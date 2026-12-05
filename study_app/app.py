import asyncio
import base64
import hashlib
import hmac
import importlib.util
import io
import ipaddress
import json
import os
import re
import time
import uuid
import warnings
from datetime import datetime
from functools import lru_cache
from mimetypes import guess_type
from pathlib import Path
from typing import Annotated, Any
from urllib.parse import urlsplit

from fastapi import (
    BackgroundTasks,
    Depends,
    FastAPI,
    File,
    Form,
    HTTPException,
    Query,
    Request,
    Response,
    UploadFile,
)
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse
from PIL import Image, ImageOps, UnidentifiedImageError
from starlette.middleware.gzip import GZipMiddleware
from starlette.types import ASGIApp, Receive, Scope, Send

from .auth import COOKIE_NAME, CSRF_HEADER, LoginThrottle, Session, SessionStore, verify_password
from .config import Settings
from .git_ops import GitError, GitRepository
from .library_validation import IMAGE_DECODE_LOCK, MAX_REFERENCE_QUERY_LENGTH
from .models import (
    CommutativeDiagramCreate,
    ContentUpdate,
    EntryCreate,
    EntryUpdate,
    ExportRequest,
    FolderCreate,
    FolderUpdate,
    GitCommitRequest,
    LoginRequest,
    MacrosUpdate,
    MoveRequest,
    ReorderRequest,
    ReviewGrade,
    ReviewReveal,
    SupplementCreate,
    VariantCreate,
    VariantUpdate,
)
from .review import ReviewEngine
from .store import LibraryStore, StoreError

_PRECOMPRESSED_SUFFIXES = {
    ".avif",
    ".br",
    ".gif",
    ".gz",
    ".jpeg",
    ".jpg",
    ".mp3",
    ".mp4",
    ".ogg",
    ".pdf",
    ".png",
    ".webm",
    ".webp",
    ".woff",
    ".woff2",
    ".zip",
}
_BROTLI_SUFFIXES = {".css", ".js", ".mjs"}
_ENCODING_WEIGHT = re.compile(r"(?:0(?:\.\d{0,3})?|1(?:\.0{0,3})?)\Z")
_GZIP_MINIMUM_SIZE = 1000
_DYNAMIC_GZIP_ETAG_SUFFIX = '-gzip"'


def _encoding_preferences(values: list[str]) -> dict[str, float]:
    preferences = {}
    for value in values:
        for item in value.split(","):
            name, separator, weight = item.strip().lower().partition(";")
            name = name.strip()
            if not separator:
                preferences[name] = 1.0
                continue
            parameter, _, quality = weight.strip().partition("=")
            quality = quality.strip()
            preferences[name] = (
                float(quality)
                if parameter.strip() == "q" and _ENCODING_WEIGHT.fullmatch(quality)
                else 0.0
            )
    return preferences


class _SelectiveGZipMiddleware:
    """Compress useful full responses without re-encoding media or byte ranges."""

    def __init__(
        self, app: ASGIApp, *, minimum_size: int = 1000, compresslevel: int = 5
    ) -> None:
        self.app = app
        self.gzip = GZipMiddleware(
            app, minimum_size=minimum_size, compresslevel=compresslevel
        )

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        headers = scope.get("headers", [])
        path = str(scope.get("path", ""))
        if (
            any(key == b"range" for key, _ in headers)
            or path == "/api/export/pdf"
            or path.startswith("/media/")
            or Path(path).suffix.casefold() in _PRECOMPRESSED_SUFFIXES
        ):
            await self.app(scope, receive, send)
            return
        values = [value.decode("latin-1") for key, value in headers if key == b"accept-encoding"]
        preferences = _encoding_preferences(values)
        gzip_weight = preferences.get("gzip", preferences.get("*", 0))
        use_gzip = gzip_weight > 0 and gzip_weight >= preferences.get("identity", 0)
        # Starlette only checks whether the header contains the string "gzip".
        # Preserve the full preferences for the static route's Brotli selection.
        scope.setdefault("state", {})["encoding_preferences"] = preferences
        scope["state"]["use_gzip"] = use_gzip
        negotiated = [
            *((key, value) for key, value in headers if key != b"accept-encoding"),
            (b"accept-encoding", b"gzip" if use_gzip else b"identity"),
        ]
        await self.gzip({**scope, "headers": negotiated}, receive, send)


SAFE_FILE = re.compile(r"^[a-f0-9]{64}\.(?:png|jpe?g|webp)$")
SAFE_DIAGRAM = re.compile(r"^[a-f0-9]{32}\.excalidraw$")
SAFE_COMMUTATIVE = re.compile(r"^[a-f0-9]{32}\.commutative\.json$")
INLINE_SCRIPT = re.compile(
    r"<script\b(?P<attributes>[^>]*)>(?P<body>.*?)</script\s*>",
    flags=re.IGNORECASE | re.DOTALL,
)
SCRIPT_SRC = re.compile(r"(?:^|\s)src\s*=", flags=re.IGNORECASE)
LOOPBACK_HOSTS = ("127.0.0.1", "localhost", "::1")
LIBRARY_PATH = re.compile(r"[a-z][a-z0-9-]*(?::[a-z][a-z0-9-]*)*")
ALLOWED_IMAGE_FORMATS = {"JPEG", "PNG", "WEBP"}
_IMAGE_DECODE_LOCK = IMAGE_DECODE_LOCK


def _host_and_port(value: str, scheme: str | None = None) -> tuple[str, int | None] | None:
    value = value.strip().casefold()
    if not value or any(character.isspace() for character in value) or "/" in value:
        return None
    port: int | None = None
    if value.startswith("["):
        closing = value.find("]")
        if closing < 0:
            return None
        host = value[1:closing]
        remainder = value[closing + 1 :]
        if remainder:
            if not remainder.startswith(":") or not remainder[1:].isdigit():
                return None
            port = int(remainder[1:])
    else:
        if value.count(":") > 1:
            return None
        if ":" in value:
            host, port_text = value.rsplit(":", 1)
            if not port_text.isdigit():
                return None
            port = int(port_text)
        else:
            host = value
    host = host.rstrip(".")
    if not host or (port is not None and not 1 <= port <= 65535):
        return None
    if port is None and scheme in {"http", "https"}:
        port = 80 if scheme == "http" else 443
    return host, port


def _configured_host(value: str) -> str:
    return (
        value[1:-1].casefold()
        if value.startswith("[") and value.endswith("]")
        else value.casefold()
    )


def _same_origin(request: Request) -> bool:
    fetch_site = request.headers.get("sec-fetch-site")
    if fetch_site and fetch_site.casefold() != "same-origin":
        return False
    source = request.headers.get("origin") or request.headers.get("referer")
    if not source:
        return False
    try:
        parsed = urlsplit(source)
        source_port = parsed.port
    except ValueError:
        return False
    if (
        parsed.scheme not in {"http", "https"}
        or parsed.username is not None
        or parsed.password is not None
        or not parsed.hostname
    ):
        return False
    request_scheme = request.url.scheme.casefold()
    if parsed.scheme.casefold() != request_scheme:
        return False
    request_target = _host_and_port(request.headers.get("host", ""), request_scheme)
    if request_target is None:
        return False
    source_target = (
        parsed.hostname.casefold().rstrip("."),
        source_port or (80 if parsed.scheme == "http" else 443),
    )
    return source_target == request_target


def _is_loopback_client(request: Request) -> bool:
    if request.client is None:
        return False
    try:
        return ipaddress.ip_address(request.client.host).is_loopback
    except ValueError:
        return request.client.host.casefold() == "localhost"


def _safe_existing_file(directory: Path, filename: str) -> Path | None:
    root = directory.resolve()
    candidate = (root / filename).resolve()
    if root not in candidate.parents or not candidate.is_file():
        return None
    return candidate


@lru_cache(maxsize=1)
def _pdf_export_available() -> bool:
    if not all(
        importlib.util.find_spec(package) is not None
        for package in ("markdown_it", "mdit_py_plugins", "playwright")
    ):
        return False
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright:
            executable = Path(playwright.chromium.executable_path)
            return executable.is_file() and os.access(executable, os.X_OK)
    except Exception:  # noqa: BLE001 - a capability probe must fail closed.
        return False


def _atomic_bytes(path: Path, value: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    try:
        with temporary.open("xb") as stream:
            stream.write(value)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def _atomic_json(path: Path, value: Any) -> None:
    _atomic_bytes(path, (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


def _json_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def _markdown_alt(value: str) -> str:
    return re.sub(r"\s+", " ", value).replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")


def _inline_script_sources(html: str) -> tuple[str, ...]:
    """Return exact CSP hashes for inline scripts in one HTML response body."""
    sources: list[str] = []
    for match in INLINE_SCRIPT.finditer(html):
        if SCRIPT_SRC.search(match.group("attributes")):
            continue
        digest = hashlib.sha256(match.group("body").encode("utf-8")).digest()
        sources.append(f"'sha256-{base64.b64encode(digest).decode('ascii')}'")
    return tuple(dict.fromkeys(sources))


def _content_security_policy(inline_script_sources: tuple[str, ...] = ()) -> str:
    script_policy = " ".join(("'self'", "'wasm-unsafe-eval'", *inline_script_sources))
    return (
        f"default-src 'self'; script-src {script_policy}; "
        "style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; "
        "font-src 'self' data:; connect-src 'self'; worker-src 'self' blob:; "
        "object-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"
    )


def _frontend_html_response(path: Path, *, cache_control: str | None = None) -> Response:
    """Serve and authorize the same immutable snapshot of an HTML file."""
    try:
        body = path.read_bytes()
        html = body.decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return HTMLResponse("<h1>Study frontend is unreadable</h1>", status_code=503)
    headers = {"Content-Security-Policy": _content_security_policy(_inline_script_sources(html))}
    if cache_control is not None:
        headers["Cache-Control"] = cache_control
    return Response(content=body, media_type="text/html", headers=headers)


def create_app(settings: Settings, local_mode: bool = False) -> FastAPI:
    store = LibraryStore(settings.data_dir, recovery_backups=False)
    # Warm the immutable search snapshot so the first editor picker/hover has
    # no disk-indexing latency.
    store.reload_search_index()
    review = ReviewEngine(store)
    review.prune_to_current_library()
    store.cleanup_completed_deletions()
    sessions = SessionStore(
        store.runtime_dir / "sessions.sqlite3",
        settings.session_days,
        settings.session_generation,
    )
    def validate_candidate_data(candidate_data: Path) -> None:
        for required_name in ("library.json", "macros.json", "review.json"):
            required = candidate_data / required_name
            if required.is_symlink() or not required.is_file():
                raise StoreError(f"upstream data is missing safe {required_name}")
        candidate_store = LibraryStore(candidate_data)
        candidate_store.reload_search_index()
        candidate_store.get_macros()
        candidate_review = ReviewEngine(candidate_store)

        log_path = candidate_data / "review-log.jsonl"
        if log_path.exists():
            if log_path.is_symlink() or not log_path.is_file():
                raise StoreError("upstream review log is unsafe")
            try:
                with log_path.open(encoding="utf-8") as stream:
                    for line_number, line in enumerate(stream, 1):
                        if line.strip() and not isinstance(json.loads(line), dict):
                            raise StoreError(
                                f"upstream review log line {line_number} is not an object"
                            )
            except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise StoreError("upstream review log is unreadable or invalid") from exc

        # Rebuild from the candidate's complete history so malformed schedules,
        # observations, or checkpoints are rejected before Git advances HEAD.
        candidate_review.validate_log()
        candidate_review.queue(include_not_due=True, limit=500)

        library_path = candidate_data / "excalidraw" / "library.excalidrawlib"
        if library_path.exists():
            if library_path.is_symlink() or not library_path.is_file():
                raise StoreError("upstream Excalidraw library is unsafe")
            try:
                template_library = json.loads(library_path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise StoreError("upstream Excalidraw library is unreadable or invalid") from exc
            if not isinstance(template_library, dict) or not isinstance(
                template_library.get("libraryItems"), list
            ):
                raise StoreError("upstream Excalidraw library has an invalid structure")

    git = GitRepository(settings.root, settings.data_dir, store.mutation_lock)
    throttle = LoginThrottle()
    app = FastAPI(title="Study", version="0.1.0", docs_url=None, redoc_url=None)
    app.add_middleware(_SelectiveGZipMiddleware, minimum_size=_GZIP_MINIMUM_SIZE, compresslevel=5)
    allowed_hosts = {
        _configured_host(host)
        for host in (LOOPBACK_HOSTS if local_mode else settings.allowed_hosts)
    }
    app.state.settings = settings
    app.state.local_mode = local_mode
    app.state.store = store
    app.state.review = review
    app.state.sessions = sessions

    @app.middleware("http")
    async def security_headers(request: Request, call_next):
        request_host = _host_and_port(request.headers.get("host", ""))
        if request_host is None or request_host[0] not in allowed_hosts:
            response = JSONResponse(status_code=400, content={"detail": "invalid Host header"})
        elif local_mode and not _is_loopback_client(request):
            response = JSONResponse(
                status_code=403, content={"detail": "local mode accepts loopback clients only"}
            )
        else:
            response = await call_next(request)
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("Referrer-Policy", "same-origin")
        quiver_frame = request.url.path == "/vendor/quiver/index.html"
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN" if quiver_frame else "DENY")
        response.headers.setdefault(
            "Permissions-Policy", "camera=(), microphone=(), geolocation=(), payment=(), usb=()"
        )
        response.headers.setdefault(
            "Content-Security-Policy",
            _content_security_policy().replace("frame-ancestors 'none'", "frame-ancestors 'self'")
            if quiver_frame else _content_security_policy(),
        )
        if request.url.path.startswith("/api/"):
            response.headers.setdefault("Cache-Control", "no-store")
        return response

    def current_session(request: Request) -> Session | None:
        if local_mode:
            return None
        token = request.cookies.get(COOKIE_NAME)
        session = sessions.get(token)
        if session is None:
            raise HTTPException(status_code=401, detail="authentication required")
        return session

    def mutation_session(request: Request) -> Session | None:
        session = current_session(request)
        if not _same_origin(request):
            raise HTTPException(status_code=403, detail="cross-origin request refused")
        expected = "local" if local_mode else session.csrf if session else ""
        provided = request.headers.get(CSRF_HEADER, "")
        if not hmac.compare_digest(provided, expected):
            raise HTTPException(status_code=403, detail="invalid CSRF token")
        return session

    Auth = Annotated[Session | None, Depends(current_session)]
    Mutation = Annotated[Session | None, Depends(mutation_session)]

    @app.exception_handler(StoreError)
    async def store_error_handler(_request: Request, exc: StoreError):
        return JSONResponse(status_code=422, content={"detail": str(exc)})

    @app.exception_handler(GitError)
    async def git_error_handler(_request: Request, exc: GitError):
        return JSONResponse(status_code=409, content={"detail": str(exc)})

    @app.get("/healthz")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    def session_info(request: Request, response: Response) -> dict[str, Any]:
        if local_mode:
            return {
                "authenticated": True,
                "auth_required": False,
                "csrf": "local",
                "local_mode": True,
            }
        cookie = request.cookies.get(COOKIE_NAME)
        session = sessions.get(cookie)
        if cookie and session is None:
            response.delete_cookie(
                COOKIE_NAME,
                path="/",
                secure=settings.secure_cookie,
                httponly=True,
                samesite="strict",
            )
        return {
            "authenticated": session is not None,
            "auth_required": True,
            "csrf": session.csrf if session else None,
            "local_mode": False,
        }

    @app.get("/api/session")
    def get_session(request: Request, response: Response) -> dict[str, Any]:
        return session_info(request, response)

    @app.post("/api/login")
    def login(request: Request, payload: LoginRequest, response: Response) -> dict[str, Any]:
        if local_mode:
            return {"authenticated": True, "csrf": "local"}
        if not _same_origin(request):
            raise HTTPException(status_code=403, detail="cross-origin request refused")
        if not settings.password_hash:
            raise HTTPException(status_code=503, detail="server mode has no configured password")
        remote = request.client.host if request.client else "unknown"
        if not throttle.check(remote):
            raise HTTPException(
                status_code=429,
                detail="too many login attempts; try again later",
                headers={"Retry-After": "300"},
            )
        if not verify_password(payload.password, settings.password_hash):
            throttle.fail(remote)
            time.sleep(0.35)
            raise HTTPException(status_code=401, detail="incorrect password")
        throttle.succeed(remote)
        sessions.revoke(request.cookies.get(COOKIE_NAME))
        session = sessions.create()
        response.set_cookie(
            COOKIE_NAME,
            session.token,
            httponly=True,
            secure=settings.secure_cookie,
            samesite="strict",
            max_age=settings.session_days * 86400,
            path="/",
        )
        return {"authenticated": True, "csrf": session.csrf}

    @app.post("/api/logout")
    def logout(request: Request, response: Response, _session: Mutation) -> dict[str, bool]:
        sessions.revoke(request.cookies.get(COOKIE_NAME))
        response.delete_cookie(
            COOKIE_NAME,
            path="/",
            secure=settings.secure_cookie,
            httponly=True,
            samesite="strict",
        )
        return {"authenticated": False}

    def bootstrap_payload(library: dict[str, Any], review_stats: dict[str, Any]) -> dict[str, Any]:
        return {
            **library,
            "review": review_stats,
            "capabilities": {
                "editing": True,
                "pdf_export": _pdf_export_available(),
                "excalidraw": True,
                "commutative_diagrams": True,
                "local_mode": local_mode,
            },
        }

    def compact_reader_library(library: dict[str, Any]) -> None:
        for entry in library["entries"]:
            # The folder already carries its namespace. Only alternate
            # formulation IDs are needed to resolve a URL before opening it.
            del entry["canonical_tag"]
            entry["formulations"] = [variant for variant in entry["formulations"] if not variant["main"]]

    @app.get("/api/bootstrap")
    def bootstrap(
        _session: Auth,
        compact: Annotated[bool, Query()] = False,
        navigation: Annotated[bool, Query()] = False,
        reader: Annotated[bool, Query()] = False,
    ) -> JSONResponse:
        with store.mutation_lock:
            library = store.snapshot(
                include_tree=not (compact or navigation or reader), navigation_only=navigation or reader,
            )
            review_stats = review.stats(library)
        if reader:
            compact_reader_library(library)
        payload = bootstrap_payload(library, review_stats)
        if not reader:
            payload["git"] = git.status()
        return JSONResponse(payload)

    @app.get("/api/startup")
    def startup(
        request: Request,
        tag: Annotated[str | None, Query(max_length=MAX_REFERENCE_QUERY_LENGTH)] = None,
    ) -> JSONResponse:
        response = Response()
        session = session_info(request, response)
        if not session["authenticated"]:
            payload = JSONResponse({"session": session})
            if cookie := response.headers.get("set-cookie"):
                payload.headers["set-cookie"] = cookie
            return payload
        if tag is not None and LIBRARY_PATH.fullmatch(tag) is None:
            tag = ""
        with store.mutation_lock:
            library, entry = store.startup_snapshot(tag)
            review_stats = review.stats(library)
        compact_reader_library(library)
        return JSONResponse({
            "session": session, "library": bootstrap_payload(library, review_stats), "entry": entry,
        })

    @app.get("/api/entries/{entry_id}")
    def get_entry(entry_id: str, _session: Auth) -> dict[str, Any]:
        return store.get_entry(entry_id)

    @app.get("/api/entries/{entry_id}/linked-items")
    def linked_items(
        entry_id: str,
        _session: Auth,
        offset: Annotated[int, Query(ge=0)] = 0,
        limit: Annotated[int, Query(ge=1, le=200)] = 40,
    ) -> dict[str, Any]:
        return store.linked_items(entry_id, offset, limit)

    @app.get("/api/search")
    def search(
        q: Annotated[str, Query(min_length=1, max_length=1000)],
        _session: Auth,
        folder_id: Annotated[str | None, Query(max_length=128)] = None,
        limit: Annotated[int, Query(ge=1, le=200)] = 40,
    ) -> dict[str, Any]:
        return {"results": store.search(q, limit, folder_id)}

    @app.get("/api/references/resolve")
    def resolve_reference(
        folder_id: Annotated[str, Query(min_length=1, max_length=128)],
        tag: Annotated[str, Query(min_length=1, max_length=MAX_REFERENCE_QUERY_LENGTH)],
        _session: Auth,
    ) -> dict[str, Any]:
        return store.resolve_reference(folder_id, tag)

    @app.get("/api/references/resolve-batch")
    def resolve_references(
        folder_id: Annotated[str, Query(min_length=1, max_length=128)],
        tag: Annotated[
            list[Annotated[str, Query(min_length=1, max_length=MAX_REFERENCE_QUERY_LENGTH)]],
            Query(min_length=1, max_length=100),
        ],
        _session: Auth,
        preview: Annotated[bool, Query()] = True,
    ) -> dict[str, Any]:
        return store.resolve_references(folder_id, tag, preview=preview)

    @app.get("/api/references/candidates")
    def reference_candidates(
        folder_id: Annotated[str, Query(min_length=1, max_length=128)],
        _session: Auth,
        q: Annotated[str, Query(max_length=1000)] = "",
        limit: Annotated[int, Query(ge=1, le=200)] = 40,
    ) -> dict[str, Any]:
        return {"results": store.reference_candidates(folder_id, q, limit)}

    @app.post("/api/folders")
    def create_folder(payload: FolderCreate, _session: Mutation) -> dict[str, Any]:
        return store.create_folder(payload.name, payload.slug, payload.parent_id, payload.index)

    @app.patch("/api/folders/{folder_id}")
    def update_folder(
        folder_id: str,
        payload: FolderUpdate,
        _session: Mutation,
        include_review_stats: Annotated[bool, Query()] = False,
        include_git: Annotated[bool, Query()] = True,
    ) -> dict[str, Any]:
        updates = payload.model_dump(exclude_unset=True)
        if not include_review_stats:
            return store.update_folder(folder_id, updates)
        with store.mutation_lock:
            folder = store.update_folder(folder_id, updates)
            review_stats = review.stats()
        return {"folder": folder, "review": review_stats, **({"git": git.status()} if include_git else {})}

    @app.delete("/api/folders/{folder_id}")
    def delete_folder(
        folder_id: str,
        _session: Mutation,
        background_tasks: BackgroundTasks,
        recursive: Annotated[bool, Query()] = False,
        include_library: Annotated[bool, Query()] = True,
    ) -> dict[str, Any]:
        with store.mutation_lock:
            review.validate_log()
            deletion = store.delete_folder(folder_id, recursive=recursive)
            snapshot = store.snapshot(include_tree=include_library)
            review_cleanup = review.prune_to_current_library(snapshot)
            background_tasks.add_task(store.cleanup_completed_deletions)
            return {
                "ok": True,
                "deletion": deletion,
                "review_cleanup": review_cleanup,
                **({"library": snapshot} if include_library else {}),
            }

    @app.post("/api/entries")
    def create_entry(payload: EntryCreate, _session: Mutation) -> dict[str, Any]:
        return store.create_entry(
            payload.folder_id,
            payload.kind,
            payload.title,
            payload.tag,
            payload.header,
            payload.content,
            payload.review_modes,
            payload.index,
            payload.review_enabled,
            payload.proof_review_enabled,
        )

    @app.patch("/api/entries/{entry_id}")
    def update_entry(
        entry_id: str,
        payload: EntryUpdate,
        _session: Mutation,
        include_review_stats: Annotated[bool, Query()] = False,
        include_git: Annotated[bool, Query()] = True,
    ) -> dict[str, Any]:
        updates = payload.model_dump(exclude_unset=True)
        with store.mutation_lock:
            if "kind" in updates:
                review.validate_log()
            updated = store.update_entry(entry_id, updates)
            if "kind" in updates:
                review.prune_to_current_library()
            if not include_review_stats:
                return updated
            review_stats = review.stats()
        return {"entry": updated, "review": review_stats, **({"git": git.status()} if include_git else {})}

    @app.delete("/api/entries/{entry_id}")
    def delete_entry(
        entry_id: str,
        _session: Mutation,
        background_tasks: BackgroundTasks,
        include_library: Annotated[bool, Query()] = True,
    ) -> dict[str, Any]:
        with store.mutation_lock:
            review.validate_log()
            deletion = store.delete_entry(entry_id)
            snapshot = store.snapshot(include_tree=include_library)
            review_cleanup = review.prune_to_current_library(snapshot)
            background_tasks.add_task(store.cleanup_completed_deletions)
            return {
                "ok": True,
                "deletion": deletion,
                "review_cleanup": review_cleanup,
                **({"library": snapshot} if include_library else {}),
            }

    @app.put("/api/entries/{entry_id}/content/{variant_id}")
    def update_content(entry_id: str, variant_id: str, payload: ContentUpdate, _session: Mutation):
        return store.write_variant_content(entry_id, variant_id, payload.content)

    @app.post("/api/entries/{entry_id}/formulations")
    def add_formulation(entry_id: str, payload: VariantCreate, _session: Mutation):
        return store.add_formulation(entry_id, payload.model_dump())

    @app.post("/api/entries/{entry_id}/supplements")
    def add_supplement(entry_id: str, payload: SupplementCreate, _session: Mutation):
        with store.mutation_lock:
            if not payload.subtag:
                review.finish_removed_card_cleanup(entry_id, "solve" if payload.kind == "sl" else "proof-plan")
            return store.add_supplement(entry_id, payload.model_dump())

    @app.delete("/api/entries/{entry_id}/supplements/{supplement_id}")
    def delete_supplement(
        entry_id: str, supplement_id: str, _session: Mutation,
        expected_main_id: Annotated[str | None, Query()] = None,
    ):
        with store.mutation_lock:
            review.validate_log()
            entry = store.delete_supplement(entry_id, supplement_id, expected_main_id)
            if not entry["supplements"]:
                review.prune_to_current_library()
            return entry

    @app.patch("/api/entries/{entry_id}/variants/{variant_id}")
    def update_variant(entry_id: str, variant_id: str, payload: VariantUpdate, _session: Mutation):
        return store.update_variant(entry_id, variant_id, payload.model_dump(exclude_unset=True))

    @app.post("/api/items/{item_type}/{item_id}/move")
    def move_item(
        item_type: str, item_id: str, payload: MoveRequest, _session: Mutation,
        include_library: Annotated[bool, Query()] = True,
    ):
        store.move_item(item_type, item_id, payload.destination_folder_id, payload.index)
        return {"ok": True, **({"library": store.snapshot()} if include_library else {})}

    @app.put("/api/folders/{folder_id}/order")
    def reorder(folder_id: str, payload: ReorderRequest, _session: Mutation):
        store.reorder_entries(folder_id, payload.entry_ids)
        return {"ok": True, "library": store.snapshot()}

    @app.put("/api/macros")
    def update_macros(payload: MacrosUpdate, _session: Mutation):
        return store.set_macros(payload.macros)

    async def prepare_image(upload: UploadFile) -> tuple[str, int, int, bytes]:
        limit = settings.max_upload_mb * 1024 * 1024
        try:
            raw = await upload.read(limit + 1)
        finally:
            await upload.close()
        if len(raw) > limit:
            raise HTTPException(
                status_code=413, detail=f"image exceeds {settings.max_upload_mb} MB"
            )
        if not raw:
            raise HTTPException(status_code=415, detail="the uploaded image is empty")
        pixel_limit = settings.max_image_megapixels * 1_000_000
        try:
            with _IMAGE_DECODE_LOCK:
                previous_limit = Image.MAX_IMAGE_PIXELS
                Image.MAX_IMAGE_PIXELS = pixel_limit
                try:
                    with warnings.catch_warnings():
                        warnings.simplefilter("error", Image.DecompressionBombWarning)
                        with Image.open(io.BytesIO(raw)) as opened:
                            if opened.format not in ALLOWED_IMAGE_FORMATS:
                                raise UnidentifiedImageError("image format is not allowed")
                            if getattr(opened, "is_animated", False):
                                raise UnidentifiedImageError("animated images are not allowed")
                            source_width, source_height = opened.size
                            if (
                                source_width <= 0
                                or source_height <= 0
                                or source_width * source_height > pixel_limit
                            ):
                                raise HTTPException(
                                    status_code=413, detail="decoded image is too large"
                                )
                            opened.verify()
                        with Image.open(io.BytesIO(raw)) as opened:
                            image = ImageOps.exif_transpose(opened)
                            width, height = image.size
                            if width <= 0 or height <= 0 or width * height > pixel_limit:
                                raise HTTPException(
                                    status_code=413, detail="decoded image is too large"
                                )
                            image.load()
                            if image.mode not in {"RGB", "RGBA"}:
                                has_alpha = "A" in image.getbands() or "transparency" in image.info
                                image = image.convert("RGBA" if has_alpha else "RGB")
                            output = io.BytesIO()
                            image.save(output, format="PNG", optimize=True)
                            normalized = output.getvalue()
                finally:
                    Image.MAX_IMAGE_PIXELS = previous_limit
        except (MemoryError, Image.DecompressionBombError, Image.DecompressionBombWarning) as exc:
            raise HTTPException(status_code=413, detail="decoded image is too large") from exc
        except (UnidentifiedImageError, OSError) as exc:
            raise HTTPException(status_code=415, detail="unsupported or unsafe image") from exc
        digest = hashlib.sha256(normalized).hexdigest()
        filename = f"{digest}.png"
        return filename, width, height, normalized

    @app.post("/api/entries/{entry_id}/images")
    async def upload_image(
        entry_id: str,
        _session: Mutation,
        image: Annotated[UploadFile, File()],
        alt: Annotated[str, Form()] = "Pasted image",
        width: Annotated[int, Form()] = 70,
        invert_lightness: Annotated[bool, Form()] = False,
    ):
        filename, pixels_wide, pixels_high, normalized = await prepare_image(image)
        width = min(100, max(10, width))
        asset = {
            "id": uuid.uuid4().hex,
            "kind": "image",
            "path": f"media/{filename}",
            "alt": alt.strip()[:240] or "Image",
            "width": width,
            "invert_lightness": invert_lightness,
            "pixels": [pixels_wide, pixels_high],
        }
        asset = store.register_asset(entry_id, asset, {"path": normalized})
        fragment = f"width={width}" + ("&invert=lightness" if invert_lightness else "")
        asset["markdown"] = f"![{_markdown_alt(asset['alt'])}](/media/{filename}#{fragment})"
        return asset

    @app.post("/api/entries/{entry_id}/diagrams/excalidraw")
    async def save_excalidraw(
        entry_id: str,
        _session: Mutation,
        scene: Annotated[str, Form()],
        preview: Annotated[UploadFile, File()],
        name: Annotated[str, Form()] = "Diagram",
        width: Annotated[int, Form()] = 76,
        invert_lightness: Annotated[bool, Form()] = True,
    ):
        if len(scene.encode("utf-8")) > 8 * 1024 * 1024:
            raise HTTPException(status_code=413, detail="Excalidraw scene is too large")
        try:
            parsed = json.loads(scene)
        except (json.JSONDecodeError, RecursionError) as exc:
            raise HTTPException(status_code=422, detail="invalid Excalidraw JSON") from exc
        if not isinstance(parsed, dict) or not isinstance(parsed.get("elements", []), list):
            raise HTTPException(status_code=422, detail="invalid Excalidraw scene")
        diagram_id = uuid.uuid4().hex
        source_name = f"{diagram_id}.excalidraw"
        preview_name, pixels_wide, pixels_high, normalized = await prepare_image(preview)
        width = min(100, max(10, width))
        asset = {
            "id": diagram_id,
            "kind": "excalidraw",
            "source": f"diagrams/{source_name}",
            "path": f"media/{preview_name}",
            "alt": name.strip()[:240] or "Diagram",
            "width": width,
            "invert_lightness": invert_lightness,
            "pixels": [pixels_wide, pixels_high],
        }
        asset = store.register_asset(
            entry_id,
            asset,
            {"path": normalized, "source": _json_bytes(parsed)},
        )
        fragment = f"width={width}" + ("&invert=lightness" if invert_lightness else "")
        asset["markdown"] = (
            f"![{_markdown_alt(asset['alt'])}](/media/{preview_name}#{fragment})\n"
            f"<!-- excalidraw:{source_name} -->"
        )
        return asset

    @app.get("/api/diagrams/{filename}")
    def get_diagram(filename: str, _session: Auth):
        if not SAFE_DIAGRAM.fullmatch(filename):
            raise HTTPException(status_code=404)
        path = store.resolve_excalidraw_file(filename)
        if path is None:
            raise HTTPException(status_code=404)
        return FileResponse(
            path, media_type="application/json", headers={"Cache-Control": "no-store"}
        )

    @app.get("/api/excalidraw/library")
    def get_excalidraw_library(_session: Auth):
        root = store.data_dir / "excalidraw"
        configured_path = root / "library.excalidrawlib"
        path = _safe_existing_file(root, "library.excalidrawlib")
        if path is None and not configured_path.exists() and not configured_path.is_symlink():
            return {"type": "excalidrawlib", "version": 2, "libraryItems": []}
        if path is None:
            raise HTTPException(status_code=500, detail="the Excalidraw template library is unsafe")
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
            raise HTTPException(
                status_code=500, detail="the Excalidraw template library is invalid"
            ) from exc

    @app.put("/api/excalidraw/library")
    async def put_excalidraw_library(request: Request, _session: Mutation):
        raw = await request.body()
        if len(raw) > 8 * 1024 * 1024:
            raise HTTPException(status_code=413, detail="template library is too large")
        try:
            value = json.loads(raw)
        except (UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
            raise HTTPException(status_code=422, detail="invalid template library JSON") from exc
        if not isinstance(value, dict) or not isinstance(value.get("libraryItems"), list):
            raise HTTPException(status_code=422, detail="invalid Excalidraw template library")
        value["type"] = "excalidrawlib"
        value["version"] = 2
        path = store.data_dir / "excalidraw" / "library.excalidrawlib"
        with store.mutation_lock:
            _atomic_json(path, value)
        return {"ok": True, "items": len(value["libraryItems"])}

    @app.post("/api/entries/{entry_id}/diagrams/commutative")
    def save_commutative(entry_id: str, payload: CommutativeDiagramCreate, _session: Mutation):
        node_ids = [node.id for node in payload.nodes]
        if len(set(node_ids)) != len(node_ids):
            raise HTTPException(status_code=422, detail="diagram node ids must be unique")
        known = set(node_ids)
        if any(arrow.source not in known or arrow.target not in known for arrow in payload.arrows):
            raise HTTPException(
                status_code=422, detail="every arrow endpoint must name a diagram node"
            )
        diagram_id = uuid.uuid4().hex
        filename = f"{diagram_id}.commutative.json"
        diagram = {"version": 1, **payload.model_dump()}
        asset = {
            "id": diagram_id,
            "kind": "commutative",
            "source": f"diagrams/{filename}",
            "alt": payload.name,
            "width": payload.width,
        }
        asset = store.register_asset(
            entry_id, asset, {"source": _json_bytes(diagram)}
        )
        asset["markdown"] = f"[[commutative:{diagram_id}|width={payload.width}]]"
        return asset

    @app.get("/api/commutative/{filename}")
    def get_commutative(filename: str, _session: Auth):
        if not SAFE_COMMUTATIVE.fullmatch(filename):
            raise HTTPException(status_code=404)
        path = store.resolve_commutative_file(filename)
        if path is None:
            raise HTTPException(status_code=404)
        return FileResponse(
            path, media_type="application/json", headers={"Cache-Control": "private, max-age=60"}
        )

    @app.get("/media/{filename}")
    def media(filename: str, _session: Auth):
        if not SAFE_FILE.fullmatch(filename):
            raise HTTPException(status_code=404)
        path = store.resolve_media_file(filename)
        if path is None:
            raise HTTPException(status_code=404)
        media_type = {
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".webp": "image/webp",
        }[path.suffix.casefold()]
        return FileResponse(
            path,
            media_type=media_type,
            headers={"Cache-Control": "private, max-age=31536000, immutable"},
        )

    @app.get("/api/review/stats")
    def review_stats(_session: Auth) -> dict[str, Any]:
        return review.stats()

    @app.get("/api/review/queue")
    def review_queue(_session: Auth, include_not_due: bool = False, limit: int = 100):
        return {
            "cards": review.queue(include_not_due=include_not_due, limit=min(500, max(1, limit)))
        }

    @app.get("/api/review/calendar")
    def review_calendar(
        _session: Auth,
        start: datetime | None = None,
        end: datetime | None = None,
        include_inactive: bool = False,
        timezone_name: Annotated[
            str, Query(alias="timezone", min_length=1, max_length=128)
        ] = "UTC",
    ):
        return review.calendar(
            start=start,
            end=end,
            include_inactive=include_inactive,
            timezone_name=timezone_name,
        )

    @app.post("/api/review/{card_id:path}/reveal")
    def reveal(card_id: str, payload: ReviewReveal, _session: Mutation):
        if payload.overt and not payload.attempt.strip():
            raise HTTPException(
                status_code=422,
                detail="a written attempt cannot be empty",
            )
        return review.reveal(card_id, payload.model_dump())

    @app.post("/api/review/{card_id:path}/grade")
    def grade(card_id: str, payload: ReviewGrade, _session: Mutation):
        return review.grade(card_id, payload.attempt_id, payload.grade)

    @app.get("/api/git/status")
    def git_status(_session: Auth):
        return git.status()

    @app.post("/api/git/commit")
    def git_commit(payload: GitCommitRequest, _session: Mutation):
        with store.mutation_lock:
            review.prune_to_current_library()
            return git.commit_content(payload.message)

    @app.post("/api/git/pull")
    def git_pull(_session: Mutation):
        with store.mutation_lock:
            result = git.pull_fast_forward(validate_candidate_data)
            store.ensure_layout()
            store.reload_search_index()
            review.prune_to_current_library()
            review.stats()
            return result

    @app.post("/api/export/pdf")
    async def create_pdf(payload: ExportRequest, _session: Mutation):
        if not await asyncio.to_thread(_pdf_export_available):
            raise HTTPException(status_code=503, detail="PDF export dependencies are not installed")
        from .export import export_pdf

        entries = store.ordered_entries(
            folder_id=payload.folder_id,
            recursive=payload.recursive,
            kinds=set(payload.kinds),
        )
        title = payload.title or "Study export"
        mathjax = settings.frontend_public / "vendor" / "mathjax" / "tex-svg.js"
        target = await export_pdf(store, entries, title, payload.include_supplements, mathjax)
        safe_title = re.sub(r"[^A-Za-z0-9._-]+", "-", title).strip("-") or "study"
        return FileResponse(target, media_type="application/pdf", filename=f"{safe_title}.pdf")

    @app.get("/api/webmcp/library-summary")
    def webmcp_summary(_session: Auth):
        with store.mutation_lock:
            snapshot = store.snapshot()
            due = review.stats(snapshot)["due"]
        return {
            "folders": len(snapshot["folders"]),
            "entries": len(snapshot["entries"]),
            "due": due,
        }

    @app.get("/{path:path}")
    def frontend(path: str, request: Request):
        if path in {"api", "media"} or path.startswith(("api/", "media/")):
            raise HTTPException(status_code=404, detail="API route not found")
        root = settings.frontend_public
        candidate = (root / path).resolve()
        if root.exists() and root.resolve() in candidate.parents and candidate.is_file():
            if candidate.suffix.casefold() == ".html":
                response = _frontend_html_response(candidate)
                if path == "vendor/quiver/index.html":
                    response.headers["Content-Security-Policy"] = response.headers[
                        "Content-Security-Policy"
                    ].replace("frame-ancestors 'none'", "frame-ancestors 'self'")
                return response
            cache_control = (
                "private, max-age=31536000, immutable"
                if path.startswith("_next/static/")
                else "private, max-age=3600"
                if path.startswith("vendor/")
                else "no-cache"
            )
            stat_result = candidate.stat()
            headers = {"Cache-Control": cache_control}
            media_type = None
            vary_encoding = candidate.suffix in _BROTLI_SUFFIXES and stat_result.st_size >= _GZIP_MINIMUM_SIZE
            use_gzip = getattr(request.state, "use_gzip", False) and vary_encoding
            if vary_encoding and "range" not in request.headers:
                compressed = _safe_existing_file(root, f"{path}.br")
                if compressed is not None:
                    compressed_stat = compressed.stat()
                    preferences = request.state.encoding_preferences
                    brotli = preferences.get("br", preferences.get("*", 0))
                    gzip = preferences.get("gzip", preferences.get("*", 0))
                    if (compressed_stat.st_mtime_ns >= stat_result.st_mtime_ns
                            and brotli > 0 and brotli >= max(gzip, preferences.get("identity", 0))):
                        media_type = guess_type(candidate)[0]
                        candidate, stat_result = compressed, compressed_stat
                        headers["Content-Encoding"] = "br"
                        headers["Vary"] = "Accept-Encoding"
                        headers["Accept-Ranges"] = "none"
                        use_gzip = False
            response = FileResponse(candidate, stat_result=stat_result, media_type=media_type,
                                    headers=headers)
            if use_gzip:
                response.headers["ETag"] = response.headers["etag"][:-1] + _DYNAMIC_GZIP_ETAG_SUFFIX
            validators = request.headers.get("if-none-match", "")
            if any(value.strip().removeprefix("W/") in {"*", response.headers["etag"]}
                   for value in validators.split(",")):
                revalidation_headers = {
                    key: response.headers[key] for key in ("etag", "last-modified", "cache-control")
                }
                if vary_encoding:
                    revalidation_headers["Vary"] = "Accept-Encoding"
                return Response(status_code=304, headers=revalidation_headers)
            return response
        if path in {"_next", "vendor"} or path.startswith(("_next/", "vendor/")):
            raise HTTPException(status_code=404, detail="Frontend asset not found")
        if Path(path).suffix:
            raise HTTPException(status_code=404, detail="Frontend file not found")
        index = _safe_existing_file(root, "index.html")
        if index is not None:
            return _frontend_html_response(index, cache_control="no-cache")
        return HTMLResponse("<h1>Study interface is missing</h1>", status_code=503)

    return app

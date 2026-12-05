from __future__ import annotations

import copy
import hashlib
import json
import os
import re
import shutil
import threading
import time
import uuid
from bisect import bisect_left
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from datetime import datetime, timezone
from itertools import pairwise
from pathlib import Path
from types import TracebackType
from typing import Any, BinaryIO, Literal

try:
    import fcntl
except ImportError:  # pragma: no cover - Windows uses msvcrt below.
    fcntl = None  # type: ignore[assignment]

try:
    import msvcrt
except ImportError:  # pragma: no cover - POSIX uses fcntl above.
    msvcrt = None  # type: ignore[assignment]

from .library_validation import (
    COMMUTATIVE_PATH_RE,
    EXCALIDRAW_PATH_RE,
    MEDIA_PATH_RE,
    LibraryValidationError,
    validate_library,
)
from .scoped_deletion import ScopedDeletionError, ScopedDeletions
from .search_index import LibrarySearchIndex, SearchIndexError

SLUG_RE = re.compile(r"^[a-z][a-z0-9-]*$")
KINDS = {"ax", "df", "rk", "th", "pb"}
ALT_KINDS = {"ax", "df", "th"}
SUPPLEMENT_BY_ENTRY = {"th": "pf", "pb": "sl"}
REVIEW_MODES_BY_KIND = {
    "ax": {"statement"},
    "df": {"statement"},
    "rk": {"statement"},
    "th": {"statement", "proof-plan"},
    "pb": {"solve"},
}
SUPPLEMENT_REVIEW_MODE = {"th": "proof-plan", "pb": "solve"}
SEARCH_STALENESS_SECONDS = 0.25
V2_LIBRARY_ROOT = "library"
V2_ROOT_METADATA = "_library.json"
V2_DEEP_DIRECTORY = "_deep"
V2_FOLDER_METADATA = "_folder.json"
V2_ITEMS_DIRECTORY = "_items"
V2_ENTRY_METADATA = "_entry.json"
V2_ASSETS_DIRECTORY = "assets"
V2_WRITE_JOURNAL = "library-write-journal.tmp"
V2_ENTRY_WRITE_JOURNAL = "library-entry-write-journal.tmp"
V2_RANK_GAP = 1 << 32
V2_MAX_RANK = (1 << 63) - 1
V2_MAX_RELATIVE_PATH = 768
V2_ENTRY_PATH_RESERVE = len("/_items/th/") + 80 + 1 + len("formulation.") + 128 + len(".md")


class StoreError(ValueError):
    pass


class _SharedFileLockState:
    def __init__(self) -> None:
        self.thread_lock = threading.RLock()
        self.depth = 0
        self.stream: BinaryIO | None = None


_FILE_LOCK_STATES_GUARD = threading.Lock()
_FILE_LOCK_STATES: dict[Path, _SharedFileLockState] = {}


class _InterprocessRLock:
    """Reentrant in-process lock backed by one advisory lock per data root."""

    def __init__(self, path: Path):
        self.path = path
        key = path.resolve()
        with _FILE_LOCK_STATES_GUARD:
            self._state = _FILE_LOCK_STATES.setdefault(key, _SharedFileLockState())

    def _open_lock_file(self) -> BinaryIO:
        flags = os.O_CREAT | os.O_RDWR
        if hasattr(os, "O_NOFOLLOW"):
            flags |= os.O_NOFOLLOW
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            if os.name != "nt" and os.open in os.supports_dir_fd:
                parent_flags = os.O_RDONLY
                if hasattr(os, "O_DIRECTORY"):
                    parent_flags |= os.O_DIRECTORY
                if hasattr(os, "O_NOFOLLOW"):
                    parent_flags |= os.O_NOFOLLOW
                parent_descriptor = os.open(self.path.parent, parent_flags)
                try:
                    descriptor = os.open(
                        self.path.name,
                        flags,
                        0o600,
                        dir_fd=parent_descriptor,
                    )
                finally:
                    os.close(parent_descriptor)
            else:  # pragma: no cover - POSIX exercises the dirfd-safe path.
                if self.path.parent.is_symlink():
                    raise OSError("authored-data runtime directory is a symbolic link")
                descriptor = os.open(self.path, flags, 0o600)
        except OSError as exc:
            raise StoreError("cannot open the authored-data mutation lock") from exc
        return os.fdopen(descriptor, "r+b", buffering=0)

    @staticmethod
    def _acquire_file(stream: BinaryIO) -> None:
        if fcntl is not None:
            fcntl.flock(stream.fileno(), fcntl.LOCK_EX)
            return
        if msvcrt is not None:  # pragma: no cover - exercised on Windows.
            if os.fstat(stream.fileno()).st_size == 0:
                stream.write(b"\0")
                stream.flush()
            stream.seek(0)
            while True:
                try:
                    msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
                    return
                except OSError:
                    time.sleep(0.05)
        raise StoreError("this platform cannot lock authored data safely")

    @staticmethod
    def _release_file(stream: BinaryIO) -> None:
        if fcntl is not None:
            fcntl.flock(stream.fileno(), fcntl.LOCK_UN)
        elif msvcrt is not None:  # pragma: no cover - exercised on Windows.
            stream.seek(0)
            msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)

    def __enter__(self):
        state = self._state
        state.thread_lock.acquire()
        try:
            if state.depth == 0:
                stream = self._open_lock_file()
                try:
                    self._acquire_file(stream)
                except BaseException:
                    stream.close()
                    raise
                state.stream = stream
            state.depth += 1
            return self
        except BaseException:
            state.thread_lock.release()
            raise

    def __exit__(
        self,
        _exc_type: type[BaseException] | None,
        _exc: BaseException | None,
        _traceback: TracebackType | None,
    ) -> None:
        state = self._state
        try:
            state.depth -= 1
            if state.depth == 0:
                stream = state.stream
                state.stream = None
                if stream is not None:
                    try:
                        self._release_file(stream)
                    finally:
                        stream.close()
        finally:
            state.thread_lock.release()


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _atomic_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
    try:
        with temporary.open("x", encoding="utf-8") as stream:
            stream.write(text)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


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


def _fsync_directory(path: Path) -> None:
    """Durably record directory-entry changes where directory fsync is supported."""
    if os.name == "nt":  # pragma: no cover - Windows cannot open directories this way.
        return
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def _atomic_json(path: Path, value: Any) -> None:
    _atomic_text(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def _slug(value: str, label: str = "slug") -> str:
    value = value.strip().lower()
    if not SLUG_RE.fullmatch(value):
        raise StoreError(
            f"{label} must start with a letter and use lowercase letters, digits, or hyphens"
        )
    return value


class LibraryStore:
    """Git-friendly content store with atomic metadata and Markdown writes."""

    def __init__(self, data_dir: Path, *, recovery_backups: bool = True):
        self.data_dir = data_dir.resolve()
        self.recovery_backups = recovery_backups
        self.library_path = self.data_dir / "library.json"
        self.macros_path = self.data_dir / "macros.json"
        self.legacy_content_dir = self.data_dir / "content"
        self.library_dir = self.data_dir / V2_LIBRARY_ROOT
        self.media_dir = self.data_dir / "media"
        self.diagram_dir = self.data_dir / "diagrams"
        self.templates_dir = self.data_dir / "excalidraw" / "templates"
        self.exports_dir = self.data_dir / "exports"
        self.runtime_dir = self.data_dir / "runtime"
        self._lock = _InterprocessRLock(self.runtime_dir / "library-lock.tmp")
        self._search_index: LibrarySearchIndex | None = None
        self._last_search_index: LibrarySearchIndex | None = None
        self._search_signatures: dict[Path, tuple[int, int, int, int, int] | None] = {}
        self._next_search_staleness_check = 0.0
        self._search_build_count = 0
        self._search_content_read_count = 0
        self._search_content_cache: dict[
            str, tuple[str, Path, tuple[int, int, int, int, int]]
        ] = {}
        self._library_cache: dict[str, Any] | None = None
        self._library_signatures: dict[
            Path, tuple[int, int, int, int, int] | None
        ] = {}
        self._v2_folder_paths: dict[str, Path] = {}
        self._v2_entry_paths: dict[str, Path] = {}
        self._v2_folder_ranks: dict[str, int] = {}
        self._v2_entry_ranks: dict[str, int] = {}
        self._v2_signature_paths: set[Path] = set()
        self._v2_transaction_depth = 0
        self._scoped_deletions = ScopedDeletions(self.data_dir, _atomic_json, _fsync_directory)
        with self._lock:
            self._ensure_layout()

    def _format_version(self) -> int:
        if not self.library_path.exists():
            return 1
        try:
            with self.library_path.open(encoding="utf-8") as stream:
                value = json.load(stream)
        except (OSError, UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
            raise StoreError("library.json is unreadable or invalid") from exc
        if not isinstance(value, dict) or value.get("version") not in {1, 2}:
            raise StoreError("unsupported library version")
        if value["version"] == 2 and value != {"version": 2, "root": V2_LIBRARY_ROOT}:
            raise StoreError("library.json has an invalid version 2 marker")
        return int(value["version"])

    @property
    def content_dir(self) -> Path:
        return self.library_dir if self._format_version() == 2 else self.legacy_content_dir

    @property
    def format_version(self) -> int:
        return self._format_version()

    @property
    def mutation_lock(self) -> Any:
        """Application-wide lock shared with review and Git mutations."""
        return self._lock

    def _ensure_layout(self) -> None:
        root = self.data_dir.resolve()
        common_directories = (
            self.data_dir,
            self.media_dir,
            self.diagram_dir,
            self.templates_dir,
            self.exports_dir,
            self.runtime_dir,
        )
        for directory in common_directories:
            try:
                directory.mkdir(parents=True, exist_ok=True)
            except OSError as exc:
                raise StoreError(f"cannot create data directory: {directory.name}") from exc
            resolved = directory.resolve()
            if not resolved.is_dir() or (
                directory != self.data_dir and root not in resolved.parents
            ):
                raise StoreError(
                    f"data directory escapes the configured data root: {directory.name}"
                )
        for metadata in (self.library_path, self.macros_path):
            if metadata.is_symlink():
                raise StoreError(f"{metadata.name} cannot be a symbolic link")
        if not self.library_path.exists():
            if self.legacy_content_dir.exists():
                raise StoreError(
                    "library.json is missing while the legacy content directory exists"
                )
            if self.library_dir.is_symlink():
                raise StoreError("version 2 library root cannot be a symbolic link")
            try:
                self.library_dir.mkdir(parents=False, exist_ok=True)
                children = list(self.library_dir.iterdir())
            except OSError as exc:
                raise StoreError("cannot initialize the version 2 library root") from exc
            root_metadata = self.library_dir / V2_ROOT_METADATA
            if children:
                if children != [root_metadata] or self._read_json_object(
                    root_metadata, "version 2 root metadata"
                ) != {"version": 1}:
                    raise StoreError("library.json is missing beside a nonempty library tree")
            else:
                _atomic_json(root_metadata, {"version": 1})
            _atomic_json(self.library_path, {"version": 2, "root": V2_LIBRARY_ROOT})
        version = self._format_version()
        try:
            self._scoped_deletions.recover(conflicting_writes=any(
                (self.runtime_dir / name).exists() or (self.runtime_dir / name).is_symlink()
                for name in (V2_WRITE_JOURNAL, V2_ENTRY_WRITE_JOURNAL)
            ))
        except (ScopedDeletionError, OSError) as exc:
            raise StoreError(str(exc)) from exc
        if version == 2:
            self._recover_v2_entry_write()
            self._recover_v2_write()
        content_root = self.library_dir if version == 2 else self.legacy_content_dir
        if version == 1:
            try:
                content_root.mkdir(parents=True, exist_ok=True)
            except OSError as exc:
                raise StoreError(f"cannot create data directory: {content_root.name}") from exc
        elif not content_root.exists():
            raise StoreError("version 2 library root is missing")
        resolved_content_root = content_root.resolve()
        if (
            not resolved_content_root.is_dir()
            or root not in resolved_content_root.parents
            or content_root.is_symlink()
        ):
            raise StoreError(f"data directory escapes the configured data root: {content_root.name}")
        if not self.macros_path.exists():
            _atomic_json(self.macros_path, {"version": 1, "macros": {}})

    def _entry_journal_files(self, value: dict[str, Any]) -> dict[Path, str | None]:
        """Validate a small before-image journal before trusting any recovery path."""
        if (
            set(value) != {"version", "state", "files"}
            or value.get("version") not in {1, 2}
            or value.get("state") not in {"prepared", "committed"}
            or not isinstance(value.get("files"), dict)
            or not value["files"]
        ):
            raise StoreError("entry write journal is invalid")
        files: dict[Path, str | None] = {}
        for relative, text in value["files"].items():
            new_file = value["version"] == 2 and text is None
            if not isinstance(relative, str) or not (isinstance(text, str) or new_file):
                raise StoreError("entry write journal is invalid")
            path = self.data_dir / relative
            if (
                "\\" in relative
                or Path(relative).is_absolute()
                or path.resolve() != path
                or self.library_dir not in path.parents
                or len(path.parts) < 4
                or path.parent.parent.parent.name != V2_ITEMS_DIRECTORY
                or path.parent.parent.name not in KINDS
                or not SLUG_RE.fullmatch(path.parent.name)
                or path.is_symlink()
                or not path.parent.is_dir()
            ):
                raise StoreError("entry write journal has an unsafe path")
            files[path] = text
        parents = {path.parent for path in files}
        if len(parents) != 1:
            raise StoreError("entry write journal must describe one entry")
        metadata_path = next(iter(parents)) / V2_ENTRY_METADATA
        try:
            metadata = json.loads(files[metadata_path])
            names = {
                variant["file"]
                for group in ("formulations", "supplements")
                for variant in metadata[group]
            }
        except (KeyError, TypeError, ValueError) as exc:
            raise StoreError("entry write journal metadata is invalid") from exc
        for path, text in files.items():
            if path == metadata_path:
                continue
            if text is None:
                # An absent before-image is allowed only for a new, generated
                # variant in this entry. Never unlink a pre-existing variant.
                if (path.name in names
                        or not re.fullmatch(r"(?:formulation|proof|solution)\.[a-f0-9]{32}\.md", path.name)):
                    raise StoreError("entry write journal contains an unrelated new file")
            elif path.suffix.casefold() != ".md" or path.name not in names:
                raise StoreError("entry write journal contains an unrelated file")
        return files

    @staticmethod
    def _apply_entry_before_image(path: Path, text: str | None) -> None:
        if text is None:
            path.unlink(missing_ok=True)
        else:
            _atomic_text(path, text)

    def _retain_externally_registered_files(
        self, metadata_path: Path, rollback: dict[Path, str | None],
    ) -> None:
        if not any(prior is None for prior in rollback.values()):
            return
        try:
            metadata = self._read_json_object(metadata_path, "changed entry metadata")
            names = {
                variant["file"] for group in ("formulations", "supplements")
                for variant in metadata[group]
            }
        except (KeyError, TypeError, StoreError):
            # With unreadable external metadata, preserve the new bytes.
            names = {path.name for path in rollback}
        for path in list(rollback):
            if rollback[path] is None and path.name in names:
                del rollback[path]

    def _restore_v2_entry_files(self, files: dict[Path, str | None]) -> None:
        # Retain displaced bytes for inspection, including a direct edit made
        # after interruption. Unrelated entries are never part of this rollback.
        failed = self.runtime_dir / f"library-entry-failed-{uuid.uuid4().hex}.tmp"
        failed.mkdir()
        for path in files:
            if path.exists():
                _atomic_bytes(failed / path.name, path.read_bytes())
        for path, text in sorted(
            files.items(), key=lambda item: (item[1] is None, item[0].name == V2_ENTRY_METADATA)
        ):
            self._apply_entry_before_image(path, text)
        _fsync_directory(next(iter(files)).parent)
        self._invalidate_library_cache()
        self._invalidate_search_index()

    def _recover_v2_entry_write(self) -> None:
        journal = self.runtime_dir / V2_ENTRY_WRITE_JOURNAL
        if not journal.exists():
            return
        if (self.runtime_dir / V2_WRITE_JOURNAL).exists():
            raise StoreError("conflicting unfinished library writes require recovery")
        value = self._read_json_object(journal, "entry write journal")
        files = self._entry_journal_files(value)
        if value["state"] == "prepared":
            # Recovery is exceptional: validate the complete proposed tree in
            # isolation before replacing any live bytes from a journal.
            check_root = self.runtime_dir / f"library-entry-check-{uuid.uuid4().hex}.tmp"
            try:
                shutil.copytree(self.library_dir, check_root, symlinks=True)
                for path, text in files.items():
                    self._apply_entry_before_image(check_root / path.relative_to(self.library_dir), text)
                self._read_v2(check_root)
            finally:
                shutil.rmtree(check_root, ignore_errors=True)
            self._restore_v2_entry_files(files)
        self._read_v2()
        journal.unlink()

    def _recover_v2_write(self) -> None:
        journal = self.runtime_dir / V2_WRITE_JOURNAL
        if not journal.exists():
            return
        value = self._read_json_object(journal, "version 2 write journal")
        if set(value) != {"version", "state", "backup"} or value.get("version") != 1:
            raise StoreError("version 2 write journal is invalid")
        state = value.get("state")
        backup_name = value.get("backup")
        if state not in {"prepared", "committed"} or not isinstance(
            backup_name, str
        ) or not re.fullmatch(r"library-write-backup-[a-f0-9]{32}\.tmp", backup_name):
            raise StoreError("version 2 write journal is invalid")
        backup = self.runtime_dir / backup_name
        if backup.is_symlink():
            raise StoreError("version 2 write backup is unsafe")

        if state == "prepared" and backup.is_dir():
            self._read_v2(backup)
            failed = self.runtime_dir / f"library-recovery-failed-{uuid.uuid4().hex}.tmp"
            try:
                if self.library_dir.exists() or self.library_dir.is_symlink():
                    os.replace(self.library_dir, failed)
                os.replace(backup, self.library_dir)
                self._read_v2()
            except OSError as exc:
                raise StoreError("cannot restore the interrupted version 2 write") from exc
            journal.unlink(missing_ok=True)
            # The displaced tree may contain a direct edit made after the
            # process stopped. Keep it inert under ignored runtime storage
            # rather than guessing that it is safe to delete.
            return

        # A missing prepared backup means normal rollback already restored the
        # live tree. A committed journal means the validated live tree won.
        self._read_v2()
        if backup.exists():
            shutil.rmtree(backup, ignore_errors=True)
        journal.unlink(missing_ok=True)

    def _write_v2_structure(
        self, library: dict[str, Any], contents: dict[Path, str] | None = None,
    ) -> bool:
        """Persist creation, folder changes, and reordering from a validated snapshot.

        Existing entries may only change their derived order here. Whole-folder
        renames preserve local files; deep-path layout transitions use the general
        writer. Publish the new snapshot only when every disk change is accounted
        for, otherwise reload through the normal validator.
        """
        if library["version"] != 2 or self.recovery_backups or self._library_cache is None:
            return False
        previous = self._library_cache
        old_entries = {entry["id"]: entry for entry in previous["entries"]}
        old_folders = {folder["id"]: folder for folder in previous["folders"]}
        entries = {entry["id"]: entry for entry in library["entries"]}
        folders = {folder["id"]: folder for folder in library["folders"]}
        if (len(entries) != len(library["entries"]) or len(folders) != len(library["folders"])
                or not old_entries.keys() <= entries.keys()
                or not old_folders.keys() <= folders.keys()):
            return False
        for entry_id, old in old_entries.items():
            if {**old, "order": entries[entry_id]["order"]} != entries[entry_id]:
                return False
        try:
            validate_library(
                {"folders": library["folders"], "entries": []},
                self.data_dir, self.library_dir, self.media_dir, self.diagram_dir,
            )
        except LibraryValidationError as exc:
            raise StoreError(str(exc)) from exc
        folder_paths = self._desired_v2_folder_paths(library)
        entry_paths = {}
        for entry_id, entry in entries.items():
            folder_id = entry["folder_id"]
            if (entry_id in self._v2_entry_paths
                    and folder_paths[folder_id] == self._v2_folder_paths[folder_id]):
                entry_paths[entry_id] = self._v2_entry_paths[entry_id]
            else:
                path = folder_paths[folder_id] / V2_ITEMS_DIRECTORY / entry["kind"] / entry["tag"]
                self._v2_data_relative(path)
                entry_paths[entry_id] = path
        relocations: list[tuple[Path, Path]] = []
        for folder_id, old in sorted(self._v2_folder_paths.items(), key=lambda pair: len(pair[1].parts)):
            new = folder_paths[folder_id]
            if old == new:
                continue
            if old.parent.name == V2_DEEP_DIRECTORY or new.parent.name == V2_DEEP_DIRECTORY:
                return False
            if not any(old.is_relative_to(source) for source, _ in relocations):
                relocations.append((old, new))

        def relocated(path: Path) -> Path:
            for source, destination in relocations:
                if path.parts[:len(source.parts)] == source.parts:
                    return destination.joinpath(*path.parts[len(source.parts):])
            return path

        if any(relocated(old) != folder_paths[key] for key, old in self._v2_folder_paths.items()):
            return False
        if any(relocated(old) != entry_paths[key] for key, old in self._v2_entry_paths.items()):
            return False
        # New IDs must not alias any existing entry, variant, asset, or folder.
        known_ids = set(self._record_ids(previous))
        new_ids = [key for key in folders if key not in old_folders]
        new_entries = [entry for key, entry in entries.items() if key not in old_entries]
        for entry in new_entries:
            new_ids.append(entry["id"])
            new_ids.extend(record["id"] for group in ("formulations", "supplements", "assets")
                           for record in entry[group])
        if len(set(new_ids)) != len(new_ids) or known_ids.intersection(new_ids):
            raise StoreError("duplicate record id in new records")
        entry_keys = [(entry["folder_id"], entry["kind"], entry["tag"]) for entry in entries.values()]
        if len(set(entry_keys)) != len(entry_keys):
            raise StoreError("entry tags must be unique within a folder and content type")

        def ranks(records: list[dict[str, Any]], parent_key: str, existing: dict[str, int]) -> dict[str, int]:
            groups: dict[str | None, list[dict[str, Any]]] = {}
            for record in records:
                groups.setdefault(record.get(parent_key), []).append(record)
            result = {}
            for group in groups.values():
                group.sort(key=lambda record: (record["order"], record["id"]))
                result.update(self._sparse_ranks([record["id"] for record in group], existing))
            return result

        folder_ranks = ranks(library["folders"], "parent_id", self._v2_folder_ranks)
        entry_ranks = ranks(library["entries"], "folder_id", self._v2_entry_ranks)
        writes: dict[Path, str] = dict(contents or {})
        for folder_id, folder in folders.items():
            new = self._v2_folder_metadata(folder, folder_ranks[folder_id], folder_paths[folder_id])
            old = (self._v2_folder_metadata(old_folders[folder_id], self._v2_folder_ranks[folder_id],
                                          self._v2_folder_paths[folder_id])
                   if folder_id in old_folders else None)
            if old != new:
                writes[folder_paths[folder_id] / V2_FOLDER_METADATA] = json.dumps(new, ensure_ascii=False, indent=2) + "\n"
        for entry_id, entry in entries.items():
            if entry_id not in old_entries or entry_ranks[entry_id] != self._v2_entry_ranks[entry_id]:
                metadata = self._v2_entry_metadata(entry, entry_ranks[entry_id], entry_paths[entry_id])
                writes[entry_paths[entry_id] / V2_ENTRY_METADATA] = json.dumps(metadata, ensure_ascii=False, indent=2) + "\n"
        if not self._library_cache_is_current():
            raise StoreError("library changed while planning the write; retry")
        if not writes and not relocations:
            return True
        before = dict(self._library_signatures)
        expected = {relocated(path): signature for path, signature in before.items()}
        created_dirs: set[Path] = set()
        changed_dirs: set[Path] = set()
        for source, destination in relocations:
            if destination.exists() or destination.is_symlink():
                raise StoreError("folder destination already exists")
            changed_dirs.update((source.parent, destination.parent, destination))
        for path in (*folder_paths.values(), *(path.parent for path in writes)):
            while path != self.library_dir and path not in expected:
                if path.exists() or path.is_symlink():
                    raise StoreError("write destination contains unvalidated files")
                created_dirs.add(path)
                changed_dirs.add(path.parent)
                path = path.parent
        changed_dirs.update(path.parent for path in writes)
        saved: dict[Path, tuple[int, int, int, int, int] | None] = {}
        self._invalidate_search_index()
        with self._v2_write_transaction():
            self._invalidate_library_cache()
            for path in sorted(created_dirs, key=lambda path: len(path.parts)):
                path.mkdir(exist_ok=True)
            for source, destination in relocations:
                os.rename(source, destination)
            for path, text in writes.items():
                _atomic_text(path, text)
                saved[path] = self._file_signature(path)
            for entry in library["entries"]:
                if (entry["id"] not in old_entries
                        or entry_paths[entry["id"]] == self._v2_entry_paths[entry["id"]]):
                    continue
                for variant in (*entry["formulations"], *entry["supplements"]):
                    variant["file"] = self._v2_data_relative(relocated(self.data_dir / variant["file"]))
                for asset in entry["assets"]:
                    for field in ("path", "source"):
                        if field in asset:
                            asset[field] = self._v2_data_relative(relocated(self.data_dir / asset[field]))
            try:
                validate_library(
                    {"version": 2, "folders": library["folders"], "entries": new_entries},
                    self.data_dir, self.library_dir, self.media_dir, self.diagram_dir,
                )
                exact_writes = all(path.read_text(encoding="utf-8") == text for path, text in writes.items())
                signatures = {self.library_path: self._file_signature(self.library_path),
                              **self._v2_tree_signatures()}
                signatures.update({path: self._file_signature(path) for path in expected if path not in signatures})
                valid = (exact_writes and not any(path.is_symlink() for path in created_dirs | set(writes))
                         and set(signatures) == set(expected) | created_dirs | set(writes)
                         and all(signature is not None for signature in signatures.values())
                         and all(signatures[path] == signature for path, signature in saved.items()))
                for path, signature in expected.items():
                    if path in writes:
                        continue
                    if path in changed_dirs:
                        valid = valid and signatures[path][:2] == signature[:2]
                    else:
                        valid = valid and signatures[path] == signature
                if valid:
                    self._v2_folder_paths = folder_paths
                    self._v2_entry_paths = entry_paths
                    self._v2_folder_ranks = folder_ranks
                    self._v2_entry_ranks = entry_ranks
                    self._v2_signature_paths = {relocated(path) for path in self._v2_signature_paths} | set(writes)
                    library["updated_at"] = _now()
                    self._cache_validated_library(library, signatures=signatures)
                else:
                    self._read()
            except LibraryValidationError as exc:
                raise StoreError(str(exc)) from exc
        return True

    def _move_v2_entry(self, library: dict[str, Any], item: dict[str, Any]) -> bool:
        """Move one entry without backing up or rewriting unrelated entries.

        Rare exhausted sparse-rank gaps use the generic transaction, which can
        safely renumber several peers. Folder moves retain that path too.
        """
        source = self._v2_entry_paths[item["id"]]
        destination = (self._v2_folder_paths[item["folder_id"]]
                       / V2_ITEMS_DIRECTORY / item["kind"] / item["tag"])
        peers = sorted((entry for entry in library["entries"]
                        if entry["folder_id"] == item["folder_id"]),
                       key=lambda entry: (entry.get("order", 0), entry["id"]))
        ranks = self._sparse_ranks([entry["id"] for entry in peers], {
            key: rank for key, rank in self._v2_entry_ranks.items() if key != item["id"]
        })
        if any(rank != self._v2_entry_ranks[key]
               for key, rank in ranks.items() if key != item["id"]):
            return False
        if source == destination:
            previous_rank = self._v2_entry_ranks[item["id"]]
            self._v2_entry_ranks[item["id"]] = ranks[item["id"]]
            try:
                self._write_v2_entry_files(library, item, {})
            except BaseException:
                self._v2_entry_ranks[item["id"]] = previous_rank
                raise
            return True
        self._v2_data_relative(destination)
        if destination.exists() or destination.is_symlink():
            raise StoreError("entry move destination already exists")
        if any((self.runtime_dir / name).exists() or (self.runtime_dir / name).is_symlink()
               for name in (V2_WRITE_JOURNAL, V2_ENTRY_WRITE_JOURNAL)):
            raise StoreError("an unfinished library write requires recovery")
        before = dict(self._library_signatures)
        original_metadata = (source / V2_ENTRY_METADATA).read_bytes()
        if not self._library_cache_is_current():
            raise StoreError("library changed while planning the move; retry")
        created_parents = {path for path in (destination.parent, destination.parent.parent)
                           if not path.exists()}
        self._invalidate_library_cache()
        self._invalidate_search_index()
        moved = False
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            os.rename(source, destination)
            moved = True
            metadata = self._v2_entry_metadata(item, ranks[item["id"]], destination)
            _atomic_json(destination / V2_ENTRY_METADATA, metadata)
            if not self._cache_v2_entry_move(
                library, item, source, destination, ranks[item["id"]], metadata,
                before, created_parents,
            ):
                # Unexpected disk changes require the ordinary complete parse.
                self._read()
        except Exception as exc:
            self._invalidate_library_cache()
            self._invalidate_search_index()
            if moved:
                try:
                    _atomic_bytes(destination / V2_ENTRY_METADATA, original_metadata)
                    os.rename(destination, source)
                except OSError as rollback_error:
                    raise StoreError("the move could not be undone; reload Study to inspect its location") from rollback_error
            raise StoreError(str(exc)) from exc
        return True

    def _cache_v2_entry_move(
        self, library: dict[str, Any], item: dict[str, Any], source: Path, destination: Path,
        rank: int, metadata: dict[str, Any],
        before: dict[Path, tuple[int, int, int, int, int] | None], created_parents: set[Path],
    ) -> bool:
        """Validate the moved entry and prove every other file stayed unchanged."""
        source_parts = source.parts

        def moved(path: Path) -> Path:
            return (destination.joinpath(*path.parts[len(source_parts):])
                    if path.parts[:len(source_parts)] == source_parts else path)

        for variant in (*item["formulations"], *item["supplements"]):
            variant["file"] = self._v2_data_relative(moved(self.data_dir / variant["file"]))
        for asset in item["assets"]:
            for field in ("path", "source"):
                if field in asset:
                    asset[field] = self._v2_data_relative(moved(self.data_dir / asset[field]))
        metadata_path = destination / V2_ENTRY_METADATA
        expected_text = json.dumps(metadata, ensure_ascii=False, indent=2) + "\n"
        try:
            if any(path.is_symlink() or not path.is_dir() for path in created_parents):
                return False
            saved_signature = self._file_signature(metadata_path)
            if metadata_path.read_text(encoding="utf-8") != expected_text:
                return False
            validate_library(
                {"version": 2, "folders": library["folders"], "entries": [item]},
                self.data_dir, self.library_dir, self.media_dir, self.diagram_dir,
            )
            expected = {moved(path): signature for path, signature in before.items()}
            signatures = {self.library_path: self._file_signature(self.library_path),
                          **self._v2_tree_signatures()}
            signatures.update({path: self._file_signature(path)
                               for path in expected if path not in signatures})
            if (set(signatures) != set(expected) | created_parents
                    or any(signature is None for signature in signatures.values())
                    or signatures[metadata_path] != saved_signature):
                return False
            changed_dirs = {destination, source.parent, destination.parent,
                            destination.parent.parent, destination.parent.parent.parent}
            for path, signature in expected.items():
                if path == metadata_path:
                    continue
                if path in changed_dirs:
                    if signatures[path][:2] != signature[:2]:
                        return False
                elif signatures[path] != signature:
                    return False
            self._v2_entry_paths[item["id"]] = destination
            self._v2_entry_ranks[item["id"]] = rank
            self._v2_signature_paths = {moved(path) for path in self._v2_signature_paths}
            library["updated_at"] = _now()
            self._cache_validated_library(library, signatures=signatures)
            return True
        except (OSError, UnicodeDecodeError, LibraryValidationError, StoreError):
            self._invalidate_library_cache()
            return False

    def ensure_layout(self) -> None:
        """Recheck/recreate safe auxiliary directories after a Git fast-forward."""
        with self._lock:
            self._ensure_layout()

    def _library_cache_is_current(self) -> bool:
        try:
            self._scoped_deletions.ensure_ready()
        except (ScopedDeletionError, OSError) as exc:
            self._invalidate_library_cache()
            self._invalidate_search_index()
            raise StoreError(str(exc)) from exc
        if (
            self._library_cache is None
            or self._library_cache.get("version") != 2
            or not self._library_signatures
        ):
            return False
        return all(
            self._file_signature(path) == signature
            for path, signature in self._library_signatures.items()
        )

    def _invalidate_library_cache(self) -> None:
        self._library_cache = None
        self._library_signatures = {}

    def _cache_validated_library(
        self,
        library: dict[str, Any],
        *,
        signatures: dict[Path, tuple[int, int, int, int, int] | None],
        take_ownership: bool = False,
    ) -> None:
        # Version 1 keeps authored files in several separate legacy roots.
        # Revalidating it preserves the existing fail-closed behavior; the
        # performance-sensitive current format is the self-contained v2 tree.
        if library["version"] != 2:
            self._invalidate_library_cache()
            return
        if any(signature is None for signature in signatures.values()):
            raise StoreError("library changed while loading")
        self._library_cache = library if take_ownership else copy.deepcopy(library)
        # Publish the exact signatures that bracketed validation. Never rescan
        # here: doing so could attach post-validation signatures to stale data.
        self._library_signatures = dict(signatures)

    def _read(self) -> dict[str, Any]:
        if self._library_cache_is_current():
            return copy.deepcopy(self._library_cache)

        # A manual edit or Git replacement can race a read. Cache only a
        # completely validated snapshot whose on-disk signatures stayed fixed
        # for the duration of the parse.
        for attempt in range(2):
            library_before = self._file_signature(self.library_path)
            version_before = self._format_version()
            v2_tree_before = self._v2_tree_signatures() if version_before == 2 else {}
            library = self._read_uncached()
            library_after = self._file_signature(self.library_path)
            v2_tree_after = self._v2_tree_signatures() if library["version"] == 2 else {}
            if library_before == library_after and v2_tree_before == v2_tree_after:
                signatures = {self.library_path: library_after, **v2_tree_after}
                signatures.update(
                    {
                        path: self._file_signature(path)
                        for path in self._v2_signature_paths
                        if path not in signatures
                    }
                )
                self._cache_validated_library(
                    library,
                    signatures=signatures,
                )
                return library
            if attempt == 1:
                raise StoreError("library changed repeatedly while loading")
        raise AssertionError("unreachable")

    def _read_view(self) -> dict[str, Any]:
        """Read under the store lock without copying metadata that callers only inspect.

        The view must never escape or be mutated. Public readers decorate/copy
        their results. Writers detach the affected record or take a full `_read` copy.
        Disk signatures are still checked on every read.
        """
        if self._library_cache_is_current():
            assert self._library_cache is not None
            return self._library_cache
        return self._read()

    def _read_record_for_edit(
        self, group: Literal["folders", "entries"], record_id: str,
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        """Detach the single folder or entry being edited. Neighbors remain read-only."""
        view = self._read_view()
        for position, record in enumerate(view[group]):
            if record["id"] == record_id:
                if view["version"] == 1:
                    # V1 reads always parse an independent aggregate from disk.
                    return view, record
                edited = copy.deepcopy(record)
                records = view[group].copy()
                records[position] = edited
                return {**view, group: records}, edited
        raise StoreError("folder not found" if group == "folders" else "entry not found")

    def _read_uncached(self) -> dict[str, Any]:
        try:
            with self.library_path.open(encoding="utf-8") as stream:
                library = json.load(stream)
        except (OSError, UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
            raise StoreError("library.json is unreadable or invalid") from exc
        if not isinstance(library, dict) or library.get("version") not in {1, 2}:
            raise StoreError("unsupported library version")
        if library.get("version") == 2:
            if library != {"version": 2, "root": V2_LIBRARY_ROOT}:
                raise StoreError("library.json has an invalid version 2 marker")
            return self._read_v2()
        if not isinstance(library.get("folders"), list) or not isinstance(
            library.get("entries"), list
        ):
            raise StoreError("library.json must contain folder and entry lists")
        try:
            validate_library(
                library,
                self.data_dir,
                self.content_dir,
                self.media_dir,
                self.diagram_dir,
            )
        except LibraryValidationError as exc:
            raise StoreError(str(exc)) from exc
        return library

    @staticmethod
    def _read_json_object(path: Path, label: str) -> dict[str, Any]:
        if path.is_symlink() or not path.is_file():
            raise StoreError(f"{label} is missing or unsafe")
        try:
            with path.open(encoding="utf-8") as stream:
                value = json.load(stream)
        except (OSError, UnicodeDecodeError, json.JSONDecodeError, RecursionError) as exc:
            raise StoreError(f"{label} is unreadable or invalid") from exc
        if not isinstance(value, dict):
            raise StoreError(f"{label} must contain a JSON object")
        return value

    def _v2_data_relative(self, path: Path, *, logical_path: Path | None = None) -> str:
        # Both paths are absolute, lexical paths here. Comparing their components
        # has the same containment semantics as Path.relative_to, without its
        # repeated ancestor construction on Python 3.12. Disk/symlink containment
        # is enforced separately by validation and guarded file access.
        prefix = self.data_dir.parts
        if path.parts[:len(prefix)] != prefix:
            raise StoreError("version 2 library path escapes data")
        relative = "/".join(path.parts[len(prefix):]) or "."
        logical_relative = relative
        if logical_path is not None:
            if logical_path.parts[:len(prefix)] != prefix:
                raise StoreError("version 2 logical library path escapes data")
            logical_relative = "/".join(logical_path.parts[len(prefix):]) or "."
        if len(logical_relative.encode("utf-8")) > V2_MAX_RELATIVE_PATH:
            raise StoreError(
                "version 2 library path exceeds "
                f"{V2_MAX_RELATIVE_PATH} UTF-8 bytes: {logical_relative}"
            )
        return relative

    @staticmethod
    def _v2_rank(value: Any, label: str) -> int:
        if (
            isinstance(value, bool)
            or not isinstance(value, int)
            or not 0 <= value <= V2_MAX_RANK
        ):
            raise StoreError(f"{label} rank must be an integer from 0 through {V2_MAX_RANK}")
        return value

    @staticmethod
    def _reject_unexpected_keys(
        value: dict[str, Any], allowed: set[str], label: str
    ) -> None:
        unexpected = sorted(set(value) - allowed)
        if unexpected:
            raise StoreError(f"{label} has unexpected field: {unexpected[0]}")

    def _read_v2(self, root: Path | None = None) -> dict[str, Any]:
        library_root = (root or self.library_dir).resolve()
        if (root or self.library_dir).is_symlink() or not library_root.is_dir():
            raise StoreError("version 2 library root is missing or unsafe")
        if self.data_dir not in library_root.parents:
            raise StoreError("version 2 library root escapes data")

        folders: list[dict[str, Any]] = []
        entries: list[dict[str, Any]] = []
        folder_paths: dict[str, Path] = {}
        entry_paths: dict[str, Path] = {}
        folder_ranks: dict[str, int] = {}
        entry_ranks: dict[str, int] = {}
        signature_paths: set[Path] = {library_root}

        def logical_path(path: Path) -> Path:
            try:
                return self.library_dir / path.relative_to(library_root)
            except ValueError as exc:
                raise StoreError("version 2 path escapes its library root") from exc

        root_metadata_path = library_root / V2_ROOT_METADATA
        root_metadata = self._read_json_object(root_metadata_path, "version 2 root metadata")
        if root_metadata != {"version": 1}:
            raise StoreError("version 2 root metadata is invalid")
        signature_paths.add(root_metadata_path.resolve())

        def checked_children(directory: Path, label: str) -> list[Path]:
            try:
                children = sorted(directory.iterdir(), key=lambda path: path.name)
            except OSError as exc:
                raise StoreError(f"cannot read {label}") from exc
            for child in children:
                if child.is_symlink():
                    raise StoreError(f"symbolic links are not allowed in the version 2 library: {child.name}")
            signature_paths.add(directory)
            return children

        def read_entry(entry_dir: Path, folder_id: str, kind: str, tag: str) -> None:
            self._v2_data_relative(entry_dir, logical_path=logical_path(entry_dir))
            metadata_path = entry_dir / V2_ENTRY_METADATA
            metadata = self._read_json_object(metadata_path, f"entry metadata at {entry_dir.name}")
            self._reject_unexpected_keys(
                metadata,
                {
                    "version",
                    "id",
                    "title",
                    "rank",
                    "header",
                    "review_enabled",
                    "proof_review_enabled",
                    "problem_family",
                    "confusable_with",
                    "formulations",
                    "supplements",
                    "assets",
                    "created_at",
                    "updated_at",
                },
                f"entry metadata at {entry_dir.name}",
            )
            if metadata.get("version") != 1:
                raise StoreError(f"entry metadata at {entry_dir.name} has an unsupported version")
            entry_id = metadata.get("id")
            if not isinstance(entry_id, str):
                raise StoreError(f"entry metadata at {entry_dir.name} has an invalid id")
            rank = self._v2_rank(metadata.get("rank"), f"entry {entry_id}")
            entry = {
                key: copy.deepcopy(value)
                for key, value in metadata.items()
                if key not in {"version", "rank"}
            }
            entry.update(
                {
                    "id": entry_id,
                    "folder_id": folder_id,
                    "kind": kind,
                    "tag": tag,
                    "order": 0,
                }
            )
            referenced_files: set[Path] = set()
            for group_name in ("formulations", "supplements"):
                group = entry.get(group_name)
                if not isinstance(group, list):
                    raise StoreError(f"entry {entry_id} {group_name} must be a list")
                for variant in group:
                    if not isinstance(variant, dict):
                        raise StoreError(f"entry {entry_id} {group_name} must contain objects")
                    local = variant.get("file")
                    if (
                        not isinstance(local, str)
                        or not local
                        or "\\" in local
                        or Path(local).name != local
                        or Path(local).suffix.casefold() != ".md"
                    ):
                        raise StoreError(f"entry {entry_id} has an invalid colocated Markdown path")
                    source = entry_dir / local
                    if source.is_symlink() or not source.is_file():
                        raise StoreError(f"entry {entry_id} Markdown is missing or unsafe: {local}")
                    referenced_files.add(source.resolve())
                    signature_paths.add(source.resolve())
                    resolved_source = source.resolve()
                    variant["file"] = self._v2_data_relative(
                        resolved_source, logical_path=logical_path(resolved_source)
                    )

            assets = entry.get("assets")
            if not isinstance(assets, list):
                raise StoreError(f"entry {entry_id} assets must be a list")
            referenced_assets: set[Path] = set()
            for asset in assets:
                if not isinstance(asset, dict):
                    raise StoreError(f"entry {entry_id} assets must contain objects")
                for field, route_prefix in (("path", "media"), ("source", "diagrams")):
                    if field not in asset:
                        continue
                    local = asset[field]
                    local_path = Path(local) if isinstance(local, str) else Path()
                    is_local = (
                        isinstance(local, str)
                        and local
                        and "\\" not in local
                        and len(local_path.parts) == 2
                        and local_path.parts[0] == V2_ASSETS_DIRECTORY
                        and local_path.name not in {"", ".", ".."}
                    )
                    if is_local:
                        source = entry_dir / local_path
                        if source.is_symlink() or not source.is_file():
                            raise StoreError(
                                f"entry {entry_id} asset is missing or unsafe: {local}"
                            )
                        resolved_source = source.resolve()
                        referenced_assets.add(resolved_source)
                        signature_paths.add(resolved_source)
                        self._v2_data_relative(
                            resolved_source, logical_path=logical_path(resolved_source)
                        )
                        asset[field] = f"{route_prefix}/{local_path.name}"
                        continue

                    kind = asset.get("kind")
                    pattern = MEDIA_PATH_RE if field == "path" else None
                    global_root = self.media_dir if field == "path" else self.diagram_dir
                    suffixes = {".png", ".jpg", ".jpeg", ".webp"}
                    if field == "source" and kind == "excalidraw":
                        pattern = EXCALIDRAW_PATH_RE
                        suffixes = {".excalidraw"}
                    elif field == "source" and kind == "commutative":
                        pattern = COMMUTATIVE_PATH_RE
                        suffixes = {".json"}
                    if (
                        not isinstance(local, str)
                        or pattern is None
                        or pattern.fullmatch(local) is None
                    ):
                        raise StoreError(
                            f"entry {entry_id} has an invalid colocated asset path"
                        )
                    try:
                        source = self._safe_owned_file(local, global_root, suffixes)
                    except StoreError as exc:
                        raise StoreError(
                            f"entry {entry_id} legacy asset is missing or unsafe: {local}"
                        ) from exc
                    signature_paths.add(source)

            for child in checked_children(entry_dir, f"entry directory {entry_id}"):
                if child == metadata_path:
                    signature_paths.add(child.resolve())
                    continue
                if child.is_file() and child.resolve() in referenced_files:
                    continue
                if child.name == V2_ASSETS_DIRECTORY and child.is_dir():
                    if not referenced_assets:
                        raise StoreError(
                            f"entry {entry_id} contains an unrecognized path: {child.name}"
                        )
                    for asset_file in checked_children(
                        child, f"assets for entry {entry_id}"
                    ):
                        if not asset_file.is_file() or asset_file.resolve() not in referenced_assets:
                            raise StoreError(
                                f"entry {entry_id} contains an unrecognized asset: "
                                f"{asset_file.name}"
                            )
                    continue
                raise StoreError(f"entry {entry_id} contains an unrecognized path: {child.name}")

            entry["review_modes"] = self.review_modes_for_entry(entry)
            entries.append(entry)
            if entry_id in entry_paths:
                raise StoreError(f"duplicate record id: {entry_id}")
            entry_paths[entry_id] = entry_dir.resolve()
            entry_ranks[entry_id] = rank

        def read_items(items_dir: Path, folder_id: str) -> None:
            if items_dir.is_symlink() or not items_dir.is_dir():
                raise StoreError(f"folder {folder_id} has an unsafe {V2_ITEMS_DIRECTORY} directory")
            for kind_dir in checked_children(items_dir, f"items for folder {folder_id}"):
                kind = kind_dir.name
                if not kind_dir.is_dir() or kind not in KINDS:
                    raise StoreError(f"folder {folder_id} has an invalid item kind path: {kind}")
                for entry_dir in checked_children(kind_dir, f"{kind} items for folder {folder_id}"):
                    tag = entry_dir.name
                    if not entry_dir.is_dir() or not SLUG_RE.fullmatch(tag):
                        raise StoreError(f"folder {folder_id} has an invalid entry tag path: {tag}")
                    read_entry(entry_dir, folder_id, kind, tag)

        def read_folder(
            folder_dir: Path,
            parent_id: str | None,
            depth: int,
            *,
            deep: bool = False,
        ) -> None:
            if depth > 64:
                raise StoreError("folder nesting cannot exceed 64 levels")
            directory_name = folder_dir.name
            if not folder_dir.is_dir() or (
                not deep and not SLUG_RE.fullmatch(directory_name)
            ):
                raise StoreError(f"invalid version 2 folder path: {directory_name}")
            self._v2_data_relative(folder_dir, logical_path=logical_path(folder_dir))
            metadata_path = folder_dir / V2_FOLDER_METADATA
            metadata = self._read_json_object(
                metadata_path, f"folder metadata at {directory_name}"
            )
            allowed = {
                "version",
                "id",
                "name",
                "rank",
                "review_enabled",
                "created_at",
                "updated_at",
            }
            if deep:
                allowed.update({"slug", "parent_id"})
            self._reject_unexpected_keys(
                metadata,
                allowed,
                f"folder metadata at {directory_name}",
            )
            if metadata.get("version") != 1:
                raise StoreError(
                    f"folder metadata at {directory_name} has an unsupported version"
                )
            folder_id = metadata.get("id")
            if not isinstance(folder_id, str):
                raise StoreError(f"folder metadata at {directory_name} has an invalid id")
            if deep:
                slug = metadata.get("slug")
                match = re.fullmatch(
                    r"([a-f0-9]{32})-([a-z][a-z0-9-]{0,63})", directory_name
                )
                if not isinstance(slug, str) or match is None or match.group(2) != slug:
                    raise StoreError(f"deep folder path is invalid: {directory_name}")
                parent_id = metadata.get("parent_id")
            else:
                slug = directory_name
            rank = self._v2_rank(metadata.get("rank"), f"folder {folder_id}")
            folder = {
                key: copy.deepcopy(value)
                for key, value in metadata.items()
                if key not in {"version", "rank", "slug", "parent_id"}
            }
            folder.update(
                {
                    "id": folder_id,
                    "slug": slug,
                    "parent_id": parent_id,
                    "order": 0,
                }
            )
            folders.append(folder)
            if folder_id in folder_paths:
                raise StoreError(f"duplicate record id: {folder_id}")
            folder_paths[folder_id] = folder_dir.resolve()
            folder_ranks[folder_id] = rank
            signature_paths.add(metadata_path.resolve())

            for child in checked_children(folder_dir, f"folder {folder_id}"):
                if child == metadata_path:
                    continue
                if child.name == V2_ITEMS_DIRECTORY:
                    read_items(child, folder_id)
                    continue
                if not deep and child.is_dir() and SLUG_RE.fullmatch(child.name):
                    read_folder(child, folder_id, depth + 1)
                    continue
                raise StoreError(f"folder {folder_id} contains an unrecognized path: {child.name}")

        for root_folder in checked_children(library_root, "version 2 library root"):
            if root_folder == root_metadata_path:
                continue
            if root_folder.name == V2_DEEP_DIRECTORY:
                if not root_folder.is_dir():
                    raise StoreError("version 2 deep folder container is invalid")
                for deep_folder in checked_children(
                    root_folder, "version 2 deep folder container"
                ):
                    read_folder(deep_folder, None, 1, deep=True)
                continue
            if not root_folder.is_dir() or not SLUG_RE.fullmatch(root_folder.name):
                raise StoreError(f"invalid version 2 root folder path: {root_folder.name}")
            read_folder(root_folder, None, 1)

        for parent_id in {None, *(folder["id"] for folder in folders)}:
            siblings = [folder for folder in folders if folder.get("parent_id") == parent_id]
            siblings.sort(key=lambda folder: (folder_ranks[folder["id"]], folder["id"]))
            for order, folder in enumerate(siblings):
                folder["order"] = order
        for folder in folders:
            direct = [entry for entry in entries if entry["folder_id"] == folder["id"]]
            direct.sort(key=lambda entry: (entry_ranks[entry["id"]], entry["id"]))
            for order, entry in enumerate(direct):
                entry["order"] = order

        library = {"version": 2, "folders": folders, "entries": entries}
        try:
            validate_library(
                library,
                self.data_dir,
                library_root,
                self.media_dir,
                self.diagram_dir,
            )
        except LibraryValidationError as exc:
            raise StoreError(str(exc)) from exc
        desired_folder_paths = self._desired_v2_folder_paths(library, library_root)
        for folder_id, actual_path in folder_paths.items():
            if desired_folder_paths.get(folder_id, Path()) != actual_path:
                raise StoreError(f"folder {folder_id} is stored at a noncanonical path")
        self._v2_folder_paths = folder_paths
        self._v2_entry_paths = entry_paths
        self._v2_folder_ranks = folder_ranks
        self._v2_entry_ranks = entry_ranks
        self._v2_signature_paths = signature_paths
        return library

    def _desired_v2_folder_paths(
        self, library: dict[str, Any], root: Path | None = None
    ) -> dict[str, Path]:
        folders = {folder["id"]: folder for folder in library["folders"]}
        result: dict[str, Path] = {}
        namespaces: dict[str, tuple[str, ...]] = {}
        library_root = root or self.library_dir

        def namespace(folder_id: str, pending: set[str]) -> tuple[str, ...]:
            if folder_id in namespaces:
                return namespaces[folder_id]
            if folder_id in pending:
                raise StoreError("folder cycle detected")
            folder = folders.get(folder_id)
            if folder is None:
                raise StoreError("folder not found")
            parent_id = folder.get("parent_id")
            prefix = () if parent_id is None else namespace(parent_id, pending | {folder_id})
            namespaces[folder_id] = (*prefix, folder["slug"])
            return namespaces[folder_id]

        for folder_id in folders:
            segments = namespace(folder_id, set())
            literal_relative = Path(V2_LIBRARY_ROOT).joinpath(*segments).as_posix()
            if (
                len(literal_relative.encode("utf-8")) + V2_ENTRY_PATH_RESERVE
                <= V2_MAX_RELATIVE_PATH
            ):
                relative = Path(*segments)
            else:
                full_namespace = ":".join(segments)
                digest = hashlib.sha256(full_namespace.encode("utf-8")).hexdigest()[:32]
                relative = Path(V2_DEEP_DIRECTORY) / f"{digest}-{segments[-1]}"
            path = library_root / relative
            self._v2_data_relative(self.library_dir / relative)
            if path in result.values():
                raise StoreError("version 2 folder path hash collision")
            result[folder_id] = path
        return result

    def _desired_v2_entry_paths(
        self, library: dict[str, Any], folder_paths: dict[str, Path]
    ) -> dict[str, Path]:
        result: dict[str, Path] = {}
        for entry in library["entries"]:
            path = (
                folder_paths[entry["folder_id"]]
                / V2_ITEMS_DIRECTORY
                / entry["kind"]
                / entry["tag"]
            )
            self._v2_data_relative(path)
            result[entry["id"]] = path
        return result

    @staticmethod
    def _longest_increasing_rank_anchors(
        item_ids: list[str], existing: dict[str, int]
    ) -> list[int]:
        tails: list[int] = []
        tail_indices: list[int] = []
        previous: list[int | None] = [None] * len(item_ids)
        for index, item_id in enumerate(item_ids):
            if item_id not in existing:
                continue
            value = existing[item_id]
            position = bisect_left(tails, value)
            if position == len(tails):
                tails.append(value)
                tail_indices.append(index)
            else:
                tails[position] = value
                tail_indices[position] = index
            if position:
                previous[index] = tail_indices[position - 1]
        if not tail_indices:
            return []
        anchors: list[int] = []
        cursor: int | None = tail_indices[-1]
        while cursor is not None:
            anchors.append(cursor)
            cursor = previous[cursor]
        anchors.reverse()
        return anchors

    @classmethod
    def _sparse_ranks(cls, item_ids: list[str], existing: dict[str, int]) -> dict[str, int]:
        if not item_ids:
            return {}
        anchors = cls._longest_increasing_rank_anchors(item_ids, existing)
        result = {item_ids[index]: existing[item_ids[index]] for index in anchors}
        boundaries = [(-1, 0), *((index, existing[item_ids[index]]) for index in anchors)]
        boundaries.append((len(item_ids), V2_MAX_RANK + 1))
        for (left_index, left_rank), (right_index, right_rank) in pairwise(boundaries):
            count = right_index - left_index - 1
            if not count:
                continue
            available = right_rank - left_rank - 1
            if available < count:
                return {
                    item_id: (index + 1) * V2_RANK_GAP
                    for index, item_id in enumerate(item_ids)
                }
            spacing = max(1, (right_rank - left_rank) // (count + 1))
            for offset in range(1, count + 1):
                result[item_ids[left_index + offset]] = left_rank + spacing * offset
        if any(rank > V2_MAX_RANK for rank in result.values()):
            return {
                item_id: (index + 1) * V2_RANK_GAP for index, item_id in enumerate(item_ids)
            }
        return result

    @staticmethod
    def _write_json_if_changed(path: Path, value: dict[str, Any]) -> None:
        encoded = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
        try:
            if not path.is_symlink() and path.read_text(encoding="utf-8") == encoded:
                return
        except FileNotFoundError:
            pass
        except (OSError, UnicodeDecodeError) as exc:
            raise StoreError(f"cannot inspect metadata before writing: {path.name}") from exc
        _atomic_text(path, encoded)

    def _write_json_if_signature_matches(
        self,
        path: Path,
        value: dict[str, Any],
        expected_signature: tuple[int, int, int, int, int] | None,
        *,
        conflict: str = "folder metadata changed before saving its review preference",
    ) -> None:
        """Replace one JSON file only if it is still the version we validated."""
        encoded = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
        temporary = path.with_name(f".{path.name}.{uuid.uuid4().hex}.tmp")
        try:
            before = self._file_signature(path)
            try:
                current = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as exc:
                raise StoreError(f"cannot inspect metadata before writing: {path.name}") from exc
            after = self._file_signature(path)
            if before != expected_signature or after != expected_signature:
                raise StoreError(conflict)
            if current == encoded:
                return
            with temporary.open("x", encoding="utf-8") as stream:
                stream.write(encoded)
                stream.flush()
                os.fsync(stream.fileno())
            if self._file_signature(path) != expected_signature:
                raise StoreError(conflict)
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)

    @staticmethod
    def _v2_folder_metadata(
        folder: dict[str, Any], rank: int, path: Path
    ) -> dict[str, Any]:
        value = {
            "version": 1,
            "id": folder["id"],
            "name": folder["name"],
            "rank": rank,
            "review_enabled": folder["review_enabled"],
        }
        if path.parent.name == V2_DEEP_DIRECTORY:
            value["slug"] = folder["slug"]
            value["parent_id"] = folder.get("parent_id")
        for field in ("created_at", "updated_at"):
            if field in folder:
                value[field] = folder[field]
        return value

    @staticmethod
    def _v2_entry_metadata(
        entry: dict[str, Any], rank: int, entry_path: Path
    ) -> dict[str, Any]:
        value: dict[str, Any] = {
            "version": 1,
            "id": entry["id"],
            "title": entry["title"],
            "rank": rank,
            "header": entry.get("header", ""),
            "problem_family": entry.get("problem_family", ""),
            "confusable_with": copy.deepcopy(entry.get("confusable_with", [])),
            "formulations": copy.deepcopy(entry.get("formulations", [])),
            "supplements": copy.deepcopy(entry.get("supplements", [])),
            "assets": copy.deepcopy(entry.get("assets", [])),
        }
        if "review_enabled" in entry:
            value["review_enabled"] = entry["review_enabled"]
        if "proof_review_enabled" in entry:
            value["proof_review_enabled"] = entry["proof_review_enabled"]
        for variant in (*value["formulations"], *value["supplements"]):
            variant.pop("content", None)
            variant.pop("canonical_tag", None)
            variant["file"] = Path(variant["file"]).name
        for asset in value["assets"]:
            for field in ("path", "source"):
                if field in asset:
                    filename = Path(asset[field]).name
                    local = entry_path / V2_ASSETS_DIRECTORY / filename
                    if local.exists() or local.is_symlink():
                        asset[field] = f"{V2_ASSETS_DIRECTORY}/{filename}"
        for field in ("created_at", "updated_at"):
            if field in entry:
                value[field] = entry[field]
        return value

    def _trash_v2_path(self, path: Path, trash_root: Path) -> None:
        if not path.exists():
            return
        trash_root.mkdir(parents=True, exist_ok=True)
        target = trash_root / uuid.uuid4().hex
        try:
            os.replace(path, target)
        except OSError as exc:
            raise StoreError(f"cannot safely remove version 2 path: {path.name}") from exc

    def _apply_v2_write(self, library: dict[str, Any]) -> None:
        old_folder_paths = dict(self._v2_folder_paths)
        old_entry_paths = dict(self._v2_entry_paths)
        desired_folder_paths = self._desired_v2_folder_paths(library)
        desired_entry_paths = self._desired_v2_entry_paths(library, desired_folder_paths)
        trash_root = self.runtime_dir / f"library-write-{uuid.uuid4().hex}.tmp"

        old_entry_ids = set(old_entry_paths)
        desired_entry_ids = set(desired_entry_paths)
        for entry_id in sorted(old_entry_ids - desired_entry_ids):
            self._trash_v2_path(old_entry_paths[entry_id], trash_root)

        old_folder_ids = set(old_folder_paths)
        desired_folder_ids = set(desired_folder_paths)
        deleted_folders = old_folder_ids - desired_folder_ids
        deleted_roots = [
            folder_id
            for folder_id in deleted_folders
            if not any(
                other != folder_id
                and old_folder_paths[other] in old_folder_paths[folder_id].parents
                for other in deleted_folders
            )
        ]
        for folder_id in sorted(deleted_roots, key=lambda value: len(old_folder_paths[value].parts)):
            self._trash_v2_path(old_folder_paths[folder_id], trash_root)

        for path in sorted(desired_folder_paths.values(), key=lambda value: len(value.parts)):
            try:
                path.mkdir(parents=True, exist_ok=True)
            except OSError as exc:
                raise StoreError(f"cannot create version 2 folder path: {path.name}") from exc
            if path.is_symlink() or not path.is_dir():
                raise StoreError(f"version 2 folder path is unsafe: {path.name}")

        for entry_id, desired in desired_entry_paths.items():
            old = old_entry_paths.get(entry_id)
            if old is not None and old != desired and old.exists():
                desired.parent.mkdir(parents=True, exist_ok=True)
                if desired.exists():
                    raise StoreError(f"version 2 entry destination already exists: {desired.name}")
                try:
                    os.replace(old, desired)
                except OSError as exc:
                    raise StoreError(f"cannot move version 2 entry: {desired.name}") from exc
            else:
                desired.mkdir(parents=True, exist_ok=True)

        folder_rank_by_id: dict[str, int] = {}
        for parent_id in {None, *(folder["id"] for folder in library["folders"])}:
            siblings = sorted(
                (folder for folder in library["folders"] if folder.get("parent_id") == parent_id),
                key=lambda folder: (folder.get("order", 0), folder["id"]),
            )
            folder_rank_by_id.update(
                self._sparse_ranks(
                    [folder["id"] for folder in siblings], self._v2_folder_ranks
                )
            )

        entry_rank_by_id: dict[str, int] = {}
        for folder in library["folders"]:
            direct = sorted(
                (entry for entry in library["entries"] if entry["folder_id"] == folder["id"]),
                key=lambda entry: (entry.get("order", 0), entry["id"]),
            )
            entry_rank_by_id.update(
                self._sparse_ranks([entry["id"] for entry in direct], self._v2_entry_ranks)
            )

        for folder in library["folders"]:
            path = desired_folder_paths[folder["id"]]
            self._write_json_if_changed(
                path / V2_FOLDER_METADATA,
                self._v2_folder_metadata(
                    folder, folder_rank_by_id[folder["id"]], path
                ),
            )
        for folder_id, old in old_folder_paths.items():
            desired = desired_folder_paths.get(folder_id)
            if desired is not None and old != desired:
                try:
                    (old / V2_FOLDER_METADATA).unlink(missing_ok=True)
                except OSError as exc:
                    raise StoreError(f"cannot retire old version 2 folder metadata: {old.name}") from exc

        for entry in library["entries"]:
            entry_path = desired_entry_paths[entry["id"]]
            for variant in (*entry.get("formulations", []), *entry.get("supplements", [])):
                local = Path(variant["file"]).name
                variant["file"] = self._v2_data_relative(entry_path / local)
            self._write_json_if_changed(
                entry_path / V2_ENTRY_METADATA,
                self._v2_entry_metadata(
                    entry, entry_rank_by_id[entry["id"]], entry_path
                ),
            )

        for folder_id, old in old_folder_paths.items():
            desired = desired_folder_paths.get(folder_id)
            if desired is None or desired == old or not old.exists():
                continue
            for directory, _children, _files in os.walk(old, topdown=False, followlinks=False):
                try:
                    Path(directory).rmdir()
                except OSError:
                    pass

        for path in sorted(
            {parent for old in old_folder_paths.values() for parent in (old, *old.parents)},
            key=lambda value: len(value.parts),
            reverse=True,
        ):
            if path == self.library_dir or self.library_dir not in path.parents:
                continue
            try:
                path.rmdir()
            except OSError:
                pass

        try:
            # Validate the finished tree with before/after signatures and retain
            # that exact snapshot for the next read. Never attach a later scan
            # to the pre-write metadata supplied by the caller.
            self._invalidate_library_cache()
            self._read()
        finally:
            shutil.rmtree(trash_root, ignore_errors=True)

    def _begin_v2_transaction(self) -> dict[str, Any]:
        journal = self.runtime_dir / V2_WRITE_JOURNAL
        if journal.exists() or (self.runtime_dir / V2_ENTRY_WRITE_JOURNAL).exists():
            raise StoreError("an unfinished version 2 write requires recovery")
        backup = self.runtime_dir / f"library-write-backup-{uuid.uuid4().hex}.tmp"
        failed = self.runtime_dir / f"library-write-failed-{uuid.uuid4().hex}.tmp"
        old_state = (
            dict(self._v2_folder_paths),
            dict(self._v2_entry_paths),
            dict(self._v2_folder_ranks),
            dict(self._v2_entry_ranks),
            set(self._v2_signature_paths),
        )
        try:
            shutil.copytree(self.library_dir, backup, copy_function=shutil.copy2)
        except OSError as exc:
            shutil.rmtree(backup, ignore_errors=True)
            raise StoreError("cannot stage a safe version 2 metadata write") from exc
        try:
            _atomic_json(
                journal,
                {"version": 1, "state": "prepared", "backup": backup.name},
            )
        except OSError as exc:
            shutil.rmtree(backup, ignore_errors=True)
            raise StoreError("cannot record a safe version 2 metadata write") from exc
        return {
            "journal": journal,
            "backup": backup,
            "failed": failed,
            "old_state": old_state,
        }

    def _rollback_v2_transaction(self, transaction: dict[str, Any]) -> None:
        self._invalidate_library_cache()
        self._invalidate_search_index()
        backup: Path = transaction["backup"]
        failed: Path = transaction["failed"]
        journal: Path = transaction["journal"]
        rollback_errors: list[str] = []
        try:
            os.replace(self.library_dir, failed)
        except OSError as exc:
            rollback_errors.append(f"could not preserve the failed tree: {exc}")
        if not rollback_errors:
            try:
                os.replace(backup, self.library_dir)
            except OSError as exc:
                rollback_errors.append(f"could not restore the prior tree: {exc}")
        if rollback_errors:
            details = "; ".join(rollback_errors)
            raise StoreError(
                "version 2 write failed and automatic rollback was incomplete; "
                f"recovery data remains under {self.runtime_dir}: {details}"
            )
        (
            self._v2_folder_paths,
            self._v2_entry_paths,
            self._v2_folder_ranks,
            self._v2_entry_ranks,
            self._v2_signature_paths,
        ) = transaction["old_state"]
        journal.unlink(missing_ok=True)
        # A failed tree can contain content not present in the prior snapshot.
        # Preserve it under runtime for explicit inspection.

    def _mark_v2_transaction_committed(self, transaction: dict[str, Any]) -> None:
        journal: Path = transaction["journal"]
        backup: Path = transaction["backup"]
        _atomic_json(
            journal,
            {"version": 1, "state": "committed", "backup": backup.name},
        )

    @staticmethod
    def _cleanup_committed_v2_transaction(transaction: dict[str, Any]) -> None:
        journal: Path = transaction["journal"]
        backup: Path = transaction["backup"]
        try:
            journal.unlink(missing_ok=True)
        except OSError:
            # The committed journal is deliberately recoverable at next startup.
            # Reporting a failed authored write here could make a client retry a
            # non-idempotent operation that already committed.
            return
        shutil.rmtree(backup, ignore_errors=True)

    @contextmanager
    def _v2_write_transaction(self) -> Iterator[None]:
        if self._format_version() != 2 or self._v2_transaction_depth:
            yield
            return
        if not self.recovery_backups:
            if any((self.runtime_dir / name).exists() or (self.runtime_dir / name).is_symlink()
                   for name in (V2_WRITE_JOURNAL, V2_ENTRY_WRITE_JOURNAL)):
                raise StoreError("an unfinished library write requires recovery")
            # Interactive writes prioritize latency over crash rollback. Individual
            # files remain atomic; a multi-file operation is not a crash transaction.
            self._v2_transaction_depth = 1
            try:
                yield
            except BaseException:
                self._invalidate_library_cache()
                self._invalidate_search_index()
                raise
            finally:
                self._v2_transaction_depth = 0
            return
        transaction = self._begin_v2_transaction()
        self._v2_transaction_depth = 1
        try:
            try:
                yield
            except BaseException as exc:
                try:
                    self._rollback_v2_transaction(transaction)
                except StoreError as rollback_exc:
                    raise rollback_exc from exc
                raise
            try:
                self._mark_v2_transaction_committed(transaction)
            except BaseException as exc:
                try:
                    self._rollback_v2_transaction(transaction)
                except StoreError as rollback_exc:
                    raise rollback_exc from exc
                raise
            self._cleanup_committed_v2_transaction(transaction)
        finally:
            self._v2_transaction_depth = 0

    def _write_v2(self, library: dict[str, Any]) -> None:
        with self._v2_write_transaction():
            self._apply_v2_write(library)

    def _write(self, library: dict[str, Any]) -> None:
        for entry in library["entries"]:
            entry["review_modes"] = self.review_modes_for_entry(entry)
        library["updated_at"] = _now()
        try:
            validate_library(
                library,
                self.data_dir,
                self.content_dir,
                self.media_dir,
                self.diagram_dir,
            )
        except LibraryValidationError as exc:
            raise StoreError(str(exc)) from exc
        if self._format_version() == 2:
            self._write_v2(library)
        else:
            _atomic_json(self.library_path, library)
            self._invalidate_library_cache()
        # V2's final read already bracketed full validation with signatures.
        # A direct edit after that read changes those recorded signatures and
        # forces fresh validation rather than being hidden by a post-write scan.
        self._invalidate_search_index()

    def _write_v2_entry_files(
        self,
        library: dict[str, Any],
        entry: dict[str, Any],
        contents: dict[Path, str],
        *,
        preserve_search: bool = False,
        remove_content: Path | None = None,
    ) -> None:
        """Commit one entry’s metadata and changed Markdown with a shared recovery journal."""
        preserved_index = None
        preserved_signatures = {}
        if preserve_search and not contents and self._search_snapshot_matches_disk():
            preserved_index = self._search_index
            preserved_signatures = dict(self._search_signatures)
        entry_path = self._v2_entry_paths[entry["id"]]
        metadata_path = entry_path / V2_ENTRY_METADATA
        metadata = self._v2_entry_metadata(entry, self._v2_entry_ranks[entry["id"]], entry_path)
        replacements = {
            **contents,
            metadata_path: json.dumps(metadata, ensure_ascii=False, indent=2) + "\n",
        }
        prior_signatures = dict(self._library_signatures)
        originals: dict[Path, str | None] = {}
        affected = [*replacements] if remove_content is None else [remove_content, *replacements]
        for path in affected:
            expected = prior_signatures.get(path)
            if path in contents and expected is None:
                originals[path] = None
            else:
                if expected is None or self._file_signature(path) != expected:
                    raise StoreError("entry changed before saving; reopen it and try again")
                originals[path] = path.read_text(encoding="utf-8")
            if path.is_symlink() or self._file_signature(path) != expected:
                self._invalidate_library_cache()
                self._invalidate_search_index()
                raise StoreError("entry changed before saving; reopen it and try again")
        value = {
            "version": 2 if None in originals.values() else 1, "state": "prepared",
            "files": {self._v2_data_relative(path): text for path, text in originals.items()},
        }
        self._entry_journal_files(value)
        journal = self.runtime_dir / V2_ENTRY_WRITE_JOURNAL
        if journal.exists() or (self.runtime_dir / V2_WRITE_JOURNAL).exists():
            raise StoreError("an unfinished library write requires recovery")
        _atomic_json(journal, value)
        _fsync_directory(self.runtime_dir)
        self._invalidate_search_index()
        written: dict[Path, tuple[int, int, int, int, int] | None] = {}
        try:
            for path, text in contents.items():
                if originals[path] is None:
                    # Exclusive creation protects a file added outside Study
                    # between planning and this write.
                    with path.open("x", encoding="utf-8") as stream:
                        try:
                            stream.write(text)
                            stream.flush()
                            os.fsync(stream.fileno())
                        finally:
                            written[path] = self._file_signature(path)
                else:
                    if self._file_signature(path) != prior_signatures[path]:
                        raise StoreError("entry changed while saving")
                    _atomic_text(path, text)
                    written[path] = self._file_signature(path)
            try:
                validate_library(
                    {"version": 2, "folders": library["folders"], "entries": [entry]},
                    self.data_dir, self.library_dir, self.media_dir, self.diagram_dir,
                )
            except LibraryValidationError as exc:
                raise StoreError(str(exc)) from exc
            if self._file_signature(metadata_path) != prior_signatures[metadata_path]:
                raise StoreError("entry metadata changed while saving")
            _atomic_text(metadata_path, replacements[metadata_path])
            written[metadata_path] = self._file_signature(metadata_path)
            if remove_content is not None:
                if (remove_content.is_symlink()
                        or self._file_signature(remove_content) != prior_signatures[remove_content]):
                    raise StoreError("solution or proof changed while removing it")
                remove_content.unlink()
                written[remove_content] = None
            _fsync_directory(entry_path)
            _atomic_json(journal, {**value, "state": "committed"})
        except BaseException:
            self._invalidate_library_cache()
            self._invalidate_search_index()
            rollback = {
                path: originals[path] for path, signature in written.items()
                if path.resolve() == path and self._file_signature(path) == signature
            }
            # A direct sidecar edit may have registered our newly created
            # file before our commit. Respect that ownership even on failure.
            metadata_changed = self._file_signature(metadata_path) != prior_signatures[metadata_path]
            if metadata_changed and metadata_path not in rollback:
                self._retain_externally_registered_files(metadata_path, rollback)
            if rollback:
                self._restore_v2_entry_files(rollback)
            journal.unlink(missing_ok=True)
            raise
        # A committed write must not look failed because journal cleanup failed.
        try:
            journal.unlink()
        except OSError:
            pass
        self._invalidate_search_index()
        if remove_content is not None:
            self._v2_signature_paths.discard(remove_content)
            del prior_signatures[remove_content]
        self._v2_signature_paths.update(path for path, prior in originals.items() if prior is None)
        cache_refreshed = self._refresh_v2_file_cache(library, replacements, prior_signatures)
        if preserved_index is not None and cache_refreshed:
            # Only the review preference changed. Restore the previous index
            # after verifying the exact saved bytes and every unchanged neighbor.
            self._search_index = preserved_index
            self._search_signatures = preserved_signatures
            self._refresh_search_signatures({*replacements, entry_path})

    def _refresh_v2_file_cache(
        self,
        library: dict[str, Any],
        replacements: dict[Path, str],
        prior_signatures: dict[Path, tuple[int, int, int, int, int] | None],
        *,
        added_files: dict[Path, tuple[int, int, int, int, int] | None] | None = None,
        added_dirs: dict[Path, tuple[int, int]] | None = None,
    ) -> bool:
        """Publish only signatures verified against our writes and unchanged neighbors."""
        try:
            written_signatures = dict(added_files or {})
            for path, text in replacements.items():
                before = self._file_signature(path)
                actual = path.read_text(encoding="utf-8")
                after = self._file_signature(path)
                if actual != text or before != after:
                    self._invalidate_library_cache()
                    return False
                written_signatures[path] = after
            # Unchanged directory signatures account for all their children.
            # Only directories where we replaced/created a file can legitimately
            # have new timestamps, so only those need their names enumerated.
            signatures = {**prior_signatures, **written_signatures}
            new_dirs = added_dirs or {}
            modified_dirs = {path.parent for path in written_signatures} | new_dirs.keys()
            for directory in modified_dirs:
                actual = self._file_signature(directory)
                identity = new_dirs.get(directory) or prior_signatures[directory][:2]
                if (actual is None or actual[:2] != identity or directory.is_symlink()
                        or any(child.is_symlink() or (child not in signatures and child not in new_dirs)
                               for child in directory.iterdir())):
                    self._invalidate_library_cache()
                    return False
                signatures[directory] = actual
            if (any(path.is_symlink() for path in written_signatures)
                    or any(self._file_signature(path) != expected for path, expected in signatures.items())):
                self._invalidate_library_cache()
                return False
            # Callers own the edited record and return independent copies.
            self._cache_validated_library(library, signatures=signatures, take_ownership=True)
            return True
        except (OSError, StoreError, UnicodeDecodeError):
            self._invalidate_library_cache()
            return False

    @staticmethod
    def _folder(library: dict[str, Any], folder_id: str) -> dict[str, Any]:
        try:
            return next(folder for folder in library["folders"] if folder["id"] == folder_id)
        except StopIteration as exc:
            raise StoreError("folder not found") from exc

    @staticmethod
    def _entry(library: dict[str, Any], entry_id: str) -> dict[str, Any]:
        try:
            return next(entry for entry in library["entries"] if entry["id"] == entry_id)
        except StopIteration as exc:
            raise StoreError("entry not found") from exc

    def _safe_content_path(self, relative: str) -> Path:
        if not isinstance(relative, str) or "\\" in relative:
            raise StoreError("invalid content path")
        candidate = (self.data_dir / relative).resolve()
        root = self.content_dir.resolve()
        if root not in candidate.parents or candidate.suffix.casefold() != ".md":
            location = "data/content" if self._format_version() == 1 else "the active library root"
            raise StoreError(f"content files must be Markdown files inside {location}")
        return candidate

    def _read_content(self, relative: str) -> str:
        path = self._safe_content_path(relative)
        if not path.is_file() or path.is_symlink():
            raise StoreError(f"Markdown content is missing or unsafe: {relative}")
        try:
            return path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            raise StoreError(f"Markdown content is unreadable: {relative}") from exc

    def _write_content(self, relative: str, content: str) -> None:
        _atomic_text(self._safe_content_path(relative), content.rstrip() + "\n")
        self._invalidate_search_index()

    def _new_variant_relative(
        self,
        library: dict[str, Any],
        *,
        entry_id: str,
        folder_id: str,
        kind: str,
        tag: str,
        variant_id: str,
        supplement_kind: str | None = None,
    ) -> str:
        if library["version"] == 1:
            return f"content/{entry_id}/{variant_id}.md"
        entry_path = self._v2_entry_paths.get(entry_id)
        if entry_path is None:
            entry_path = self._v2_folder_paths[folder_id] / V2_ITEMS_DIRECTORY / kind / tag
        role = (
            "proof"
            if supplement_kind == "pf"
            else "solution"
            if supplement_kind == "sl"
            else "formulation"
        )
        return self._v2_data_relative(entry_path / f"{role}.{variant_id}.md")

    @staticmethod
    def _next_order(items: Iterable[dict[str, Any]]) -> int:
        values = [int(item.get("order", 0)) for item in items]
        return max(values, default=-1) + 1

    def _assert_folder_slug_unique(
        self,
        library: dict[str, Any],
        slug: str,
        parent_id: str | None,
        excluding: str | None = None,
    ) -> None:
        if any(
            folder["id"] != excluding
            and folder.get("parent_id") == parent_id
            and folder["slug"] == slug
            for folder in library["folders"]
        ):
            raise StoreError("that namespace segment is already used in this folder")

    @staticmethod
    def _assert_entry_tag_unique(
        library: dict[str, Any],
        folder_id: str,
        kind: str,
        tag: str,
        excluding: str | None = None,
    ) -> None:
        if any(
            entry["id"] != excluding
            and entry["folder_id"] == folder_id
            and entry["kind"] == kind
            and entry["tag"] == tag
            for entry in library["entries"]
        ):
            raise StoreError("that tag is already used for this content type in this folder")

    @staticmethod
    def _folder_namespaces(library: dict[str, Any]) -> dict[str, str]:
        """Compute every namespace once, even when folders arrive child-first."""
        folders = {folder["id"]: folder for folder in library["folders"]}
        namespaces: dict[str, str] = {}
        for folder_id in folders:
            trail: list[str] = []
            seen: set[str] = set()
            current: str | None = folder_id
            while current is not None and current not in namespaces:
                if current in seen:
                    raise StoreError("folder cycle detected")
                seen.add(current)
                folder = folders.get(current)
                if folder is None:
                    raise StoreError("folder not found")
                trail.append(current)
                current = folder.get("parent_id")
            namespace = namespaces.get(current, "") if current is not None else ""
            for current_id in reversed(trail):
                slug = folders[current_id]["slug"]
                namespace = f"{namespace}:{slug}" if namespace else slug
                namespaces[current_id] = namespace
        return namespaces

    def folder_namespace(self, library: dict[str, Any], folder_id: str) -> str:
        try:
            return self._folder_namespaces(library)[folder_id]
        except KeyError as exc:
            raise StoreError("folder not found") from exc

    def _entry_tag(
        self,
        library: dict[str, Any],
        entry: dict[str, Any],
        namespaces: dict[str, str] | None = None,
    ) -> str:
        namespace = (
            namespaces[entry["folder_id"]]
            if namespaces is not None
            else self.folder_namespace(library, entry["folder_id"])
        )
        return (
            f"{namespace}:{entry['kind']}:{entry['tag']}"
        )

    def _decorate_entry(
        self,
        library: dict[str, Any],
        entry: dict[str, Any],
        full: bool,
        namespaces: dict[str, str] | None = None,
    ) -> dict[str, Any]:
        result = copy.deepcopy(entry)
        result["review_enabled"] = entry.get("review_enabled", True)
        if entry["kind"] == "th":
            result["proof_review_enabled"] = entry.get("proof_review_enabled", True)
        result["review_modes"] = self.review_modes_for_entry(result)
        result["canonical_tag"] = self._entry_tag(library, entry, namespaces)
        if full:
            for group in ("formulations", "supplements"):
                for variant in result.get(group, []):
                    variant.update(self._variant_content(
                        variant, result["canonical_tag"], supplement=group == "supplements"
                    ))
        return result

    def _variant_content(
        self, variant: dict[str, Any], entry_tag: str, *, supplement: bool
    ) -> dict[str, str]:
        canonical_tag = entry_tag
        if supplement:
            canonical_tag += f":{variant['kind']}"
        if variant.get("subtag"):
            canonical_tag += f":{variant['subtag']}"
        return {"content": self._read_content(variant["file"]), "canonical_tag": canonical_tag}

    def snapshot(self, *, include_tree: bool = True, navigation_only: bool = False) -> dict[str, Any]:
        with self._lock:
            library = self._read_view()
            namespaces = self._folder_namespaces(library)
            result = self._snapshot(library, namespaces, navigation_only=navigation_only)
            if include_tree:
                result["tree"] = self._tree(library, namespaces)
            return result

    def _snapshot(
        self, library: dict[str, Any], namespaces: dict[str, str], *, navigation_only: bool,
    ) -> dict[str, Any]:
        folders = copy.deepcopy(library["folders"])
        for folder in folders:
            folder["namespace"] = namespaces[folder["id"]]
        return {
            "version": library["version"],
            "folders": folders,
            "entries": [
                self._navigation_entry(library, entry, namespaces) if navigation_only
                else self._decorate_entry(library, entry, False, namespaces)
                for entry in library["entries"]
            ],
            "macros": self.get_macros(),
        }

    def startup_snapshot(self, canonical_tag: str | None) -> tuple[dict[str, Any], dict | None]:
        """Get navigation and the initial entry from the same validated library view."""
        with self._lock:
            library = self._read_view()
            namespaces = self._folder_namespaces(library)
            snapshot = self._snapshot(library, namespaces, navigation_only=True)
            selected = None
            for entry, summary in zip(library["entries"], snapshot["entries"]):
                entry_tag = summary["canonical_tag"]
                if canonical_tag is None or entry_tag == canonical_tag:
                    selected = entry
                    break
                if canonical_tag.startswith(f"{entry_tag}:"):
                    suffix = canonical_tag[len(entry_tag) + 1:]
                    if any(variant.get("subtag") == suffix for variant in entry["formulations"]) or any(
                        ":".join(filter(None, (variant["kind"], variant.get("subtag")))) == suffix
                        for variant in entry["supplements"]
                    ):
                        selected = entry
                        break
            detail = self._decorate_entry(library, selected, True, namespaces) if selected else None
            return snapshot, detail

    def _navigation_entry(
        self, library: dict[str, Any], entry: dict[str, Any], namespaces: dict[str, str],
    ) -> dict[str, Any]:
        """Only metadata needed for the tree, deep links, and review eligibility."""
        return {
            **{key: entry[key] for key in ("id", "folder_id", "kind", "title", "tag", "order")},
            "canonical_tag": self._entry_tag(library, entry, namespaces),
            "review_enabled": entry.get("review_enabled", True),
            **({"proof_review_enabled": entry.get("proof_review_enabled", True)}
               if entry["kind"] == "th" else {}),
            "review_modes": self.review_modes_for_entry(entry),
            **{group: [{key: variant[key] for key in ("id", "main", "subtag", "kind") if key in variant}
                       for variant in entry[group]]
               for group in ("formulations", "supplements")},
        }

    def _tree(
        self, library: dict[str, Any], namespaces: dict[str, str] | None = None
    ) -> list[dict[str, Any]]:
        namespaces = namespaces or self._folder_namespaces(library)
        folders_by_parent: dict[str | None, list[dict[str, Any]]] = {}
        entries_by_folder: dict[str, list[dict[str, Any]]] = {}
        for folder in library["folders"]:
            folders_by_parent.setdefault(folder.get("parent_id"), []).append(folder)
        for entry in library["entries"]:
            entries_by_folder.setdefault(entry["folder_id"], []).append(entry)
        for children in folders_by_parent.values():
            children.sort(key=lambda folder: (folder.get("order", 0), folder["name"].lower()))
        for entries in entries_by_folder.values():
            entries.sort(key=lambda entry: (entry.get("order", 0), entry["title"].lower()))

        def nodes(parent_id: str | None) -> list[dict[str, Any]]:
            result = []
            for folder in folders_by_parent.get(parent_id, []):
                result.append(
                    {
                        **copy.deepcopy(folder),
                        "namespace": namespaces[folder["id"]],
                        "entries": [
                            self._decorate_entry(library, entry, False, namespaces)
                            for entry in entries_by_folder.get(folder["id"], [])
                        ],
                        "children": nodes(folder["id"]),
                    }
                )
            return result

        return nodes(None)

    def get_entry(self, entry_id: str) -> dict[str, Any]:
        return self.get_entries((entry_id,))[entry_id]

    def get_entries(self, entry_ids: Iterable[str]) -> dict[str, dict[str, Any]]:
        """Hydrate selected entries with one validation of the library."""
        selected_ids = tuple(dict.fromkeys(entry_ids))
        if not selected_ids:
            return {}
        with self._lock:
            library = self._read_view()
            entries = {entry["id"]: entry for entry in library["entries"]}
            if any(entry_id not in entries for entry_id in selected_ids):
                raise StoreError("entry not found")
            namespaces = self._folder_namespaces(library)
            return {
                entry_id: self._decorate_entry(library, entries[entry_id], True, namespaces)
                for entry_id in selected_ids
            }

    def create_folder(
        self, name: str, slug: str, parent_id: str | None, index: int | None = None
    ) -> dict[str, Any]:
        with self._lock:
            library = self._read()
            name = name.strip()
            if not name:
                raise StoreError("folder name cannot be blank")
            slug = _slug(slug, "namespace")
            if parent_id is not None:
                self._folder(library, parent_id)
            self._assert_folder_slug_unique(library, slug, parent_id)
            peers = sorted(
                (
                    folder
                    for folder in library["folders"]
                    if folder.get("parent_id") == parent_id
                ),
                key=lambda folder: folder.get("order", 0),
            )
            insertion_index = len(peers) if index is None else max(0, min(index, len(peers)))
            for order, peer in enumerate(peers):
                peer["order"] = order if order < insertion_index else order + 1
            folder = {
                "id": uuid.uuid4().hex,
                "name": name,
                "slug": slug,
                "parent_id": parent_id,
                "order": insertion_index,
                "review_enabled": True,
                "created_at": _now(),
            }
            library["folders"].append(folder)
            if not self._write_v2_structure(library):
                self._write(library)
            return {**folder, "namespace": self.folder_namespace(library, folder["id"])}

    def update_folder(self, folder_id: str, updates: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            if set(updates) == {"review_enabled"} and updates["review_enabled"] is not None:
                library, folder = self._read_record_for_edit("folders", folder_id)
                folder["review_enabled"] = bool(updates["review_enabled"])
                folder["updated_at"] = _now()
                if library["version"] == 2:
                    if not self._write_v2_folder_review_preference(library, folder):
                        library = self._read()
                        folder = self._folder(library, folder_id)
                else:
                    self._write(library)
                return {
                    **copy.deepcopy(folder),
                    "namespace": self.folder_namespace(library, folder_id),
                }
            library = self._read()
            folder = self._folder(library, folder_id)
            new_parent = updates.get("parent_id", folder.get("parent_id"))
            if new_parent == folder_id:
                raise StoreError("a folder cannot contain itself")
            if new_parent is not None:
                self._folder(library, new_parent)
                cursor: str | None = new_parent
                while cursor is not None:
                    if cursor == folder_id:
                        raise StoreError("a folder cannot move inside one of its descendants")
                    cursor = self._folder(library, cursor).get("parent_id")
            new_slug = _slug(updates.get("slug", folder["slug"]), "namespace")
            self._assert_folder_slug_unique(library, new_slug, new_parent, folder_id)
            if "name" in updates and updates["name"] is not None:
                name = updates["name"].strip()
                if not name:
                    raise StoreError("folder name cannot be blank")
                folder["name"] = name
            folder["slug"] = new_slug
            if "parent_id" in updates:
                old_parent = folder.get("parent_id")
                folder["parent_id"] = new_parent
                if old_parent != new_parent:
                    folder["order"] = self._next_order(
                        f
                        for f in library["folders"]
                        if f.get("parent_id") == new_parent and f["id"] != folder_id
                    )
            if updates.get("review_enabled") is not None:
                folder["review_enabled"] = bool(updates["review_enabled"])
            folder["updated_at"] = _now()
            if not self._write_v2_structure(library):
                self._write(library)
            return {**copy.deepcopy(folder), "namespace": self.folder_namespace(library, folder_id)}

    def _write_v2_folder_review_preference(
        self, library: dict[str, Any], folder: dict[str, Any]
    ) -> bool:
        """Atomically persist the one sidecar field that has no structural dependencies."""
        folder_id = folder["id"]
        folder_path = self._v2_folder_paths.get(folder_id)
        rank = self._v2_folder_ranks.get(folder_id)
        if folder_path is None or rank is None:
            raise StoreError("folder metadata path is unavailable")
        metadata_path = folder_path / V2_FOLDER_METADATA
        expected_changes = {metadata_path.resolve(), folder_path.resolve()}
        prior_library_signatures = dict(self._library_signatures)
        preserve_search = self._search_snapshot_matches_disk()
        expected_metadata = self._v2_folder_metadata(folder, rank, folder_path)
        prior_target_signature = prior_library_signatures.get(metadata_path.resolve())

        try:
            self._write_json_if_signature_matches(
                metadata_path,
                expected_metadata,
                prior_target_signature,
            )
        except StoreError:
            self._invalidate_library_cache()
            self._invalidate_search_index()
            raise

        text = json.dumps(expected_metadata, ensure_ascii=False, indent=2) + "\n"
        cache_refreshed = self._refresh_v2_file_cache(
            library, {metadata_path: text}, prior_library_signatures,
        )
        if preserve_search and cache_refreshed:
            self._refresh_search_signatures(expected_changes)
        else:
            self._invalidate_search_index()
        return cache_refreshed

    @staticmethod
    def _next_sibling_id(items: list[dict[str, Any]], item_id: str) -> str | None:
        ordered = sorted(items, key=lambda item: item.get("order", 0))
        position = next(index for index, item in enumerate(ordered) if item["id"] == item_id)
        if position + 1 < len(ordered):
            return ordered[position + 1]["id"]
        if position > 0:
            return ordered[position - 1]["id"]
        return None

    def _safe_owned_file(self, relative: str, root: Path, suffixes: set[str]) -> Path:
        if not isinstance(relative, str) or not relative or "\\" in relative:
            raise StoreError("invalid owned file path")
        unresolved = self.data_dir / relative
        try:
            candidate = unresolved.resolve(strict=True)
            resolved_root = root.resolve()
        except OSError as exc:
            raise StoreError(f"owned file is missing or unsafe: {relative}") from exc
        if (
            resolved_root not in candidate.parents
            or candidate.suffix.casefold() not in suffixes
            or unresolved.is_symlink()
            or not candidate.is_file()
        ):
            raise StoreError(f"owned file is missing or unsafe: {relative}")
        return candidate

    def _safe_entry_asset_file(
        self,
        entry: dict[str, Any],
        relative: str,
        field: str,
        global_root: Path,
        suffixes: set[str],
    ) -> Path:
        pattern = MEDIA_PATH_RE if field == "path" else None
        if field == "source":
            pattern = (
                EXCALIDRAW_PATH_RE
                if Path(relative).suffix.casefold() == ".excalidraw"
                else COMMUTATIVE_PATH_RE
            )
        if pattern is None or pattern.fullmatch(relative) is None:
            raise StoreError(f"invalid owned asset path: {relative}")
        if self._format_version() == 1:
            return self._safe_owned_file(relative, global_root, suffixes)
        entry_root = self._v2_entry_paths.get(entry["id"])
        if entry_root is None:
            raise StoreError(f"entry asset owner is missing: {entry['id']}")
        local_root = entry_root / V2_ASSETS_DIRECTORY
        local = local_root / Path(relative).name
        if local.exists() or local.is_symlink():
            local_relative = self._v2_data_relative(local)
            return self._safe_owned_file(local_relative, local_root, suffixes)
        # A logical route in a v2 sidecar is an explicit pre-colocation record.
        # Resolver callers have already matched it against a registered asset.
        return self._safe_owned_file(relative, global_root, suffixes)

    def _entry_owned_files(
        self, entries: list[dict[str, Any]]
    ) -> tuple[dict[Path, str], dict[Path, tuple[str, set[str]]]]:
        content_files: dict[Path, str] = {}
        asset_files: dict[Path, tuple[str, set[str]]] = {}
        for entry in entries:
            for variant in (*entry.get("formulations", []), *entry.get("supplements", [])):
                relative = variant["file"]
                path = self._safe_owned_file(relative, self.content_dir, {".md"})
                content_files[path] = relative
            for asset in entry.get("assets", []):
                for field, root, suffixes in (
                    ("path", self.media_dir, {".png", ".jpg", ".jpeg", ".webp"}),
                    ("source", self.diagram_dir, {".excalidraw", ".json"}),
                ):
                    relative = asset.get(field)
                    if relative is None:
                        continue
                    path = self._safe_entry_asset_file(
                        entry, relative, field, root, suffixes
                    )
                    existing = asset_files.get(path)
                    tokens = {
                        relative,
                        Path(relative).name,
                        asset["id"],
                    }
                    if existing is None:
                        asset_files[path] = (relative, tokens)
                    else:
                        existing[1].update(tokens)
        return content_files, asset_files

    def _surviving_asset_references(
        self, entries: list[dict[str, Any]]
    ) -> tuple[set[Path], set[str], list[str]]:
        paths: set[Path] = set()
        tokens: set[str] = set()
        markdown: list[str] = []
        for entry in entries:
            for variant in (*entry.get("formulations", []), *entry.get("supplements", [])):
                markdown.append(self._read_content(variant["file"]))
            for asset in entry.get("assets", []):
                for field, root, suffixes in (
                    ("path", self.media_dir, {".png", ".jpg", ".jpeg", ".webp"}),
                    ("source", self.diagram_dir, {".excalidraw", ".json"}),
                ):
                    relative = asset.get(field)
                    if relative is not None:
                        paths.add(
                            self._safe_entry_asset_file(
                                entry, relative, field, root, suffixes
                            )
                        )
                        tokens.update({relative, Path(relative).name, asset["id"]})
        return paths, tokens, markdown

    def _plan_unreferenced_files(
        self,
        content_files: dict[Path, str],
        asset_files: dict[Path, tuple[str, set[str]]],
        surviving_entries: list[dict[str, Any]],
    ) -> tuple[dict[Path, str], dict[Path, str]]:
        if not asset_files:
            # Only asset deletion depends on surviving Markdown references.
            # With no candidate assets, no survivor content needs to be read.
            return dict(content_files), {}
        surviving_asset_paths, surviving_asset_tokens, surviving_markdown = (
            self._surviving_asset_references(
                surviving_entries
            )
        )
        local_reference_blockers: list[str] = []
        if self._format_version() == 2:
            for relative, tokens in asset_files.values():
                matching_assets = tokens & surviving_asset_tokens
                referenced = any(
                    token in text for token in tokens for text in surviving_markdown
                )
                if referenced and not matching_assets:
                    local_reference_blockers.append(relative)
        if local_reference_blockers:
            raise StoreError(
                "cannot delete content while surviving Markdown references its local asset: "
                f"{min(local_reference_blockers)}"
            )
        preserved = {
            path: relative
            for path, (relative, tokens) in asset_files.items()
            if path in surviving_asset_paths
            or (
                self._format_version() == 1
                and any(token in text for token in tokens for text in surviving_markdown)
            )
        }
        deletions = {
            **content_files,
            **{
                path: relative
                for path, (relative, _tokens) in asset_files.items()
                if path not in preserved
            },
        }
        return deletions, preserved

    def _delete_planned_files(
        self,
        deletions: dict[Path, str],
        preserved: dict[Path, str],
    ) -> dict[str, Any]:
        deleted: list[str] = []
        pending: list[str] = []
        content_parents: set[Path] = set()
        for path, relative in sorted(deletions.items(), key=lambda item: item[1]):
            try:
                if path.exists() and (path.is_symlink() or path.resolve(strict=True) != path):
                    pending.append(relative)
                    continue
                path.unlink(missing_ok=True)
                deleted.append(relative)
                if self.content_dir.resolve() in path.parents:
                    content_parents.add(path.parent)
            except OSError:
                pending.append(relative)

        content_root = self.content_dir.resolve()
        for directory in sorted(content_parents, key=lambda path: len(path.parts), reverse=True):
            current = directory
            while current != content_root and content_root in current.parents:
                try:
                    current.rmdir()
                except OSError:
                    break
                current = current.parent

        return {
            "deleted_file_count": len(deleted),
            "deleted_paths": deleted,
            "preserved_shared_file_count": len(preserved),
            "preserved_shared_paths": sorted(preserved.values()),
            "cleanup_pending_count": len(pending),
            "cleanup_pending_paths": pending,
        }

    def pending_deletions(self) -> dict[str, list[str]]:
        """Durable deleted-entry tombstones awaiting successful review pruning."""
        with self._lock:
            try:
                return self._scoped_deletions.pending()
            except (ScopedDeletionError, OSError) as exc:
                raise StoreError(str(exc)) from exc

    def complete_pending_deletions(self, transaction_ids: Iterable[str]) -> None:
        transaction_ids = list(transaction_ids)
        if not transaction_ids:
            return
        with self._lock:
            try:
                self._scoped_deletions.complete(transaction_ids)
            except (ScopedDeletionError, OSError) as exc:
                raise StoreError(str(exc)) from exc

    def cleanup_completed_deletions(self) -> None:
        """Remove acknowledged, inert trash outside the deletion response path."""
        with self._lock:
            try:
                self._scoped_deletions.cleanup()
            except (ScopedDeletionError, OSError) as exc:
                raise StoreError(str(exc)) from exc

    @staticmethod
    def _deletion_tree_signatures(root: Path) -> dict[Path, tuple[int, int, int, int, int]]:
        """Inspect tree topology and lstat signatures without following symlinks."""
        import stat

        result = {}
        pending = [root]
        while pending:
            path = pending.pop()
            status = path.lstat()
            if stat.S_ISLNK(status.st_mode):
                raise StoreError("library changed to contain a symbolic link during deletion")
            result[path] = (status.st_dev, status.st_ino, status.st_size,
                            status.st_mtime_ns, status.st_ctime_ns)
            if stat.S_ISDIR(status.st_mode):
                with os.scandir(path) as children:
                    pending.extend(path / child.name for child in children)
            elif not stat.S_ISREG(status.st_mode):
                raise StoreError("library changed to contain an unsafe file during deletion")
        return result

    def _verify_scoped_deletion(
        self, before: dict[Path, Any], mapping: dict[Path, Path],
    ) -> dict[Path, Any]:
        """Prove the only change is detaching the declared, unchanged roots."""
        removed = {path for path in before if any(
            path == source or source in path.parents for source in mapping
        )}
        next_signatures = self._deletion_tree_signatures(self.library_dir)
        next_signatures[self.library_path] = self._file_signature(self.library_path)
        for path in set(before) - removed - set(next_signatures):
            if path.is_symlink() or path.resolve() != path:
                raise StoreError("library asset changed to an unsafe path during deletion")
            next_signatures[path] = self._file_signature(path)
        if set(next_signatures) != set(before) - removed:
            raise StoreError("library topology changed during deletion")
        changed_parents = {source.parent for source in mapping}
        for path, signature in next_signatures.items():
            expected = before[path]
            if signature is None or (
                signature[:2] != expected[:2] if path in changed_parents else signature != expected
            ):
                raise StoreError("library changed during deletion")
        # The detached bytes remain authoritative until commit. A concurrent
        # direct edit inside a renamed root is preserved by rollback, not lost.
        for source, saved in mapping.items():
            actual = self._deletion_tree_signatures(saved)
            expected = {saved / path.relative_to(source): signature
                        for path, signature in before.items()
                        if path == source or source in path.parents}
            if set(actual) != set(expected):
                raise StoreError("deleted content changed during deletion")
            for path, signature in actual.items():
                previous = expected[path]
                # Renaming the root changes its ctime, but not its bytes,
                # children, identity, size or modification time.
                if (signature[:4] != previous[:4] if path == saved else signature != previous):
                    raise StoreError("deleted content changed during deletion")
        return next_signatures

    def _delete_v2_scoped(
        self, library: dict[str, Any], deleted_entry_ids: set[str],
        deleted_folder_ids: set[str], deletions: dict[Path, str], preserved: dict[Path, str],
    ) -> dict[str, Any]:
        if any((self.runtime_dir / name).exists() or (self.runtime_dir / name).is_symlink()
               for name in (V2_WRITE_JOURNAL, V2_ENTRY_WRITE_JOURNAL)):
            raise StoreError("an interrupted library write requires recovery before deletion")
        # The caller starts from a validated independent metadata copy. A second
        # complete signature check covers asset planning and direct-file races.
        if not self._library_cache_is_current():
            self._invalidate_library_cache()
            self._invalidate_search_index()
            raise StoreError("library changed while planning deletion; retry")
        before = dict(self._library_signatures)
        selected = [(self._v2_folder_paths[item_id], "folder", item_id)
                    for item_id in deleted_folder_ids]
        selected += [(self._v2_entry_paths[item_id], "entry", item_id)
                     for item_id in deleted_entry_ids]
        selected.sort(key=lambda item: (len(item[0].parts), str(item[0])))
        minimal: list[tuple[Path, str, str | None]] = []
        for path, kind, item_id in selected:
            if not any(parent in path.parents for parent, _, _ in minimal):
                minimal.append((path, kind, item_id))
        if any(path == root or root in path.parents for path in preserved for root, _, _ in minimal):
            raise StoreError("cannot delete a directory containing a surviving shared asset")
        for path in deletions:
            if not any(root == path or root in path.parents for root, _, _ in minimal):
                minimal.append((path, "asset", None))
        roots = []
        for path, kind, item_id in minimal:
            signature = before.get(path)
            if signature is None:
                raise StoreError("deletion root is not in the validated library")
            roots.append({"path": path.relative_to(self.data_dir).as_posix(), "kind": kind,
                          "id": item_id, "identity": list(signature[:2])})
        next_signatures: dict[Path, Any] = {}

        def verify(mapping: dict[Path, Path]) -> None:
            next_signatures.update(self._verify_scoped_deletion(before, mapping))

        try:
            self._scoped_deletions.commit(roots, sorted(deleted_entry_ids), verify)
            self._v2_entry_paths = {key: value for key, value in self._v2_entry_paths.items()
                                    if key not in deleted_entry_ids}
            self._v2_folder_paths = {key: value for key, value in self._v2_folder_paths.items()
                                     if key not in deleted_folder_ids}
            self._v2_entry_ranks = {key: value for key, value in self._v2_entry_ranks.items()
                                    if key not in deleted_entry_ids}
            self._v2_folder_ranks = {key: value for key, value in self._v2_folder_ranks.items()
                                     if key not in deleted_folder_ids}
            self._v2_signature_paths.intersection_update(next_signatures)
            self._cache_validated_library(library, signatures=next_signatures)
            self._invalidate_search_index()
        except BaseException as exc:
            self._invalidate_library_cache()
            self._invalidate_search_index()
            if isinstance(exc, (ScopedDeletionError, OSError)):
                raise StoreError(str(exc)) from exc
            raise
        # Authored paths are gone; their bytes stay in recoverable trash until
        # review pruning acknowledges the transaction and background cleanup runs.
        return {"deleted_file_count": len(deletions), "deleted_paths": sorted(deletions.values()),
                "preserved_shared_file_count": len(preserved),
                "preserved_shared_paths": sorted(preserved.values()),
                "cleanup_pending_count": 0, "cleanup_pending_paths": []}

    def delete_entry(self, entry_id: str) -> dict[str, Any]:
        """Delete one entry and its exclusively owned files."""
        with self._lock:
            library = self._read()
            entry = self._entry(library, entry_id)
            peers = [
                candidate
                for candidate in library["entries"]
                if candidate["folder_id"] == entry["folder_id"]
            ]
            next_entry_id = self._next_sibling_id(peers, entry_id)
            content_files, asset_files = self._entry_owned_files([entry])
            surviving_entries = [
                candidate for candidate in library["entries"] if candidate["id"] != entry_id
            ]
            deletions, preserved = self._plan_unreferenced_files(
                content_files, asset_files, surviving_entries
            )
            library["entries"] = surviving_entries
            self._renumber_entries(library, entry["folder_id"])

            # Commit metadata first. A later unlink failure can leave an inert orphan,
            # but it can never leave the library pointing at a deleted file.
            if library["version"] == 2:
                files = self._delete_v2_scoped(library, {entry_id}, set(), deletions, preserved)
            else:
                self._write(library)
                files = self._delete_planned_files(deletions, preserved)
            return {
                "item_type": "entry",
                "item_id": entry_id,
                "title": entry["title"],
                "folder_count": 0,
                "entry_count": 1,
                "next_entry_id": next_entry_id,
                **files,
            }

    def delete_folder(self, folder_id: str, recursive: bool = False) -> dict[str, Any]:
        """Delete an empty folder, or an explicitly confirmed complete subtree."""
        with self._lock:
            library = self._read()
            folder = self._folder(library, folder_id)
            direct_children = [
                candidate
                for candidate in library["folders"]
                if candidate.get("parent_id") == folder_id
            ]
            direct_entries = [
                entry for entry in library["entries"] if entry["folder_id"] == folder_id
            ]
            if not recursive and (direct_children or direct_entries):
                raise StoreError(
                    "folder is not empty; confirm recursive deletion to remove its "
                    "subfolders and entries"
                )

            folder_ids = self.descendants(library, folder_id) if recursive else {folder_id}
            deleted_entries = [
                entry for entry in library["entries"] if entry["folder_id"] in folder_ids
            ]
            content_files, asset_files = self._entry_owned_files(deleted_entries)
            surviving_entries = [
                entry for entry in library["entries"] if entry["folder_id"] not in folder_ids
            ]
            deletions, preserved = self._plan_unreferenced_files(
                content_files, asset_files, surviving_entries
            )
            siblings = [
                candidate
                for candidate in library["folders"]
                if candidate.get("parent_id") == folder.get("parent_id")
            ]
            next_folder_id = self._next_sibling_id(siblings, folder_id) or folder.get("parent_id")

            library["entries"] = surviving_entries
            library["folders"] = [
                candidate for candidate in library["folders"] if candidate["id"] not in folder_ids
            ]
            self._renumber_folders(library, folder.get("parent_id"))
            if library["version"] == 2:
                files = self._delete_v2_scoped(
                    library, {entry["id"] for entry in deleted_entries}, folder_ids,
                    deletions, preserved,
                )
            else:
                self._write(library)
                files = self._delete_planned_files(deletions, preserved)
            return {
                "item_type": "folder",
                "item_id": folder_id,
                "title": folder["name"],
                "folder_count": len(folder_ids),
                "entry_count": len(deleted_entries),
                "next_folder_id": next_folder_id,
                **files,
            }

    def create_entry(
        self,
        folder_id: str,
        kind: str,
        title: str,
        tag: str,
        header: str,
        content: str,
        review_modes: list[str] | None = None,
        index: int | None = None,
        review_enabled: bool = True,
        proof_review_enabled: bool = True,
    ) -> dict[str, Any]:
        with self._lock:
            library = self._read()
            self._folder(library, folder_id)
            if kind not in KINDS:
                raise StoreError("invalid content type")
            tag = _slug(tag, "tag")
            title = title.strip()
            if not title:
                raise StoreError("entry title cannot be blank")
            self._assert_entry_tag_unique(library, folder_id, kind, tag)
            modes = self.default_review_modes(kind)
            if review_modes is not None and list(dict.fromkeys(review_modes)) != modes:
                raise StoreError("review modes are fixed for this content type")
            entry_id = uuid.uuid4().hex
            formulation_id = uuid.uuid4().hex
            relative = self._new_variant_relative(
                library,
                entry_id=entry_id,
                folder_id=folder_id,
                kind=kind,
                tag=tag,
                variant_id=formulation_id,
            )
            peers = sorted(
                (entry for entry in library["entries"] if entry["folder_id"] == folder_id),
                key=lambda entry: entry.get("order", 0),
            )
            insertion_index = len(peers) if index is None else max(0, min(index, len(peers)))
            for order, peer in enumerate(peers):
                peer["order"] = order if order < insertion_index else order + 1
            entry = {
                "id": entry_id,
                "folder_id": folder_id,
                "kind": kind,
                "title": title,
                "tag": tag,
                "header": header.strip(),
                "order": insertion_index,
                "review_enabled": review_enabled,
                **({"proof_review_enabled": proof_review_enabled}
                   if kind == "th" or proof_review_enabled is not True else {}),
                "review_modes": modes,
                "problem_family": "",
                "confusable_with": [],
                "formulations": [
                    {
                        "id": formulation_id,
                        "label": "Main",
                        "subtag": None,
                        "file": relative,
                        "main": True,
                    }
                ],
                "supplements": [],
                "assets": [],
                "created_at": _now(),
                "updated_at": _now(),
            }
            library["entries"].append(entry)
            if not self._write_v2_structure(library, {self.data_dir / relative: content.rstrip() + "\n"}):
                with self._v2_write_transaction():
                    self._write_content(relative, content)
                    self._write(library)
            return self._decorate_entry(library, entry, True)

    @staticmethod
    def default_review_modes(kind: str) -> list[str]:
        return {
            "ax": ["statement"],
            "df": ["statement"],
            "rk": ["statement"],
            "th": ["statement"],
            "pb": [],
        }[kind]

    @classmethod
    def review_modes_for_entry(cls, entry: dict[str, Any]) -> list[str]:
        modes = cls.default_review_modes(entry["kind"])
        guarded_mode = SUPPLEMENT_REVIEW_MODE.get(entry["kind"])
        expected = SUPPLEMENT_BY_ENTRY.get(entry["kind"])
        if guarded_mode and any(
            supplement.get("kind") == expected and supplement.get("main")
            for supplement in entry.get("supplements", [])
        ):
            modes.append(guarded_mode)
        return modes

    @staticmethod
    def _assert_formulation_subtag_available(kind: str, subtag: str | None) -> None:
        reserved = SUPPLEMENT_BY_ENTRY.get(kind)
        if subtag and subtag == reserved:
            raise StoreError(f"the formulation subtag {subtag!r} is reserved for this content type")

    @staticmethod
    def review_mode_available(entry: dict[str, Any], mode: str) -> bool:
        kind = entry["kind"]
        if mode not in REVIEW_MODES_BY_KIND[kind]:
            return False
        guarded_mode = SUPPLEMENT_REVIEW_MODE.get(kind)
        if mode != guarded_mode:
            return True
        expected = SUPPLEMENT_BY_ENTRY[kind]
        return any(
            supplement.get("kind") == expected and supplement.get("main")
            for supplement in entry.get("supplements", [])
        )

    @classmethod
    def review_mode_enabled(cls, entry: dict[str, Any], mode: str) -> bool:
        """Apply task preferences without changing the cards retained in history."""
        return cls.review_mode_available(entry, mode) and (
            mode != "proof-plan" or entry.get("proof_review_enabled", True)
        )

    def update_entry(self, entry_id: str, updates: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            if {"folder_id", "kind", "tag"}.intersection(updates):
                library = self._read()
                entry = self._entry(library, entry_id)
            else:
                library, entry = self._read_record_for_edit("entries", entry_id)
            original = copy.deepcopy(entry)
            folder_id = updates.get("folder_id") or entry["folder_id"]
            kind = updates.get("kind") or entry["kind"]
            tag = _slug(updates.get("tag") or entry["tag"], "tag")
            self._folder(library, folder_id)
            if kind not in KINDS:
                raise StoreError("invalid content type")
            if kind not in ALT_KINDS and len(entry.get("formulations", [])) > 1:
                raise StoreError(
                    "remove alternative formulations before changing to this content type"
                )
            expected_supplement = SUPPLEMENT_BY_ENTRY.get(kind)
            if any(
                item.get("kind") != expected_supplement for item in entry.get("supplements", [])
            ):
                raise StoreError(
                    "remove incompatible proofs or solutions before changing content type"
                )
            for formulation in entry.get("formulations", []):
                self._assert_formulation_subtag_available(kind, formulation.get("subtag"))
            self._assert_entry_tag_unique(library, folder_id, kind, tag, entry_id)
            if folder_id != entry["folder_id"]:
                entry["folder_id"] = folder_id
                entry["order"] = self._next_order(
                    e
                    for e in library["entries"]
                    if e["folder_id"] == folder_id and e["id"] != entry_id
                )
            entry["kind"] = kind
            entry["tag"] = tag
            for field in ("title", "header", "problem_family"):
                if field in updates and updates[field] is not None:
                    value = updates[field].strip()
                    if field == "title" and not value:
                        raise StoreError("entry title cannot be blank")
                    entry[field] = value
            fixed_modes = self.review_modes_for_entry(entry)
            if updates.get("review_modes") is not None and list(
                dict.fromkeys(updates["review_modes"])
            ) != fixed_modes:
                raise StoreError("review modes are fixed for this content type")
            entry["review_modes"] = fixed_modes
            if updates.get("review_enabled") is not None:
                entry["review_enabled"] = updates["review_enabled"]
            if updates.get("proof_review_enabled") is not None:
                entry["proof_review_enabled"] = updates["proof_review_enabled"]
            if updates.get("confusable_with") is not None:
                entry["confusable_with"] = list(dict.fromkeys(updates["confusable_with"]))
            if entry == original:
                return self._decorate_entry(library, entry, True)
            entry["updated_at"] = _now()
            if library["version"] == 2 and all(
                entry[field] == original[field] for field in ("folder_id", "kind", "tag")
            ):
                preference_fields = {"review_enabled", "proof_review_enabled"}
                review_preference_only = set(updates) <= preference_fields and all(
                    entry.get(field) == original.get(field)
                    for field in entry.keys() | original.keys()
                    if field not in preference_fields | {"updated_at"}
                )
                try:
                    self._write_v2_entry_files(
                        library, entry, {}, preserve_search=review_preference_only
                    )
                except BaseException:
                    self._invalidate_library_cache()
                    self._invalidate_search_index()
                    raise
                return self.get_entry(entry_id)
            self._write(library)
            return self._decorate_entry(library, entry, True)

    def _variant(self, entry: dict[str, Any], variant_id: str) -> dict[str, Any]:
        for group in (entry.get("formulations", []), entry.get("supplements", [])):
            for variant in group:
                if variant["id"] == variant_id:
                    return variant
        raise StoreError("formulation or supplement not found")

    @staticmethod
    def _demotion_subtag(group: list[dict[str, Any]], excluding: str) -> str:
        used = {item.get("subtag") for item in group if item["id"] != excluding}
        candidate = "standard"
        sequence = 2
        while candidate in used:
            candidate = f"standard-{sequence}"
            sequence += 1
        return candidate

    def write_variant_content(self, entry_id: str, variant_id: str, content: str) -> dict[str, Any]:
        with self._lock:
            library, entry = self._read_record_for_edit("entries", entry_id)
            variant = self._variant(entry, variant_id)
            normalized = content.rstrip() + "\n"
            if self._read_content(variant["file"]) == normalized:
                return self._decorate_entry(library, entry, True)
            return self._save_variant_edit(library, entry, variant["file"], content)

    @staticmethod
    def _record_ids(library: dict[str, Any]) -> Iterator[str]:
        yield from (folder["id"] for folder in library["folders"])
        for entry in library["entries"]:
            yield entry["id"]
            for group in ("formulations", "supplements", "assets"):
                yield from (item["id"] for item in entry[group])

    def _new_variant_id(self, library: dict[str, Any]) -> str:
        variant_id = uuid.uuid4().hex
        if variant_id in self._record_ids(library):
            raise StoreError(f"duplicate record id: {variant_id}")
        return variant_id

    def _save_variant_edit(
        self, library: dict[str, Any], entry: dict[str, Any], relative: str, content: str | None,
    ) -> dict[str, Any]:
        entry["updated_at"] = _now()
        if library["version"] == 2:
            contents = {} if content is None else {self.data_dir / relative: content.rstrip() + "\n"}
            self._write_v2_entry_files(library, entry, contents)
            if self._library_cache is None:
                return self.get_entry(entry["id"])
        else:
            path = self._safe_content_path(relative)
            signature = self._file_signature(self.library_path)
            if content is not None:
                original = path.read_bytes() if path.exists() else None
                self._write_content(relative, content)
                written = self._file_signature(path)
            try:
                self._write(library)
            except BaseException:
                if (content is not None and self._file_signature(self.library_path) == signature
                        and self._file_signature(path) == written):
                    if original is None:
                        path.unlink()
                    else:
                        _atomic_bytes(path, original)
                raise
        return self._decorate_entry(library, entry, True)

    def add_formulation(self, entry_id: str, value: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            library, entry = self._read_record_for_edit("entries", entry_id)
            if entry["kind"] not in ALT_KINDS:
                raise StoreError("this content type cannot have alternative formulations")
            label = value["label"].strip()
            if not label:
                raise StoreError("formulation label cannot be blank")
            subtag = _slug(value["subtag"], "subtag") if value.get("subtag") else None
            self._assert_formulation_subtag_available(entry["kind"], subtag)
            if value.get("main") and subtag:
                raise StoreError("a main formulation cannot have a subtag")
            if not value.get("main") and not subtag:
                raise StoreError("an alternative formulation needs a subtag")
            if any(item.get("subtag") == subtag and subtag for item in entry["formulations"]):
                raise StoreError("that formulation subtag is already used")
            variant_id = self._new_variant_id(library)
            relative = self._new_variant_relative(
                library,
                entry_id=entry_id,
                folder_id=entry["folder_id"],
                kind=entry["kind"],
                tag=entry["tag"],
                variant_id=variant_id,
            )
            variant = {
                "id": variant_id,
                "label": label,
                "subtag": None if value.get("main") else subtag,
                "file": relative,
                "main": bool(value.get("main")),
            }
            if variant["main"]:
                for existing in entry["formulations"]:
                    existing["main"] = False
                    if not existing.get("subtag"):
                        existing["subtag"] = self._demotion_subtag(
                            entry["formulations"], existing["id"]
                        )
            entry["formulations"].append(variant)
            return self._save_variant_edit(library, entry, relative, value.get("content", ""))

    def add_supplement(self, entry_id: str, value: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            library, entry = self._read_record_for_edit("entries", entry_id)
            expected = SUPPLEMENT_BY_ENTRY.get(entry["kind"])
            if value["kind"] != expected:
                raise StoreError("only theorems have proofs and only problems have solutions")
            label = value["label"].strip()
            if not label:
                raise StoreError("proof or solution label cannot be blank")
            subtag = _slug(value["subtag"], "subtag") if value.get("subtag") else None
            same_kind = [item for item in entry["supplements"] if item["kind"] == expected]
            main = bool(value.get("main")) or not same_kind
            if main and subtag:
                raise StoreError("a main proof or solution cannot have a subtag")
            if not main and not subtag:
                raise StoreError("an alternative proof or solution needs a subtag")
            if any(item.get("subtag") == subtag and subtag for item in same_kind):
                raise StoreError("that supplement subtag is already used")
            variant_id = self._new_variant_id(library)
            relative = self._new_variant_relative(
                library,
                entry_id=entry_id,
                folder_id=entry["folder_id"],
                kind=entry["kind"],
                tag=entry["tag"],
                variant_id=variant_id,
                supplement_kind=expected,
            )
            supplement = {
                "id": variant_id,
                "kind": expected,
                "label": label,
                "subtag": None if main else subtag,
                "file": relative,
                "main": main,
            }
            if main:
                for existing in same_kind:
                    existing["main"] = False
                    if not existing.get("subtag"):
                        existing["subtag"] = self._demotion_subtag(same_kind, existing["id"])
            entry["supplements"].append(supplement)
            entry["review_modes"] = self.review_modes_for_entry(entry)
            return self._save_variant_edit(library, entry, relative, value.get("content", ""))

    def update_variant(
        self, entry_id: str, variant_id: str, updates: dict[str, Any]
    ) -> dict[str, Any]:
        with self._lock:
            library, entry = self._read_record_for_edit("entries", entry_id)
            original = copy.deepcopy(entry)
            variant = self._variant(entry, variant_id)
            group_name = "formulations" if variant in entry["formulations"] else "supplements"
            group = entry[group_name]
            if updates.get("label") is not None:
                label = updates["label"].strip()
                if not label:
                    raise StoreError("variant label cannot be blank")
                variant["label"] = label
            if updates.get("subtag") and (variant.get("main") or updates.get("main") is True):
                raise StoreError("a main variant cannot have a subtag")
            if "subtag" in updates:
                subtag = _slug(updates["subtag"], "subtag") if updates["subtag"] else None
                if group_name == "formulations":
                    self._assert_formulation_subtag_available(entry["kind"], subtag)
                if any(
                    item["id"] != variant_id and item.get("subtag") == subtag and subtag
                    for item in group
                ):
                    raise StoreError("that subtag is already used")
                variant["subtag"] = subtag
            if updates.get("main") is False and variant.get("main"):
                raise StoreError(
                    "select another main variant instead of leaving the group without one"
                )
            if updates.get("main") is True:
                for item in group:
                    if item["id"] != variant_id:
                        item["main"] = False
                        if not item.get("subtag"):
                            item["subtag"] = self._demotion_subtag(group, item["id"])
                variant["main"] = True
                variant["subtag"] = None
            if not variant.get("main") and not variant.get("subtag"):
                raise StoreError("an alternative variant needs a subtag")
            content = updates.get("content")
            if content is not None and self._read_content(variant["file"]) == content.rstrip() + "\n":
                content = None
            if entry == original and content is None:
                return self._decorate_entry(library, entry, True)
            return self._save_variant_edit(library, entry, variant["file"], content)

    def delete_supplement(
        self, entry_id: str, supplement_id: str, expected_main_id: str | None = None,
    ) -> dict[str, Any]:
        """Remove a proof or solution, promoting the first remaining one in authored order."""
        with self._lock:
            library, entry = self._read_record_for_edit("entries", entry_id)
            supplements = entry["supplements"]
            target = next((item for item in supplements if item["id"] == supplement_id), None)
            if target is None:
                if any(item["id"] == supplement_id for item in entry["formulations"]):
                    raise StoreError("only proofs and solutions can be removed here")
                # A response or the subsequent review cleanup can fail after commit.
                # A retry must return the current entry without removing its new main.
                return self._decorate_entry(library, entry, True)
            path = self._safe_owned_file(target["file"], self.content_dir, {".md"})
            supplements.remove(target)
            if target["main"] and supplements:
                supplements[0].update(main=True, subtag=None)
            main_id = next((item["id"] for item in supplements if item["main"]), "")
            if expected_main_id is not None and expected_main_id != main_id:
                raise StoreError("the proofs or solutions changed; reopen the editor before removing one")
            entry["review_modes"] = self.review_modes_for_entry(entry)
            entry["updated_at"] = _now()
            if library["version"] == 2:
                self._write_v2_entry_files(library, entry, {}, remove_content=path)
                if self._library_cache is None:
                    return self.get_entry(entry_id)
            else:
                original_metadata = self.library_path.read_bytes()
                self._write(library)
                try:
                    path.unlink(missing_ok=True)
                except OSError:
                    _atomic_bytes(self.library_path, original_metadata)
                    raise
            return self._decorate_entry(library, entry, True)

    def move_item(
        self, item_type: str, item_id: str, destination_folder_id: str | None, index: int
    ) -> None:
        with self._lock:
            library = self._read()
            if item_type == "entry":
                if destination_folder_id is None:
                    raise StoreError("entries must be inside a folder")
                self._folder(library, destination_folder_id)
                item = self._entry(library, item_id)
                source_folder_id = item["folder_id"]
                self._assert_entry_tag_unique(
                    library,
                    destination_folder_id,
                    item["kind"],
                    item["tag"],
                    item_id,
                )
                source_peers = sorted(
                    (
                        entry
                        for entry in library["entries"]
                        if entry["folder_id"] == source_folder_id
                    ),
                    key=lambda entry: entry.get("order", 0),
                )
                source_index = next(
                    position
                    for position, peer in enumerate(source_peers)
                    if peer["id"] == item_id
                )
                insertion_index = max(0, index)
                if source_folder_id == destination_folder_id and source_index < insertion_index:
                    insertion_index -= 1
                item["folder_id"] = destination_folder_id
                if source_folder_id != destination_folder_id:
                    for order, peer in enumerate(
                        entry for entry in source_peers if entry["id"] != item_id
                    ):
                        peer["order"] = order
                peers = sorted(
                    (
                        entry
                        for entry in library["entries"]
                        if entry["folder_id"] == destination_folder_id and entry["id"] != item_id
                    ),
                    key=lambda entry: entry.get("order", 0),
                )
                peers.insert(min(insertion_index, len(peers)), item)
                for order, peer in enumerate(peers):
                    peer["order"] = order
                item["updated_at"] = _now()
            elif item_type == "folder":
                item = self._folder(library, item_id)
                if destination_folder_id == item_id:
                    raise StoreError("a folder cannot contain itself")
                if destination_folder_id is not None:
                    self._folder(library, destination_folder_id)
                    cursor: str | None = destination_folder_id
                    while cursor is not None:
                        if cursor == item_id:
                            raise StoreError(
                                "a folder cannot move inside one of its descendants"
                            )
                        cursor = self._folder(library, cursor).get("parent_id")
                self._assert_folder_slug_unique(
                    library, item["slug"], destination_folder_id, item_id
                )
                source_parent_id = item.get("parent_id")
                source_peers = sorted(
                    (
                        folder
                        for folder in library["folders"]
                        if folder.get("parent_id") == source_parent_id
                    ),
                    key=lambda folder: folder.get("order", 0),
                )
                source_index = next(
                    position
                    for position, peer in enumerate(source_peers)
                    if peer["id"] == item_id
                )
                insertion_index = max(0, index)
                if source_parent_id == destination_folder_id and source_index < insertion_index:
                    insertion_index -= 1
                if source_parent_id != destination_folder_id:
                    for order, peer in enumerate(
                        folder for folder in source_peers if folder["id"] != item_id
                    ):
                        peer["order"] = order
                item["parent_id"] = destination_folder_id
                peers = sorted(
                    (
                        folder
                        for folder in library["folders"]
                        if folder.get("parent_id") == destination_folder_id
                        and folder["id"] != item_id
                    ),
                    key=lambda folder: folder.get("order", 0),
                )
                peers.insert(min(insertion_index, len(peers)), item)
                for order, peer in enumerate(peers):
                    peer["order"] = order
                item["updated_at"] = _now()
            else:
                raise StoreError("item type must be folder or entry")
            if (library["version"] == 2 and item_type == "entry" and not self.recovery_backups
                    and self._move_v2_entry(library, item)):
                return
            if item_type == "folder" and self._write_v2_structure(library):
                return
            self._write(library)

    @staticmethod
    def _renumber_entries(library: dict[str, Any], folder_id: str) -> None:
        peers = sorted(
            (entry for entry in library["entries"] if entry["folder_id"] == folder_id),
            key=lambda entry: entry.get("order", 0),
        )
        for order, peer in enumerate(peers):
            peer["order"] = order

    @staticmethod
    def _renumber_folders(library: dict[str, Any], parent_id: str | None) -> None:
        peers = sorted(
            (
                folder
                for folder in library["folders"]
                if folder.get("parent_id") == parent_id
            ),
            key=lambda folder: folder.get("order", 0),
        )
        for order, peer in enumerate(peers):
            peer["order"] = order

    def reorder_entries(self, folder_id: str, entry_ids: list[str]) -> None:
        with self._lock:
            library = self._read()
            self._folder(library, folder_id)
            actual = {
                entry["id"] for entry in library["entries"] if entry["folder_id"] == folder_id
            }
            if set(entry_ids) != actual or len(entry_ids) != len(actual):
                raise StoreError("reorder must include every direct entry exactly once")
            lookup = {entry["id"]: entry for entry in library["entries"]}
            for order, entry_id in enumerate(entry_ids):
                lookup[entry_id]["order"] = order
            if not self._write_v2_structure(library):
                self._write(library)

    def get_macros(self) -> dict[str, str | list[str | int]]:
        with self._lock:
            try:
                with self.macros_path.open(encoding="utf-8") as stream:
                    value = json.load(stream)
            except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise StoreError("macros.json is unreadable or invalid") from exc
            if not isinstance(value, dict) or value.get("version") != 1:
                raise StoreError("unsupported macros version")
            macros = value.get("macros")
            if not isinstance(macros, dict):
                raise StoreError("macros.json must contain a macros object")
            self._validate_macros(macros)
            return macros

    @staticmethod
    def _validate_macros(macros: dict[str, Any]) -> None:
        for name, definition in macros.items():
            if not re.fullmatch(r"[A-Za-z]+", name):
                raise StoreError(f"invalid macro name: {name}")
            if isinstance(definition, str):
                continue
            if not isinstance(definition, list) or len(definition) not in {2, 3}:
                raise StoreError(
                    f"macro {name} must be a string or [replacement, argument-count, optional-default]"
                )
            if not isinstance(definition[0], str):
                raise StoreError(f"macro {name} replacement must be a string")
            if (
                isinstance(definition[1], bool)
                or not isinstance(definition[1], int)
                or not 0 <= definition[1] <= 9
            ):
                raise StoreError(f"macro {name} argument count must be an integer from 0 through 9")
            if len(definition) == 3 and not isinstance(definition[2], str):
                raise StoreError(f"macro {name} optional default must be a string")

    def set_macros(self, macros: dict[str, str | list[str | int]]) -> dict[str, Any]:
        self._validate_macros(macros)
        value = {"version": 1, "macros": macros, "updated_at": _now()}
        with self._lock:
            _atomic_json(self.macros_path, value)
        return value

    def check_data(self) -> dict[str, int]:
        with self._lock:
            library = self._read()
            self.get_macros()
            for entry in library["entries"]:
                for variant in (
                    *entry.get("formulations", []),
                    *entry.get("supplements", []),
                ):
                    self._read_content(variant["file"])
            markdown_files = sum(
                len(entry.get("formulations", [])) + len(entry.get("supplements", []))
                for entry in library["entries"]
            )
            return {
                "version": int(library["version"]),
                "folders": len(library["folders"]),
                "entries": len(library["entries"]),
                "markdown_files": markdown_files,
            }

    def descendants(self, library: dict[str, Any], folder_id: str) -> set[str]:
        result = {folder_id}
        children: dict[str, list[str]] = {}
        for folder in library["folders"]:
            parent_id = folder.get("parent_id")
            if parent_id is not None:
                children.setdefault(parent_id, []).append(folder["id"])
        pending = [folder_id]
        while pending:
            current = pending.pop()
            for child_id in children.get(current, []):
                if child_id not in result:
                    result.add(child_id)
                    pending.append(child_id)
        return result

    def ordered_entries(
        self,
        folder_id: str | None = None,
        recursive: bool = True,
        kinds: set[str] | None = None,
        review_only: bool = False,
    ) -> list[dict[str, Any]]:
        with self._lock:
            library = self._read()
            allowed: set[str] | None = None
            if folder_id is not None:
                self._folder(library, folder_id)
                allowed = self.descendants(library, folder_id) if recursive else {folder_id}

            folder_by_id = {folder["id"]: folder for folder in library["folders"]}
            namespaces = self._folder_namespaces(library)
            eligible: dict[str, bool] = {}

            def is_review_enabled(fid: str) -> bool:
                if fid in eligible:
                    return eligible[fid]
                folder = folder_by_id[fid]
                value = bool(folder.get("review_enabled", True)) and (
                    folder.get("parent_id") is None or is_review_enabled(folder["parent_id"])
                )
                eligible[fid] = value
                return value

            ordered: list[dict[str, Any]] = []
            children: dict[str | None, list[dict[str, Any]]] = {}
            entries_by_folder: dict[str, list[dict[str, Any]]] = {}
            for folder in library["folders"]:
                children.setdefault(folder.get("parent_id"), []).append(folder)
            for values in children.values():
                values.sort(key=lambda folder: folder.get("order", 0))
            for entry in library["entries"]:
                entries_by_folder.setdefault(entry["folder_id"], []).append(entry)
            for values in entries_by_folder.values():
                values.sort(key=lambda entry: entry.get("order", 0))

            pending = list(reversed(children.get(None, [])))
            while pending:
                folder = pending.pop()
                if (allowed is None or folder["id"] in allowed) and (
                    not review_only or is_review_enabled(folder["id"])
                ):
                    for entry in entries_by_folder.get(folder["id"], []):
                        if review_only and not entry.get("review_enabled", True):
                            continue
                        if kinds is None or entry["kind"] in kinds:
                            ordered.append(
                                self._decorate_entry(library, entry, True, namespaces)
                            )
                pending.extend(reversed(children.get(folder["id"], [])))
            return ordered

    def _asset_file_targets(
        self,
        entry: dict[str, Any],
        asset: dict[str, Any],
        version: int,
    ) -> dict[str, Path]:
        targets: dict[str, Path] = {}
        for field in ("path", "source"):
            relative = asset.get(field)
            if relative is None:
                continue
            pattern = MEDIA_PATH_RE if field == "path" else None
            if field == "source" and asset.get("kind") == "excalidraw":
                pattern = EXCALIDRAW_PATH_RE
            elif field == "source" and asset.get("kind") == "commutative":
                pattern = COMMUTATIVE_PATH_RE
            if (
                not isinstance(relative, str)
                or pattern is None
                or pattern.fullmatch(relative) is None
            ):
                raise StoreError(f"asset {field} is not a safe Study asset path")
            if version == 1:
                targets[field] = self.data_dir / relative
                continue
            entry_root = self._v2_entry_paths.get(entry["id"])
            if entry_root is None:
                raise StoreError("entry asset owner is missing")
            targets[field] = (
                entry_root / V2_ASSETS_DIRECTORY / Path(relative).name
            )
        return targets

    def register_asset(
        self,
        entry_id: str,
        asset: dict[str, Any],
        file_contents: dict[str, bytes] | None = None,
    ) -> dict[str, Any]:
        """Atomically register an asset and, when supplied, write its owned files."""
        with self._lock:
            library = self._read()
            entry = self._entry(library, entry_id)
            stored_asset = copy.deepcopy(asset)
            version = int(library["version"])
            targets = self._asset_file_targets(entry, stored_asset, version)
            contents = dict(file_contents or {})
            if set(contents) - set(targets):
                raise StoreError("asset file contents do not match its metadata")
            if any(not isinstance(value, bytes) for value in contents.values()):
                raise StoreError("asset file contents must be bytes")
            asset_fields = {
                "image": {"path"}, "excalidraw": {"path", "source"}, "commutative": {"source"}
            }.get(stored_asset.get("kind"))
            if (
                version == 2 and not self.recovery_backups
                and asset_fields == set(targets) == set(contents)
            ):
                self._register_v2_asset(library, entry, stored_asset, targets, contents)
                return copy.deepcopy(stored_asset)

            created: list[Path] = []
            try:
                with self._v2_write_transaction():
                    for field, value in contents.items():
                        target = targets[field]
                        if target.is_symlink():
                            raise StoreError(f"asset destination is unsafe: {target.name}")
                        if target.exists():
                            if not target.is_file():
                                raise StoreError(
                                    f"asset destination is unsafe: {target.name}"
                                )
                            try:
                                existing = target.read_bytes()
                            except OSError as exc:
                                raise StoreError(
                                    f"cannot inspect existing asset: {target.name}"
                                ) from exc
                            if existing != value:
                                raise StoreError(
                                    f"asset filename collides with different content: {target.name}"
                                )
                            continue
                        _atomic_bytes(target, value)
                        created.append(target)
                    entry.setdefault("assets", []).append(stored_asset)
                    entry["updated_at"] = _now()
                    self._write(library)
            except BaseException:
                if version == 1:
                    for path in created:
                        path.unlink(missing_ok=True)
                raise
            return copy.deepcopy(stored_asset)

    def _register_v2_asset(
        self,
        library: dict[str, Any],
        entry: dict[str, Any],
        asset: dict[str, Any],
        targets: dict[str, Path],
        contents: dict[str, bytes],
    ) -> None:
        if any(
            item["id"] == asset.get("id")
            for owner in library["entries"] if owner is not entry
            for item in owner["assets"]
        ):
            raise StoreError(f"duplicate asset id: {asset['id']}")
        entry_path = self._v2_entry_paths[entry["id"]]
        assets_dir = entry_path / V2_ASSETS_DIRECTORY
        metadata_path = entry_path / V2_ENTRY_METADATA
        prior_signatures = self._library_signatures
        created_dir_identity = None
        created: dict[Path, tuple[int, int, int, int, int] | None] = {}
        try:
            with self._v2_write_transaction():
                if (
                    assets_dir.resolve() != assets_dir
                    or self._file_signature(assets_dir) != prior_signatures.get(assets_dir)
                ):
                    raise StoreError("asset directory is unsafe")
                if contents and assets_dir not in prior_signatures:
                    assets_dir.mkdir()
                    directory_signature = self._file_signature(assets_dir)
                    if directory_signature is None:
                        raise StoreError("asset directory disappeared while saving")
                    created_dir_identity = directory_signature[:2]
                for field, body in contents.items():
                    target = targets[field]
                    signature = self._file_signature(target)
                    if target.is_symlink() or signature != prior_signatures.get(target):
                        raise StoreError(f"asset destination changed or is unsafe: {target.name}")
                    if signature is not None:
                        if not target.is_file() or target.read_bytes() != body:
                            raise StoreError(f"asset filename collides with different content: {target.name}")
                        continue
                    self._v2_data_relative(target)
                    _atomic_bytes(target, body)
                    created[target] = self._file_signature(target)
                entry["assets"].append(asset)
                entry["updated_at"] = _now()
                validate_library(
                    {"version": 2, "folders": library["folders"], "entries": [entry]},
                    self.data_dir, self.library_dir, self.media_dir, self.diagram_dir,
                )
                if any(
                    signature is None or self._file_signature(path) != signature
                    for path, signature in created.items()
                ):
                    raise StoreError("asset file changed while saving")
                if assets_dir.resolve() != assets_dir or any(path.is_symlink() for path in created):
                    raise StoreError("asset destination became unsafe while saving")
                metadata = self._v2_entry_metadata(entry, self._v2_entry_ranks[entry["id"]], entry_path)
                self._write_json_if_signature_matches(
                    metadata_path, metadata, prior_signatures[metadata_path],
                    conflict="entry metadata changed before saving its asset",
                )
        except (StoreError, LibraryValidationError, OSError) as exc:
            # A concurrent direct edit may already have registered one of
            # these paths. Remove only our own files if the sidecar still
            # matches the pre-upload snapshot.
            if (
                assets_dir.resolve() == assets_dir
                and self._file_signature(metadata_path) == prior_signatures[metadata_path]
            ):
                for path, signature in created.items():
                    if signature is not None and self._file_signature(path) == signature:
                        path.unlink(missing_ok=True)
                directory_signature = self._file_signature(assets_dir)
                if (directory_signature is not None
                        and directory_signature[:2] == created_dir_identity
                        and not any(assets_dir.iterdir())):
                    assets_dir.rmdir()
            raise StoreError(str(exc)) from exc
        self._invalidate_search_index()
        text = json.dumps(metadata, ensure_ascii=False, indent=2) + "\n"
        self._refresh_v2_file_cache(
            library, {metadata_path: text}, prior_signatures,
            added_files=created,
            added_dirs={assets_dir: created_dir_identity} if created_dir_identity else None,
        )

    def _resolve_asset_file(
        self,
        *,
        field: str,
        filename: str,
        kinds: set[str],
        global_root: Path,
        suffixes: set[str],
    ) -> Path | None:
        route_prefix = "media" if field == "path" else "diagrams"
        relative = f"{route_prefix}/{filename}"
        pattern = MEDIA_PATH_RE if field == "path" else None
        if field == "source" and kinds == {"excalidraw"}:
            pattern = EXCALIDRAW_PATH_RE
        elif field == "source" and kinds == {"commutative"}:
            pattern = COMMUTATIVE_PATH_RE
        if pattern is None or pattern.fullmatch(relative) is None:
            return None
        with self._lock:
            library = self._read_view()
            if library["version"] == 1:
                try:
                    return self._safe_owned_file(relative, global_root, suffixes)
                except StoreError:
                    return None
            for entry in library["entries"]:
                for asset in entry.get("assets", []):
                    if asset.get("kind") not in kinds or asset.get(field) != relative:
                        continue
                    return self._safe_entry_asset_file(
                        entry, relative, field, global_root, suffixes
                    )
            return None

    def resolve_media_file(self, filename: str) -> Path | None:
        return self._resolve_asset_file(
            field="path",
            filename=filename,
            kinds={"image", "excalidraw"},
            global_root=self.media_dir,
            suffixes={".png", ".jpg", ".jpeg", ".webp"},
        )

    def resolve_excalidraw_file(self, filename: str) -> Path | None:
        return self._resolve_asset_file(
            field="source",
            filename=filename,
            kinds={"excalidraw"},
            global_root=self.diagram_dir,
            suffixes={".excalidraw"},
        )

    def resolve_commutative_file(self, filename: str) -> Path | None:
        return self._resolve_asset_file(
            field="source",
            filename=filename,
            kinds={"commutative"},
            global_root=self.diagram_dir,
            suffixes={".json"},
        )

    @staticmethod
    def _file_signature(path: Path) -> tuple[int, int, int, int, int] | None:
        try:
            status = os.stat(str(path))
        except FileNotFoundError:
            return None
        except OSError as exc:
            raise StoreError(f"cannot inspect indexed file: {path.name}") from exc
        return (
            status.st_dev,
            status.st_ino,
            status.st_size,
            status.st_mtime_ns,
            status.st_ctime_ns,
        )

    def _v2_tree_signatures(
        self,
    ) -> dict[Path, tuple[int, int, int, int, int] | None]:
        signatures = {self.library_dir: self._file_signature(self.library_dir)}
        if self.library_dir.is_symlink() or not self.library_dir.is_dir():
            return signatures
        pending = [self.library_dir]
        while pending:
            path = pending.pop()
            # A directory may have been replaced since its parent was scanned.
            # Never follow a replacement symlink into a different tree.
            if path.is_symlink():
                continue
            try:
                with os.scandir(path) as children:
                    for child in children:
                        child_path = path / child.name
                        try:
                            status = child.stat()
                        except FileNotFoundError:
                            signatures[child_path] = None
                            continue
                        signatures[child_path] = (
                            status.st_dev,
                            status.st_ino,
                            status.st_size,
                            status.st_mtime_ns,
                            status.st_ctime_ns,
                        )
                        if child.is_dir(follow_symlinks=False):
                            pending.append(child_path)
            except OSError as exc:
                raise StoreError("cannot inspect the version 2 library tree") from exc
        return signatures

    def _invalidate_search_index(self) -> None:
        self._search_index = None
        self._search_signatures = {}
        self._next_search_staleness_check = 0.0

    def _search_snapshot_matches_disk(self) -> bool:
        if self._search_index is None or not self._search_signatures:
            return False
        try:
            return all(
                self._file_signature(path) == signature
                for path, signature in self._search_signatures.items()
            )
        except StoreError:
            return False

    def _refresh_search_signatures(self, changed_paths: set[Path]) -> None:
        """Keep an index after an atomic write to metadata it does not consume."""
        if any(
            path not in self._search_signatures or path not in self._library_signatures
            for path in changed_paths
        ):
            self._invalidate_search_index()
            return
        for path in changed_paths:
            self._search_signatures[path] = self._library_signatures[path]
        self._next_search_staleness_check = time.monotonic() + SEARCH_STALENESS_SECONDS

    def invalidate_search_index(self) -> None:
        """Invalidate indexes after an out-of-band operation such as Git pull."""
        with self._lock:
            self._invalidate_search_index()

    def _search_files_are_current(self, now: float) -> bool:
        if self._search_index is None:
            return False
        library_signature = self._search_signatures.get(self.library_path)
        if self._file_signature(self.library_path) != library_signature:
            return False
        if now < self._next_search_staleness_check:
            return True
        self._next_search_staleness_check = now + SEARCH_STALENESS_SECONDS
        return all(
            self._file_signature(path) == signature
            for path, signature in self._search_signatures.items()
            if path != self.library_path
        )

    def _read_indexed_content(
        self, relative: str
    ) -> tuple[str, Path, tuple[int, int, int, int, int] | None]:
        path = self._safe_content_path(relative)
        for attempt in range(2):
            before = self._file_signature(path)
            try:
                content = self._read_content(relative)
            except (OSError, UnicodeDecodeError) as exc:
                raise StoreError(f"indexed Markdown is unreadable: {relative}") from exc
            self._search_content_read_count += 1
            after = self._file_signature(path)
            if before == after:
                return content, path, after
            if attempt == 1:
                raise StoreError(f"indexed Markdown changed repeatedly while loading: {relative}")
        raise AssertionError("unreachable")

    def _build_search_index(self) -> LibrarySearchIndex:
        # A Git/manual replacement can race a read. Retry once rather than
        # attaching fresh signatures to an older metadata/content snapshot.
        for attempt in range(2):
            library_before = self._file_signature(self.library_path)
            library = self._read_view()
            # V2's validated metadata already carries the complete signature
            # set. Its directories detect added/removed paths, so check these
            # same signatures after reading instead of rebuilding the tree.
            v2_signatures = self._library_signatures if library["version"] == 2 else {}
            relative_paths = sorted(
                {
                    variant["file"]
                    for entry in library["entries"]
                    for variant in (
                        *entry.get("formulations", []),
                        *entry.get("supplements", []),
                    )
                }
            )
            content_by_path: dict[str, str] = {}
            indexed_paths: dict[Path, tuple[int, int, int, int, int] | None] = {}
            next_content_cache: dict[
                str, tuple[str, Path, tuple[int, int, int, int, int]]
            ] = {}
            for relative in relative_paths:
                cached = self._search_content_cache.get(relative)
                if (
                    library["version"] == 2
                    and cached is not None
                    and cached[1] == self.data_dir / relative
                    and v2_signatures.get(cached[1]) == cached[2]
                ):
                    # Reuse only previously validated bytes at the same path.
                    # The signature checks bracketing this read still cover
                    # replacement files, directory changes, and concurrent edits.
                    content, path, signature = cached
                else:
                    content, path, signature = self._read_indexed_content(relative)
                content_by_path[relative] = content
                indexed_paths[path] = signature
                if library["version"] == 2 and signature is not None:
                    next_content_cache[relative] = (content, path, signature)
            library_after = self._file_signature(self.library_path)
            if library_before == library_after and all(
                self._file_signature(path) == signature
                for path, signature in v2_signatures.items()
            ):
                break
            if attempt == 1:
                raise StoreError("library changed repeatedly while the search index was loading")

        try:
            namespaces = self._folder_namespaces(library)
            index = LibrarySearchIndex(
                library, namespaces, content_by_path, previous=self._last_search_index
            )
        except (KeyError, SearchIndexError) as exc:
            raise StoreError(str(exc)) from exc
        self._search_index = index
        self._search_signatures = {
            self.library_path: library_after,
            **v2_signatures,
            **indexed_paths,
        }
        # Publish only a completed, coherent build; replacing the dictionary
        # also drops every path that is no longer part of the current library.
        self._search_content_cache = next_content_cache
        # Retain one completed index solely for immutable posting reuse. Queries
        # use `_search_index` only after its normal disk-coherence checks.
        self._last_search_index = index
        self._next_search_staleness_check = time.monotonic() + SEARCH_STALENESS_SECONDS
        self._search_build_count += 1
        return index

    def _ensure_search_index(self) -> LibrarySearchIndex:
        now = time.monotonic()
        if not self._search_files_are_current(now):
            self._invalidate_search_index()
        return self._search_index or self._build_search_index()

    def reload_search_index(self) -> None:
        """Synchronously reload indexes after Git changes application data."""
        with self._lock:
            self._invalidate_search_index()
            self._build_search_index()

    def search_index_stats(self) -> dict[str, int]:
        """Small test/diagnostic surface; it contains no content."""
        with self._lock:
            index = self._ensure_search_index()
            return {
                "builds": self._search_build_count,
                "content_reads": self._search_content_read_count,
                "entries": len(index.entry_documents),
                "targets": len(index.targets),
                "indexed_files": len(self._search_signatures) - 1,
                "staleness_bound_ms": round(SEARCH_STALENESS_SECONDS * 1000),
            }

    def search(
        self, query: str, limit: int = 40, folder_id: str | None = None
    ) -> list[dict[str, Any]]:
        if limit <= 0:
            return []
        with self._lock:
            index = self._ensure_search_index()
            try:
                return index.search_entries(query, min(limit, 200), folder_id)
            except SearchIndexError as exc:
                raise StoreError(str(exc)) from exc

    def resolve_reference(self, folder_id: str, reference: str) -> dict[str, Any]:
        with self._lock:
            index = self._ensure_search_index()
            try:
                return index.resolve(folder_id, reference)
            except SearchIndexError as exc:
                raise StoreError(str(exc)) from exc

    def resolve_references(
        self, folder_id: str, references: list[str], *, preview: bool = True
    ) -> dict[str, Any]:
        if not 1 <= len(references) <= 100 or sum(map(len, references)) > 65536:
            raise StoreError("a reference batch requires 1 to 100 tags and at most 65536 characters")
        with self._lock:
            index = self._ensure_search_index()
            try:
                return {
                    "revision": index.revision,
                    "results": [
                        {
                            "tag": reference,
                            "result": index.resolve(folder_id, reference, preview=preview),
                        }
                        for reference in references
                    ],
                }
            except SearchIndexError as exc:
                raise StoreError(str(exc)) from exc

    def linked_items(self, entry_id: str, offset: int = 0, limit: int = 40) -> dict[str, Any]:
        with self._lock:
            index = self._ensure_search_index()
            try:
                return index.linked_items(entry_id, offset, limit)
            except SearchIndexError as exc:
                raise StoreError(str(exc)) from exc

    def reference_candidates(
        self, folder_id: str, query: str = "", limit: int = 40
    ) -> list[dict[str, Any]]:
        if limit <= 0:
            return []
        with self._lock:
            index = self._ensure_search_index()
            try:
                return index.search_visible_references(folder_id, query, min(limit, 200))
            except SearchIndexError as exc:
                raise StoreError(str(exc)) from exc

# Study

Study is a local-first web application for writing, organizing, reading, and reviewing
mathematics. Its Python backend stores the library as Markdown and JSON under `data/`; the
responsive web interface supplies local MathJax, editing, review, and review-calendar statistics.
The complete interface includes Vim editing, Excalidraw, advanced image handling, resolved `@tag`
links and previews, and PDF controls.

Study has one library and no user accounts. Local mode is loopback-only and skips the password.
Server mode is password-protected and stores revocable sessions.

## Performance priorities

Study prioritizes fast interaction and low bandwidth. The reader opens with one authenticated
request for navigation and the selected entry. Other entry bodies, repository status, reference
previews, and drawing tools load on demand. MathJax starts when a view needs math. Large static
scripts and styles support browser caching, conditional requests, and prebuilt Brotli transfers.
Content-changing actions batch reader refreshes, and move responses omit unused library copies.
See the [solution editing benchmarks](docs/performance/2026-12-04.md) and the
[November 2026 performance measurements](docs/performance/2026-11-13.md).

The interactive app does not copy the whole library for rollback before a multi-file write.
Individual metadata and Markdown files are still written atomically, but interrupted multi-file
operations are not guaranteed to roll back. Ordinary entry moves rename the existing directory,
preserve its content and stable IDs, and update only its position metadata. Whole-library reparsing
is skipped when the moved entry validates and disk signatures confirm that other files are unchanged.
Direct `LibraryStore` callers retain the optional conservative backup default; the web app explicitly
uses `recovery_backups=False`. Existing deletion guards and review semantics remain in effect.

Routine entry/folder creation, entry reordering, and folder renaming/moving write affected sidecars.
An ordinary upload validates the owning entry and its new asset files before committing the sidecar.
Folder moves rename the directory as a unit, retaining descendant Markdown and assets. Validated
metadata is reused only when the resulting tree matches the planned changes; outside edits trigger
a full reload. Moves that change the special deep-folder storage layout retain the general writer.

## What Study supports

- Nested folders with computed namespaces such as `math:algebra`.
- Axioms (`ax`), definitions (`df`), remarks (`rk`), theorems (`th`), and problems (`pb`).
- Alternative formulations for axioms, definitions, and theorems, with one main formulation.
- Proofs (`pf`) for theorems and solutions (`sl`) for problems, including tagged alternatives.
  To remove one, open **Edit**, select its tab, and choose **Remove proof** or **Remove solution**.
  Removing the main promotes the first remaining alternative. Removing the last also clears that
  review task's schedule, pending attempts, and history.
- GitHub-flavored Markdown in the web reader, local MathJax, global LaTeX macros, and custom
  Markdown headers with a full-width, vertically resizable input. PDF export currently uses portable
  CommonMark.
- A CodeMirror editor with Vim keybindings and a preview that updates after 500 ms without typing.
  Escape stays inside Vim; `:w` saves without closing, `:wq` saves and closes after success, and `:q`
  closes the editor explicitly.
- Image upload or clipboard paste, selectable width, and optional HSL-lightness inversion in dark
  mode. Hue and saturation are preserved; this is not an RGB color inversion.
- Embedded Excalidraw scenes with sharp strokes and plain text by default, a shared template library,
  ExcaliMath function graphs and STEM shapes, editable equations using the reader's MathJax macros,
  and a locally hosted Quiver canvas with editable TikZ-CD code.
- Exact-position insertion controls for entries and folders, drag-and-drop ordering, and a tree
  picker for moving a folder under another folder. Canonical namespaces are recomputed after a move.
- Confirmed deletion for entries and folders. Deleting a non-empty folder requires typing its name
  and removes the complete subtree; Study refuses a deletion that would strand a surviving asset
  reference.
- Scoped `@tag` references that expand from the current folder through progressively broader
  subtrees, then fall back across the full library. `@[replacement text]tag` customizes the inline
  wording while previews retain the entry title. References include fully rendered hover/focus/tap
  previews and a `Cmd/Ctrl+Shift+K` insertion picker.
- A hideable, resizable library panel and an uncluttered single reading panel. Select a folder and
  click **Focus** to make it the root of the tree. Click child folders to browse their contents
  while keeping the same root. Click
  **Focus** again to make the selected child the root, or **All folders** to restore the full tree.
  The tab remembers its focus after a reload. Search and reading links still reach the whole library.
- Canonical entry URLs that survive reloads and browser Back/Forward navigation. On startup, Study
  expands the path to the current entry and any focused root.
- Fast full-library search over titles, tags, headers, formulations, proofs, and solutions.
- PDF export for the whole library or a folder, recursively or not, filtered by entry type, in the
  same authored order as the library.
- A phone layout intended for reading and think-only review. Editing controls are deliberately
  hidden on narrow screens.
- A review calendar with one next-due event per previously reviewed card, the scheduling decision
  that produced it, validated history statistics, and Bayesian self-grade diagnostics.
- Local Git controls that commit only authored `data/`, plus fast-forward-only pull when the entire
  worktree is clean. Fetched Study data is validated in a detached checkout before the current
  branch advances, and the browser reloads the library before editing is re-enabled.

## Install

Study requires only Python 3.10 or newer at runtime. From the repository root:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

That installs the complete interface: reading, authoring, CodeMirror/Vim, Excalidraw, references,
review, the calendar, statistics, and local math typesetting. Its already-built browser assets and
pinned MathJax runtime are shipped with Study, so users do not need Node.js, npm, or a frontend
build.

PDF export is optional because its browser runtime is comparatively large:

```sh
python -m pip install -e '.[pdf]'
python -m playwright install chromium
```

Frontend maintainers need Node.js 22.13 or newer and npm only when changing the TypeScript source.
`npm run build` refreshes the complete checked-in snapshot under `study_app/web/`. Study serves that
single snapshot; there is no reduced or alternate interface. For development and tests, install
`.[dev]` instead of the runtime package.

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1` instead.

## Run locally

```sh
python study.py
```

With no arguments, Study binds to `127.0.0.1`, waits for the health check, and opens
`http://127.0.0.1:8765` in the default browser. A password is not requested in this mode, and the
server is not reachable from another device.

The installed command is equivalent when run anywhere inside the Study checkout:

```sh
study
```

## Run for phone access

First create a password hash:

```sh
python study.py --set-password
```

Study accepts any non-empty password and writes only an Argon2 hash to the ignored, owner-readable
`config.local.toml`. Add the exact LAN host or HTTPS hostname used by the browser to
`allowed_hosts`, then start server mode:

```sh
python study.py --server
```

Server mode binds to `server_host` and does not open a browser. It uses an HTTP-only, SameSite
session cookie by default, same-origin checks, CSRF tokens for mutations, exact host allowlisting,
and login throttling. These controls do **not** encrypt traffic. For access beyond a trusted local
network, put Study behind HTTPS or a trusted VPN and set `secure_cookie = true`. Do not expose the
default HTTP listener directly to the public Internet.

Configuration is read from `config.toml`, then overlaid by `config.local.toml`. A separate file can
be selected with `--config PATH`; for example, `server.toml` is overlaid by `server.local.toml`.
Important fields are:

```toml
[study]
port = 8765
server_host = "0.0.0.0"
allowed_hosts = ["127.0.0.1", "localhost", "[::1]", "192.0.2.10"]
session_days = 30
secure_cookie = false
max_upload_mb = 12
max_image_megapixels = 32
```

The data location is intentionally not configurable: authored material and runtime state always
live in `data/` beside `study.py`.

Keep `password_hash` in `config.local.toml`, not the tracked configuration. Study is a single-owner
application; password protection is not multi-user authorization.

## Content model and tags

Folder slugs form the namespace from the root down. Every entry has a type and tag:

```text
math:algebra:df:group
```

An alternative formulation adds its subtag:

```text
math:algebra:df:group:category
```

The main formulation uses the entry tag without a subtag. Proofs and solutions append their own
kind and, for a non-main alternative, a subtag:

```text
math:algebra:th:lagrange:pf
math:algebra:th:lagrange:pf:action
math:algebra:pb:z12-subgroups:sl
math:algebra:pb:z12-subgroups:sl:generators
```

Each canonical tag also has a browser path with colons replaced by slashes. For example,
`math:algebra:th:lagrange:pf` is available at `/library/math/algebra/th/lagrange/pf`. Main and
alternative formulations, proofs, and solutions can be linked directly. Loading one of these URLs
opens only its folder ancestry in the source tree; unrelated branches stay collapsed. Because the
path is canonical and human-readable, changing an entry tag or moving or renaming its folder also
changes its URL.

Slugs, tags, and subtags start with a lowercase letter and then use lowercase letters, digits, or
hyphens. Moving or renaming a folder changes computed canonical tags for its descendants; references
written inside Markdown are not rewritten automatically. Folder nesting is capped at 64 levels,
which keeps every valid canonical reference within the bounded API and prevents pathological trees.

### Scoped references and search

The interface renders resolved references, previews, and the insertion picker. In ordinary
Markdown prose, `@group` resolves in the entry's own folder first, then its descendant
subtree. Study next checks the direct parent and the sibling subtrees exposed at that level, and
repeats outward through real ancestors. If the originating top-level tree has no match, one final
stage checks every other top-level tree. The first nonempty stage wins, so a local or higher-level
target always shadows global matches. Alternative formulations and supplements use the same
concise syntax, such as `@group:category`, `@lagrange:pf`, or `@lagrange:pf:action`.

Use `@[replacement text]tag` when the surrounding sentence needs different wording. For example,
`@[this definition]group` resolves `@group` but displays “this definition.” Replacement text must
be nonempty, single-line plain text without square brackets. It changes only the inline wording;
the preview heading remains the resolved entry title.

If the first nonempty stage contains more than one matching target, Study marks the reference
ambiguous and does not guess or continue outward. The insertion picker uses a fully qualified tag
such as `@math:algebra:df:group` in that case. A resolved plain reference displays the entry title
while leaving the authored `@tag` unchanged; missing and ambiguous references, including labeled
ones, remain visible as their exact source text. References are recognized only in Markdown
text—not in code, links, email addresses, or mathematics. Resolved hover previews use the same
Markdown, MathJax, image, Excalidraw, and commutative-diagram renderer as the reader.

Global search and the insertion picker use an immutable in-memory index. Study precomputes folder
ancestry, preorder subtree intervals, direct/canonical reference buckets, and trigram posting lists;
it reads each Markdown file once per index build, verifies exact substrings after candidate
filtering, and uses deterministic ranking. App
writes invalidate the cache immediately, Pull rebuilds it synchronously, and direct file edits are
detected within 250 ms. The complete contract is in [`docs/SEARCH.md`](docs/SEARCH.md).

## Markdown and media

Use `$x$` for inline mathematics and `$$x$$` for display mathematics. `\(...\)` and `\[...\]` are
also accepted. Macro names and definitions are global and stored in `data/macros.json`.

Images inserted through the editor are normalized to PNG, stored by content hash inside the owning
entry's `assets/` directory, and served through a stable URL. The generated Markdown carries display
settings in its URL fragment:

```markdown
![Cayley graph](/media/0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef.png#width=70&invert=lightness)
```

Use the editor for images and diagrams whenever possible so the source file, preview, asset
metadata, width, and entry association remain consistent. Excalidraw source remains editable beside
the entry it belongs to; its Markdown includes a preview and an `excalidraw` source comment.
Existing commutative diagrams keep their JSON source with the entry and remain supported via tokens
such as:

```text
[[commutative:0123456789abcdef0123456789abcdef|width=76]]
```

New commutative diagrams are stored directly as editable TikZ-CD source:

````markdown
```tikzcd
\begin{tikzcd}
A \arrow[r, "f"] \arrow[d, "g"'] & B \arrow[d, "h"] \\
C \arrow[r, "k"'] & D
\end{tikzcd}
```
````

The **TikZ-CD** button opens a local Quiver canvas beside a code pane. Double-click to place
objects and drag between objects to create arrows. Code edits use **Apply code to canvas**;
**Render preview** checks the actual TikZ output. Place the Markdown cursor inside an existing
`tikzcd` or `tikz-cd` fence and press **TikZ-CD** to replace that block. Inserting validates the
code before changing the draft. TikZ-CD in display math is also rendered; ordinary LaTeX code
examples stay literal. Diagram object labels inherit the surrounding text size in the reader,
preview, and PDF export; arrow labels retain TikZ-CD's usual smaller size. PDF export uses the
same local TikZ compiler and shared macro definitions.

Quiver imports a supported subset of TikZ-CD. Import diagnostics preserve the original code and
keep that canvas read-only; the code pane and renderer remain usable. The local compiler uses the
classic Quiver 1.4.2 styles. A canvas feature that cannot be faithfully exported is reported rather
than silently dropped. TikZ compilation runs in a worker, is loaded only for diagrams, and has a
20-second timeout. No system TeX installation or external rendering service is required.

MathJax's current TeX extensions and their extra font data are shipped locally. Compatible modern
extensions are enabled for reading, preview, and PDF export. `physics`, `colorv2`, `fontsizev3`, and
`noerrors` can be requested explicitly with `\require{...}` because they redefine commands or error
presentation. The configuration-changing `setoptions` extension and unfiltered-HTML `texhtml`
extension remain disabled. TikZ-CD is a separate TeX package, rendered by TikZJax rather than MathJax.
Study's shared macros render labels on the canvas and are supplied to TikZ as LaTeX definitions;
MathJax-only commands still need a LaTeX equivalent in TikZ source.

Raw HTML is not a portable content format in Study and is disabled by the PDF renderer. The web
reader supports GitHub-flavored additions such as tables; the PDF path currently renders CommonMark,
so do not put essential meaning in a web-only extension without checking the export.

## Review, exactly as implemented

Each available review task of an entry is a separate card: axioms, definitions, and remarks have
Statement; theorems have Statement and, when a main proof exists, an optional Proof of theorem task
that is enabled by default; problems have Solve once a main solution exists. Review loads new or due
cards in authored order in batches of at most 200. After a batch is exhausted, it fetches the next
due batch and only reports completion after a fresh request returns no cards. The flow for each card is:

1. Read the kind-specific prompt: definitions say “Define,” axioms and theorems say “State,” theorem
   proofs say “Prove,” and problems say “Solve.” Proof and problem tasks also display the main
   theorem or problem statement.
2. Make an attempt. Larger screens provide an optional Markdown answer and preview; leaving it empty
   records a think-only attempt. Phone review is always think-only. Study does not currently provide
   hints.
3. Rate confidence as Unsure, Somewhat, or Confident before revealing the stored answer.
4. Reveal only the matching answer and its alternatives: formulations, proofs, or solutions.
5. Compare hypotheses, conclusions, dependencies, strategy, and justification—not wording alone.
6. Self-grade with Again, Hard, Good, or Easy. Keys `1` through `4` select those grades.

This is self-assessment, not automatic proof checking. A familiar-looking answer is not evidence
that the attempted statement, proof, or solution was correct.

Due cards follow authored order: root folders, each folder's direct entries, then its child folders,
recursively. Entries and sibling folders use their stored `order`; theorem statement precedes proof.
Cards that are not due are skipped without disturbing the relative
order of eligible cards. Disabling a folder excludes that folder and all descendants, even if a
descendant's own checkbox is enabled. Each item also has an **Include this item in review**
checkbox in the reader (including on phones), and a checkbox in the desktop library tree.
Unchecking an item excludes all its review tasks while preserving its schedules and history.
An enabled item is still paused while any containing folder is disabled; the reader shows why.
Existing items without an explicit preference remain enabled. New items can be created with
`review_enabled: false` through the API without changing their folder or neighboring items.

Theorems also have an **Include proof in review** checkbox. Unchecking it keeps statement review
enabled under the item's usual settings and leaves the stored proof available to read. The
`proof_review_enabled` preference defaults to true, including for older items without that field;
it does not change the content-derived `review_modes`. Opting out preserves the proof card's
schedule, history, and pending attempts. An already-revealed attempt can still be graded, but no new
proof attempt can be revealed while opted out. Re-enabling proof review uses the stored due time,
subject to the item and its containing folders being enabled and a main proof being available.

An Again grade sets the next due time to ten minutes and also inserts a retry after up to three
currently available intervening cards. Hard, Good, and Easy update a per-card stability estimate and
schedule an integer-day interval. After enough genuinely delayed observations, a bounded Bayesian
self-grade delay model adjusts those intervals toward a 90% probability that this learner will
self-grade the next attempt Good or Easy, as estimated by the model. It learns pooled behavior and separate
statement, proof, and problem behavior, slightly discounts evidence per qualified observation, and
falls back exactly to the prior intervals while evidence is sparse, concentrated in fewer than eight
cards, or pressed against a model boundary. The model predicts self-grades, not correctness or
mastery. Its formulas, gates, assumptions, and constants are transparent in
[`docs/LEARNING_SCIENCE.md`](docs/LEARNING_SCIENCE.md); they remain engineering choices rather than a
scientifically validated optimum.

The Calendar view reports the next scheduled due time for every active, previously reviewed card in
the selected month; a toggle also reveals disabled or unavailable scheduled cards, including proofs
excluded from review. Those proofs' past attempts remain in history and model calibration. Selecting
an event shows the stability and difficulty heuristics, repetitions, lapses, scheduling source,
posterior interval-scale median and 90% model-conditional credible interval, boundary checks,
distinct-card evidence, and predicted Good-or-Easy self-grade probability now and at the due time.
Predictions are omitted for sub-six-hour or beyond-cap delays rather than extrapolated. The report
also includes Brier score, log loss, reliability bins, and every validated attempt in the selected
period, including multiple attempts on the same day. Future recurrences are not projected because
the next self-grade changes the schedule. These predictions and scores are not probabilities or
measurements of remembering correctly, accuracy, or mastery; Study does not collect an objective
correctness label from which to estimate those quantities.

The scientific distinction matters: spacing has robust direct evidence in mathematics, with a
recent meta-analysis finding a small-to-medium benefit. General retrieval-practice evidence is
substantial, but the same mathematics meta-analysis found too little math-specific evidence to
establish a consistent retrieval-over-restudy advantage. Study therefore uses retrieval as a
useful practice mechanism, not as a claim that flashcards alone produce mathematical mastery. See
the [learning-science rationale](docs/LEARNING_SCIENCE.md) and
[source-provenance ledger](docs/research/report-source.md).

## Data and Git

All library data is rooted at `data/` relative to `study.py`:

```text
data/
  library.json                 tiny v2 format marker
  library/                     v2 folder/entry sidecars, Markdown, and entry-owned assets
    _library.json              v2 root sentinel, including for an empty library
  macros.json                  global MathJax macros
  review.json                  current schedules and pending attempts
  review-log.jsonl             graded attempts and calibration observations for current items
  media/                       legacy v1 image and drawing previews
  diagrams/                    legacy v1 editable diagram sources
  excalidraw/                  shared Excalidraw library
  exports/                     generated PDFs
  runtime/                     ephemeral export work and the session database
```

The `data/` directory is intentionally not ignored. Authored content, diagrams, macros, and review
history can be committed. Deleting an entry also removes its schedules, pending attempts, and
graded-attempt records; disabled but existing entries retain their history. The sole persistent
exception is the session SQLite database and its journal files, because they contain live
authentication tokens. `config.local.toml`, dependencies, and intermediate frontend build output
are ignored. The complete release frontend and its local runtime assets are tracked under
`study_app/web/`.

The editor saves only changed fields and variants. In v2, adding or editing a formulation,
proof, or solution writes only the affected Markdown and entry metadata. Promoting a variant
updates that entry's metadata. These edits share the small recovery journal used for title
and header changes under `data/runtime/`. After an interruption, Study can restore the
entry and retain displaced bytes there for inspection. Saving unchanged values preserves the
entry's timestamp.

Bayesian posterior grids are derived from `review-log.jsonl` and cached only in memory. They are not
duplicated in `review.json`, which keeps ordinary grade diffs small and avoids versioning a large
rebuildable array.

The in-app Commit action commits only `data/` while preserving unrelated staged work. To make that
scope enforceable, this narrowly scoped action does not run repository hooks; use normal Git when a
hook-controlled commit is required. Pull refuses a dirty worktree, rejects upstream session or
transient runtime files, and uses fast-forward-only mode; it never creates a merge commit or
discards work.
Study validates folder, entry, variant, review-mode, asset, and Markdown-file invariants when loading
the library so a broken manual edit or pull fails visibly instead of silently becoming empty content.

New data roots use the sharded format, which keeps each folder's metadata in `_folder.json` and each
entry's metadata and Markdown together under its slug-derived path. This makes ordinary entry edits
local in Git. `python study.py --check-data` validates the library. See the
[storage format guide](docs/STORAGE.md).

## Development checks

Run the checks relevant to a change:

```sh
python -m ruff check study.py study_app tests
python -m pytest

cd frontend
npm run lint
npm run build
```

For changes to Markdown rendering, MathJax, diagrams, or PDF export, also launch Study, inspect both
themes and the phone layout, and render a representative PDF. See [`AGENTS.md`](AGENTS.md) for the
repository and mathematical-content verification rules.

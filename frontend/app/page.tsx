'use client';

import { lazy, memo, Suspense, useCallback, useEffect, useMemo, useRef, useState, useSyncExternalStore, type CSSProperties } from 'react';
import {
  BookOpen, Braces, CalendarDays, ChevronDown, ChevronRight, Download, FilePlus2, FolderInput,
  ChevronLeft, FolderPen, FolderPlus, FolderTree, GitBranch, Library, LoaderCircle, LogIn, LogOut, Menu,
  Moon, PanelLeftClose, PanelLeftOpen, Search, Plus, Sigma, Sun, Trash2, X,
} from 'lucide-react';

import { DeleteItemDialog, type DeleteTarget } from '@/components/DeleteItemDialog';
import { DeferredDetails } from '@/components/DeferredDetails';
import { ExportDialog } from '@/components/ExportDialog';
import { GitSyncDialog } from '@/components/GitSyncDialog';
import { MacrosDialog } from '@/components/MacrosDialog';
import { LinkedItems } from '@/components/LinkedItems';
import { MathMarkdown } from '@/components/MathMarkdown';
import { MoveFolderDialog } from '@/components/MoveFolderDialog';
import { Button } from '@/components/ui/button';
import { Checkbox } from '@/components/ui/checkbox';
import { Input } from '@/components/ui/input';
import {
  Popover,
  PopoverContent,
  PopoverDescription,
  PopoverHeader,
  PopoverTitle,
  PopoverTrigger,
} from '@/components/ui/popover';
import { useIsMobile } from '@/hooks/use-mobile';
import { api, batchLibraryWrites, setCsrfToken } from '@/lib/api';
import { folderPathIds, libraryPathForEntry, resolveLibraryPath, tagFromLibraryPath } from '@/lib/library-path';
import { acceptLibraryDrag, LIBRARY_DRAG_TYPE } from '@/lib/library-drag';
import { applySavedEntry, findFolderNode, hydrateReaderLibrary, entryReviewStatus, proofReviewAvailable, updateBootstrapEntryReview, updateBootstrapFolder } from '@/lib/library-tree';
import { configureMathJax } from '@/lib/mathjax';
import { readingVariantSelection } from '@/lib/reference-navigation';
import type { Bootstrap, ReaderLibraryPayload, EntryDetail, EntryKind, EntrySummary, Folder, FolderNode, ReviewStats, StartupPayload } from '@/lib/types';

const EditorDialog = lazy(async () => {
  // Shared drawing chunks can initialize font faces while the editor loads.
  window.EXCALIDRAW_ASSET_PATH = '/vendor/excalidraw/';
  const loaded = await import('@/components/EditorDialog');
  return { default: loaded.EditorDialog };
});
const ReviewView = lazy(async () => {
  const loaded = await import('@/components/ReviewView');
  return { default: loaded.ReviewView };
});
const ReviewCalendar = lazy(async () => {
  const loaded = await import('@/components/ReviewCalendar');
  return { default: loaded.ReviewCalendar };
});

const KIND_LABEL: Record<EntryKind, string> = { ax: 'Axiom', df: 'Definition', rk: 'Remark', th: 'Theorem', pb: 'Problem' };
const ENTRY_KINDS = Object.entries(KIND_LABEL) as [EntryKind, string][];
const FOCUSED_FOLDER_KEY = 'study-focused-folder';
interface DragPayload { type: 'folder' | 'entry'; id: string }
interface SearchResult { id: string; title: string; kind: EntryKind; canonical_tag: string; folder_id?: string }
interface DeleteResponse { deletion: { next_entry_id?: string | null; next_folder_id?: string | null } }

function subscribeTheme(onChange: () => void) {
  const observer = new MutationObserver(onChange);
  observer.observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
  return () => observer.disconnect();
}

function getThemeSnapshot() {
  return document.documentElement.classList.contains('dark');
}

function parseDrag(event: React.DragEvent): DragPayload | null {
  try { return JSON.parse(event.dataTransfer.getData(LIBRARY_DRAG_TYPE)) as DragPayload; }
  catch { return null; }
}

function beginDrag(event: React.DragEvent, payload: DragPayload, label: string) {
  event.stopPropagation();
  event.dataTransfer.effectAllowed = 'move';
  event.dataTransfer.setData(LIBRARY_DRAG_TYPE, JSON.stringify(payload));
  const preview = document.createElement('div');
  preview.className = 'tree-drag-preview';
  preview.textContent = label;
  document.body.appendChild(preview);
  event.dataTransfer.setDragImage(preview, 12, 12);
  window.setTimeout(() => preview.remove(), 0);
}

function folderSubtreeIds(folderId: string, folders: Folder[]) {
  const result = new Set<string>([folderId]);
  let changed = true;
  while (changed) {
    changed = false;
    for (const folder of folders) {
      if (folder.parent_id && result.has(folder.parent_id) && !result.has(folder.id)) {
        result.add(folder.id);
        changed = true;
      }
    }
  }
  return result;
}

function folderEntryCount(node: FolderNode): number {
  return node.entries.length
    + node.children.reduce((total, child) => total + folderEntryCount(child), 0);
}

function authoredEntries(nodes: FolderNode[]): EntrySummary[] {
  return nodes.flatMap((node) => [
    ...node.entries,
    ...authoredEntries(node.children),
  ]);
}

const InsertionPoint = memo(function InsertionPoint({ parentFolderId, folderName, entryIndex, folderIndex, empty, onInsertEntry, onInsertFolder, onMove }: {
  parentFolderId: string | null;
  folderName: string;
  entryIndex?: number;
  folderIndex?: number;
  empty?: boolean;
  onInsertEntry: (folderId: string, index: number, kind: EntryKind) => void;
  onInsertFolder: (parentId: string | null, index: number) => void;
  onMove: (payload: DragPayload, destination: string | null, index: number) => void;
}) {
  const [open, setOpen] = useState(false);
  const allowsEntries = parentFolderId !== null && entryIndex !== undefined;
  const allowsFolders = folderIndex !== undefined;
  const position = entryIndex ?? folderIndex ?? 0;
  return <div
    className={`entry-insert-slot ${allowsEntries ? 'entry-slot' : ''} ${allowsFolders ? 'folder-slot' : ''} ${empty ? 'empty' : ''}`}
    onDragEnter={acceptLibraryDrag}
    onDragOver={acceptLibraryDrag}
    onDragLeave={(event) => event.currentTarget.classList.remove('drop-target')}
    onDrop={(event) => {
      event.preventDefault();
      event.stopPropagation();
      event.currentTarget.classList.remove('drop-target');
      const payload = parseDrag(event);
      if (payload?.type === 'entry' && allowsEntries) onMove(payload, parentFolderId, entryIndex);
      if (payload?.type === 'folder' && allowsFolders) onMove(payload, parentFolderId, folderIndex);
    }}
  >
    <Popover open={open} onOpenChange={setOpen}>
      <PopoverTrigger
        className="entry-insert-trigger"
        aria-label={`${empty ? 'Add the first item' : 'Insert here'} in ${folderName} at position ${position + 1}`}
        title="Insert here"
      >
        <Plus aria-hidden="true" />
      </PopoverTrigger>
      <PopoverContent align="start" side="right" className="entry-insert-menu">
        <PopoverHeader>
          <PopoverTitle>{empty ? 'Add first item' : 'Insert here'}</PopoverTitle>
          <PopoverDescription>Choose what to add at this exact position.</PopoverDescription>
        </PopoverHeader>
        <div className="entry-kind-options">
          {allowsEntries && ENTRY_KINDS.map(([kind, label]) => <button key={kind} type="button" onClick={() => { setOpen(false); onInsertEntry(parentFolderId, entryIndex, kind); }}>
            <span className={`type-chip type-${kind}`}>{kind}</span><span>{label}</span>
          </button>)}
          {allowsFolders && <button type="button" onClick={() => { setOpen(false); onInsertFolder(parentFolderId, folderIndex); }}>
            <span className="folder-option-icon"><FolderPlus /></span><span>Folder</span>
          </button>}
        </div>
      </PopoverContent>
    </Popover>
  </div>;
});

const EntryTreeRow = memo(function EntryTreeRow({ entry, index, active, readOnly, reviewPending, onSelect, onReview, onMove }: {
  entry: EntrySummary; index: number; active: boolean; readOnly: boolean; reviewPending: boolean;
  onSelect: (id: string, folderId: string) => void;
  onReview: (id: string, enabled: boolean) => void;
  onMove: (payload: DragPayload, destination: string | null, index: number) => void;
}) {
  return <div className="entry-review-row">
    {!readOnly && <Checkbox checked={entry.review_enabled !== false} disabled={reviewPending} aria-label={`Include ${entry.title} in review`} onCheckedChange={(checked) => onReview(entry.id, Boolean(checked))} />}
    <button className={`entry-row ${active ? 'active' : ''}`} draggable={!readOnly}
      onDragStart={readOnly ? undefined : (event) => beginDrag(event, { type: 'entry', id: entry.id }, entry.title)}
      onDragEnter={readOnly ? undefined : acceptLibraryDrag}
      onDragOver={readOnly ? undefined : acceptLibraryDrag}
      onDragLeave={(event) => event.currentTarget.classList.remove('drop-target')}
      onDrop={readOnly ? undefined : (event) => {
        event.preventDefault();
        event.stopPropagation();
        event.currentTarget.classList.remove('drop-target');
        const payload = parseDrag(event);
        if (payload?.type === 'entry') onMove(payload, entry.folder_id, index);
      }}
      onClick={() => onSelect(entry.id, entry.folder_id)}><span className={`type-chip type-${entry.kind}`}>{entry.kind}</span><span>{entry.title}</span></button>
  </div>;
});

function TreeNode({ node, selectedEntry, selectedFolder, expanded, pendingReviewPreferences, readOnly, onToggle, onSelectEntry, onSelectFolder, onReviewToggle, onEntryReviewToggle, onMove, onInsertEntry, onInsertFolder }: {
  node: FolderNode; selectedEntry: string | null; selectedFolder: string | null; expanded: Set<string>;
  pendingReviewPreferences: Set<string>;
  readOnly: boolean;
  onToggle: (id: string) => void; onSelectEntry: (id: string, folderId: string) => void;
  onSelectFolder: (id: string) => void; onReviewToggle: (id: string, enabled: boolean) => void;
  onEntryReviewToggle: (id: string, enabled: boolean) => void;
  onMove: (payload: DragPayload, destination: string | null, index: number) => void;
  onInsertEntry: (folderId: string, index: number, kind: EntryKind) => void;
  onInsertFolder: (parentId: string | null, index: number) => void;
}) {
  const open = expanded.has(node.id);
  const count = useMemo(() => folderEntryCount(node), [node]);
  return <div className="tree-node">
    <div className={`tree-row folder-row ${selectedFolder === node.id ? 'selected-folder' : ''}`} draggable={!readOnly}
      onDragStart={readOnly ? undefined : (event) => beginDrag(event, { type: 'folder', id: node.id }, node.name)}
      onDragEnter={readOnly ? undefined : acceptLibraryDrag}
      onDragOver={readOnly ? undefined : acceptLibraryDrag}
      onDragLeave={(event) => event.currentTarget.classList.remove('drop-target')}
      onDrop={readOnly ? undefined : (event) => { event.preventDefault(); event.stopPropagation(); event.currentTarget.classList.remove('drop-target'); const payload = parseDrag(event); if (payload && payload.id !== node.id) onMove(payload, node.id, payload.type === 'entry' ? node.entries.length : node.children.length); }}>
      <button className="tree-chevron" aria-label={open ? 'Collapse folder' : 'Expand folder'} onClick={() => onToggle(node.id)}>{open ? <ChevronDown /> : <ChevronRight />}</button>
      <Checkbox checked={node.review_enabled} disabled={readOnly || pendingReviewPreferences.size > 0} aria-label={`Include ${node.name} in review`} onCheckedChange={(checked) => !readOnly && onReviewToggle(node.id, Boolean(checked))} />
      <button className="folder-name" onClick={() => { onSelectFolder(node.id); if (!open) onToggle(node.id); }}>{node.name}</button>
      <span className="count">{count}</span>
    </div>
    {open && <div className="tree-children"><div className="entry-list">
      {!readOnly && <InsertionPoint parentFolderId={node.id} folderName={node.name} entryIndex={0} folderIndex={!node.entries.length ? 0 : undefined} empty={!node.entries.length && !node.children.length} onInsertEntry={onInsertEntry} onInsertFolder={onInsertFolder} onMove={onMove} />}
      {node.entries.map((entry, index) => <div className="entry-row-group" key={entry.id}>
        <EntryTreeRow entry={entry} index={index} active={selectedEntry === entry.id} readOnly={readOnly}
          reviewPending={pendingReviewPreferences.size > 0} onSelect={onSelectEntry} onReview={onEntryReviewToggle} onMove={onMove} />
        {!readOnly && <InsertionPoint parentFolderId={node.id} folderName={node.name} entryIndex={index + 1} folderIndex={index === node.entries.length - 1 ? 0 : undefined} onInsertEntry={onInsertEntry} onInsertFolder={onInsertFolder} onMove={onMove} />}
      </div>)}</div>
      {node.children.map((child, index) => <div className="folder-row-group" key={child.id}><TreeNode node={child} selectedEntry={selectedEntry} selectedFolder={selectedFolder} expanded={expanded} pendingReviewPreferences={pendingReviewPreferences} readOnly={readOnly} onToggle={onToggle} onSelectEntry={onSelectEntry} onSelectFolder={onSelectFolder} onReviewToggle={onReviewToggle} onEntryReviewToggle={onEntryReviewToggle} onMove={onMove} onInsertEntry={onInsertEntry} onInsertFolder={onInsertFolder} />
        {!readOnly && <InsertionPoint parentFolderId={node.id} folderName={node.name} folderIndex={index + 1} onInsertEntry={onInsertEntry} onInsertFolder={onInsertFolder} onMove={onMove} />}
      </div>)}
    </div>}
  </div>;
}

const LibraryTree = memo(function LibraryTree({ tree, focusedFolder, ...props }: Omit<React.ComponentProps<typeof TreeNode>, 'node'> & { tree: FolderNode[]; focusedFolder: FolderNode | null }) {
  if (focusedFolder) return <nav id="study-library-tree" aria-label="Content library" className="tree"><TreeNode {...props} node={focusedFolder} /></nav>;
  return <nav id="study-library-tree" aria-label="Content library" className="tree">
    {!props.readOnly && <InsertionPoint parentFolderId={null} folderName="the library" folderIndex={0} empty={!tree.length} onInsertEntry={props.onInsertEntry} onInsertFolder={props.onInsertFolder} onMove={props.onMove} />}
    {tree.map((node, index) => <div className="folder-row-group" key={node.id}><TreeNode {...props} node={node} />
      {!props.readOnly && <InsertionPoint parentFolderId={null} folderName="the library" folderIndex={index + 1} onInsertEntry={props.onInsertEntry} onInsertFolder={props.onInsertFolder} onMove={props.onMove} />}
    </div>)}
  </nav>;
});

function LibraryResizeHandle({ value, onChange }: { value: number; onChange: (value: number) => void }) {
  const clamp = (next: number) => Math.min(520, Math.max(220, next));
  const startResize = (event: React.PointerEvent<HTMLButtonElement>) => {
    event.preventDefault();
    const origin = event.clientX;
    const initial = value;
    document.body.classList.add('panel-resizing');
    const move = (pointerEvent: PointerEvent) => onChange(clamp(initial + pointerEvent.clientX - origin));
    const finish = () => {
      document.body.classList.remove('panel-resizing');
      window.removeEventListener('pointermove', move);
      window.removeEventListener('pointerup', finish);
      window.removeEventListener('pointercancel', finish);
    };
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', finish);
    window.addEventListener('pointercancel', finish);
  };
  return <button type="button" className="library-resizer" aria-label={`Resize library panel; current width ${value} pixels`} title="Drag or use arrow keys to resize the library panel"
    onPointerDown={startResize}
    onKeyDown={(event) => {
      if (event.key === 'ArrowLeft') { event.preventDefault(); onChange(clamp(value - 20)); }
      if (event.key === 'ArrowRight') { event.preventDefault(); onChange(clamp(value + 20)); }
      if (event.key === 'Home') { event.preventDefault(); onChange(220); }
      if (event.key === 'End') { event.preventDefault(); onChange(520); }
    }} />;
}

function LoginScreen({ onLogin }: { onLogin: () => Promise<void> }) {
  const [password, setPassword] = useState(''); const [error, setError] = useState(''); const [busy, setBusy] = useState(false);
  const submit = async (event: React.SubmitEvent<HTMLFormElement>) => { event.preventDefault(); setBusy(true); setError(''); try { await api('/api/login', { method: 'POST', body: JSON.stringify({ password }) }); await onLogin(); } catch (reason) { setError((reason as Error).message); } finally { setBusy(false); } };
  return <main className="login-screen"><form className="login-card" onSubmit={submit}><span className="brand-mark large"><Sigma /></span><h1>Study</h1><p>Your mathematical library is password protected.</p><label className="field-label" htmlFor="study-password">Password<Input id="study-password" type="password" value={password} onChange={(event) => setPassword(event.target.value)} /></label>{error && <div className="form-error">{error}</div>}<Button type="submit" disabled={busy || !password}><LogIn /> {busy ? 'Opening…' : 'Open library'}</Button></form></main>;
}

function ReadingPane({ entry, isMobile, folders, onReviewToggle, onProofReviewToggle, canEdit, editing, inactive, previousEntry, nextEntry, selectedVariantId, onSelectVariant, onEdit, onDelete, onOpenEntry, onNavigate }: { entry: EntryDetail | null; isMobile: boolean; folders: Folder[]; onReviewToggle: (id: string, enabled: boolean) => void; onProofReviewToggle: (id: string, enabled: boolean) => void; canEdit: boolean; editing: boolean; inactive: boolean; previousEntry: EntrySummary | null; nextEntry: EntrySummary | null; selectedVariantId: string | null; onSelectVariant: (variantId: string) => void; onEdit: () => void; onDelete: () => void; onOpenEntry: (entryId: string, variantId?: string) => void; onNavigate: (entry: EntrySummary) => void }) {
  const paneRef = useRef<HTMLElement>(null);
  if (!entry) return <article className="reading-pane empty-library" inert={inactive || undefined} tabIndex={-1}><div><span className="brand-mark large"><Library /></span><h1>Your study library</h1><p>Select an entry, or create one in a folder. Content is stored as ordinary Markdown under <code>data/</code>.</p></div></article>;
  const target = readingVariantSelection(entry, selectedVariantId);
  const hasProofReview = proofReviewAvailable(entry);
  const folder = folders.find((item) => item.id === entry.folder_id); const active = entry.formulations.find((item) => item.id === target.formulationId) || entry.formulations[0];
  const navigate = (neighbor: EntrySummary | null) => {
    if (!neighbor) return;
    if (!isMobile) {
      paneRef.current?.scrollTo({ top: 0 });
      paneRef.current?.focus({ preventScroll: true });
    }
    onNavigate(neighbor);
  };
  const sequenceNav = <nav className="reading-sequence-nav" aria-label="Adjacent entries in authored order">
    <Button variant="outline" disabled={!previousEntry} title={previousEntry?.title} onClick={() => navigate(previousEntry)}>
      <ChevronLeft /><span className={isMobile ? undefined : 'sr-only'}><small>Previous</small> <strong>{previousEntry?.title || 'Start of library'}</strong></span>
    </Button>
    <Button variant="outline" disabled={!nextEntry} title={nextEntry?.title} onClick={() => navigate(nextEntry)}>
      <span className={isMobile ? undefined : 'sr-only'}><small>Next</small> <strong>{nextEntry?.title || 'End of library'}</strong></span><ChevronRight />
    </Button>
  </nav>;
  return <article ref={paneRef} className="reading-pane" inert={inactive || undefined} tabIndex={-1}>
    {!isMobile && sequenceNav}
    <div className="breadcrumbs">{folder?.namespace.split(':').join(' / ')} <span>/</span> {KIND_LABEL[entry.kind]}</div>
    <div className="document-heading"><div><span className="canonical-tag">{active?.canonical_tag || entry.canonical_tag}</span><h1>{entry.title}</h1></div><div className="document-actions desktop-write"><Button variant="outline" disabled={!canEdit} onClick={onEdit}>Edit</Button><Button variant="destructive" disabled={!canEdit} onClick={onDelete}><Trash2 /> Delete</Button></div></div>
    <div className="entry-review-control">
      <label htmlFor="entry-review-enabled"><Checkbox id="entry-review-enabled" checked={entry.review_enabled !== false} disabled={!canEdit} onCheckedChange={(checked) => onReviewToggle(entry.id, Boolean(checked))} /> Include this item in review</label>
      <output>{entryReviewStatus(entry, folders)}</output>
    </div>
    {entry.kind === 'th' && <div className="entry-review-control">
      <label htmlFor="entry-proof-review-enabled"><Checkbox id="entry-proof-review-enabled" checked={entry.proof_review_enabled !== false} disabled={!canEdit || !hasProofReview} aria-describedby={!hasProofReview ? 'entry-proof-review-help' : undefined} onCheckedChange={(checked) => onProofReviewToggle(entry.id, Boolean(checked))} /> Include proof in review</label>
      {!hasProofReview && <output id="entry-proof-review-help">Add a main proof to review it</output>}
    </div>}
    {entry.header && <MathMarkdown content={entry.header} className="content-header" folderId={entry.folder_id} onOpenEntry={onOpenEntry} />}
    {entry.formulations.length > 1 && <div className="variant-tabs">{entry.formulations.map((item) => <button key={item.id} className={active?.id === item.id ? 'selected' : ''} onClick={() => onSelectVariant(item.id)}>{item.label}{item.main ? ' · main' : ''}</button>)}</div>}
    <MathMarkdown content={active?.content || ''} folderId={entry.folder_id} onOpenEntry={onOpenEntry} />
    {!!entry.supplements.length && <section className="supplement-list"><h2>{entry.kind === 'th' ? 'Proofs' : 'Solutions'}</h2>{entry.supplements.map((item) => {
      const selected = target.supplementId === item.id;
      const initiallyOpen = selected || (target.supplementId === null && item.main);
      return <DeferredDetails key={`${item.id}:${selected}:${initiallyOpen}`} initiallyOpen={initiallyOpen}
        summary={<><span>{item.label}</span><code>{item.canonical_tag}</code></>}>
        <MathMarkdown content={item.content || ''} folderId={entry.folder_id} onOpenEntry={onOpenEntry} />
      </DeferredDetails>;
    })}</section>}
    <LinkedItems entryId={entry.id} editing={editing} onOpenEntry={onOpenEntry} />
    {isMobile && sequenceNav}
  </article>;
}

export default function Home() {
  const isMobile = useIsMobile();
  const [session, setSession] = useState({ loading: true, authenticated: false, authRequired: false });
  const [focusedFolderId, setFocusedFolderId] = useState<string | null>(null);
  const [data, setData] = useState<Bootstrap | null>(null); const [selectedEntryId, setSelectedEntryId] = useState<string | null>(null); const [selectedFolderId, setSelectedFolderId] = useState<string | null>(null); const [selectedVariantId, setSelectedVariantId] = useState<string | null>(null); const [entry, setEntry] = useState<EntryDetail | null>(null);
  const [expanded, setExpanded] = useState<Set<string>>(new Set()); const dark = useSyncExternalStore(subscribeTheme, getThemeSnapshot, () => false); const [mode, setMode] = useState<'library' | 'review' | 'calendar'>('library'); const [editorOpen, setEditorOpen] = useState(false); const [createEntry, setCreateEntry] = useState(false); const [createKind, setCreateKind] = useState<EntryKind>('df'); const [createIndex, setCreateIndex] = useState<number | null>(null);
  const [pendingReviewPreferences, setPendingReviewPreferences] = useState<Set<string>>(new Set());
  const reviewPreferencePending = pendingReviewPreferences.size > 0;
  const [gitOpen, setGitOpen] = useState(false); const [exportOpen, setExportOpen] = useState(false); const [macrosOpen, setMacrosOpen] = useState(false); const [moveFolderOpen, setMoveFolderOpen] = useState(false); const [deleteTarget, setDeleteTarget] = useState<DeleteTarget | null>(null); const [mobileLibrary, setMobileLibrary] = useState(false); const [libraryOpen, setLibraryOpen] = useState(true); const [libraryWidth, setLibraryWidth] = useState(270); const [query, setQuery] = useState(''); const [searchResults, setSearchResults] = useState<SearchResult[]>([]); const [searching, setSearching] = useState(false); const [notice, setNotice] = useState(''); const [error, setError] = useState(''); const searchRef = useRef<HTMLInputElement>(null);
  const [librarySynchronized, setLibrarySynchronized] = useState(true); const [pullReloadError, setPullReloadError] = useState(''); const [locationError, setLocationError] = useState('');
  const dataRef = useRef<Bootstrap | null>(null);
  const selectedEntryRef = useRef<string | null>(null);
  const pendingReviewPreferencesRef = useRef<Set<string>>(new Set());
  const reviewStatsRequest = useRef(0);
  const movePendingRef = useRef(false);
  const locationInitialized = useRef(false);
  const prefetchedEntryId = useRef<string | null>(null);
  const editorOpenRef = useRef(false);
  const pendingPopstate = useRef(false);
  const mobileLibraryTriggerRef = useRef<HTMLButtonElement>(null);
  const mobileLibraryCloseRef = useRef<HTMLButtonElement>(null);
  const focusButtonRef = useRef<HTMLButtonElement>(null);
  const allFoldersRef = useRef<HTMLButtonElement>(null);
  const tree = data?.tree;
  const focusedFolder = useMemo(() => tree && focusedFolderId ? findFolderNode(tree, focusedFolderId) : null, [tree, focusedFolderId]);
  const hasLibrary = data !== null;
  const validFocusId = focusedFolder?.id ?? null;
  useEffect(() => {
    if (!hasLibrary) return;
    try {
      if (validFocusId) window.sessionStorage.setItem(FOCUSED_FOLDER_KEY, validFocusId);
      else window.sessionStorage.removeItem(FOCUSED_FOLDER_KEY);
    } catch { /* Focus still works when browser storage is unavailable. */ }
  }, [hasLibrary, validFocusId]);

  const writeEntryPath = useCallback((target: EntrySummary, variantId: string | null, mode: 'push' | 'replace') => {
    if (pendingPopstate.current) return;
    const path = libraryPathForEntry(target, variantId);
    if (window.location.pathname === path) return;
    if (mode === 'push') window.history.pushState(null, '', path);
    else window.history.replaceState(null, '', path);
  }, []);

  const selectFromPath = useCallback((snapshot: Bootstrap, pathname: string, focusId: string | null, initialEntry?: EntryDetail | null) => {
    const resolution = resolveLibraryPath(pathname, snapshot.entries);
    const target = resolution.kind === 'root' ? snapshot.entries[0] : resolution.kind === 'entry' ? resolution.entry : null;
    const pathIds = target ? folderPathIds(target.folder_id, snapshot.folders) : new Set<string>();
    if (focusId) pathIds.add(focusId);
    setExpanded(pathIds);
    if (resolution.kind === 'missing') {
      setEntry(null);
      setSelectedEntryId(null);
      setSelectedFolderId(null);
      setSelectedVariantId(null);
      setLocationError('No Study entry matches this URL.');
      return;
    }

    if (!target) {
      setEntry(null);
      setSelectedEntryId(null);
      setSelectedFolderId(snapshot.folders[0]?.id || null);
      setSelectedVariantId(null);
      setLocationError('');
      return;
    }

    const variantId = resolution.kind === 'entry' ? resolution.variantId : null;
    const path = resolution.kind === 'entry'
      ? resolution.canonicalPath
      : libraryPathForEntry(target);
    if (initialEntry?.id === target.id) {
      prefetchedEntryId.current = target.id;
      setEntry(initialEntry);
    } else {
      setEntry((current) => current?.id === target.id ? current : null);
    }
    setSelectedEntryId(target.id);
    setSelectedFolderId(target.folder_id);
    setSelectedVariantId(variantId);
    setLocationError('');
    if (window.location.pathname !== path) window.history.replaceState(null, '', path);
  }, []);

  const chooseEntry = useCallback((id: string, folderId: string, variantId: string | null = null) => {
    setEntry((current) => current?.id === id ? current : null);
    setSelectedEntryId(id);
    setSelectedFolderId(folderId);
    setSelectedVariantId(variantId);
    setExpanded((current) => {
      const next = new Set(current);
      folderPathIds(folderId, dataRef.current?.folders || []).forEach((folder) => next.add(folder));
      return next;
    });
    setLocationError('');
    setMobileLibrary(false);
    if (isMobile) window.requestAnimationFrame(() => document.querySelector<HTMLElement>('.reading-pane')?.focus());
    const target = dataRef.current?.entries.find((item) => item.id === id);
    if (target) writeEntryPath(target, variantId, 'push');
  }, [isMobile, writeEntryPath]);

  const applyLibrary = useCallback((next: Bootstrap) => {
    dataRef.current = next;
    configureMathJax(next.macros);
    setFocusedFolderId((id) => id && next.folders.some((folder) => folder.id === id) ? id : null);
    setData(next);
  }, []);

  const refreshReviewStats = useCallback(async () => {
    const previous = dataRef.current?.review;
    if (!previous) return;
    const request = ++reviewStatsRequest.current;
    try {
      const review = await api<ReviewStats>('/api/review/stats');
      const current = dataRef.current;
      if (request !== reviewStatsRequest.current || current?.review !== previous
        || pendingReviewPreferencesRef.current.size) return;
      const next = { ...current, review };
      dataRef.current = next;
      setData(next);
    } catch (reason) {
      if (request === reviewStatsRequest.current && dataRef.current?.review === previous) {
        setError((reason as Error).message);
      }
    }
  }, []);

  const load = useCallback(async () => {
    try {
      const next = hydrateReaderLibrary(await api<ReaderLibraryPayload>('/api/bootstrap?reader=true'));
      applyLibrary(next);
      setExpanded((current) => {
        const valid = new Set(next.folders.map((folder) => folder.id));
        return new Set([...current].filter((id) => valid.has(id)));
      });
      setSelectedEntryId((current) => current && next.entries.some((item) => item.id === current) ? current : next.entries[0]?.id || null);
      setSelectedFolderId((current) => current && next.folders.some((item) => item.id === current) ? current : next.entries[0]?.folder_id || next.folders[0]?.id || null);
      return next;
    } catch (reason) {
      setError((reason as Error).message);
      return undefined;
    }
  }, [applyLibrary]);

  const start = useCallback(async (signal?: AbortSignal) => {
    const tag = tagFromLibraryPath(window.location.pathname);
    const url = tag === null ? '/api/startup' : `/api/startup?tag=${encodeURIComponent(tag)}`;
    const result = await api<StartupPayload>(url, { signal });
    if (signal?.aborted) return;
    if (result.library) {
      const next = hydrateReaderLibrary(result.library);
      let focusId: string | null = null;
      try { focusId = window.sessionStorage.getItem(FOCUSED_FOLDER_KEY); } catch { /* Storage is optional. */ }
      setFocusedFolderId(focusId);
      applyLibrary(next);
      locationInitialized.current = true;
      selectFromPath(next, window.location.pathname, focusId, result.entry);
    }
    setCsrfToken(result.session.csrf);
    setSession({ loading: false, authenticated: result.session.authenticated, authRequired: result.session.auth_required });
  }, [applyLibrary, selectFromPath]);

  useEffect(() => {
    const controller = new AbortController();
    Promise.resolve().then(() => start(controller.signal)).catch((reason: Error) => {
      if (controller.signal.aborted) return;
      setSession({ loading: false, authenticated: false, authRequired: true });
      setError(reason.message);
    });
    return () => controller.abort();
  }, [start]);
  useEffect(() => { dataRef.current = data; }, [data]);
  useEffect(() => { selectedEntryRef.current = selectedEntryId; }, [selectedEntryId]);
  useEffect(() => {
    const handlePopstate = () => {
      const snapshot = dataRef.current;
      if (!snapshot || !locationInitialized.current) return;
      if (editorOpenRef.current) {
        pendingPopstate.current = true;
        return;
      }
      selectFromPath(snapshot, window.location.pathname, validFocusId);
    };
    window.addEventListener('popstate', handlePopstate);
    return () => window.removeEventListener('popstate', handlePopstate);
  }, [selectFromPath, validFocusId]);
  useEffect(() => {
    editorOpenRef.current = editorOpen;
    if (editorOpen || !pendingPopstate.current || !dataRef.current) return;
    pendingPopstate.current = false;
    selectFromPath(dataRef.current, window.location.pathname, validFocusId);
  }, [editorOpen, selectFromPath, validFocusId]);
  useEffect(() => {
    if (!locationInitialized.current || !data || !selectedEntryId) return;
    const target = data.entries.find((item) => item.id === selectedEntryId);
    if (target) writeEntryPath(target, selectedVariantId, 'replace');
  }, [data, selectedEntryId, selectedVariantId, writeEntryPath]);
  useEffect(() => {
    if (!selectedEntryId || !session.authenticated || !librarySynchronized) return;
    const entryWasLoaded = prefetchedEntryId.current === selectedEntryId;
    prefetchedEntryId.current = null;
    if (entryWasLoaded) return;
    const controller = new AbortController();
    api<EntryDetail>(`/api/entries/${selectedEntryId}`, { signal: controller.signal })
      .then(setEntry)
      .catch((reason: Error) => { if (reason.name !== 'AbortError') setError(reason.message); });
    return () => controller.abort();
  }, [librarySynchronized, selectedEntryId, session.authenticated]);
  useEffect(() => { const stored = localStorage.getItem('study-theme'); const value = stored ? stored === 'dark' : window.matchMedia('(prefers-color-scheme: dark)').matches; document.documentElement.classList.toggle('dark', value); }, []);
  useEffect(() => {
    if (!isMobile || !mobileLibrary) return;
    const previousOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    mobileLibraryCloseRef.current?.focus();
    window.requestAnimationFrame(() => {
      const tree = document.querySelector<HTMLElement>('#study-library-sidebar .tree');
      const active = tree?.querySelector<HTMLElement>('.entry-row.active');
      if (!tree || !active) return;
      const treeBounds = tree.getBoundingClientRect();
      const activeBounds = active.getBoundingClientRect();
      tree.scrollTop += activeBounds.top - treeBounds.top - (treeBounds.height - activeBounds.height) / 2;
    });
    const handleDrawerKeyDown = (event: KeyboardEvent) => {
      if (event.key === 'Escape') {
        event.preventDefault();
        setMobileLibrary(false);
        window.requestAnimationFrame(() => mobileLibraryTriggerRef.current?.focus());
        return;
      }
      if (event.key !== 'Tab') return;
      const drawer = document.getElementById('study-library-sidebar');
      const focusable = drawer ? [...drawer.querySelectorAll<HTMLElement>('button:not(:disabled), a[href], input:not(:disabled), [tabindex]:not([tabindex="-1"])')].filter((item) => item.getClientRects().length > 0) : [];
      if (!focusable.length) return;
      const first = focusable[0];
      const last = focusable[focusable.length - 1];
      if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
      else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
    };
    window.addEventListener('keydown', handleDrawerKeyDown);
    return () => {
      document.body.style.overflow = previousOverflow;
      window.removeEventListener('keydown', handleDrawerKeyDown);
    };
  }, [isMobile, mobileLibrary]);
  useEffect(() => { const handler = (event: KeyboardEvent) => { if ((event.metaKey || event.ctrlKey) && !event.shiftKey && event.key.toLowerCase() === 'k') { event.preventDefault(); searchRef.current?.focus(); } }; window.addEventListener('keydown', handler); return () => window.removeEventListener('keydown', handler); }, []);
  useEffect(() => {
    const needle = query.trim();
    if (!needle) return;
    const controller = new AbortController();
    const timer = window.setTimeout(() => {
      setSearching(true);
      api<{ results: SearchResult[] }>(`/api/search?q=${encodeURIComponent(needle)}&limit=40`, { signal: controller.signal })
        .then((result) => setSearchResults(result.results))
        .catch((reason: Error) => { if (reason.name !== 'AbortError') setError(reason.message); })
        .finally(() => { if (!controller.signal.aborted) setSearching(false); });
    }, 140);
    return () => { window.clearTimeout(timer); controller.abort(); };
  }, [query]);
  useEffect(() => { const context = document.modelContext; if (!context?.registerTool || !data) return; const lifecycle = new AbortController(); const report = (reason: unknown) => setError(reason instanceof Error ? reason.message : String(reason)); const registrations = [
    context.registerTool({ name: 'read_study_library_summary', title: 'Read Study library summary', description: 'Return folder, entry, and due-review counts without changing the library.', inputSchema: { type: 'object', properties: {}, additionalProperties: false }, annotations: { readOnlyHint: true, untrustedContentHint: false }, execute: () => api('/api/webmcp/library-summary') }, { signal: lifecycle.signal }),
    context.registerTool({ name: 'start_study_review', title: 'Start review', description: 'Open the visible due-review flow in authored library order.', inputSchema: { type: 'object', properties: {}, additionalProperties: false }, annotations: { readOnlyHint: false, untrustedContentHint: false }, execute: () => { if (!librarySynchronized || pendingReviewPreferencesRef.current.size) throw new Error('Study is still saving a library preference.'); setMode('review'); return { status: 'opened', due: data.review.due }; } }, { signal: lifecycle.signal }),
    ...(!isMobile && librarySynchronized ? [context.registerTool({ name: 'create_study_entry', title: 'Create study entry', description: 'Create one Markdown mathematics entry in a named folder using the same action as the editor.', inputSchema: { type: 'object', properties: { folder_id: { type: 'string' }, kind: { type: 'string', enum: ['ax', 'df', 'rk', 'th', 'pb'] }, title: { type: 'string' }, tag: { type: 'string' }, content: { type: 'string' } }, required: ['folder_id', 'kind', 'title', 'tag', 'content'], additionalProperties: false }, annotations: { readOnlyHint: false, untrustedContentHint: false }, execute: async (input) => { if (pendingReviewPreferencesRef.current.size) throw new Error('Study is still saving a library preference.'); const value = input as { folder_id: string; kind: EntryKind; title: string; tag: string; content: string }; const created = await api<EntryDetail>('/api/entries', { method: 'POST', body: JSON.stringify({ ...value, header: '' }) }); await load(); chooseEntry(created.id, created.folder_id); return { id: created.id, canonical_tag: created.canonical_tag }; } }, { signal: lifecycle.signal })] : []),
  ]; registrations.forEach((registration) => void Promise.resolve(registration).catch(report)); return () => lifecycle.abort(); }, [chooseEntry, data, isMobile, librarySynchronized, load]);

  const orderedEntries = useMemo(() => authoredEntries(data?.tree || []), [data?.tree]);

  const toggleTheme = () => { const next = !dark; document.documentElement.classList.toggle('dark', next); localStorage.setItem('study-theme', next ? 'dark' : 'light'); };
  const openEntryReference = useCallback((entryId: string, variantId?: string) => {
    const target = dataRef.current?.entries.find((item) => item.id === entryId);
    if (target) chooseEntry(target.id, target.folder_id, variantId ?? null);
  }, [chooseEntry]);
  const chooseSearchResult = (result: SearchResult) => {
    const folderId = result.folder_id || dataRef.current?.entries.find((item) => item.id === result.id)?.folder_id;
    if (folderId) chooseEntry(result.id, folderId);
    setQuery(''); setSearchResults([]); setSearching(false);
  };
  const chooseVariant = useCallback((variantId: string) => {
    const target = dataRef.current?.entries.find((item) => item.id === selectedEntryId);
    if (target) chooseEntry(target.id, target.folder_id, variantId);
  }, [chooseEntry, selectedEntryId]);
  const reloadAfterPull = useCallback(async () => {
    setLibrarySynchronized(false);
    setPullReloadError('');
    setEditorOpen(false);
    setCreateEntry(false);
    setCreateIndex(null);
    setEntry(null);
    try {
      const next = hydrateReaderLibrary(await api<ReaderLibraryPayload>('/api/bootstrap?reader=true'));
      const nextEntryId = selectedEntryId && next.entries.some((item) => item.id === selectedEntryId)
        ? selectedEntryId
        : next.entries[0]?.id || null;
      const nextEntry = nextEntryId
        ? await api<EntryDetail>(`/api/entries/${nextEntryId}`)
        : null;
      const nextFolderId = nextEntry?.folder_id
        || (selectedFolderId && next.folders.some((item) => item.id === selectedFolderId) ? selectedFolderId : null)
        || next.folders[0]?.id
        || null;
      applyLibrary(next);
      setExpanded((current) => {
        const valid = new Set(next.folders.map((folder) => folder.id));
        const expandedFolders = new Set([...current].filter((id) => valid.has(id)));
        if (nextEntry) folderPathIds(nextEntry.folder_id, next.folders).forEach((id) => expandedFolders.add(id));
        return expandedFolders;
      });
      setSelectedEntryId(nextEntryId);
      setSelectedFolderId(nextFolderId);
      setSelectedVariantId(null);
      setEntry(nextEntry);
      prefetchedEntryId.current = nextEntryId;
      setLocationError('');
      setLibrarySynchronized(true);
    } catch (reason) {
      const detail = reason instanceof Error ? reason.message : String(reason);
      const message = `Pull completed, but Study could not reload the updated library (${detail}). Editing is disabled to protect pulled content.`;
      setPullReloadError(message);
      throw new Error(message);
    }
  }, [applyLibrary, selectedEntryId, selectedFolderId]);
  const updateReviewPreference = useCallback(async (type: 'folder' | 'entry' | 'proof', id: string, enabled: boolean) => {
    if ((type === 'folder' && isMobile) || !librarySynchronized || pendingReviewPreferencesRef.current.size > 0) return;
    const snapshot = dataRef.current;
    const currentEntry = snapshot?.entries.find((entry) => entry.id === id);
    const current = type === 'folder' ? snapshot?.folders.find((folder) => folder.id === id)
      : currentEntry;
    const preferenceField = type === 'proof' ? 'proof_review_enabled' : 'review_enabled';
    const currentPreference = type === 'proof' ? currentEntry?.proof_review_enabled : current?.review_enabled;
    if (!snapshot || !current || (currentPreference !== false) === enabled) return;
    if (type === 'proof' && (!currentEntry || !proofReviewAvailable(currentEntry))) return;
    const applyPreference = (value: Bootstrap, preference: boolean) => type === 'folder'
      ? updateBootstrapFolder(value, { ...value.folders.find((folder) => folder.id === id)!, review_enabled: preference })
      : updateBootstrapEntryReview(value, id, preference, preferenceField);

    pendingReviewPreferencesRef.current.add(id);
    setPendingReviewPreferences(new Set(pendingReviewPreferencesRef.current));
    const optimistic = applyPreference(snapshot, enabled);
    dataRef.current = optimistic;
    setData(optimistic);
    try {
      const result = await api<{ folder?: Folder; entry?: EntryDetail; review: ReviewStats }>(
        `/api/${type === 'folder' ? 'folders' : 'entries'}/${id}?include_review_stats=true&include_git=false`,
        { method: 'PATCH', body: JSON.stringify({ [preferenceField]: enabled }) },
      );
      const latest = dataRef.current;
      if (latest) {
        if (latest !== optimistic) {
          const reconciled = await load();
          if (!reconciled) {
            setLibrarySynchronized(false);
            setError('The review preference was saved, but Study could not verify the current library. Reload Study before making more changes.');
          }
          return;
        }
        const saved = type === 'folder' ? result.folder : result.entry;
        const savedPreference = type === 'proof' ? result.entry?.proof_review_enabled : saved?.review_enabled;
        if (!saved || typeof savedPreference !== 'boolean' || !result.review) {
          throw new Error('The running server does not support this review control. Restart Study and reload');
        }
        const authoritative = applyPreference(latest, savedPreference);
        const next = { ...authoritative, review: result.review };
        dataRef.current = next;
        setData(next);
      }
    } catch (reason) {
      const detail = (reason as Error).message;
      const recovered = await load();
      if (recovered) {
        setError(`Study reloaded the library after it could not confirm that preference (${detail}).`);
      } else {
        dataRef.current = snapshot;
        setData(snapshot);
        setLibrarySynchronized(false);
        setError(`Study could not verify that preference or reload the library (${detail}). Reload Study before making more changes.`);
      }
    } finally {
      pendingReviewPreferencesRef.current.delete(id);
      setPendingReviewPreferences(new Set(pendingReviewPreferencesRef.current));
    }
  }, [isMobile, librarySynchronized, load]);
  const refreshSelectedEntry = useCallback(async (syncFolder: boolean) => {
    const id = selectedEntryRef.current;
    if (!id) return;
    const refreshed = await api<EntryDetail>(`/api/entries/${id}`);
    if (selectedEntryRef.current !== id) return;
    setEntry(refreshed);
    if (syncFolder) setSelectedFolderId(refreshed.folder_id);
    setExpanded((current) => {
      const next = new Set(current);
      folderPathIds(refreshed.folder_id, dataRef.current?.folders || []).forEach((folder) => next.add(folder));
      return next;
    });
  }, []);
  const moveItem = useCallback(async (payload: DragPayload, destination: string | null, index: number) => {
    if (isMobile || !librarySynchronized || pendingReviewPreferencesRef.current.size || movePendingRef.current) return false;
    movePendingRef.current = true;
    setError('');
    setNotice(payload.type === 'folder' ? 'Moving folder…' : 'Moving entry…');
    try {
      await batchLibraryWrites(async () => {
        await api(`/api/items/${payload.type}/${payload.id}/move?include_library=false`, { method: 'POST', body: JSON.stringify({ destination_folder_id: destination, index }) });
        const refreshed = await load();
        if (!refreshed) throw new Error('The move was saved, but the library could not be refreshed. Reload Study.');
        if (destination) setExpanded((current) => {
          const next = new Set(current);
          folderPathIds(destination, refreshed.folders).forEach((id) => next.add(id));
          return next;
        });
        if (payload.type === 'folder' || payload.id === selectedEntryRef.current) await refreshSelectedEntry(payload.type === 'entry');
      });
      setNotice(payload.type === 'folder' ? 'Folder moved. Its canonical namespace has changed.' : 'Entry moved. Its canonical namespace has changed.');
      return true;
    } catch (reason) {
      setNotice('');
      setError((reason as Error).message);
      return false;
    } finally {
      movePendingRef.current = false;
    }
  }, [isMobile, librarySynchronized, load, refreshSelectedEntry]);
  const addFolder = useCallback(async (parentId: string | null, index: number | null = null) => { if (isMobile || !librarySynchronized || pendingReviewPreferencesRef.current.size) return; const name = window.prompt(parentId ? 'Subfolder name' : 'Top-level folder name'); if (!name) return; const slug = window.prompt('Namespace segment', name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '')); if (!slug) return; try { const created = await api<Folder>('/api/folders', { method: 'POST', body: JSON.stringify({ name, slug, parent_id: parentId, index }) }); setSelectedFolderId(created.id); setExpanded((current) => new Set(current).add(parentId || created.id)); await load(); } catch (reason) { setError((reason as Error).message); } }, [isMobile, librarySynchronized, load]);
  const renameFolder = async () => { if (isMobile || !librarySynchronized || pendingReviewPreferencesRef.current.size || !data || !selectedFolderId) return; const folder = data.folders.find((item) => item.id === selectedFolderId); if (!folder) return; const name = window.prompt('Folder name', folder.name); if (!name) return; const slug = window.prompt('Namespace segment', folder.slug); if (!slug) return; try { await api(`/api/folders/${folder.id}`, { method: 'PATCH', body: JSON.stringify({ name, slug }) }); await load(); await refreshSelectedEntry(false); } catch (reason) { setError((reason as Error).message); } };
  const beginDeleteFolder = () => {
    if (isMobile || !librarySynchronized || pendingReviewPreferencesRef.current.size || !data || !selectedFolderId) return;
    const folder = data.folders.find((item) => item.id === selectedFolderId);
    if (!folder) return;
    const subtree = folderSubtreeIds(folder.id, data.folders);
    setDeleteTarget({
      type: 'folder',
      id: folder.id,
      name: folder.name,
      namespace: folder.namespace,
      parentId: folder.parent_id,
      descendantFolders: subtree.size - 1,
      entries: data.entries.filter((item) => subtree.has(item.folder_id)).length,
    });
  };
  const deleteItem = async (target: DeleteTarget) => {
    const recursive = target.type === 'folder' && (target.descendantFolders > 0 || target.entries > 0);
    const deletedFolders = target.type === 'folder' && data
      ? folderSubtreeIds(target.id, data.folders)
      : null;
    const response = await api<DeleteResponse>(target.type === 'entry'
      ? `/api/entries/${target.id}`
      : `/api/folders/${target.id}${recursive ? '?recursive=true' : ''}`, { method: 'DELETE' });
    const selectedEntryDeleted = target.type === 'entry' && selectedEntryId === target.id;
    const selectedEntrySummary = data?.entries.find((item) => item.id === selectedEntryId);
    const selectedEntryFolder = selectedEntrySummary?.folder_id;
    const selectionDeleted = Boolean(
      selectedEntryDeleted || (selectedEntryFolder && deletedFolders?.has(selectedEntryFolder)),
    );
    if (selectionDeleted) {
      setEntry(null);
      const nextEntryId = target.type === 'entry' ? response.deletion.next_entry_id || null : null;
      const nextEntryFolder = data?.entries.find((item) => item.id === nextEntryId)?.folder_id || null;
      setSelectedEntryId(nextEntryId);
      setSelectedFolderId(nextEntryFolder);
      setSelectedVariantId(null);
    }
    if (target.type === 'folder') {
      setSelectedFolderId(selectedEntryFolder && !deletedFolders?.has(selectedEntryFolder)
        ? selectedEntryFolder
        : null);
      setExpanded((current) => {
        const next = new Set(current);
        deletedFolders?.forEach((id) => next.delete(id));
        return next;
      });
    }
    setSearchResults([]);
    const next = await load();
    if (selectionDeleted && next && !next.entries.length) {
      window.history.replaceState(null, '', '/');
      setLocationError('');
    }
    setNotice(`${target.type === 'folder' ? 'Folder' : 'Entry'} deleted.`);
  };
  const beginCreateEntry = useCallback((folderId: string, index: number | null, kind: EntryKind = 'df') => { if (isMobile || !librarySynchronized || pendingReviewPreferencesRef.current.size) return; setSelectedFolderId(folderId); setCreateKind(kind); setCreateIndex(index); setCreateEntry(true); setEditorOpen(true); }, [isMobile, librarySynchronized]);
  const handleSaved = async (saved: EntryDetail, variantId = selectedVariantId, notice = 'Saved.') => {
    const snapshot = dataRef.current;
    const previous = snapshot?.entries.find((item) => item.id === saved.id);
    const variants = [...saved.formulations, ...saved.supplements];
    const nextVariantId = variantId && variants.some((variant) => variant.id === variantId) ? variantId : null;
    writeEntryPath(saved, nextVariantId, previous ? 'replace' : 'push');
    if (saved.id !== selectedEntryId) prefetchedEntryId.current = saved.id;
    setSelectedEntryId(saved.id);
    setSelectedFolderId(saved.folder_id);
    setSelectedVariantId(nextVariantId);
    setEntry(saved);
    setLocationError('');
    if (snapshot && previous && previous.folder_id === saved.folder_id && previous.order === saved.order) {
      const next = applySavedEntry(snapshot, saved);
      dataRef.current = next;
      setData(next);
      if (previous.review_modes.join() !== saved.review_modes.join()
        || previous.review_enabled !== saved.review_enabled
        || (previous.proof_review_enabled !== false) !== (saved.proof_review_enabled !== false)) {
        void refreshReviewStats();
      }
    } else {
      // Inserting or moving an entry can also renumber its siblings.
      setExpanded((current) => new Set([...current, ...folderPathIds(saved.folder_id, snapshot?.folders || [])]));
      await load();
    }
    setNotice(notice);
  };
  const logout = async () => { await api('/api/logout', { method: 'POST' }); setCsrfToken(null); setSession({ loading: false, authenticated: false, authRequired: true }); dataRef.current = null; locationInitialized.current = false; setData(null); setEntry(null); setSelectedEntryId(null); };

  const toggleFolder = useCallback((id: string) => setExpanded((current) => {
    const next = new Set(current);
    if (next.has(id)) next.delete(id);
    else next.add(id);
    return next;
  }), []);
  const toggleFolderReview = useCallback((id: string, enabled: boolean) => {
    void updateReviewPreference('folder', id, enabled);
  }, [updateReviewPreference]);
  const toggleEntryReview = useCallback((id: string, enabled: boolean) => {
    void updateReviewPreference('entry', id, enabled);
  }, [updateReviewPreference]);
  const toggleProofReview = useCallback((id: string, enabled: boolean) => {
    void updateReviewPreference('proof', id, enabled);
  }, [updateReviewPreference]);

  if (session.loading) return <div className="app-loading"><LoaderCircle className="spin" /><span>Opening Study…</span></div>;
  if (!session.authenticated && session.authRequired) return <LoginScreen onLogin={start} />;
  if (mode === 'review' && data) return <Suspense fallback={<div className="app-loading"><LoaderCircle className="spin" /><span>Opening review…</span></div>}><ReviewView initialDue={data.review.due} isMobile={isMobile} onExit={() => { setMode('library'); void refreshReviewStats(); }} /></Suspense>;
  if (mode === 'calendar') return <Suspense fallback={<div className="app-loading"><LoaderCircle className="spin" /><span>Opening calendar…</span></div>}><ReviewCalendar onExit={() => { setMode('library'); void refreshReviewStats(); }} /></Suspense>;

  const resizeLibrary = (width: number) => setLibraryWidth(width);
  const selectedFolder = data?.folders.find((folder) => folder.id === selectedFolderId) || null;
  const sidebarFolder = !focusedFolder || selectedFolder?.id === focusedFolder.id
    || selectedFolder?.namespace.startsWith(focusedFolder.namespace + ':') ? selectedFolder : null;
  const folderActionsDisabled = !librarySynchronized || reviewPreferencePending || !sidebarFolder;
  const focusSelectedFolder = () => {
    if (!sidebarFolder) return;
    setFocusedFolderId(sidebarFolder.id);
    setExpanded((current) => new Set(current).add(sidebarFolder.id));
    window.requestAnimationFrame(() => allFoldersRef.current?.focus());
  };
  const showAllFolders = () => {
    setFocusedFolderId(null);
    window.requestAnimationFrame(() => focusButtonRef.current?.focus());
  };
  const selectedEntryIndex = orderedEntries.findIndex((item) => item.id === selectedEntryId);
  const selectedEntrySummary = data?.entries.find((item) => item.id === entry?.id);
  const previousEntry = selectedEntryIndex > 0 ? orderedEntries[selectedEntryIndex - 1] : null;
  const nextEntry = selectedEntryIndex >= 0 && selectedEntryIndex < orderedEntries.length - 1 ? orderedEntries[selectedEntryIndex + 1] : null;
  const treeProps = { tree: tree || [], focusedFolder, selectedEntry: selectedEntryId, selectedFolder: sidebarFolder?.id ?? null, expanded, pendingReviewPreferences, readOnly: isMobile || !librarySynchronized, onToggle: toggleFolder, onSelectEntry: chooseEntry, onSelectFolder: setSelectedFolderId, onReviewToggle: toggleFolderReview,
    onEntryReviewToggle: toggleEntryReview, onMove: moveItem, onInsertEntry: beginCreateEntry, onInsertFolder: addFolder };
  return <main className={`app-frame ${libraryOpen ? '' : 'library-closed'}`} style={{ '--library-width': `${libraryWidth}px` } as CSSProperties}><header className="topbar" inert={isMobile && mobileLibrary ? true : undefined}><div className="brand-cluster"><Button className="library-toggle" variant="ghost" size="icon-sm" aria-label={libraryOpen ? 'Hide library panel' : 'Show library panel'} onClick={() => setLibraryOpen((value) => !value)}>{libraryOpen ? <PanelLeftClose /> : <PanelLeftOpen />}</Button><button ref={mobileLibraryTriggerRef} className="brand" aria-label="Open Study library" aria-controls="study-library-sidebar" aria-expanded={isMobile ? mobileLibrary : libraryOpen} onClick={() => { if (isMobile) { setQuery(''); setSearchResults([]); setMobileLibrary(true); } else setLibraryOpen(true); }}><span className="brand-mark"><Sigma className="desktop-brand-icon" /><Menu className="mobile-brand-icon" /></span><span>Study</span></button></div>
    <div className="searchbox"><Search /><input ref={searchRef} type="search" maxLength={1000} aria-label="Search your library" aria-controls="study-search-results" placeholder="Search definitions, theorems, problems…" value={query} onChange={(event) => { const value = event.target.value; setQuery(value); setSearchResults([]); setSearching(Boolean(value.trim())); }} onKeyDown={(event) => { if (event.key === 'Enter' && searchResults[0]) { event.preventDefault(); chooseSearchResult(searchResults[0]); } else if (event.key === 'Escape') { setQuery(''); setSearchResults([]); setSearching(false); } }} /><kbd>⌘ K</kbd>{query.trim() && <section id="study-search-results" className="search-results" aria-label="Search results"><div className="search-status" aria-live="polite">{searching ? 'Searching…' : `${searchResults.length} result${searchResults.length === 1 ? '' : 's'}`}</div>{!searching && searchResults.map((result) => <button key={result.id} type="button" onMouseDown={(event) => event.preventDefault()} onClick={() => chooseSearchResult(result)}><span className={`type-chip type-${result.kind}`}>{result.kind}</span><span><strong>{result.title}</strong><code>{result.canonical_tag}</code></span></button>)}</section>}</div>
    <div className="top-actions"><Button variant="ghost" size="icon" aria-label="Edit global LaTeX macros" disabled={!librarySynchronized || reviewPreferencePending} onClick={() => setMacrosOpen(true)}><Braces /></Button>{data?.capabilities.pdf_export && <Button variant="ghost" size="icon" aria-label="Export PDF" onClick={() => setExportOpen(true)}><Download /></Button>}<Button variant="ghost" size="icon" aria-label="Toggle dark mode" onClick={toggleTheme}>{dark ? <Sun /> : <Moon />}</Button><Button variant="outline" disabled={!librarySynchronized || reviewPreferencePending} onClick={() => setGitOpen(true)}><GitBranch /> Git</Button><Button variant="outline" className="calendar-button" disabled={!librarySynchronized || reviewPreferencePending} onClick={() => setMode('calendar')}><CalendarDays /> Calendar</Button><Button className="review-button" disabled={!librarySynchronized || reviewPreferencePending} aria-label={`Start review, ${data?.review.due || 0} due`} onClick={() => setMode('review')}><BookOpen /><span className="review-label">Review</span><span className="review-count-badge">{data?.review.due || 0}</span></Button>{session.authRequired && <Button variant="ghost" size="icon" aria-label="Log out" onClick={() => void logout()}><LogOut /></Button>}</div></header>
    <aside id="study-library-sidebar" className={`library-sidebar ${mobileLibrary ? 'mobile-open' : ''}`} role={isMobile && mobileLibrary ? 'dialog' : 'complementary'} aria-label="Study library" aria-modal={isMobile && mobileLibrary ? true : undefined} aria-hidden={isMobile && !mobileLibrary ? true : undefined}>
      <div className="sidebar-heading">
        {focusedFolder
          ? <Button ref={allFoldersRef} variant="ghost" size="xs" aria-controls="study-library-tree" onClick={showAllFolders}><ChevronLeft /> All folders</Button>
          : <span>Library</span>}
        <div className="sidebar-heading-actions">
          <Button ref={focusButtonRef} variant="outline" size="xs" aria-controls="study-library-tree"
            disabled={!sidebarFolder || sidebarFolder.id === validFocusId}
            title={sidebarFolder ? `Focus on ${sidebarFolder.name}` : 'Select a folder to focus'}
            onClick={focusSelectedFolder}>Focus</Button>
          <Button ref={mobileLibraryCloseRef} className="mobile-close" variant="ghost" size="icon-sm" aria-label="Close library" onClick={() => { setMobileLibrary(false); window.requestAnimationFrame(() => mobileLibraryTriggerRef.current?.focus()); }}><X /></Button>
        </div>
      </div>
      <div className="mobile-sidebar-actions"><Button disabled={!librarySynchronized || reviewPreferencePending} onClick={() => { setMobileLibrary(false); setMode('review'); }}><BookOpen /> Review <span className="review-count-badge">{data?.review.due || 0}</span></Button><Button variant="outline" disabled={!librarySynchronized || reviewPreferencePending} onClick={() => { setMobileLibrary(false); setMode('calendar'); }}><CalendarDays /> Calendar</Button><Button variant="outline" onClick={toggleTheme}>{dark ? <Sun /> : <Moon />} {dark ? 'Light mode' : 'Dark mode'}</Button>{session.authRequired && <Button variant="outline" onClick={() => void logout()}><LogOut /> Log out</Button>}</div>
      {data && <LibraryTree key={validFocusId ?? 'library'} {...treeProps} />}
      <div className="sidebar-create desktop-write">
        {!focusedFolder && <Button size="sm" variant="ghost" disabled={!librarySynchronized || reviewPreferencePending} onClick={() => void addFolder(null)}><FolderPlus /> Top-level</Button>}
        <Button size="sm" variant="ghost" disabled={folderActionsDisabled} onClick={() => sidebarFolder && void addFolder(sidebarFolder.id)}><FolderInput /> Subfolder</Button>
        <Button size="sm" variant="ghost" disabled={folderActionsDisabled} onClick={() => sidebarFolder && beginCreateEntry(sidebarFolder.id, null)}><FilePlus2 /> Entry</Button>
        <Button size="sm" variant="ghost" disabled={folderActionsDisabled} onClick={() => setMoveFolderOpen(true)}><FolderTree /> Move</Button>
        <Button size="sm" variant="ghost" disabled={folderActionsDisabled} onClick={renameFolder}><FolderPen /> Rename</Button>
        <Button size="sm" variant="destructive" disabled={folderActionsDisabled} onClick={beginDeleteFolder}><Trash2 /> Delete</Button>
      </div>
    </aside>
    {libraryOpen && <LibraryResizeHandle value={libraryWidth} onChange={resizeLibrary} />}
    <ReadingPane isMobile={isMobile} entry={entry ? { ...entry, review_enabled: selectedEntrySummary?.review_enabled ?? entry.review_enabled, proof_review_enabled: selectedEntrySummary?.proof_review_enabled ?? entry.proof_review_enabled } : null} onReviewToggle={toggleEntryReview} onProofReviewToggle={toggleProofReview} folders={data?.folders || []} canEdit={librarySynchronized && !reviewPreferencePending} editing={editorOpen} inactive={isMobile && mobileLibrary} previousEntry={previousEntry} nextEntry={nextEntry} selectedVariantId={selectedVariantId} onSelectVariant={chooseVariant} onEdit={() => { setCreateEntry(false); setCreateIndex(null); setEditorOpen(true); }} onDelete={() => entry && setDeleteTarget({ type: 'entry', id: entry.id, title: entry.title, canonicalTag: entry.canonical_tag })} onOpenEntry={openEntryReference} onNavigate={(target) => chooseEntry(target.id, target.folder_id)} />
    {notice && <button className="toast-notice" onClick={() => setNotice('')}>{notice}</button>}{pullReloadError ? <button className="toast-error" onClick={() => window.location.reload()}>{pullReloadError} Reload Study.</button> : locationError ? <button className="toast-error" onClick={() => setLocationError('')}>{locationError}</button> : error && <button className="toast-error" onClick={() => setError('')}>{error}</button>}
    {editorOpen && <Suspense fallback={<output className="dialog-loading"><LoaderCircle className="spin" /><span>Opening editor…</span></output>}><EditorDialog open entry={createEntry ? null : entry} initialVariantId={selectedVariantId} folderId={selectedFolderId} initialKind={createKind} insertIndex={createIndex} dark={dark} onClose={() => { setEditorOpen(false); setCreateEntry(false); setCreateIndex(null); }} onSaved={handleSaved} /></Suspense>}
    <DeleteItemDialog target={deleteTarget} onClose={() => setDeleteTarget(null)} onDelete={deleteItem} />
    {data && <MoveFolderDialog open={moveFolderOpen} folder={selectedFolder} folders={data.folders} tree={data.tree} onClose={() => setMoveFolderOpen(false)} onMove={async (destinationId, index) => {
      if (!selectedFolderId) return false;
      const moved = await moveItem({ type: 'folder', id: selectedFolderId }, destinationId, index);
      if (moved) setExpanded((current) => { const next = new Set(current); next.add(selectedFolderId); if (destinationId) next.add(destinationId); return next; });
      return moved;
    }} />}
    {data && <GitSyncDialog open={gitOpen} onClose={() => setGitOpen(false)} onPulled={reloadAfterPull} />}{data?.capabilities.pdf_export && <ExportDialog open={exportOpen} folders={data.folders} selectedFolderId={selectedFolderId} onClose={() => setExportOpen(false)} />}{data && <MacrosDialog open={macrosOpen} macros={data.macros} onClose={() => setMacrosOpen(false)} />}
  </main>;
}

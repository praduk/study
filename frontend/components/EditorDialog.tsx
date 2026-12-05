'use client';

import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import CodeMirror, { ReactCodeMirrorRef } from '@uiw/react-codemirror';
import { markdown } from '@codemirror/lang-markdown';
import { EditorView } from '@codemirror/view';
import { Vim, vim } from '@replit/codemirror-vim';
import { AtSign, FileImage, GitCompareArrows, ImagePlus, Plus, Save, Shapes } from 'lucide-react';

import { CommutativeDiagramDialog } from '@/components/CommutativeDiagramDialog';
import { ExcalidrawDialog } from '@/components/ExcalidrawDialog';
import { EditorPreview } from '@/components/EditorPreview';
import { ReferencePicker } from '@/components/ReferencePicker';
import { Button } from '@/components/ui/button';
import { Dialog, DialogContent, DialogHeader, DialogTitle } from '@/components/ui/dialog';
import { Input } from '@/components/ui/input';
import { api, batchLibraryWrites } from '@/lib/api';
import { saveEditorChanges } from '@/lib/editor-save';
import { activateEditorVimActions, editorVimCommands } from '@/lib/editor-vim-commands';
import { tikzCdAtCursor } from '@/lib/tikzcd';
import type { EntryDetail, EntryKind } from '@/lib/types';

const KINDS: { value: EntryKind; label: string }[] = [
  { value: 'ax', label: 'Axiom' }, { value: 'df', label: 'Definition' }, { value: 'rk', label: 'Remark' },
  { value: 'th', label: 'Theorem' }, { value: 'pb', label: 'Problem' },
];
const EDITOR_SETUP = { lineNumbers: true, foldGutter: true, autocompletion: true };

editorVimCommands.forEach(({ name, prefix, run }) => Vim.defineEx(name, prefix, run));

interface Props {
  open: boolean;
  entry: EntryDetail | null;
  folderId: string | null;
  initialKind?: EntryKind;
  initialVariantId?: string | null;
  insertIndex?: number | null;
  dark: boolean;
  onClose: () => void;
  onSaved: (entry: EntryDetail, variantId?: string | null, notice?: string) => void | Promise<void>;
}

function EditorDialogSession({ open, entry, folderId, initialKind = 'df', initialVariantId, insertIndex = null, dark, onClose, onSaved }: Props) {
  const [working, setWorking] = useState<EntryDetail | null>(entry);
  const [title, setTitle] = useState(entry?.title || '');
  const [tag, setTag] = useState(entry?.tag || '');
  const [kind, setKind] = useState<EntryKind>(entry?.kind || initialKind);
  const [header, setHeader] = useState(entry?.header || '');
  const [activeId, setActiveId] = useState(() => entry
    ? [...entry.formulations, ...entry.supplements].find((item) => item.id === initialVariantId)?.id
      || entry.formulations.find((item) => item.main)?.id || entry.formulations[0].id
    : 'new');
  const [drafts, setDrafts] = useState<Record<string, string>>(() => {
    if (!entry) return { new: '' };
    return Object.fromEntries([...entry.formulations, ...entry.supplements].map((item) => [item.id, item.content || '']));
  });
  const [preview, setPreview] = useState(true);
  const [saving, setSaving] = useState(false);
  const [uploads, setUploads] = useState(0);
  const [error, setError] = useState('');
  const [imageWidth, setImageWidth] = useState(76);
  const [invertImage, setInvertImage] = useState(true);
  const [drawingOpen, setDrawingOpen] = useState(false);
  const [diagramOpen, setDiagramOpen] = useState(false);
  const [diagramTarget, setDiagramTarget] = useState<ReturnType<typeof tikzCdAtCursor>>(null);
  const [referenceOpen, setReferenceOpen] = useState(false);
  const editorRef = useRef<ReactCodeMirrorRef>(null);
  const fileInput = useRef<HTMLInputElement>(null);
  const savingRef = useRef(false);
  const retryAllRef = useRef(false);
  const uploadsRef = useRef(0);
  const editorExtensions = useMemo(
    () => [vim({ status: true }), markdown(), EditorView.lineWrapping],
    [],
  );

  const variants = useMemo(() => working ? [...working.formulations, ...working.supplements] : [], [working]);
  const active = variants.find((variant) => variant.id === activeId);
  const currentContent = drafts[activeId] || '';
  const changeContent = useCallback((value: string) => {
    setDrafts((current) => ({ ...current, [activeId]: value }));
  }, [activeId]);
  const hasMainProof = kind === 'th' && working?.supplements.some((item) => item.kind === 'pf' && item.main);
  const hasMainSolution = kind === 'pb' && working?.supplements.some((item) => item.kind === 'sl' && item.main);
  const reviewPolicy = kind === 'th'
    ? hasMainProof ? 'Statement · Proof of theorem' : 'Statement · proof review starts after a main proof is added'
    : kind === 'pb'
      ? hasMainSolution ? 'Solve' : 'Solve review starts after a main solution is added'
      : 'Statement';

  useEffect(() => {
    if (!open) return;
    const handler = (event: KeyboardEvent) => {
      if ((event.metaKey || event.ctrlKey) && event.shiftKey && event.key.toLowerCase() === 'k') {
        event.preventDefault();
        event.stopPropagation();
        if (!savingRef.current && (working?.folder_id || folderId)) setReferenceOpen(true);
      }
    };
    window.addEventListener('keydown', handler, { capture: true });
    return () => window.removeEventListener('keydown', handler, { capture: true });
  }, [folderId, open, working?.folder_id]);

  const insertAtCursor = (text: string) => {
    if (savingRef.current) return;
    const view = editorRef.current?.view;
    if (!view) {
      setDrafts((current) => ({ ...current, [activeId]: `${current[activeId] || ''}\n${text}\n` }));
      return;
    }
    const position = view.state.selection.main.head;
    view.dispatch({ changes: { from: position, insert: text }, selection: { anchor: position + text.length } });
    view.focus();
  };

  const openDiagram = () => {
    const view = editorRef.current?.view;
    const selection = view?.state.selection.main;
    setDiagramTarget(selection ? tikzCdAtCursor(view!.state.doc.toString(), selection.anchor, selection.head) : null);
    setDiagramOpen(true);
  };

  const insertDiagram = (markdown: string) => {
    const view = editorRef.current?.view;
    if (diagramTarget && view) {
      if (view.state.doc.sliceString(diagramTarget.from, diagramTarget.to) !== diagramTarget.original) {
        setError('The diagram source changed. Reopen it before replacing it.'); return;
      }
      view.dispatch({ changes: { from: diagramTarget.from, to: diagramTarget.to, insert: markdown } });
    } else insertAtCursor(`\n\n${markdown}\n\n`);
  };

  const uploadImage = async (file: File) => {
    if (savingRef.current) return;
    if (!working) { setError('Save the entry before adding images.'); return; }
    setError('');
    const form = new FormData();
    form.set('image', file, file.name || 'pasted-image.png');
    form.set('alt', file.name.replace(/\.[^.]+$/, '') || 'Pasted image');
    form.set('width', String(imageWidth));
    form.set('invert_lightness', String(invertImage));
    uploadsRef.current += 1;
    setUploads(uploadsRef.current);
    try {
      const result = await api<{ markdown: string }>(`/api/entries/${working.id}/images`, { method: 'POST', body: form });
      insertAtCursor(result.markdown);
    } catch (reason) {
      setError((reason as Error).message);
    } finally {
      uploadsRef.current -= 1;
      setUploads(uploadsRef.current);
    }
  };

  const handlePaste = (event: React.ClipboardEvent<HTMLDivElement>) => {
    if (savingRef.current) { event.preventDefault(); return; }
    const image = Array.from(event.clipboardData.files).find((file) => file.type.startsWith('image/'));
    if (!image) return;
    event.preventDefault();
    void uploadImage(image);
  };

  const save = useCallback(async ({ closeAfter = true }: { closeAfter?: boolean } = {}) => {
    if (savingRef.current) return;
    setError('');
    if (uploadsRef.current) { setError('An image is still uploading. Save again when it finishes.'); return; }
    if (!folderId && !working) { setError('Choose a folder first.'); return; }
    if (!title.trim() || !tag.trim()) { setError('Title and tag are required.'); return; }
    savingRef.current = true;
    setSaving(true);
    try {
      if (!working) {
        const created = await api<EntryDetail>('/api/entries', {
          method: 'POST',
          body: JSON.stringify({ folder_id: folderId, index: insertIndex, kind, title, tag, header, content: drafts.new || '' }),
        });
        const createdVariants = [...created.formulations, ...created.supplements];
        const createdActiveId = created.formulations.find((item) => item.main)?.id || created.formulations[0]?.id || 'new';
        setWorking(created);
        setDrafts(Object.fromEntries(createdVariants.map((item) => [item.id, item.content || ''])));
        setTitle(created.title);
        setTag(created.tag);
        setHeader(created.header);
        setActiveId(createdActiveId);
        await onSaved(created);
        if (closeAfter) onClose();
        return;
      }
      const refreshed = await batchLibraryWrites(() => saveEditorChanges(
        working, { title, tag, kind, header }, drafts,
        (path, init) => api<EntryDetail>(path, init),
        retryAllRef.current,
      ));
      retryAllRef.current = false;
      if (refreshed) {
        setWorking(refreshed);
        setTitle(refreshed.title);
        setTag(refreshed.tag);
        setKind(refreshed.kind);
        setHeader(refreshed.header);
        setDrafts(Object.fromEntries([...refreshed.formulations, ...refreshed.supplements].map(
          (item) => [item.id, item.content || ''],
        )));
        await onSaved(refreshed, activeId);
      }
      if (closeAfter) onClose();
    } catch (reason) {
      // A failed save can have committed some requests. Retry every intended value,
      // including fields the user reverted to their original value after the error.
      retryAllRef.current = true;
      setError((reason as Error).message);
    } finally {
      savingRef.current = false;
      setSaving(false);
    }
  }, [activeId, drafts, folderId, header, insertIndex, kind, onClose, onSaved, tag, title, working]);

  useEffect(() => {
    if (!open) return;
    return activateEditorVimActions({
      close: () => { if (!savingRef.current) onClose(); },
      save: () => void save({ closeAfter: false }),
      saveAndClose: () => void save({ closeAfter: true }),
    });
  }, [onClose, open, save]);

  const changeVariant = async (change: () => Promise<{ updated: EntryDetail; nextId: string; notice: string }>) => {
    if (!working || savingRef.current || uploadsRef.current) return;
    savingRef.current = true;
    setSaving(true);
    setError('');
    try {
      const { updated, nextId, notice } = await change();
      // A second editor may have changed other fields before this mutation.
      // Adopt its saved values wherever this editor has no outstanding draft.
      const retryAll = retryAllRef.current;
      if (!retryAll) {
        if (title === working.title) setTitle(updated.title);
        if (tag === working.tag) setTag(updated.tag);
        if (kind === working.kind) setKind(updated.kind);
        if (header === working.header) setHeader(updated.header);
      }
      const previous = new Map([...working.formulations, ...working.supplements].map(
        (variant) => [variant.id, variant.content ?? ''],
      ));
      setDrafts((current) => Object.fromEntries([...updated.formulations, ...updated.supplements].map((variant) => {
        const draft = current[variant.id];
        const dirty = draft !== undefined && (retryAll || draft !== previous.get(variant.id));
        return [variant.id, dirty ? draft : variant.content ?? ''];
      })));
      setWorking(updated);
      setActiveId(nextId);
      await onSaved(updated, nextId, notice);
    } catch (reason) {
      setError((reason as Error).message);
    } finally {
      savingRef.current = false;
      setSaving(false);
    }
  };

  const addFormulation = async () => {
    if (!working || savingRef.current) return;
    const label = window.prompt('Alternative formulation label (for example, Category-theoretic)');
    if (!label) return;
    const subtag = window.prompt('Unique subtag (for example, category)');
    if (!subtag) return;
    await changeVariant(async () => {
      const updated = await api<EntryDetail>(`/api/entries/${working.id}/formulations`, {
        method: 'POST', body: JSON.stringify({ label, subtag, content: '', main: false }),
      });
      return { updated, nextId: updated.formulations.at(-1)!.id, notice: 'Formulation added.' };
    });
  };

  const addSupplement = async () => {
    if (!working || savingRef.current || !['th', 'pb'].includes(working.kind)) return;
    const supplementKind = working.kind === 'th' ? 'pf' : 'sl';
    const label = window.prompt(`${supplementKind === 'pf' ? 'Proof' : 'Solution'} label`, 'Main');
    if (!label) return;
    const hasOne = working.supplements.some((item) => item.kind === supplementKind);
    const subtag = hasOne ? window.prompt('Alternative subtag') : null;
    if (hasOne && !subtag) return;
    await changeVariant(async () => {
      const updated = await api<EntryDetail>(`/api/entries/${working.id}/supplements`, {
        method: 'POST', body: JSON.stringify({ kind: supplementKind, label, subtag, content: '', main: !hasOne }),
      });
      return { updated, nextId: updated.supplements.at(-1)!.id, notice: supplementKind === 'pf' ? 'Proof added.' : 'Solution added.' };
    });
  };

  const makeMain = async () => {
    if (!working || !active || savingRef.current) return;
    await changeVariant(async () => {
      const updated = await api<EntryDetail>(`/api/entries/${working.id}/variants/${active.id}`, {
        method: 'PATCH', body: JSON.stringify({ main: true }),
      });
      return { updated, nextId: active.id, notice: `“${active.label}” is now main.` };
    });
  };

  const removeSupplement = async () => {
    if (!working || !active?.kind || savingRef.current || uploadsRef.current) return;
    const name = active.kind === 'pf' ? 'proof' : 'solution';
    const remaining = working.supplements.filter((item) => item.id !== active.id);
    const main = remaining.find((item) => item.main) || remaining[0];
    const consequence = !main
      ? `This removes the ${name} review task, its schedule, pending attempts, and review history.`
      : active.main ? `“${main.label}” will become the main ${name}.` : '';
    if (!window.confirm([`Permanently remove the ${name} “${active.label}” from “${working.title}”?`, consequence].filter(Boolean).join('\n\n'))) return;
    await changeVariant(async () => {
      const query = new URLSearchParams({ expected_main_id: main?.id ?? '' });
      const updated = await api<EntryDetail>(`/api/entries/${working.id}/supplements/${active.id}?${query}`, { method: 'DELETE' });
      const nextId = updated.supplements.find((item) => item.main)?.id || updated.formulations.find((item) => item.main)!.id;
      return { updated, nextId, notice: active.kind === 'pf' ? 'Proof removed.' : 'Solution removed.' };
    });
  };

  return (
    <Dialog open={open} onOpenChange={(value, details) => {
      if (!value && savingRef.current) return;
      if (!value && details.reason === 'escape-key') return;
      if (!value) onClose();
    }}>
      <DialogContent className="editor-dialog" showCloseButton={!saving} aria-busy={saving}>
        <DialogHeader className="editor-dialog-header">
          <DialogTitle>{working ? `Edit ${working.title}` : 'New study entry'}</DialogTitle>
          <p className="dialog-subtitle">Markdown + MathJax · Vim keybindings are active in the editor.</p>
        </DialogHeader>
        <div className="metadata-grid editor-metadata">
          <label className="field-label title-field" htmlFor="entry-title">Title<Input id="entry-title" disabled={saving} value={title} onChange={(event) => setTitle(event.target.value)} placeholder="Fundamental theorem of algebra" /></label>
          <label className="field-label">Type<select disabled={saving} value={kind} onChange={(event) => setKind(event.target.value as EntryKind)}>{KINDS.map((item) => <option key={item.value} value={item.value}>{item.label}</option>)}</select></label>
          <label className="field-label" htmlFor="entry-tag">Tag<Input id="entry-tag" disabled={saving} value={tag} onChange={(event) => setTag(event.target.value.toLowerCase())} placeholder="fundamental-theorem" /></label>
          <label className="field-label header-field" htmlFor="entry-header">Custom Markdown header<textarea id="entry-header" rows={4} disabled={saving} value={header} onChange={(event) => setHeader(event.target.value)} placeholder="Prerequisites, source, or a short orientation note…" /></label>
        </div>
        <div className="editor-variant-slot">{working && (
          <div className="variant-bar">
            <div className="variant-tabs editor-variant-tabs">
              {variants.map((variant) => (
                <button key={variant.id} disabled={saving} className={variant.id === activeId ? 'selected' : ''} onClick={() => setActiveId(variant.id)}>
                  {variant.kind ? `${variant.kind}: ` : ''}{variant.label}{variant.main ? ' · main' : ''}
                </button>
              ))}
            </div>
            <div className="variant-actions">
              {['ax', 'df', 'th'].includes(working.kind) && <Button size="xs" variant="ghost" disabled={saving || uploads > 0} onClick={addFormulation}><Plus /> Formulation</Button>}
              {['th', 'pb'].includes(working.kind) && <Button size="xs" variant="ghost" disabled={saving || uploads > 0} onClick={addSupplement}><Plus /> {working.kind === 'th' ? 'Proof' : 'Solution'}</Button>}
              {active && !active.main && <Button size="xs" variant="ghost" disabled={saving || uploads > 0} onClick={makeMain}>Make main</Button>}
              {active?.kind && <Button size="xs" variant="destructive" disabled={saving || uploads > 0} onClick={removeSupplement}>Remove {active.kind === 'pf' ? 'proof' : 'solution'}</Button>}
            </div>
          </div>
        )}</div>
        <div className={`editor-workspace ${preview ? 'with-preview' : ''}`} onPasteCapture={handlePaste}>
          <div className="editor-column">
            <div className="editor-toolbar">
              <span className="vim-status">VIM</span>
              <Button size="xs" variant="ghost" onClick={() => fileInput.current?.click()} disabled={saving || !working}><ImagePlus /> Image</Button>
              <Button size="xs" variant="ghost" onClick={() => setDrawingOpen(true)} disabled={saving || !working}><Shapes /> Excalidraw</Button>
              <Button size="xs" variant="ghost" title="Create a diagram, or place the cursor in a TikZ-CD block to edit it" onClick={openDiagram} disabled={saving}><GitCompareArrows /> TikZ-CD</Button>
              <Button size="xs" variant="ghost" aria-keyshortcuts="Control+Shift+K Meta+Shift+K" title="Insert reference (⌘/Ctrl+Shift+K)" onClick={() => setReferenceOpen(true)} disabled={saving || (!working?.folder_id && !folderId)}><AtSign /> Reference</Button>
              <Button size="xs" variant={preview ? 'secondary' : 'ghost'} title="Preview updates after 500 ms without typing" onClick={() => setPreview((value) => !value)}><FileImage /> Preview</Button>
              <span className="toolbar-spacer" />
              <label className="range-field compact">Image width <input type="range" min="20" max="100" value={imageWidth} onChange={(event) => setImageWidth(Number(event.target.value))} /><span>{imageWidth}%</span></label>
              <label className="tiny-check"><input type="checkbox" checked={invertImage} onChange={(event) => setInvertImage(event.target.checked)} /> dark invert</label>
              <input ref={fileInput} className="visually-hidden" type="file" accept="image/png,image/jpeg,image/webp" onChange={(event) => event.target.files?.[0] && void uploadImage(event.target.files[0])} />
            </div>
            <CodeMirror
              key={activeId}
              ref={editorRef}
              className="study-markdown-editor"
              value={currentContent}
              readOnly={saving}
              editable={!saving}
              height="100%"
              theme={dark ? 'dark' : 'light'}
              extensions={editorExtensions}
              onChange={changeContent}
              basicSetup={EDITOR_SETUP}
              aria-label="Markdown editor with Vim keybindings"
            />
          </div>
          {preview && <EditorPreview key={activeId} header={header} content={currentContent}
            folderId={working?.folder_id || folderId || ''} />}
        </div>
        <div className="review-policy"><strong>Review</strong><span>{reviewPolicy}</span></div>
        <div className="editor-error-slot">{error && <div className="form-error" role="alert">{error}</div>}</div>
        <div className="dialog-actions editor-actions"><Button variant="ghost" onClick={onClose} disabled={saving}>Cancel</Button><Button onClick={() => void save()} disabled={saving || uploads > 0}><Save /> {saving ? 'Saving…' : uploads > 0 ? 'Uploading image…' : 'Save'}</Button></div>
        {working && <ExcalidrawDialog open={drawingOpen} entryId={working.id} dark={dark} onClose={() => setDrawingOpen(false)} onInsert={insertAtCursor} />}
        {diagramOpen && <CommutativeDiagramDialog open dark={dark} initialSource={diagramTarget?.source} onClose={() => setDiagramOpen(false)} onInsert={insertDiagram} />}
        <ReferencePicker open={referenceOpen} folderId={working?.folder_id || folderId} onClose={() => setReferenceOpen(false)} onInsert={insertAtCursor} />
      </DialogContent>
    </Dialog>
  );
}

export function EditorDialog(props: Props) {
  return <EditorDialogSession key={`${props.open ? 'open' : 'closed'}:${props.entry?.id || 'new'}:${props.initialKind || 'df'}:${props.insertIndex ?? 'end'}`} {...props} />;
}

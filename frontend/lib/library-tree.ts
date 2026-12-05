import type {
  Bootstrap,
  BootstrapPayload,
  EntryDetail,
  EntrySummary,
  Folder,
  FolderNode,
  ReaderLibraryPayload,
  VariantSummary,
} from '@/lib/types';

function compareCodePoints(left: string, right: string) {
  const leftPoints = Array.from(left);
  const rightPoints = Array.from(right);
  const sharedLength = Math.min(leftPoints.length, rightPoints.length);
  for (let index = 0; index < sharedLength; index += 1) {
    const difference = leftPoints[index].codePointAt(0)! - rightPoints[index].codePointAt(0)!;
    if (difference) return difference;
  }
  return leftPoints.length - rightPoints.length;
}

function compareOrderThenLabel(
  left: { order: number },
  right: { order: number },
  leftLabel: string,
  rightLabel: string,
) {
  return left.order - right.order
    || compareCodePoints(leftLabel.toLowerCase(), rightLabel.toLowerCase());
}

export function buildLibraryTree(folders: Folder[], entries: EntrySummary[]): FolderNode[] {
  const nodes = new Map<string, FolderNode>(folders.map((folder) => [
    folder.id,
    { ...folder, entries: [], children: [] },
  ]));

  for (const entry of entries) nodes.get(entry.folder_id)?.entries.push(entry);
  for (const node of nodes.values()) {
    node.entries.sort((left, right) => compareOrderThenLabel(left, right, left.title, right.title));
  }

  const roots: FolderNode[] = [];
  for (const folder of folders) {
    const node = nodes.get(folder.id)!;
    const parent = folder.parent_id ? nodes.get(folder.parent_id) : undefined;
    if (parent) parent.children.push(node);
    else roots.push(node);
  }
  const sortFolders = (items: FolderNode[]) => {
    items.sort((left, right) => compareOrderThenLabel(left, right, left.name, right.name));
    items.forEach((item) => sortFolders(item.children));
  };
  sortFolders(roots);
  return roots;
}

export function findFolderNode(nodes: FolderNode[], id: string): FolderNode | null {
  for (const node of nodes) {
    if (node.id === id) return node;
    const child = findFolderNode(node.children, id);
    if (child) return child;
  }
  return null;
}

export function hydrateBootstrap(payload: BootstrapPayload): Bootstrap {
  return {
    ...payload,
    tree: payload.tree ?? buildLibraryTree(payload.folders, payload.entries),
  };
}

export function hydrateReaderLibrary(payload: ReaderLibraryPayload): Bootstrap {
  const namespaces = new Map(payload.folders.map((folder) => [folder.id, folder.namespace]));
  const entries = payload.entries.map((entry) => ({
    ...entry,
    canonical_tag: `${namespaces.get(entry.folder_id)}:${entry.kind}:${entry.tag}`,
  }));
  return hydrateBootstrap({ ...payload, entries });
}

function replaceTreeFolder(nodes: FolderNode[], folder: Folder): FolderNode[] {
  let changed = false;
  const next = nodes.map((node) => {
    if (node.id === folder.id) {
      changed = true;
      return { ...node, ...folder };
    }
    const children = replaceTreeFolder(node.children, folder);
    if (children === node.children) return node;
    changed = true;
    return { ...node, children };
  });
  return changed ? next : nodes;
}

export function updateBootstrapFolder(snapshot: Bootstrap, folder: Folder): Bootstrap {
  let found = false;
  const folders = snapshot.folders.map((item) => {
    if (item.id !== folder.id) return item;
    found = true;
    return { ...item, ...folder };
  });
  if (!found) return snapshot;
  return {
    ...snapshot,
    folders,
    tree: replaceTreeFolder(snapshot.tree, folder),
  };
}

export function updateBootstrapEntryReview(
  snapshot: Bootstrap,
  id: string,
  enabled: boolean,
  preference: 'review_enabled' | 'proof_review_enabled' = 'review_enabled',
): Bootstrap {
  const current = snapshot.entries.find((entry) => entry.id === id);
  if (!current || (current[preference] !== false) === enabled) return snapshot;
  if (preference === 'proof_review_enabled' && current.kind !== 'th') return snapshot;
  return replaceEntry(snapshot, { ...current, [preference]: enabled });
}

/** Keep only navigation metadata in the library. Markdown belongs in the open entry. */
export function applySavedEntry(snapshot: Bootstrap, saved: EntryDetail): Bootstrap {
  const { id, folder_id, kind, title, tag, order, canonical_tag, review_enabled, review_modes } = saved;
  const summarize = ({ id, main, subtag, kind }: VariantSummary) => ({ id, main, subtag, kind });
  return replaceEntry(snapshot, {
    id, folder_id, kind, title, tag, order, canonical_tag, review_enabled, review_modes,
    proof_review_enabled: saved.proof_review_enabled,
    formulations: saved.formulations.filter((variant) => !variant.main).map(summarize),
    supplements: saved.supplements.map(summarize),
  });
}

function replaceEntry(snapshot: Bootstrap, updated: EntrySummary): Bootstrap {
  const entries = snapshot.entries.map((entry) => entry.id === updated.id ? updated : entry);
  const replaceInTree = (nodes: FolderNode[]): FolderNode[] => {
    let changed = false;
    const next = nodes.map((node) => {
      if (node.id === updated.folder_id) {
        changed = true;
        const siblings = entries.filter((entry) => entry.folder_id === node.id);
        siblings.sort((left, right) => compareOrderThenLabel(left, right, left.title, right.title));
        return { ...node, entries: siblings };
      }
      const children = replaceInTree(node.children);
      if (children === node.children) return node;
      changed = true;
      return { ...node, children };
    });
    return changed ? next : nodes;
  };
  return { ...snapshot, entries, tree: replaceInTree(snapshot.tree) };
}

export function proofReviewAvailable(entry: EntrySummary): boolean {
  return entry.kind === 'th' && entry.review_modes.includes('proof-plan');
}

export function entryReviewStatus(entry: EntrySummary, folders: Folder[]): string {
  if (entry.review_enabled === false) return 'Excluded from review';
  let folder = folders.find((item) => item.id === entry.folder_id);
  while (folder) {
    if (!folder.review_enabled) return `Paused by folder: ${folder.name}`;
    folder = folders.find((item) => item.id === folder?.parent_id);
  }
  if (!entry.review_modes.length) return 'Needs a solution before review';
  if (proofReviewAvailable(entry) && entry.proof_review_enabled === false) return 'Statement only';
  return 'Included in review';
}

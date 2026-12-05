import assert from 'node:assert/strict';
import test from 'node:test';

import {
  applySavedEntry,
  buildLibraryTree,
  entryReviewStatus,
  findFolderNode,
  hydrateBootstrap,
  proofReviewAvailable,
  updateBootstrapEntryReview,
  updateBootstrapFolder,
} from '../lib/library-tree.ts';

function folder(id, name, order, parentId = null, reviewEnabled = true) {
  return {
    id,
    name,
    slug: id,
    namespace: id,
    parent_id: parentId,
    order,
    review_enabled: reviewEnabled,
  };
}

function entry(id, folderId, title, order) {
  return {
    id,
    folder_id: folderId,
    kind: 'df',
    title,
    tag: id,
    header: '',
    order,
    canonical_tag: `${folderId}:df:${id}`,
    review_modes: ['statement'],
    formulations: [],
    supplements: [],
    assets: [],
  };
}

function compactPayload(folders, entries) {
  return {
    version: 2,
    folders,
    entries,
    macros: {},
    review: {
      due: 0,
      completed_today: 0,
      minutes_today: 0,
      calibration: {
        model: 'test',
        target_grade: 'good-or-easy',
        target_probability: 0.9,
        minimum_observations: 24,
        minimum_delay_hours: 6,
        processed_log_records: 0,
        models: {},
      },
    },
    git: { available: false },
    capabilities: {},
  };
}

test('saved entries update navigation and solution links while keeping Markdown out of the tree', () => {
  const folders = [folder('math', 'Math', 0), folder('other', 'Other', 1)];
  const original = entry('problem', 'math', 'Before', 0);
  const peer = entry('peer', 'math', 'Middle', 0);
  const snapshot = hydrateBootstrap(compactPayload(folders, [original, peer]));
  const saved = {
    ...original, kind: 'pb', title: 'Renamed', canonical_tag: 'math:pb:problem',
    formulations: [{ id: 'statement', main: true, subtag: null, content: 'Prompt' }],
    supplements: [{ id: 'answer', kind: 'sl', main: true, subtag: null, content: 'Solution' }],
    review_modes: ['solve'],
  };

  const next = applySavedEntry(snapshot, saved);
  const summary = next.entries[0];
  assert.deepEqual(next.tree[0].entries, [peer, summary]);
  assert.strictEqual(next.tree[1], snapshot.tree[1]);
  assert.equal(summary.canonical_tag, saved.canonical_tag);
  assert.deepEqual(summary.formulations, []);
  assert.deepEqual(summary.supplements, [{ id: 'answer', kind: 'sl', main: true, subtag: null }]);
  assert.deepEqual(summary.review_modes, ['solve']);
  assert.equal('header' in summary, false);
  assert.deepEqual(snapshot.entries[0].supplements, []);
});

test('compact bootstrap hydration reproduces backend authored tree order', () => {
  const folders = [
    folder('stable-second', 'Same', 3),
    folder('child-zulu', 'Zulu', 1, 'root-zulu'),
    folder('root-umlaut', 'Älgebra', 1),
    folder('child-alpha', 'alpha', 1, 'root-zulu'),
    folder('root-zulu', 'Zulu', 1),
    folder('root-emoji', '😀 Emoji', 2),
    folder('root-private-use', '\ue000 Private use', 2),
    folder('stable-first', 'Same', 3),
  ];
  const entries = [
    entry('stable-entry-second', 'root-zulu', 'Same', 3),
    entry('entry-umlaut', 'root-zulu', 'Älgebra', 1),
    entry('entry-zulu', 'root-zulu', 'Zulu', 1),
    entry('stable-entry-first', 'root-zulu', 'Same', 3),
    entry('entry-first', 'root-zulu', 'First', 0),
  ];

  const hydrated = hydrateBootstrap(compactPayload(folders, entries));

  assert.deepEqual(hydrated.tree.map((node) => node.id), [
    'root-zulu',
    'root-umlaut',
    'root-private-use',
    'root-emoji',
    'stable-second',
    'stable-first',
  ]);
  assert.deepEqual(hydrated.tree[0].children.map((node) => node.id), [
    'child-alpha',
    'child-zulu',
  ]);
  assert.deepEqual(hydrated.tree[0].entries.map((item) => item.id), [
    'entry-first',
    'entry-zulu',
    'entry-umlaut',
    'stable-entry-second',
    'stable-entry-first',
  ]);
  assert.strictEqual(hydrated.tree[0].entries[0], entries[4]);
});

test('folder focus selects the original subtree by ID and preserves authored order', () => {
  const folders = [
    folder('archive', 'Archive', 0),
    folder('old-prelims', 'Prelims', 0, 'archive'),
    folder('math', 'Math', 1),
    folder('prelims', 'Prelims', 0, 'math'),
    folder('rings', 'Rings', 1, 'prelims'),
    folder('groups', 'Groups', 0, 'prelims'),
  ];
  const entries = [
    entry('later', 'prelims', 'Later', 1),
    entry('earlier', 'prelims', 'Earlier', 0),
    entry('sylow', 'groups', 'Sylow', 0),
    entry('archived', 'old-prelims', 'Archived', 0),
  ];
  const tree = buildLibraryTree(folders, entries);

  const focused = findFolderNode(tree, 'prelims');
  assert.strictEqual(focused, tree[1].children[0]);
  assert.deepEqual(focused.entries.map((item) => item.id), ['earlier', 'later']);
  assert.deepEqual(focused.children.map((child) => child.id), ['groups', 'rings']);
  assert.deepEqual(focused.children[0].entries, [entries[2]]);
});

test('folder focus follows a moved or renamed empty folder and detects its removal', () => {
  const parent = folder('course', 'Course', 0);
  const original = folder('prelims', 'Prelims', 1);
  const tree = buildLibraryTree([parent, original], []);
  const focusedId = findFolderNode(tree, original.id).id;

  const moved = { ...original, name: 'Final practice', parent_id: parent.id };
  const next = buildLibraryTree([parent, moved], []);
  assert.strictEqual(findFolderNode(next, focusedId), next[0].children[0]);
  assert.equal(findFolderNode(buildLibraryTree([parent], []), focusedId), null);
  assert.equal(findFolderNode([], focusedId), null);
});

test('hydration preserves a full bootstrap tree supplied by the server', () => {
  const folders = [folder('root', 'Root', 0)];
  const entries = [entry('entry', 'root', 'Entry', 0)];
  const tree = buildLibraryTree(folders, entries);
  const hydrated = hydrateBootstrap({ ...compactPayload(folders, entries), tree });

  assert.strictEqual(hydrated.tree, tree);
});

test('folder updates preserve entries and unaffected tree identities', () => {
  const folders = [
    folder('root', 'Root', 0),
    folder('target', 'Target', 0, 'root'),
    folder('sibling', 'Sibling', 1, 'root'),
    folder('other-root', 'Other root', 1),
  ];
  const entries = [entry('target-entry', 'target', 'Target entry', 0)];
  const snapshot = hydrateBootstrap(compactPayload(folders, entries));
  const rootBefore = snapshot.tree[0];
  const targetBefore = rootBefore.children[0];
  const siblingBefore = rootBefore.children[1];
  const otherRootBefore = snapshot.tree[1];
  const updatedFolder = { ...folders[1], review_enabled: false };

  const updated = updateBootstrapFolder(snapshot, updatedFolder);

  assert.notStrictEqual(updated, snapshot);
  assert.notStrictEqual(updated.folders, snapshot.folders);
  assert.strictEqual(updated.folders[0], snapshot.folders[0]);
  assert.equal(updated.folders[1].review_enabled, false);
  assert.strictEqual(updated.entries, snapshot.entries);
  assert.notStrictEqual(updated.tree, snapshot.tree);
  assert.notStrictEqual(updated.tree[0], rootBefore);
  assert.notStrictEqual(updated.tree[0].children[0], targetBefore);
  assert.equal(updated.tree[0].children[0].review_enabled, false);
  assert.strictEqual(updated.tree[0].children[0].entries, targetBefore.entries);
  assert.strictEqual(updated.tree[0].children[0].children, targetBefore.children);
  assert.strictEqual(updated.tree[0].children[1], siblingBefore);
  assert.strictEqual(updated.tree[1], otherRootBefore);
  assert.strictEqual(updated.review, snapshot.review);
  assert.strictEqual(updated.git, snapshot.git);
});

test('an update for an unknown folder preserves the complete snapshot identity', () => {
  const folders = [folder('root', 'Root', 0)];
  const snapshot = hydrateBootstrap(compactPayload(folders, []));

  assert.strictEqual(
    updateBootstrapFolder(snapshot, folder('missing', 'Missing', 0)),
    snapshot,
  );
});

test('entry preferences update the tree without changing folder preferences or order', async () => {
  const { updateBootstrapEntryReview, entryReviewStatus } = await import('../lib/library-tree.ts');
  const folders = [folder('parent', 'Parent', 0), folder('child', 'Child', 0, 'parent')];
  const entries = [entry('one', 'child', 'One', 0), entry('two', 'child', 'Two', 1)];
  const original = hydrateBootstrap(compactPayload(folders, entries));
  const updated = updateBootstrapEntryReview(original, 'one', false);
  assert.equal(updated.tree[0].children[0].entries[0].review_enabled, false);
  assert.deepEqual(updated.folders, original.folders);
  assert.deepEqual(updated.entries.map((item) => item.id), ['one', 'two']);
  assert.equal(original.entries[0].review_enabled, undefined);
  assert.equal(entryReviewStatus(updated.entries[0], folders), 'Excluded from review');
  assert.equal(entryReviewStatus(entries[0], folders), 'Included in review');
  assert.equal(entryReviewStatus(entries[0], [{ ...folders[0], review_enabled: false }, folders[1]]), 'Paused by folder: Parent');
  assert.equal(entryReviewStatus({ ...entries[0], kind: 'pb', review_modes: [] }, folders), 'Needs a solution before review');
});

test('entry preferences preserve unrelated tree branches and unchanged snapshots', () => {
  const folders = [folder('root', 'Root', 0), folder('child', 'Child', 0, 'root'), folder('sibling', 'Sibling', 1, 'root'), folder('other', 'Other', 1)];
  const entries = [entry('one', 'child', 'One', 0), entry('two', 'child', 'Two', 1), entry('three', 'sibling', 'Three', 0)];
  const original = hydrateBootstrap(compactPayload(folders, entries));
  const updated = updateBootstrapEntryReview(original, 'one', false);

  assert.strictEqual(updated.folders, original.folders);
  assert.strictEqual(updated.tree[1], original.tree[1]);
  assert.strictEqual(updated.tree[0].children[1], original.tree[0].children[1]);
  assert.strictEqual(updated.tree[0].entries, original.tree[0].entries);
  assert.strictEqual(updated.tree[0].children[0].children, original.tree[0].children[0].children);
  assert.strictEqual(updated.tree[0].children[0].entries[1], entries[1]);
  assert.strictEqual(updated.tree[0].children[0].entries[0], updated.entries[0]);
  assert.strictEqual(updateBootstrapEntryReview(updated, 'one', false), updated);
  assert.strictEqual(updateBootstrapEntryReview(updated, 'missing', false), updated);
});

test('proof inclusion is independent of item inclusion and preserves review capabilities and content', () => {
  const folders = [folder('root', 'Root', 0), folder('child', 'Child', 0, 'root'), folder('other', 'Other', 1)];
  const theorem = {
    ...entry('theorem', 'child', 'Theorem', 0),
    kind: 'th',
    review_enabled: true,
    review_modes: ['statement', 'proof-plan'],
    supplements: [{ id: 'proof', kind: 'pf', main: true, subtag: null, content: 'The full proof.' }],
  };
  const unrelated = entry('definition', 'other', 'Definition', 0);
  const original = hydrateBootstrap(compactPayload(folders, [theorem, unrelated]));
  const changed = updateBootstrapEntryReview(original, theorem.id, false, 'proof_review_enabled');

  assert.equal(changed.entries[0].proof_review_enabled, false);
  assert.equal(changed.entries[0].review_enabled, true);
  assert.equal(entryReviewStatus(changed.entries[0], folders), 'Statement only');
  assert.equal(proofReviewAvailable(changed.entries[0]), true, 'preference does not remove the available proof task');
  assert.strictEqual(changed.entries[0].review_modes, theorem.review_modes);
  assert.strictEqual(changed.entries[0].supplements, theorem.supplements);
  assert.equal(changed.entries[0].supplements[0].content, 'The full proof.');
  assert.strictEqual(changed.entries[0].formulations, theorem.formulations);
  assert.strictEqual(changed.folders, original.folders);
  assert.strictEqual(changed.tree[1], original.tree[1]);
  assert.strictEqual(changed.entries[1], unrelated);
  assert.strictEqual(changed.tree[0].children[0].entries[0], changed.entries[0]);
  assert.equal(original.entries[0].proof_review_enabled, undefined, 'the pre-request snapshot remains valid for rollback');

  const paused = updateBootstrapEntryReview(changed, theorem.id, false);
  assert.equal(paused.entries[0].proof_review_enabled, false);
  assert.equal(entryReviewStatus(paused.entries[0], folders), 'Excluded from review');
  const resumed = updateBootstrapEntryReview(paused, theorem.id, true);
  assert.equal(entryReviewStatus(resumed.entries[0], folders), 'Statement only');
  const proofResumed = updateBootstrapEntryReview(resumed, theorem.id, true, 'proof_review_enabled');
  assert.equal(entryReviewStatus(proofResumed.entries[0], folders), 'Included in review');
  assert.deepEqual(proofResumed.entries[0].review_modes, ['statement', 'proof-plan']);
});

test('proof review defaults to included and respects theorem capability and folder pauses', () => {
  const folders = [folder('root', 'Root', 0), folder('child', 'Child', 0, 'root')];
  const theorem = { ...entry('theorem', 'child', 'Theorem', 0), kind: 'th', review_modes: ['statement', 'proof-plan'] };
  const definition = entry('definition', 'child', 'Definition', 1);
  const snapshot = hydrateBootstrap(compactPayload(folders, [theorem, definition]));

  assert.equal(proofReviewAvailable(theorem), true);
  assert.equal(entryReviewStatus(theorem, folders), 'Included in review');
  assert.strictEqual(updateBootstrapEntryReview(snapshot, theorem.id, true, 'proof_review_enabled'), snapshot);
  assert.strictEqual(updateBootstrapEntryReview(snapshot, 'missing', false, 'proof_review_enabled'), snapshot);
  assert.strictEqual(updateBootstrapEntryReview(snapshot, definition.id, false, 'proof_review_enabled'), snapshot);
  assert.equal(proofReviewAvailable(definition), false);
  assert.equal(proofReviewAvailable({ ...theorem, review_modes: ['statement'] }), false);
  assert.equal(entryReviewStatus({ ...theorem, proof_review_enabled: false }, [{ ...folders[0], review_enabled: false }, folders[1]]), 'Paused by folder: Root');

  const optedOut = updateBootstrapEntryReview(snapshot, theorem.id, false, 'proof_review_enabled');
  assert.strictEqual(updateBootstrapEntryReview(optedOut, theorem.id, false, 'proof_review_enabled'), optedOut);
});

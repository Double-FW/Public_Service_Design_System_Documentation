import fs from 'node:fs';
import path from 'node:path';

const read = file => fs.readFileSync(file, 'utf8');
const target = 'guidance/identifier-register.json';
const pilot = JSON.parse(read('guidance/principles/identifier-register.json'));
const records = new Map(pilot.records.map(record => [record.id, record]));
const seen = new Set();
const links = JSON.parse(read('guidance/test-requirements.json'));
const outcomes = new Set(Object.values(links));

function documents(directory) {
  return fs.readdirSync(directory, {withFileTypes: true}).flatMap(entry => {
    const file = path.join(directory, entry.name);
    if (entry.isDirectory()) return documents(file);
    return file.endsWith('.md') ? [file] : [];
  });
}

function add(record) {
  if (seen.has(record.id) || (records.has(record.id) && !record.id.startsWith('PSDS-DOC-'))) throw Error('Duplicate identifier: ' + record.id);
  seen.add(record.id);
  records.set(record.id, record);
}

for (const file of ['README.md', 'AGENTS.md', ...documents('guidance')]) {
  const body = read(file);
  const ids = [...body.matchAll(/^Document ID: `(PSDS-DOC-\d+)`$/gm)];
  if (ids.length !== 1) throw Error('Expected one document ID in ' + file);
  const doc = ids[0][1];
  add({id: doc, title: body.match(/^# (.+)$/m)[1], path: file});
  for (const line of body.split('\n')) {
    const markers = [...line.matchAll(/<a id="([^"]+)"><\/a>`(PSDS-(?:TEST|REQ)-\d+)` /g)];
    for (const marker of markers) {
      const [, anchor, id] = marker;
      if (anchor !== id.toLowerCase()) throw Error('Incorrect anchor for ' + id);
      const text = line.slice(marker.index + marker[0].length).replace(/<a id="[^"]+"><\/a>`PSDS-REQ-\d+` /g, '');
      const title = (text.match(/^\*\*(.+?)\*\*/)?.[1] ?? text.split('|')[0]).trim();
      const record = {id, title, document_id: doc, path: file, anchor};
      if (outcomes.has(id)) record.status = 'Expected outcome for this check';
      if (links[id]) record.verifies = links[id];
      add(record);
    }
  }
}

function requireKind(id, kind) {
  if (!records.has(id) || !id.startsWith('PSDS-' + kind + '-')) {
    throw Error('Unresolved ' + kind + ' reference: ' + id);
  }
}

for (const [test, requirement] of Object.entries(links)) {
  requireKind(test, 'TEST');
  requireKind(requirement, 'REQ');
}
for (const record of records.values()) {
  if (record.verifies) requireKind(record.verifies, 'REQ');
  if (record.document_id) requireKind(record.document_id, 'DOC');
}
const decisions = JSON.parse(read('guidance/principles/governance-map.json')).records;
for (const decision of decisions) {
  const references = [
    {document_id: decision.source_document_id, path: decision.source_path, heading: decision.source_heading},
    ...decision.related_guides
  ];
  for (const ref of references) {
    requireKind(ref.document_id, 'DOC');
    const file = records.get(ref.document_id).path;
    const headings = read(file).split('\n').map(line => line.match(/^#{1,6} (.+)$/)?.[1]);
    if (file !== ref.path || !headings.includes(ref.heading)) throw Error('Stale source: ' + ref.path);
  }
  for (const id of decision.requirement_ids) requireKind(id, 'REQ');
}
for (const baseline of [target, ...process.argv.slice(2).filter(arg => arg !== '--check')]) {
  if (baseline === target && !fs.existsSync(target)) continue;
  for (const previous of JSON.parse(read(baseline)).records) {
    const current = records.get(previous.id);
    if (!current || (previous.verifies && previous.verifies !== current.verifies)) {
      throw Error('Published ID or relationship changed: ' + previous.id);
    }
  }
}
const ordered = [...records.values()].sort((a, b) => a.id.localeCompare(b.id, 'en'));
const output = JSON.stringify({schema_version: '1.0', records: ordered}, null, 2) + '\n';
if (process.argv.includes('--check')) {
  if (read(target) !== output) throw Error('Regenerate ' + target);
} else {
  fs.writeFileSync(target, output);
}

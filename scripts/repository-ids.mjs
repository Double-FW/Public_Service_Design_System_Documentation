import fs from 'node:fs';
import path from 'node:path';

const read = file => fs.readFileSync(file, 'utf8');
const target = 'guidance/identifier-register.json';
const pilot = JSON.parse(read('guidance/principles/identifier-register.json'));
const records = new Map(pilot.records.map(record => [record.id, record]));
const seen = new Set();

function documents(directory) {
  return fs.readdirSync(directory, {withFileTypes: true}).flatMap(entry => {
    const file = path.join(directory, entry.name);
    if (entry.isDirectory()) return documents(file);
    return file.endsWith('.md') ? [file] : [];
  });
}

function add(record) {
  if (seen.has(record.id)) throw Error('Duplicate identifier: ' + record.id);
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
    const requirement = markers.find(match => match[2].startsWith('PSDS-REQ'));
    for (const marker of markers) {
      const [, anchor, id] = marker;
      if (anchor !== id.toLowerCase()) throw Error('Incorrect anchor for ' + id);
      const text = line.slice(marker.index + marker[0].length).replace(/<a id="[^"]+"><\/a>`PSDS-REQ-\d+` /g, '');
      const title = (text.match(/^\*\*(.+?)\*\*/)?.[1] ?? text.split('|')[0]).trim();
      const record = {id, title, document_id: doc, path: file, anchor};
      if (requirement && markers.length === 2) {
        if (id === requirement[2]) record.status = 'Expected outcome for this check';
        else record.verifies = requirement[2];
      }
      add(record);
    }
  }
}

for (const record of records.values()) {
  if (record.verifies && !records.has(record.verifies)) throw Error('Missing target for ' + record.id);
}
if (fs.existsSync(target)) {
  for (const previous of JSON.parse(read(target)).records) {
    if (!records.has(previous.id)) throw Error('Published identifier removed: ' + previous.id);
  }
}
const ordered = [...records.values()].sort((a, b) => a.id.localeCompare(b.id, 'en'));
const output = JSON.stringify({schema_version: '1.0', records: ordered}, null, 2) + '\n';
if (process.argv.includes('--check')) {
  if (read(target) !== output) throw Error('Regenerate ' + target);
} else {
  fs.writeFileSync(target, output);
}

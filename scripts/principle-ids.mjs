import fs from 'node:fs';

function generate(files,map){const records={};function add(id,entry){if(records[id])throw Error("Duplicate "+id);records[id]={id,...entry}}
for(const [path,body] of Object.entries(files)){const doc=body.match(/^Document ID: `([^`]+)`$/m)?.[1];if(!doc)throw Error("Missing document ID in "+path);add(doc,{title:body.split("\n")[0].slice(2),path});const parts=body.split(/^#### (PSDS-(?:REQ|TEST)-\d{4}) (.+)$/m);for(let i=1;i<parts.length;i+=3){const [id,title,section]=parts.slice(i,i+3);add(id,{title,path,document_id:doc,anchor:(id+" "+title).toLowerCase().replaceAll(" ","-")});if(id.includes("-TEST-"))records[id].verifies=section.match(/Verifies `(PSDS-REQ-\d{4})`/)[1]}}
for(const d of map.records){const doc=records[d.source_document_id];if(!files[doc.path].split("\n").includes("## "+d.source_heading))throw Error("Missing decision heading");add(d.id,{title:d.decision,path:doc.path,document_id:doc.id,anchor:d.source_heading.toLowerCase().replaceAll(" ","-")});for(const id of d.requirement_ids)records[id].decision_id=d.id}
for(const r of Object.values(records))if(r.verifies&&!records[r.verifies])throw Error("Missing requirement "+r.verifies);return {schema_version:"1.0",records:Object.keys(records).sort().map(k=>records[k])}}

const dir = 'guidance/principles';
const read = path => fs.readFileSync(path, 'utf8');
const files = Object.fromEntries(fs.readdirSync(dir).filter(name => name.endsWith('.md')).map(name => { const path = dir + '/' + name; return [path, read(path)]; }));
const register = generate(files, JSON.parse(read(dir + '/governance-map.json')));
const target = dir + '/identifier-register.json';
const result = JSON.stringify(register, null, 2) + '\n';
if (fs.existsSync(target)) {
  const ids = new Set(register.records.map(record => record.id));
  for (const previous of JSON.parse(read(target)).records) {
    if (!ids.has(previous.id)) throw Error('Published identifier removed: ' + previous.id);
  }
}
if (process.argv.includes('--check')) {
  if (read(target) !== result) throw Error('Regenerate ' + target);
} else {
  fs.writeFileSync(target, result);
}

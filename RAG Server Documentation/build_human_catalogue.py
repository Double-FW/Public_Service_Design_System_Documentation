"""Generate a human navigation view from the existing identifier register."""
from pathlib import Path
from collections import defaultdict
from urllib.parse import quote
import argparse,json,re
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(__file__).resolve().parent/'Human_Readable_Catalogue'
GROUPS={'components':'Components','patterns':'Service patterns','principles':'Principles and methods','templates':'Templates','utilities':'Utilities','vendor-procurement':'Procurement','internal-delivery':'Internal delivery','repository':'Repository routes'}
def group(path):
    parts=path.split('/')
    return parts[1] if len(parts)>2 and parts[1] in GROUPS else 'utilities' if path=='guidance/utilities.md' else 'repository'
def label(text):
    text=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',text)
    text=' '.join(text.split())
    if len(text)>200: text=text[:190].rsplit(' ',1)[0]+' … (excerpt; read source)'
    return text.replace('|',r'\|').replace('<','&lt;').replace('>','&gt;').replace('[','&#91;').replace(']','&#93;').replace(chr(96),'&#96;')
def link(record,display=None):
    path=record['path']; source=ROOT/path
    assert source.is_file(),path
    fragment=record.get('anchor')
    if fragment:
        content=source.read_text(encoding='utf-8')
        heading_slugs={re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in re.findall(r'^#{1,6} (.+)$',content,re.M)}
        assert fragment in heading_slugs or ('id="'+fragment+'"') in content or ("id='"+fragment+"'") in content,(record['id'],fragment)
    return f'[{display or record["id"]}](../../{quote(path,safe="/")}' + ('#'+fragment if fragment else '')+')'
def table(headers,rows):
    return ['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(row)+' |' for row in rows]+['']
def render():
    records=json.loads((ROOT/'guidance/identifier-register.json').read_text(encoding='utf-8'))['records']; byid={r['id']:r for r in records}
    assert len(byid)==len(records)
    docs=[x for x in records if x['id'].startswith('PSDS-DOC-')]
    req=[x for x in records if x['id'].startswith('PSDS-REQ-')]
    tests=[x for x in records if x['id'].startswith('PSDS-TEST-')]
    others=[x for x in records if x not in docs and x not in req and x not in tests]
    mapping=json.loads((ROOT/'guidance/test-requirements.json').read_text(encoding='utf-8'))
    registered={r['id']:r['verifies'] for r in tests if r.get('verifies')}
    assert all(registered.get(k)==v for k,v in mapping.items())
    assert all(byid[v].get('decision_id') for k,v in registered.items() if k not in mapping), 'Non-decision mapping missing'
    mapping=registered
    bydoc=defaultdict(list); reverse=defaultdict(list)
    for r in req+tests:
        assert r['document_id'] in byid and byid[r['document_id']]['path']==r['path']
        bydoc[r['document_id']].append(r)
    for t,r in mapping.items():
        assert r in byid and r.startswith('PSDS-REQ-');reverse[r].append(t)
    outputs={}; index=['# Public service design system catalogue','',
    'Human-readable navigation generated from the [identifier register](../../guidance/identifier-register.json) and [test-to-requirement mapping](../../guidance/test-requirements.json). Source guidance remains authoritative; this is not a second source, an assessment or evidence of conformance. Use the exact checkout revision, select applicable variants and read the complete source procedure and conditions. Titles are registered descriptions; long prose titles are marked as excerpts.','',
    f'Coverage: {len(docs)} document IDs, {len(req)} requirement IDs and {len(tests)} test IDs; {len(mapping)} tests have an explicit requirement relationship in the register (including decision-linked tests recorded separately from the mapping file) and {len(tests)-len(mapping)} do not. The register also contains {len(others)} named decision record(s), linked separately below. Requirements labelled “Expected outcome for this check” retain that classification; they are not additional normative requirements.','',
    '## Browse by context','']
    component_docs=[d for d in docs if group(d['path'])=='components']
    component_docs.sort(key=lambda d:d['title'].lower())
    group_pages=[]
    for key,name in GROUPS.items():
        selected=[d for d in docs if group(d['path'])==key]
        if key=='components':
            for i in range(0,len(component_docs),12):
                subset=component_docs[i:i+12]
                group_pages.append((f'components-{i//12+1}', f'Components: {subset[0]["title"]} to {subset[-1]["title"]}',subset))
        else: group_pages.append((key,name,selected))
    for key,name,selected in group_pages:
        if not selected: continue
        rr=sum(len([x for x in bydoc[d['id']] if x['id'].startswith('PSDS-REQ-')]) for d in selected)
        tt=sum(len([x for x in bydoc[d['id']] if x['id'].startswith('PSDS-TEST-')]) for d in selected)
        fn=key+'.md'
        index.append(f'- [{name}]({fn}) — {len(selected)} guides, {rr} requirement IDs, {tt} test IDs')
        lines=[f'# {name}','', '[Catalogue home](README.md). Guidance only; not test results. Read the full linked source for applicability, procedure, expected result and evidence conditions. A missing mapping is not a pass, failure or invented relationship.','',
        '## Guide directory','']
        for d in selected: lines.append(f'- [{label(d["title"])}](#'+d['id'].lower()+')')
        lines.append('')
        for d in selected:
            lines.extend([f'<a id="{d["id"].lower()}"></a>', f'## {label(d["title"])}', '', f'Document ID: {link(d)}.', ''])
            rlist=[r for r in bydoc[d['id']] if '-REQ-' in r['id']]
            tlist=[r for r in bydoc[d['id']] if '-TEST-' in r['id']]
            if rlist:
                lines.extend(['### Requirements and expected outcomes',''])
                lines.extend(table(['Source ID','Registered description','Classification in register','Explicitly linked test IDs'],[[link(r),label(r['title']),r.get('status','Requirement entry; no separate status recorded'),', '.join(link(byid[t]) for t in reverse[r['id']]) or 'No mapping recorded'] for r in rlist]))
            if tlist:
                lines.extend(['### Tests and checks',''])
                lines.extend(table(['Source ID','Registered check or expected result','Verifies'],[[link(t),label(t['title']),link(byid[t['verifies']]) if 'verifies' in t else 'No explicit requirement mapping'] for t in tlist]))
            if not rlist and not tlist: lines.extend(['No requirement or test IDs are registered against this guide. Read the source for its scope.',''])
        outputs[fn]='\n'.join(lines)
    index.extend(['','## Named decisions',''])
    for o in others: index.append(f'- {link(o)} — {label(o["title"])}. Decision record, not a requirement or check.')
    index.extend(['','## Verification and maintenance','','Record actual execution with the tested build, environment, supported variants, evidence and disposition. Use the [testing techniques](../../guidance/principles/testing-techniques.md), [component contract](../../guidance/templates/component-semantics-contract.md) and [agent instructions](../../AGENTS.md) to choose methods. No results are implied by inclusion in the catalogue.','',
    'Regenerate using python "RAG Server Documentation/build_human_catalogue.py"; use --check to detect drift, including changes to mappings or source anchors. This view is outside source selection and dataset export.',''])
    outputs['README.md']='\n'.join(index)
    return outputs
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');args=ap.parse_args()
    outputs=render()
    if args.check:
        assert {p.name for p in OUT.glob('*.md')}==set(outputs),'Unexpected/missing catalogue pages'
        for fn,body in outputs.items(): assert (OUT/fn).read_text(encoding='utf-8')==body,fn
        print('Catalogue matches all current register IDs, links and mappings.')
    else:
        OUT.mkdir(exist_ok=True)
        for fn,body in outputs.items(): (OUT/fn).write_text(body,encoding='utf-8')

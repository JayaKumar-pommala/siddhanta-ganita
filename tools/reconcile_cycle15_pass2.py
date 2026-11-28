"""One-time Revision 6 -> Revision 7. Retain original historical gate states."""
import csv,json,collections,copy
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data';P=R/'shared/dossiers/master-ledger'
def read(name):
 with (D/name).open() as f:return list(csv.DictReader(f))
x=json.loads((P/'MASTER_TASK_LEDGER.json').read_text());assert x['revision']==6
old=collections.Counter(t['status'] for t in x['tasks']);by={t['id']:t for t in x['tasks']}; changes=[]
checks=collections.Counter(r['id'] for r in read('cycle15_r7_formula_checks.csv') if r['result']=='PASS')
subcases=collections.Counter(r['parent'] for r in read('cycle15_r7_example_subcases.csv') if r['result']=='PASS')
mapping=read('cycle15_r7_formula_mapping.csv');assert len(mapping)==233
assert subcases=={'E-013-01':2,'E-118-01':18,'E-120-01':18,'E-123-01':3}
def update(i,status,evidence,reason):
 t=by[i];before=copy.deepcopy(t);t['status']=status;t['evidence']+='; '+evidence;t['updated']='2026-11-28';changes.append({'revision':7,'id':i,'old':before,'new':copy.deepcopy(t),'reason':reason})
for row in mapping:
 i=row['id'];t=by[i];assert t['status']=='PENDING'
 n=checks[i];ev=f"data/cycle15_r7_formula_mapping.csv [{i}]: {row['classification']} {row['targets']}"
 if n:ev+=f'; {n} passing formula-specific checks in data/cycle15_r7_formula_checks.csv'
 update(i,'PARTIAL' if n else t['status'],ev,'Arithmetic or mapping evidence only; independent source, variants, conditions and original example equivalence not certified.')
for i,n in subcases.items():
 assert by[i]['status']=='PARTIAL'
 update(i,'COMPLETE',f'data/cycle15_r7_example_subcases.csv: {n} separately identified original numerical outputs, all passed','Complete arithmetic reproduction of the identified working-source example group; historical gates unchanged; split records stored in child register, not counted again in master ledger.')
for i,ev in [('P02','233 mappings classified; 210 callable candidates; 84 entries with 430 formula-specific checks, none fully historically certified'),('P03','41 individually identified original numeric results across four completed example groups'),('P04','Eight new functions, seven new unit tests, 186 total tests passed')]:update(i,by[i]['status'],ev,'Second-pass working evidence.')
x['revision']=7;x['history'].extend(changes);(P/'MASTER_TASK_LEDGER.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
with (P/'MASTER_TASK_LEDGER.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(x['tasks'][0]));w.writeheader();w.writerows(x['tasks'])
new=collections.Counter(t['status'] for t in x['tasks']);cycle=collections.Counter(t['status'] for t in x['tasks'] if t['cycle']=='15');report={'revision':7,'prior_counts':dict(old),'counts':dict(new),'cycle15_counts':dict(cycle),'changed_records':len(changes),'formula_classification':dict(collections.Counter(r['classification'] for r in mapping)),'formula_entries_with_checks':len(checks),'formula_checks':sum(checks.values()),'example_groups_completed':len(subcases),'split_example_results':sum(subcases.values()),'regression_tests':186,'documentation_checks':45,'historical_gate_promotions':0}
(D/'cycle15_r7_validation.json').write_text(json.dumps(report,indent=2)+'\n')
with (P/'MASTER_TASK_LEDGER.md').open('a') as f:f.write('\n\n## Revision 7 — Cycle 15 formula-specific pass\n\n'+'\n'.join(f'- {k}: {old[k]} → {new[k]}' for k in ['COMPLETE','PARTIAL','PENDING','BLOCKED','N/A'])+'\n\nSee `data/cycle15_r7_validation.json` and `research/lilavati/CYCLE15_PASS2.md`. No historical gate promotions.\n')
print(json.dumps(report,indent=2))

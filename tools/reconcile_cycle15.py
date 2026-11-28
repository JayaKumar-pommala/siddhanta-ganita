"""One-time R5 -> R6 reconciliation. No historical gate auto-promotion."""
import csv,json,collections,copy
from pathlib import Path
R=Path(__file__).resolve().parents[1]; P=R/'shared/dossiers/master-ledger'; D=R/'data'
def read(p):
    with p.open(encoding='utf-8') as f:return list(csv.DictReader(f))
x=json.loads((P/'MASTER_TASK_LEDGER.json').read_text()); assert x['revision']==5
old=collections.Counter(t['status'] for t in x['tasks']);by={t['id']:t for t in x['tasks']}; records=read(D/'cycle15_exact_examples.csv'); inventory={r['id']:r for r in read(D/'cycle13_example_inventory.csv')}; changes=[]
# Single-output or single mathematically defined problem groups; larger compound
# layouts remain PARTIAL until their child records are split and reconciled.
single={'E-050-01','E-057-01','E-059-01','E-097-01','E-215-01','E-218-01','E-224-01','E-226-01','E-235-01','E-237-01','E-267-01'}
def update(i,status,ev,reason):
    t=by[i]; before=copy.deepcopy(t);t['status']=status;t['evidence']+='; '+ev;t['updated']='2026-11-28'; changes.append({'revision':6,'id':i,'old':before,'new':copy.deepcopy(t),'reason':reason})
for r in records:
    i=r['example_ids']
    if not i:continue
    assert i in by and r['result']=='PASS' and r['source']
    assert by[i]['status']=='PENDING'
    complete=inventory[i]['kind']=='example_subcase' or i in single
    update(i,'COMPLETE' if complete else 'PARTIAL',f"{r['source']}; data/cycle15_exact_examples.csv [{i}]: {r['case']}; result {r['actual']}", 'Exact identified arithmetic only; historical gates unchanged.' if complete else 'Exact selected outputs pass; split and reconcile all component records before closure.')
for parent in sorted({r['example_ids'].rsplit('-',1)[0] for r in records if len(r['example_ids'].split('-'))==4}):
    if parent in by and by[parent]['status']=='PENDING':update(parent,'PARTIAL','data/cycle15_exact_examples.csv: explicit child arithmetic checks','Parent group retained open for exhaustive inventory.')
for i,e in [('P02','233 register entries crosswalked; 70 have resolved callable candidates; independent formula-level verification open'),('P03','47 source-linked check records; 43 existing historical example IDs tested; see data/cycle15_exact_examples.csv'),('P04','Two new decimal layout functions; 179 regression tests, 45 documentation examples, 56503 targeted assertions')]:update(i,by[i]['status'],e,'Working progress only; acceptance not yet fully met.')
x['revision']=6;x['history'].extend(changes);(P/'MASTER_TASK_LEDGER.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (P/'MASTER_TASK_LEDGER.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(x['tasks'][0]));w.writeheader();w.writerows(x['tasks'])
new=collections.Counter(t['status'] for t in x['tasks']);cycle=collections.Counter(t['status'] for t in x['tasks'] if t['cycle']=='15');print(old,new,cycle,len(changes))
report={'revision':6,'prior_counts':dict(old),'counts':dict(new),'cycle15_counts':dict(cycle),'changed_records':len(changes),'new_complete':new['COMPLETE']-old['COMPLETE'],'new_partial':new['PARTIAL']-old['PARTIAL'],'targeted_assertions':56503,'regression_tests':179,'documentation_checks':45,'source_linked_checks':47,'example_ids_tested':43,'formula_crosswalk':233,'historical_gate_promotions':0}
(D/'cycle15_validation.json').write_text(json.dumps(report,indent=2)+'\n')
with (P/'MASTER_TASK_LEDGER.md').open('a',encoding='utf-8') as f:f.write('\n\n## Revision 6 — Cycle 15 first execution\n\n'+ '\n'.join(f'- {k}: {old[k]} → {new[k]}' for k in ['COMPLETE','PARTIAL','PENDING','BLOCKED','N/A'])+ '\n\nSee `data/cycle15_validation.json` and `research/lilavati/CYCLE15_AUDIT.md`. Historical gates unchanged.\n')

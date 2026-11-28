import csv,json,collections,copy
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data';P=R/'shared/dossiers/master-ledger'
def read(name):
 with (D/name).open() as f:return list(csv.DictReader(f))
def write(name,rows):
 with (D/name).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
x=json.loads((P/'MASTER_TASK_LEDGER.json').read_text());assert x['revision']==8
old=collections.Counter(t['status'] for t in x['tasks']);by={t['id']:t for t in x['tasks']};changes=[]
check=json.loads((D/'cycle15_r9_checks.json').read_text());examples=collections.Counter(r['parent'] for r in read('cycle15_r9_examples.csv'))
def upd(i,status,evidence,reason):
 t=by[i];before=copy.deepcopy(t);t['status']=status;t['evidence']+='; '+evidence;t['updated']='2026-11-28';changes.append({'revision':9,'id':i,'old':before,'new':copy.deepcopy(t),'reason':reason})
for i,n in examples.items():
 assert by[i]['status'] in ('PENDING','PARTIAL');upd(i,'COMPLETE',f'data/cycle15_r9_examples.csv [{i}]: {n} verified subchecks','Working arithmetic reproduction only; textual gates remain separate.')
upd('E-211-01','PARTIAL','data/cycle15_r9_chord_discrepancy.csv: all nine outputs compared under two profiles','Rounding discrepancy remains; no adopted emendation.')
upd('Z47-2','PARTIAL','src/zero_retained.py; data/cycle15_r9_checks.json: restored example 63 from 14','Bounded retained-history example only; full scope pending.')
conditions=[('FR-113','Positive integer nonsquare D; valid positive roots; |k|=2,4; exact scale divisions','Derived square/cube scaling and exact invariant','Legacy optional shortcut, no universal minimality'),('FR-087','SS table J; H positive; 3 sign arcs, fixed reference cycle','3.42b–43 scale and successive differences','Received rounding unresolved; 3.44 remains default'),('FR-089','Caller-chosen positive globe diameter; checklist only','Six construction stages indexed','Ring dimensions, star coordinates and physical test unresolved'),('FR-151','Retained quantity and prescribed own-share/scale history only','LIL 45–47 example 14→63','Not 0/0 or general zero-divisor arithmetic'),('FR-222','Source operation not yet determinate','Printed p.78 apparatus 420–421 reviewed','No production formula; direct folios pending')]
write('cycle15_r9_condition_review.csv',[dict(id=i,conditions=c,derivation=d,limitation=l,evidence='research/lilavati/CYCLE15_PASS4.md') for i,c,d,l in conditions])
for i,c,d,l in conditions:
 upd(i,'PARTIAL' if i!='FR-222' else by[i]['status'],'data/cycle15_r9_condition_review.csv; research/lilavati/CYCLE15_PASS4.md',l)
for i,ev in [('P02','Five targeted condition reviews; 226 formula entries with some arithmetic coverage; full audit open'),('P03','19 more historical example groups; E-211 rounding discrepancy preserved; retained zero example replayed'),('P04','Optional small-offset branch, reference rising derivation, retained zero trace and construction checklist; 195 regression tests')]:upd(i,by[i]['status'],ev,'Pass 4 evidence.')
assert all(z['old']['category']!='historical_gate' for z in changes)
workers=[]
for n,scope,ev,lim in [(1,'Small-offset completion','data/cycle15_r9_chakravala_comparison.csv','Derived schedule, not complete historical proof'),(2,'Instrument construction','src/instrument_plan.py','Checklist only; physical geometry open'),(3,'Reference rising','data/cycle15_r9_checks.json','Rounded received profile retained'),(4,'Retained zero','src/zero_retained.py','Bounded trace, no ordinary zero division'),(5,'Original example groups','data/cycle15_r9_examples.csv','19 groups; remaining special cases open'),(6,'Formula conditions and consolidation','data/cycle15_r9_condition_review.csv','Five targeted entries; not full 233-entry historical audit'),(7,'Paramesvara variant review','research/collation/PCL_CYCLE_10.md','Existing evidence reviewed; no new direct manuscript')]:
 workers.append(dict(worker=f'C15-P4-W{n:02}',scope=scope,execution='COMPLETE',checks=check['assertions'].get(f'W{n:02}',0),research_scope='PARTIAL',evidence=ev,limitation=lim))
write('cycle15_r9_worker_register.csv',workers)
# Preserve old mapping, append current evidence.
mapping=read('cycle15_r8_formula_mapping.csv')
for r in mapping:
 i=r['id'];r['pass4_evidence']={ 'FR-113':'chakravala.small_kshepa_completion','FR-087':'astronomy_math.reference_rising_derived','FR-151':'zero_retained.solve_retained_example','FR-089':'instrument_plan.globe_construction_plan (checklist only)','FR-222':'Unresolved; no API'}.get(i,'')
 if i=='FR-151':r['arithmetic_coverage']='TESTED_BOUNDED_TRACE'
write('cycle15_r9_formula_mapping.csv',mapping)
x['revision']=9;x['history'].extend(changes);(P/'MASTER_TASK_LEDGER.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
with (P/'MASTER_TASK_LEDGER.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(x['tasks'][0]));w.writeheader();w.writerows(x['tasks'])
new=collections.Counter(t['status'] for t in x['tasks']);cycle=collections.Counter(t['status'] for t in x['tasks'] if t['cycle']=='15');remaining=[dict(id=t['id'],status=t['status'],task=t['task']) for t in x['tasks'] if t['category']=='historical_example' and t['status']!='COMPLETE'];report={'revision':9,'prior_counts':dict(old),'counts':dict(new),'cycle15_counts':dict(cycle),'changed_records':len(changes),'checks':check,'remaining_historical_examples':remaining,'regression_tests':195,'documentation_checks':45,'cumulative_formula_entries_with_arithmetic_coverage':226,'historical_gate_promotions':0,'workers':workers}
(D/'cycle15_r9_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
with (P/'MASTER_TASK_LEDGER.md').open('a') as f:f.write('\n\n## Revision 9 — Cycle 15 fourth pass\n\n'+'\n'.join(f'- {k}: {old[k]} → {new[k]}' for k in ['COMPLETE','PARTIAL','PENDING','BLOCKED','N/A'])+'\n\nSee `data/cycle15_r9_validation.json`, `data/cycle15_r9_worker_register.csv` and `research/lilavati/CYCLE15_PASS4.md`. No historical gate promotions.\n')
print(json.dumps(report,ensure_ascii=False,indent=2))

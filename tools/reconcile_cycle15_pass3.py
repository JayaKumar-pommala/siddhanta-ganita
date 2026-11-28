"""One-time Revision 7 -> 8. No historical gate promotions."""
import csv,json,collections,copy
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data';P=R/'shared/dossiers/master-ledger'
def read(name):
 with (D/name).open() as f:return list(csv.DictReader(f))
def write(name,rows):
 with (D/name).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
x=json.loads((P/'MASTER_TASK_LEDGER.json').read_text());assert x['revision']==7
old=collections.Counter(t['status'] for t in x['tasks']);by={t['id']:t for t in x['tasks']};changes=[]
r7=collections.Counter(r['id'] for r in read('cycle15_r7_formula_checks.csv'));r8rows=read('cycle15_r8_formula_checks.csv');r8=collections.Counter(r['id'] for r in r8rows);examples=collections.Counter(r['parent'] for r in read('cycle15_r8_example_subcases.csv'));assert not set(r7)&set(r8)
def update(i,status,evidence,reason):
 t=by[i];before=copy.deepcopy(t);t['status']=status;t['evidence']+='; '+evidence;t['updated']='2026-11-28';changes.append({'revision':8,'id':i,'old':before,'new':copy.deepcopy(t),'reason':reason})
newapis={'FR-065':'astronomy_math.ksitijya','FR-066':'astronomy_math.chara_from_ksitijya','FR-076':'astronomy_math.manda_periphery','FR-112':'chakravala.bhavana_difference'}
remaining=[];mapping=[]
for row in read('cycle15_r7_formula_mapping.csv'):
 i=row['id'];n=r8[i];row['pass3_new_callable']=newapis.get(i,'');row['pass2_checks']=r7[i];row['pass3_checks']=n
 row['arithmetic_coverage']='TESTED' if r7[i] or n else 'NOT_EXECUTED'
 if n:
  assert by[i]['status']=='PENDING';update(i,'PARTIAL',f'data/cycle15_r8_formula_checks.csv [{i}]: {n} checks passed; '+newapis.get(i,''),'Working arithmetic/implementation checks; source conditions, historical variants and independent textual verification still open.')
 if not r7[i] and not n:remaining.append({'id':i,'classification':row['classification'],'basis':row['register_cells'],'next_action':'Separate validation-only reference' if row['classification']=='REFERENCE_ONLY' else 'Retain textual profile, no unrestricted API' if row['classification']=='TEXTUAL_PROFILE_ONLY' else 'Acquire sufficient textual/construction evidence before implementation'})
 mapping.append(row)
for i,n in examples.items():
 assert by[i]['status'] in ('PENDING','PARTIAL');update(i,'COMPLETE',f'data/cycle15_r8_example_subcases.csv: {n} working-source numerical outputs passed','Arithmetic reproduction only; textual discrepancies and historical gates unchanged.')
for i,ev in [('P02','225/233 formula entries now have arithmetic checks; eight separately classified holds/references'),('P03','18 additional example groups, 50 individual outputs reproduced'),('P04','Four new source-linked functions and four new regression test methods')]:update(i,by[i]['status'],ev,'Third-pass working evidence.')
assert all(z['old']['category']!='historical_gate' for z in changes)
write('cycle15_r8_formula_mapping.csv',mapping);write('cycle15_r8_remaining_formula_entries.csv',remaining)
workers=[]
for w,scope in enumerate(['Derived geometry and recurrence','Astronomical arithmetic','Algebra, kuttaka and chakravala','Karani, combinatorics, prosody and circle','Lilavati procedures and shadows','Square construction, remainder and proportion','Mixtures and constructed geometry','Series, circles and solids','Triangle and field geometry'],1):
 wid=f'C15-P3-W{w:02}';rr=[r for r in r8rows if r['worker']==wid];workers.append(dict(worker=wid,scope=scope,execution='COMPLETE',formula_entries=len(set(r['id'] for r in rr)),checks=len(rr),research_scope='PARTIAL',evidence='data/cycle15_r8_formula_checks.csv',limitation='Working arithmetic checks only; no new manuscript collation.'))
workers.append(dict(worker='C15-P3-W10',scope='Example groups, regression and ledger',execution='COMPLETE',formula_entries=0,checks=sum(examples.values()),research_scope='PARTIAL',evidence='data/cycle15_r8_example_subcases.csv; data/cycle15_r8_test_log.txt',limitation='Historical gate status unchanged; local sequential work packages.'))
write('cycle15_r8_worker_register.csv',workers)
x['revision']=8;x['history'].extend(changes);(P/'MASTER_TASK_LEDGER.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
with (P/'MASTER_TASK_LEDGER.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(x['tasks'][0]));w.writeheader();w.writerows(x['tasks'])
new=collections.Counter(t['status'] for t in x['tasks']);cycle=collections.Counter(t['status'] for t in x['tasks'] if t['cycle']=='15');report={'revision':8,'prior_counts':dict(old),'counts':dict(new),'cycle15_counts':dict(cycle),'changed_records':len(changes),'new_formula_entries_checked':len(r8),'new_formula_checks':sum(r8.values()),'cumulative_formula_entries_checked':len(set(r7)|set(r8)),'cumulative_formula_checks':sum(r7.values())+sum(r8.values()),'remaining_formula_entries':remaining,'example_groups_completed':len(examples),'split_example_results':sum(examples.values()),'regression_tests':190,'documentation_checks':45,'new_callable_functions':newapis,'historical_gate_promotions':0,'workers':workers}
(D/'cycle15_r8_validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
with (P/'MASTER_TASK_LEDGER.md').open('a') as f:f.write('\n\n## Revision 8 — Cycle 15 third pass\n\n'+'\n'.join(f'- {k}: {old[k]} → {new[k]}' for k in ['COMPLETE','PARTIAL','PENDING','BLOCKED','N/A'])+'\n\nSee `data/cycle15_r8_validation.json`, `data/cycle15_r8_worker_register.csv` and `research/lilavati/CYCLE15_PASS3.md`. No historical gate promotions.\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('remaining_formula_entries','workers')},ensure_ascii=False,indent=2))

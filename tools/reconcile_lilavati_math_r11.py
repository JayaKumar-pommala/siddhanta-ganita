"""Reconcile only reviewed mathematical scopes; preserve every historical gate."""
import csv,json,collections,copy
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data';P=R/'shared/dossiers/master-ledger';Q=R/'research/lilavati'
def read(p):
 with p.open() as f:return list(csv.DictReader(f))
def write(p,rows):
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def loci(s):
 for x in filter(None,s.split(';')):
  a,*b=map(int,x.split('–'));yield from range(a,(b[0] if b else a)+1)
x=json.loads((P/'MASTER_TASK_LEDGER.json').read_text());assert x['revision']==10
by={t['id']:t for t in x['tasks']};old=collections.Counter(t['status'] for t in x['tasks']);changes=[]
gates=['formula_and_conditions','proof_or_reasoning','original_examples','diagram_if_applicable','native_algorithm','documented_implementation','tests_and_independent_validation']
prior_g={g:dict(collections.Counter(t['status'] for t in x['tasks'] if t['id'].startswith('LIL-') and t['id'].endswith(':'+g))) for g in gates}
def upd(i,status,ev,why):
 t=by[i]
 if t['status'] in ('N/A','BLOCKED','COMPLETE'):return
 prior=copy.deepcopy(t);t['status']=status;t['evidence']=(t['evidence']+'; ' if t['evidence'] else '')+ev;t['updated']='2026-11-28';changes.append({'revision':11,'id':i,'old':prior,'new':copy.deepcopy(t),'reason':why})
report=json.loads((D/'lilavati_r11_results.json').read_text());assert not report['failures'];assert 'Ran 201 tests' in (D/'lilavati_r11_regression_log.txt').read_text();assert '45 documentation example checks passed' in (D/'lilavati_r11_doc_log.txt').read_text()
rows=read(D/'lilavati_r11_proofs.csv');evidence=read(D/'living_dossier_evidence.csv');links=[]; reviewed=collections.defaultdict(list)
for r in rows:
 assert r['status']=='PASS';complete=set(loci(r['proof_complete_loci']))
 for n in loci(r['loci']):
  lid=f'LIL-{n:03}';refs=sorted(set(v['living_dossier']+'#'+v['anchor'] for v in evidence if v['first_locus']<=lid<=v['last_locus'] and v['anchor'] and (R/v['living_dossier']).is_file() and v['anchor'] in (R/v['living_dossier']).read_text()));assert refs,lid
  reviewed[lid].append(r['id']);links.append(dict(locus=lid,rule=r['id'],source_locators=' | '.join(refs),callable=r['callable'],conditions=r['conditions'],limitation=r['limitation']))
  ev=f"data/lilavati_r11_proofs.csv [{r['id']}]; data/lilavati_r11_crosswalk.csv [{lid}]; tools/audit_lilavati_math_r11.py"
  for g in ('formula_and_conditions','native_algorithm','tests_and_independent_validation'):upd(lid+':'+g,'PARTIAL',ev,'Tested mathematical scope; full verse and variant acceptance not claimed.')
  upd(lid+':proof_or_reasoning','COMPLETE' if n in complete else 'PARTIAL',ev,'Specific working-profile mathematical reasoning independently reviewed; not manuscript certification.')
  upd(lid+':documented_implementation','COMPLETE' if n in complete else 'PARTIAL',ev,'Source-linked exact callable, domain and proof for reviewed operation; not full historical certification.')
write(D/'lilavati_r11_crosswalk.csv',links)
# Record actual example results without asserting entire original example groups exhaustively split.
for e in read(D/'lilavati_r11_example_checks.csv'):
 assert e['pass_check']=='True'
 for n in loci(e['locus']):
  lid=f'LIL-{n:03}';upd(lid+':original_examples','PARTIAL',f"data/lilavati_r11_example_checks.csv [{e['rule']}, {e['locus']}]",'Original working numerical result checked; complete source layout inventory not asserted.')
oldq={v['locus']:v for v in read(D/'lilavati_r10_mathematical_queue.csv')};queue=[]
for n in range(1,273):
 lid=f'LIL-{n:03}';row={'locus':lid,'reviewed_rule_ids':';'.join(filter(None,[oldq[lid]['reviewed_rule_ids'],*reviewed[lid]]))}
 for g in gates:row[g]=by[lid+':'+g]['status']
 row['remaining_applicable']=sum(row[g] not in ('COMPLETE','N/A') for g in gates);queue.append(row)
write(D/'lilavati_r11_mathematical_queue.csv',queue)
workers=[]
scopes=['Filling, commodity mixtures and gem exchange','Gold grade and inverse mixture quantities','Quadrilateral inverse, chosen diagonal and parallel-side geometry','Constructed quadrilaterals and extended fields','Circle profiles and polygon coefficients','Mixed units and proportional examples','Kuttaka and selection rows','Sum and square-difference quantities']
for j,scope in enumerate(scopes,1):
 rs=[r for r in rows if r['worker']==f'W{j:02}'];workers.append(dict(worker=f'LIL-MATH-R11-W{j:02}',scope=scope,rules=len(rs),checks=sum(int(r['checks']) for r in rs),execution='COMPLETE',research_scope='PARTIAL',evidence='data/lilavati_r11_proofs.csv; data/lilavati_r11_results.json'))
workers.append(dict(worker='LIL-MATH-R11-W09',scope='Regression, source crosswalk and ledger reconciliation',rules=0,checks=0,execution='COMPLETE',research_scope='PARTIAL',evidence='data/lilavati_r11_regression_log.txt; data/lilavati_r11_validation.json'))
write(D/'lilavati_r11_worker_register.csv',workers);assert sum(w['checks'] for w in workers)==report['checks']
x['revision']=11;x['history'].extend(changes);(P/'MASTER_TASK_LEDGER.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');write(P/'MASTER_TASK_LEDGER.csv',x['tasks'])
verses=read(Q/'verse_ledger.csv')
for v in verses:
 for g in gates:t=by[v['id']+':'+g];v[g]=t['status'];v[g+'_evidence']=t['evidence']
write(Q/'verse_ledger.csv',verses)
new=collections.Counter(t['status'] for t in x['tasks']);after_g={g:dict(collections.Counter(t['status'] for t in x['tasks'] if t['id'].startswith('LIL-') and t['id'].endswith(':'+g))) for g in gates}
summary=dict(revision=11,prior_counts=dict(old),counts=dict(new),unique_changed_records=len(set(c['id'] for c in changes)),evidence_updates=len(changes),new_completed=sum(c['new']['status']=='COMPLETE' for c in changes),rule_groups=len(rows),loci_reviewed_this_pass=sum(bool(v) for v in reviewed.values()),cumulative_loci_reviewed=sum(bool(r['reviewed_rule_ids']) for r in queue),math_gates_before=prior_g,math_gates_after=after_g,checks=report['checks'],example_checks=report['example_checks'],regression_tests=201,documentation_checks=45,new_functions=3,workers=workers,remaining_examples=[t['id'] for t in x['tasks'] if t['category']=='historical_example' and t['status']!='COMPLETE'],historical_text_gate_changes=0)
(D/'lilavati_r11_validation.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
with (P/'MASTER_TASK_LEDGER.md').open('a') as f:f.write('\n\n## Revision 11 — Līlāvatī mathematical priority\n\n'+'\n'.join(f'- {k}: {old[k]} → {new[k]}' for k in ['COMPLETE','PARTIAL','PENDING','BLOCKED','N/A'])+'\n\nSee `data/lilavati_r11_validation.json`, `data/lilavati_r11_proofs.csv`, `data/lilavati_r11_mathematical_queue.csv`. No historical-text gates changed.\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))

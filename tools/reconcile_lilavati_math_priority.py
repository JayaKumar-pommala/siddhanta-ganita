"""Revision 10: reconcile mathematical gates only, preserving historical evidence."""
import csv,json,collections,copy,re
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data';P=R/'shared/dossiers/master-ledger';Q=R/'research/lilavati'
def read(p):
 with p.open() as f:return list(csv.DictReader(f))
def write(p,rows):
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
x=json.loads((P/'MASTER_TASK_LEDGER.json').read_text());assert x['revision']==9
by={t['id']:t for t in x['tasks']};old=collections.Counter(t['status'] for t in x['tasks']);changes=[]
report=json.loads((D/'lilavati_r10_math_results.json').read_text());assert not report['failures']
proofs=read(D/'lilavati_r10_math_proofs.csv');evidence=read(D/'living_dossier_evidence.csv');byl=collections.defaultdict(list);links=[]
# Per-locus complete-proof eligibility: partial for scope-limited, empirical or
# multi-procedure passages where the supplied derivation does not exhaust the rule.
proof_holds={'M22','M31','M36','M37','M47','M53','M60','M65','M70','M73'}
# API eligibility: no promotion for explanatory-only, empirical modelling,
# incomplete text scope, or validation-only safeguards, even when callable exists.
api_holds=proof_holds|{'M25','M20','M28','M38','M51','M56','M57','M64','M72'}
def loci(s):
 a,*b=map(int,s.split('–'));return range(a,(b[0] if b else a)+1)
def upd(i,status,ev,why):
 t=by[i];prior=copy.deepcopy(t)
 if t['status'] in ('N/A','BLOCKED','COMPLETE'):return
 if status=='PARTIAL' and t['status'] not in ('PENDING','PARTIAL'):return
 t['status']=status;t['evidence']=(t['evidence']+'; ' if t['evidence'] else '')+ev;t['updated']='2026-11-28';changes.append({'revision':10,'id':i,'old':prior,'new':copy.deepcopy(t),'reason':why})
for r in proofs:
 assert r['status']=='PASS'
 for n in loci(r['loci']):
  lid=f'LIL-{n:03}'
  refs=[v['living_dossier']+'#'+v['anchor'] for v in evidence if v['first_locus']<=lid<=v['last_locus'] and v['anchor'] and (R/v['living_dossier']).is_file() and v['anchor'] in (R/v['living_dossier']).read_text()]
  assert refs,(r['id'],lid)
  refs=sorted(set(refs));byl[lid].append(r['id']);links.append({'locus':lid,'proof_id':r['id'],'source_locators':' | '.join(refs),'callable':r['callable'],'checks':r['checks'],'conditions':r['conditions'],'limitation':r['limitation']})
  ev=f"data/lilavati_r10_math_proofs.csv [{r['id']}]; data/lilavati_r10_source_crosswalk.csv [{lid}]; tools/audit_lilavati_math_priority.py"
  # Separate arithmetic derivation from source-variant certification.
  upd(lid+':proof_or_reasoning','PARTIAL' if r['id'] in proof_holds else 'COMPLETE',ev,'Independent derived reasoning recorded for the reviewed operation; not manuscript certification.')
  upd(lid+':formula_and_conditions','PARTIAL',ev,'Arithmetic and domain verified for reviewed profile; full source/variant audit still required.')
  upd(lid+':native_algorithm','PARTIAL',ev,'Operational ordering and code reviewed; complete historical native algorithm scope not established.')
  upd(lid+':documented_implementation','PARTIAL' if r['id'] in api_holds else 'COMPLETE',ev,'Source-linked callable, explicit domain and independently checked implementation; full historical scope excluded.')
  upd(lid+':tests_and_independent_validation','PARTIAL',ev,'Bounded checks passed; exact original-case inventory at locus still separately audited.')
write(D/'lilavati_r10_source_crosswalk.csv',links)
# 272-locus mathematical queue, including unreviewed/nonapplicable entries.
gates=['formula_and_conditions','proof_or_reasoning','original_examples','diagram_if_applicable','native_algorithm','documented_implementation','tests_and_independent_validation']
queue=[]
for n in range(1,273):
 lid=f'LIL-{n:03}';row={'locus':lid,'reviewed_rule_ids':';'.join(byl[lid])}
 for gate in gates:row[gate]=by[lid+':'+gate]['status']
 row['remaining_applicable']=sum(row[g] not in ('COMPLETE','N/A') for g in gates);queue.append(row)
write(D/'lilavati_r10_mathematical_queue.csv',queue)
# Separate worker execution from research completion. These are local sequential work packages.
workers=[]
for i,title,ids in [(1,'परिकर्म and roots',[*range(52,58),78,79,80]),(2,'भिन्न, inverse, वर्गकर्म and मूलगुणक',range(58,71)),(3,'त्रैराशिक and allocation',range(71,78)),(4,'श्रेढी and choice rows',range(1,10)),(5,'जात्य constructions and fields',range(10,28)),(6,'वृत्त, खात, चिति',range(28,34)),(7,'क्रकच, राशि, छाया',range(34,42)),(8,'कुट्टक',range(42,48)),(9,'अङ्कपाश',range(48,52))]:
 ids=[f'M{j:02}' for j in ids];workers.append(dict(worker=f'LIL-MATH-W{i:02}',scope=title,rule_groups=len(ids),checks=sum(report['counts'][j] for j in ids),execution='COMPLETE',research_scope='PARTIAL',evidence='data/lilavati_r10_math_proofs.csv; data/lilavati_r10_math_results.json'))
workers.append(dict(worker='LIL-MATH-W10',scope='Ledger reconciliation and nine-chord sensitivity',rule_groups=0,checks=0,execution='COMPLETE',research_scope='PARTIAL',evidence='data/lilavati_r10_source_crosswalk.csv; data/lilavati_r10_mathematical_queue.csv; data/lilavati_r10_math_results.json'))
write(D/'lilavati_r10_worker_register.csv',workers)
assert sum(w['checks'] for w in workers)==report['checks']
x['revision']=10;x['history'].extend(changes);(P/'MASTER_TASK_LEDGER.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');write(P/'MASTER_TASK_LEDGER.csv',x['tasks'])
# Synchronize the mathematical columns of the old per-verse display ledger to the master.
verses=read(Q/'verse_ledger.csv')
for v in verses:
 for k in gates:
  t=by[v['id']+':'+k];v[k]=t['status'];v[k+'_evidence']=t['evidence']
write(Q/'verse_ledger.csv',verses)
new=collections.Counter(t['status'] for t in x['tasks']);prior_g={};after_g={};before={c['id']:c['old']['status'] for c in changes}
for g in gates:
 ts=[t for t in x['tasks'] if t['id'].startswith('LIL-') and t['id'].endswith(':'+g)];prior_g[g]=dict(collections.Counter(before.get(t['id'],t['status']) for t in ts));after_g[g]=dict(collections.Counter(t['status'] for t in ts))
summary={'revision':10,'prior_counts':dict(old),'counts':dict(new),'changed_records':len(changes),'new_completed':sum(c['new']['status']=='COMPLETE' for c in changes),'rule_groups':len(proofs),'loci_with_review':sum(bool(v) for v in byl.values()),'math_gates_before':prior_g,'math_gates_after':after_g,'checks':report['checks'],'regression_tests':198,'documentation_checks':45,'new_functions':6,'workers':workers,'remaining_examples':[t['id'] for t in x['tasks'] if t['category']=='historical_example' and t['status']!='COMPLETE'],'historical_text_gate_changes':0}
(D/'lilavati_r10_validation.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
with (P/'MASTER_TASK_LEDGER.md').open('a') as f:f.write('\n\n## Revision 10 — Līlāvatī mathematical priority\n\n'+'\n'.join(f'- {k}: {old[k]} → {new[k]}' for k in ['COMPLETE','PARTIAL','PENDING','BLOCKED','N/A'])+'\n\nSee `data/lilavati_r10_validation.json`, `data/lilavati_r10_math_proofs.csv`, `data/lilavati_r10_mathematical_queue.csv`. Only mathematical gates reconciled.\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))

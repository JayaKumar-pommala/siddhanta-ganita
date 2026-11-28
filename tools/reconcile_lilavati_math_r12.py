"""Revision 12: remaining-locus review and bounded evidence-based closure."""
import csv,json,collections,copy,re
from pathlib import Path
R=Path(__file__).resolve().parents[1];D=R/'data';P=R/'shared/dossiers/master-ledger';Q=R/'research/lilavati'
def read(p):
 with p.open() as f:return list(csv.DictReader(f))
def write(p,rows):
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
x=json.loads((P/'MASTER_TASK_LEDGER.json').read_text());assert x['revision']==11
by={t['id']:t for t in x['tasks']};old=collections.Counter(t['status'] for t in x['tasks']);changes=[]
gates=['formula_and_conditions','proof_or_reasoning','original_examples','diagram_if_applicable','native_algorithm','documented_implementation','tests_and_independent_validation']
prior={g:dict(collections.Counter(t['status'] for t in x['tasks'] if t['id'].startswith('LIL-') and t['id'].endswith(':'+g))) for g in gates}
q=read(D/'lilavati_r11_mathematical_queue.csv');missing={r['locus'] for r in q if not r['reviewed_rule_ids']};assert len(missing)==102
report=json.loads((D/'lilavati_r12_results.json').read_text());assert not report['failures'];assert 'Ran 204 tests' in (D/'lilavati_r12_regression_log.txt').read_text() and 'OK' in (D/'lilavati_r12_regression_log.txt').read_text();assert '45 documentation example checks passed' in (D/'lilavati_r12_doc_log.txt').read_text()
checks=read(D/'lilavati_r12_checks.csv');assert len(checks)==report['checks'];assert all(r['status']=='PASS' for r in checks)
bycheck=collections.defaultdict(list)
for r in checks:bycheck[r['locus']].append(r)
roles={1:'Invocation, no arithmetic prescription.',9:'Invocation, no arithmetic prescription.',64:'Concluding comparison of pāṭī and bīja, not an independent algorithm.',241:'Pedagogical statement on proportion; not a universal claim about all mathematics.',271:'Concluding challenge to the calculator, no independent numerical operation.',272:'Closing praise and colophon, no independent numerical operation.'}
# Explicit reasoning and callable references for the complete bounded proof scopes.
proofs={
2:('convert_native(currency)','20×4×16×16=20480. Each link multiplies by its stated radix; reverse division is exact for rational quantities. All radices positive. No modern value implied.'),
3:('convert_native(weight_lil3)','Starting at one yava, factors 2,6,48,96 follow by products 2,2×3,6×8,48×2; the separate fourteen-valla branch gives 84. No identification with the distinct LIL-004 weighing convention.'),
4:('convert_native(weight_lil4)','5×16=80 guñjās per karṣa; 80×4=320 per pala. The gold-specific suvarṇa equals one karṣa in this reading. Positive factors permit exact reversal.'),
5:('convert_native(length)','8×24×4×2000=1536000 yavodaras per krośa. Each relative factor is transitive; conversion between units i,j multiplies by f_i/f_j, invertible for positive factors.'),
6:('convert_native(length); nivartana_square_area','Four krośas per yojana; ten hastas per vaṃśa. Thus one yojana=768000 aṅgulas. Under the explicitly square interpretation, 20×20=400 square vaṃśas; no arbitrary quadrilateral area asserted.'),
7:('convert_native(capacity)','A cube with each edge one hasta has volume one cubic hasta; four vertical plus eight perimeter edges =12. Working Magadha grain-measure equality gives one khārikā per cubic hasta. No mass or physical SI claim.'),
10:('named_place_value','The first fourteen named places start at one and proceed by the tenfold rule of LIL-011. Inductively after i multiplications by ten the value is 10^i; names are tied to this witness.'),
11:('named_place_value','Continuation of LIL-010: each next value is ten times its predecessor; the final four names have exponents 14–17. The list is not a maximum on representable integers.'),
133:('metre_class_counts','For m=2^p possible binary patterns of equal-length pādas, there are m all-equal quadruples, m(m−1) alternating quadruples (A,B,A,B), and m^4−m² remaining quadruples. Classes are disjoint and exhaust m^4. Formal patterns only, not lexical or metrical admissibility.'),
140:('approximate_fraction_root','Let v=a/b≥0 and positive integer scale s. The floor of sqrt(a b s²) is r; r²≤ab s²<(r+1)². Division by b²s² gives (r/(bs))²≤v<((r+1)/(bs))². Nearest compares 4ab s² with (2r+1)². The rounding convention is editorial; not a universal historical convention.'),
147:('right_triangle','For chosen p>q>0, (p²−q²)²+(2pq)²=(p²+q²)² by expansion. All lengths positive, so this yields a nondegenerate right triangle. No claim of exhaustive parameterization.'),
176:('triangle_components (diagnostic only)','For four sides 68,75,51,40, a diagonal d can be shared by triangles with pairs (68,75) and (51,40). Both d=77 and d=80 satisfy strict triangle inequalities and have internal feet with positive heights. Joining opposite sides constructs distinct quadrilaterals with the same ordered sides and different diagonals. Additional constraints are required; no unique inverse.'),
254:('offset_reduction','For a,b positive integers and c divisible by b, setting x=0 yields y=c/b, exactly satisfying ax+c=by. If c=0, both are zero. This is a valid least nonnegative multiplier; other solutions follow by the reduced periods. No zero divisor.')}
# The textual LIL-008 grouped additions remain open; only capacity is checked.
source=read(D/'living_dossier_evidence.csv');links=[]
def upd(lid,g,status,ev,reason):
 t=by[lid+':'+g]; before=t['status']
 if before in ('N/A','BLOCKED','COMPLETE'):return
 if before==status and ev in t['evidence']:return
 prior_t=copy.deepcopy(t);t['status']=status;t['evidence']=(t['evidence']+'; ' if t['evidence'] else '')+ev;t['updated']='2026-11-28';changes.append(dict(revision=12,id=t['id'],old=prior_t,new=copy.deepcopy(t),reason=reason))
assert set(bycheck)|{f'LIL-{n:03}' for n in roles}==missing
for lid in sorted(missing):
 n=int(lid[-3:]); refs=sorted(set(v['living_dossier']+'#'+v['anchor'] for v in source if v['first_locus']<=lid<=v['last_locus'] and v['anchor'] and (R/v['living_dossier']).exists() and v['anchor'] in (R/v['living_dossier']).read_text()));assert refs,lid
 worker=bycheck[lid][0]['worker'] if lid in bycheck else 'W10';ev=f'data/lilavati_r12_crosswalk.csv [{lid}]; research/lilavati/LILAVATI_MATHEMATICAL_PRIORITY_R12.md#{lid.lower()}'
 limitation=roles.get(n,'Working source mathematical checks; full original prose, variants and conditions not certified.')
 if n==211:limitation='Two exact rounding profiles reproduce eight of nine each; transmitted row not reproduced in full.'
 if n in (45,46,47):limitation='Bounded retained trace only; isolated खहर and full symbolic scope open.'
 if n==8:limitation='Capacity relation only; grouped additional prose remains open.'
 if n==176:limitation='Underdetermined; no unique four-side algorithm.'
 links.append(dict(locus=lid,worker=worker,source_locators=' | '.join(refs),checks=len(bycheck.get(lid,[])),review='NONPROCEDURAL' if n in roles else 'BOUNDED_MATHEMATICAL_CHECK',callable=proofs[n][0] if n in proofs else '',limitation=limitation))
 if n in roles:
  # Preserve existing gates for editorial policy review rather than blanket N/A.
  continue
 for g in ('formula_and_conditions','native_algorithm','tests_and_independent_validation','documented_implementation','proof_or_reasoning'):
  status='PARTIAL'
  if n in proofs and (g=='proof_or_reasoning' or g=='documented_implementation' and n!=176):status='COMPLETE'
  if n==176 and g in ('native_algorithm','documented_implementation'):continue
  upd(lid,g,status,ev,'Bounded working mathematical evidence; no historical certification.' if status=='PARTIAL' else 'Explicit mathematical derivation or documented callable with source crosswalk and tests.')
 if n not in {2,3,4,5,6,7,8,10,11,45,46,133,140,147,176,254,258}:upd(lid,'original_examples','PARTIAL',ev,'Numerical working example checked; associated-prose inventory remains separate.')
write(D/'lilavati_r12_crosswalk.csv',links)
# Full-locus audit record, with specific derivation evidence and source locators.
with (Q/'LILAVATI_MATHEMATICAL_PRIORITY_R12.md').open('w') as f:
 f.write('# लीलावती — mathematical priority, Revision 12\n\nExisting working Sanskrit dossiers only. No manuscript acquisition, no publication. 96 loci with numeric/domain checks, six nonprocedural classifications. The 102-locus review exhausts the prior queue at working level, not all gates.\n\n')
 for r in links:
  lid=r['locus'];n=int(lid[-3:]);f.write(f'\n<a id="{lid.lower()}"></a>\n## {lid}\n\nSource: {r["source_locators"]}.\n\n{r["limitation"]}\n\n')
  if n in proofs:f.write('Callable: `'+proofs[n][0]+'`.\n\nMathematical reasoning (editorial): '+proofs[n][1]+'\n\n')
  if lid in bycheck:f.write(f'Passed {len(bycheck[lid])} recorded assertions. See `data/lilavati_r12_checks.csv` for all results.\n')
for r in q:
 lid=r['locus']
 if lid in missing:r['reviewed_rule_ids']='R12-'+lid[-3:]
 for g in gates:r[g]=by[lid+':'+g]['status']
 r['remaining_applicable']=sum(r[g] not in ('COMPLETE','N/A') for g in gates)
write(D/'lilavati_r12_mathematical_queue.csv',q)
scopes=['Native measurements and decimal names','Arithmetic examples','Fractions and retained zero','Reverse and trial methods, square and root quantities','Proportion, progressions and metre patterns','Field geometry and ambiguity','Chord, excavation, timber, heaps and shadows','Kuttaka examples and conditions','Ankapasa enumeration','Nonprocedural classifications, regression and ledger reconciliation']
workers=[]
for i,scope in enumerate(scopes,1):
 w=f'W{i:02}';ls=[r for r in links if r['worker']==w];workers.append(dict(worker=f'LIL-MATH-R12-{w}',scope=scope,loci=len(ls),checks=sum(r['checks'] for r in ls),execution='COMPLETE',research_scope='PARTIAL',evidence='data/lilavati_r12_checks.csv; data/lilavati_r12_crosswalk.csv; research/lilavati/LILAVATI_MATHEMATICAL_PRIORITY_R12.md'))
write(D/'lilavati_r12_worker_register.csv',workers)
x['revision']=12;x['history'].extend(changes);(P/'MASTER_TASK_LEDGER.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');write(P/'MASTER_TASK_LEDGER.csv',x['tasks'])
verses=read(Q/'verse_ledger.csv')
for v in verses:
 for g in gates:t=by[v['id']+':'+g];v[g]=t['status'];v[g+'_evidence']=t['evidence']
write(Q/'verse_ledger.csv',verses)
new=collections.Counter(t['status'] for t in x['tasks']);after={g:dict(collections.Counter(t['status'] for t in x['tasks'] if t['id'].startswith('LIL-') and t['id'].endswith(':'+g))) for g in gates}
summary=dict(revision=12,prior_counts=dict(old),counts=dict(new),evidence_updates=len(changes),new_completed=sum(c['new']['status']=='COMPLETE' for c in changes),checked_loci=len(bycheck),nonprocedural_loci=len(roles),cumulative_loci_reviewed=sum(bool(r['reviewed_rule_ids']) for r in q),math_gates_before=prior,math_gates_after=after,checks=report['checks'],regression_tests=204,documentation_checks=45,new_functions=3,workers=workers,remaining_examples=[t['id'] for t in x['tasks'] if t['category']=='historical_example' and t['status']!='COMPLETE'],historical_text_gate_changes=0)
(D/'lilavati_r12_validation.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
with (P/'MASTER_TASK_LEDGER.md').open('a') as f:f.write('\n\n## Revision 12 — Līlāvatī mathematical priority\n\n'+'\n'.join(f'- {k}: {old[k]} → {new[k]}' for k in ['COMPLETE','PARTIAL','PENDING','BLOCKED','N/A'])+'\n\nRemaining-locus review complete at working level; mathematical gates remain open. See `data/lilavati_r12_validation.json`. No historical-text gate changed.\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))

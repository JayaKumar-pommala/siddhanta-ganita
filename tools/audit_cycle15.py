"""Cycle 15 sequential work packages. Exact validation, not textual certification.
Run from any directory; generated files are separate from historical source inventories.
"""
import csv, json, sys, itertools, math, ast, re, collections, hashlib
from pathlib import Path
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from src.lilavati_arithmetic import *
from src.roots import square_root,cube_root
from src.algebra import rule_of_three,sum_difference
from src.lilavati_procedures import *
from src.lilavati_mixtures_and_constructions import proportional_shares
from src.lilavati_math import *
from src.lilavati_progression_and_solids import *
from src.lilavati_timber_heaps import *
from src.lilavati_series_and_circle import minor_sagitta,sampled_excavation_volume
from src.lilavati_two_shadow import two_shadow_height
from src.kuttaka import kuttaka
from src.combinatorics import *
from src.series import progression_sum,square_sum,cube_sum
from src.jya import jya,inverse_jya
from src.units import degrees_to_kala,kala_to_degrees
from src.karani import rational_root
from src.lilavati_root_and_remainder import merged_remainder_candidates,source_unit_parts,scaled_root_quantity
NAMES=['परिकर्म','वर्ग, घन, मूल','भिन्न','शून्य, विपरीतकरण, इष्टकर्म','त्रैराशिक','मिश्रक','श्रेढी','क्षेत्रव्यवहार','खातव्यवहार','चिति, क्रकच','राशिव्यवहार','छायाव्यवहार','कुट्टक','अङ्कपाश','सिद्धान्त गणित','Consolidation']
R=ROOT/'data'; D=ROOT/'research/lilavati/cycle15-workers';D.mkdir(exist_ok=True)
def read(p):
    with p.open(encoding='utf-8') as f:return list(csv.DictReader(f))
def write(p,rows):
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def worker(n):
    for a,b,w in [(1,20,1),(21,29,2),(30,44,3),(45,72,4),(73,89,5),(90,111,6),(112,134,7),(135,213,8),(214,219,9),(220,226,10),(227,231,11),(232,241,12),(242,260,13),(261,272,14)]:
        if a<=n<=b:return w
    return 15
coverage={r['locus']:r for r in read(R/'cycle13_coverage.csv')}
checks=[]; counts=collections.Counter(); examples={}
def test(w,label,actual,expected,ids=(),locus=None):
    if actual!=expected:raise AssertionError((w,label,actual,expected))
    counts[w]+=1
    if ids or locus:
        row=dict(worker=f'C15-W{w:02}',case=label,actual=str(actual),expected=str(expected),example_ids=';'.join(ids),locus=locus or '',source=coverage.get(locus,{}).get('evidence',''),result='PASS')
        checks.append(row)
        for i in ids:examples.setdefault(i,[]).append(label)
def ex(n,label,actual,expected,*ids):test(worker(n),label,actual,expected,ids or (f'E-{n:03}-01',),f'LIL-{n:03}')
def reject(w,fn,*args):
    try:fn(*args)
    except (ValueError,ZeroDivisionError):counts[w]+=1;return
    raise AssertionError((fn.__name__,args,'expected rejection'))
# W01: exact original and separate deterministic stress tests.
v=(2,5,32,193,18,10,100);s,_=addition_layout(v);d,_=subtraction_layout(10000,s);ex(13,'sum and difference', (s,d),(360,9640))
for a in range(0,201):
    for b in (0,1,9,19,99,100,999):
        test(1,'carry',addition_layout((a,b,1001))[0],a+b+1001)
        test(1,'borrow',subtraction_layout(a+b,a)[0],b)
        test(1,'divide',divide_by_places(a,b+1)[:2],divmod(a,b+1))
reject(1,addition_layout,[]);reject(1,subtraction_layout,0,1)
# W02: native extraction vs exact power inequality.
for n in range(10000):
    for p,fn in ((2,square_root),(3,cube_root)):
        z=fn(n);test(2,'root invariant',z.root**p+z.remainder,n);test(2,'maximal root',z.root**p<=n<(z.root+1)**p,True)
for n in (9,14,297,10005):test(2,'LIL-021 root roundtrip',square_root(n*n).root,n,locus='LIL-021')
reject(2,square_root,-1);reject(2,cube_root,-1)
# W03: independent fraction oracle (cross multiplication).
ex(31,'addition common denominator',F(3)+F(1,5)+F(1,3),F(53,15),'E-031-01-01')
a,b,c=common_denominator(1,63,1,14,7);ex(31,'subtraction common denominator',F(b-a,c),F(1,18),'E-031-01-02')
ex(35,'addition of absolute quarter',F(2)+F(1,4),F(9,4),'E-035-01-01') # absolute quarter, not a textual self-share claim
ex(35,'subtraction of absolute quarter',F(3)-F(1,4),F(11,4),'E-035-01-02')
for a,b,c,d in itertools.product(range(1,6),repeat=4):
    x,y,z=common_denominator(a,b,c,d);test(3,'common denominator',(F(x,z),F(y,z)),(F(a,b),F(c,d)))
reject(3,common_denominator,1,0,1,2)
# W04
ops=[('multiply',3),('self_share',F(3,4)),('divide',7),('self_share',-F(1,3)),('square',None),('subtract',52),('root',None),('add',8),('divide',10)]
ex(50,'reverse original',reverse_operations(2,ops),28)
ex(57,'sum difference',sum_difference(101,25),(63,38))
ex(59,'square difference',square_difference_pair(400,8),(29,21))
for n in range(1,101):
    test(4,'inverse shift',reverse_operations((n+7)*3,[('add',7),('multiply',3)]),n)
    test(4,'root substitution',n*n in scaled_root_quantity(n*n+9*n,9,1),True)
reject(4,reverse_operations,1,[('multiply',0)])
# W05
ex(74,'saffron quantity and units',(rule_of_three(F(3,7),F(5,2),9),source_unit_parts(F(105,2),(4,))), (F(105,2),((52,2),F(0))))
ex(75,'camphor price and units',(rule_of_three(63,104,F(49,4)),source_unit_parts(F(182,9),(16,16,4,20))), (F(182,9),((20,3,8,3,11),F(1,9))))
for a,b,c in itertools.product(range(1,11),repeat=3):test(5,'proportion cross product',rule_of_three(a,b,c)*a,b*c)
reject(5,rule_of_three,0,1,1)
# W06
ex(97,'four streams',filling_time([1,F(1,2),F(1,3),F(1,6)]),F(1,12))
for a,b,c in itertools.product(range(1,8),repeat=3):
    q=proportional_shares(100,[a,b,c]);test(6,'sum',sum(q),100);test(6,'ratio',q[0]*b,q[1]*a)
reject(6,filling_time,[1,0])
# W07
ex(118,'nine rows successive sums',tuple((sum(range(1,n+1)),accumulated_sums(n)) for n in range(1,10)),((1,1),(3,4),(6,10),(10,20),(15,35),(21,56),(28,84),(36,120),(45,165)))
ex(120,'nine rows square/cube sums',tuple((square_sum(n),cube_sum(n)) for n in range(1,10)),((1,1),(5,9),(14,36),(30,100),(55,225),(91,441),(140,784),(204,1296),(285,2025)))
ex(123,'last, middle and total',(7+7*5,F(7+42,2),progression_sum(7,5,8)),(42,F(49,2),196))
for a,d,n in itertools.product(range(1,8),repeat=3):
    s=sum(a+i*d for i in range(n));test(7,'series total',progression_sum(a,d,n),s);test(7,'inverse count',progression_count(s,a,d),n)
# W08
for i,args,expected in [(1,(3,4),5),(2,(3,5,'koti'),4),(3,(4,5,'bhuja'),3)]:ex(137,f'right triangle {i}',rational_root(right_side_root(*args).radicand),expected,f'E-137-01-0{i}')
ex(200,'circumference',tuple(circle_measures(7,p)[0] for p in ('sukshma','sthula')),(F(27489,1250),22),'E-200-01-01');ex(200,'reverse diameter',tuple(F(22)/circle_measures(1,p)[0] for p in ('sukshma','sthula')),(F(27500,3927),7),'E-200-01-02')
ex(205,'minor sagitta',minor_sagitta(10,6)[0]-rational_root(minor_sagitta(10,6)[1].radicand),1,'E-205-01-01');ex(205,'chord',rational_root(full_chord(10,1).radicand),6,'E-205-01-02');ex(205,'diameter',diameter_from_chord(6,1),10,'E-205-01-03')
for a,b in itertools.product(range(1,31),repeat=2):test(8,'right-side squared',right_side_root(a,b).radicand,a*a+b*b)
reject(8,right_side_root,5,3,'koti')
# W09
ex(215,'sampled irregular excavation',sampled_excavation_volume([10,11,12],[6,5,7],[2,4,3]),198)
ex(218,'tapered excavation',excavation_volume(10,12,5,6,7),490)
ex(219,'pointed square',pointed_excavation(144,9),(1296,432),'E-219-01-01')
ex(219,'pointed circle both profiles',tuple(pointed_excavation(circle_measures(10,p)[1],5) for p in ('sukshma','sthula')),((F(3927,10),F(1309,10)),(F(2750,7),F(2750,21))),'E-219-01-02')
for w,l,u,v in itertools.product(range(1,6),repeat=4):test(9,'linear section integral',excavation_volume(w,l,u,v,3),3*(w*l+F(w*(v-l)+l*(u-w),2)+F((u-w)*(v-l),3)))
# W10
ex(222,'construction, brick, count, courses',brick_course_measure(8,5,3,18,12,3),(120,F(3,64),2560,24))
ex(224,'longitudinal cut',longitudinal_saw_area(20,16,100,4),F(25,2));ex(226,'transverse cut',transverse_saw_area(32,16,9),8)
for a,b,c in itertools.product(range(1,8),repeat=3):test(10,'brick conservation',brick_course_measure(a,b,c,18,12,3)[1]*brick_course_measure(a,b,c,18,12,3)[2],a*b*c)
# W11
for i,g,e in [(1,'coarse',600),(2,'fine',F(6000,11)),(3,'awned',F(2000,3))]:ex(228,g,grain_heap_estimate(60,g),e,f'E-228-01-0{i}')
for g,div in [('coarse',10),('fine',11),('awned',9)]:
    for p,m in [('open',F(1)),('wall',F(2)),('inner',F(4)),('outer',F(4,3))]:
        for c in range(1,31):test(11,'source estimate coefficient',grain_heap_estimate(c,g,p),F(c**3,36*div)*m*m)
reject(11,grain_heap_estimate,0)
# W12
ex(235,'lamp shadow',lamp_shadow(F(1,2),F(7,2),3),F(1,2));ex(237,'lamp height',lamp_height(12,72,16),66)
for g,h,d in itertools.product(range(1,8),range(8,15),range(1,8)):
    s=lamp_shadow(g,h,d);test(12,'height inversion',lamp_height(g,d,s),h);test(12,'distance inversion',lamp_ground_distance(g,h,s),d)
reject(12,lamp_shadow,2,2,1)
# W13
ex(260,'combined remainder',merged_remainder_candidates(5,10,63,7,14),(14,21,(14,)))
for a,b,c in itertools.product(range(1,16),range(1,16),range(-5,6)):
    sol=[x for x in range(b) if (a*x+c)%b==0]
    if sol:
        z=kuttaka(a,b,c);test(13,'least solution',z.multiplier,sol[0]);test(13,'equation',a*z.multiplier+c,b*z.quotient)
    else:reject(13,kuttaka,a,b,c)
# W14
for id,ds in [('E-262-01-01',[2,8]),('E-262-01-02',[3,9,8]),('E-262-01-03',list(range(2,10))),('E-265-01-01',[2,2,1,1]),('E-265-01-02',[4,8,5,5,5])]:
    p={int(''.join(map(str,x))) for x in itertools.permutations(ds)};ex(int(id[2:5]),id,(fixed_digit_count(ds),fixed_digit_sum(ds)),(len(p),sum(p)),id)
ex(263,'ten attributes',arrangement_count(10,10),math.factorial(10),'E-263-01-01');ex(263,'four attributes',arrangement_count(4,4),24,'E-263-01-02');ex(267,'six distinct nonzero digits',arrangement_count(9,6),sum(1 for _ in itertools.permutations(range(1,10),6)))
for k in range(1,6):
    c=collections.Counter(map(sum,itertools.product(range(1,10),repeat=k)))
    for s in range(k,k+9):test(14,'positive digit sum enumeration',positive_digit_sum_count(s,k),c[s])
# W15: independent invariants of native table; not physical-sky accuracy.
for a in range(-5400,5401,25):
    test(15,'inverse native interpolant',inverse_jya(jya(a)),a);test(15,'periodicity',jya(a+21600),jya(a));test(15,'odd symmetry',jya(-a),-jya(a));test(15,'unit roundtrip',degrees_to_kala(kala_to_degrees(a)),a)
# Record exact runs and all 1732 task crosswalks.
write(R/'cycle15_exact_examples.csv',checks)
ledger=json.loads((ROOT/'shared/dossiers/master-ledger/MASTER_TASK_LEDGER.json').read_text()); tasks=[x for x in ledger['tasks'] if x['cycle']=='15']
formulas={r['id']:r for r in read(R/'cycle13_formula_inventory.csv')}; oldex={r['id']:r for r in read(R/'cycle13_example_inventory.csv')}
funcs=collections.defaultdict(list)
for p in (ROOT/'src').glob('*.py'):
    for n in ast.parse(p.read_text()).body:
        if isinstance(n,ast.FunctionDef):funcs[n.name].append(f'{p.relative_to(ROOT)}:{n.lineno}')
formula_rows=[]
for k,r in formulas.items():
    raw=r['explicit_indexed_callables']; names=re.findall(r'\b[A-Za-z_]\w*\b',raw); matches=sorted({v for n in names for v in funcs[n]});
    formula_rows.append(dict(id=k,heading=r['heading'],register_line=r['register_line'],register_cells=r['register_cells'],existing_mapping=raw,resolved_candidates=';'.join(matches),status='INDEX_RECONCILED_ONLY',remaining='Independent Sanskrit reading, conditions, variants, derivation and example equivalence'))
write(R/'cycle15_formula_crosswalk.csv',formula_rows)
rows=[]
for t in tasks:
    m=re.search(r'LIL-(\d+)',t['parent']);w=worker(int(m.group(1))) if m else (16 if t['category']=='workstream' else 15)
    rows.append(dict(id=t['id'],worker=f'C15-W{w:02}',category=t['category'],opening_status=t['status'],prior_evidence=t['evidence'],working_source=coverage.get(t['parent'],{}).get('evidence',''),new_checks=';'.join(examples.get(t['id'],[])),review='EXACT_CASE_TESTED' if t['id'] in examples else 'INVENTORY_CROSSWALK_ONLY'))
write(R/'cycle15_task_crosswalk.csv',rows)
summary=[]
for w,name in enumerate(NAMES,1):
    subset=[r for r in rows if r['worker']==f'C15-W{w:02}']; matched=[r for r in checks if r['worker']==f'C15-W{w:02}']; info=dict(worker=f'C15-W{w:02}',domain=name,assigned_tasks=len(subset),exact_assertions=counts[w],recorded_cases=len(matched),status='PARTIAL' if w<16 else 'CROSSWALK_COMPLETE',scope='Sequential local work package; no independent human or remote agent claimed')
    summary.append(info);(D/f'C15-W{w:02}.json').write_text(json.dumps({**info,'task_ids':[r['id'] for r in subset],'case_records':matched,'remaining':'Full historical verification and case-by-case coverage not implied by crosswalk or test pass.'},ensure_ascii=False,indent=2))
write(R/'cycle15_worker_register.csv',summary)
print(json.dumps({'tasks':len(tasks),'formulas':len(formulas),'assertions':dict(counts),'recorded_cases':len(checks),'candidate_example_ids':list(examples)},indent=2))

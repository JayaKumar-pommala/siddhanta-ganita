"""Repeatable Cycle 15 pass 4 checks; exact arithmetic and explicit holds."""
from pathlib import Path
import sys,csv,json,collections,math
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from src.chakravala import State,chakravala,small_kshepa_completion
from src.astronomy_math import reference_rising_derived,rising_periods
from src.zero_retained import RetainedZeroTrace,solve_retained_example
from src.instrument_plan import globe_construction_plan
from src.lilavati_arithmetic import common_denominator
from src.lilavati_procedures import compound_proportion,inverse_proportion,right_triangle,approximate_chord
from src.lilavati_root_and_remainder import source_unit_parts,merged_remainder_candidates
from src.lilavati_progression_and_solids import right_side_root,pointed_excavation
from src.lilavati_triangle_constructions import triangle_given_leg,approximate_fraction_root
from src.lilavati_math import circle_measures,full_chord,diameter_from_chord
from src.lilavati_series_and_circle import minor_sagitta,approximate_minor_arc
from src.lilavati_timber_heaps import grain_heap_estimate
from src.combinatorics import fixed_digit_count,fixed_digit_sum,arrangement_count
from src.karani import rational_root
from src.lilavati_field_areas import side_product_area,equal_height_area
from src.arithmetic import fraction_divide
D=ROOT/'data'; rows=[]; counts=collections.Counter(); offsets=collections.Counter(); comparison=[]
def check(worker,actual,expected):
    assert actual==expected,(worker,actual,expected);counts[worker]+=1
for d in range(2,1001):
    if math.isqrt(d)**2==d:continue
    for y in range(1,26):
        for k in (-4,-2,2,4):
            z=d*y*y+k
            if z<=0:continue
            x=math.isqrt(z)
            if x*x!=z:continue
            sol=small_kshepa_completion(d,State(x,y,k));check('W01',sol.x**2-d*sol.y**2,1);offsets[k]+=1
    try: old=chakravala(d);new=chakravala(d,small_kshepa=True)
    except (RuntimeError,ValueError,ArithmeticError) as exc: comparison.append({'D':d,'status':'hold','reason':str(exc)});continue
    check('W01',new.solution.x**2-d*new.solution.y**2,1)
    check('W01',len(new.multipliers)<=len(old.multipliers),True)
    comparison.append({'D':d,'status':'pass','old_steps':len(old.multipliers),'new_steps':len(new.multipliers),'same_solution':old.solution==new.solution})
for d,expected in ((61,State(1766319049,226153980,1)),(67,State(48842,5967,1))):check('W01',chakravala(d,small_kshepa=True).solution,expected)
plan=globe_construction_plan(12);check('W02',plan['chosen_globe_radius'],6);check('W02',len(plan['stages']),6)
p=reference_rising_derived();check('W03',sum(p),5400);check('W03',all(x>0 for x in p),True);check('W03',sum(rising_periods([0]*3)),21600)
for a,b in zip(p,(1670,1795,1935)):check('W03',abs(a-b)<2,True)
for x in range(-100,101):
    v=RetainedZeroTrace(x).add_own_share(F(1,2)).scale(3);check('W04',v.displayed_zero,0);check('W04',v.restore_prescribed_sequence(),F(9*x,2))
check('W04',solve_retained_example(63)[0],14)
try: fraction_divide((1,1),(0,1))
except (ValueError,ZeroDivisionError): counts['W04']+=1
else:raise AssertionError('ordinary zero division accepted')
def ex(i,label,actual,expected,source,note=''):
    check('W05',actual,expected);rows.append(dict(parent=i,case=label,actual=str(actual),expected=str(expected),source=source,result='PASS',note=note))
def lil(n,label,actual,expected,doc,note=''):ex(f'E-{n:03}-01',label,actual,expected,'research/'+doc,note)
a,b,h=common_denominator(3,1,1,5);c,d,j=common_denominator(a+b,h,1,3);lil(31,'addition',F(c+d,j),F(53,15),'FRACTIONS.md#living-opening-lil-031');a,b,h=common_denominator(1,14,1,63);lil(31,'larger minus smaller',F(a-b,h),F(1,18),'FRACTIONS.md#living-opening-lil-031')
for base,delta,want in [(2,F(1,4),F(9,4)),(3,F(-1,4),F(11,4))]:
    a,b,h=common_denominator(base,1,delta.numerator,delta.denominator);lil(35,'mixed quantity',F(a+b,h),want,'FRACTIONS.md#living-opening-lil-035')
v=compound_proportion(F(5,2),direct=((F(3,7),9),));lil(74,'pala',v,F(105,2),'PROPORTIONAL_MATHEMATICS.md#living-04-lil-074');lil(74,'pala, karsha',source_unit_parts(v,(4,)),((52,2),0),'PROPORTIONAL_MATHEMATICS.md#living-04-lil-074')
v=compound_proportion(104,direct=((63,F(49,4)),));lil(75,'nishka',v,F(182,9),'PROPORTIONAL_MATHEMATICS.md#living-04-lil-075');lil(75,'subdivisions',source_unit_parts(v,(16,16,4,20)),((20,3,8,3,11),F(1,9)),'PROPORTIONAL_MATHEMATICS.md#living-04-lil-075')
lil(81,'measures',inverse_proportion(7,100,5),140,'PROPORTIONAL_MATHEMATICS.md#living-05-lil-081')
for a,b,missing,want in [(3,4,'karna',5),(3,5,'koti',4),(4,5,'bhuja',3)]:lil(137,missing,rational_root(right_side_root(a,b,missing).radicand),want,'PLANE_GEOMETRY.md#living-09-lil-137')
lil(139,'exact radicand',right_side_root(F(13,4),F(13,4)).radicand,F(169,8),'PLANE_GEOMETRY.md#living-09-lil-139');lil(139,'documented nearest root',approximate_fraction_root(F(169,8),100),F(3677,800),'PLANE_GEOMETRY.md#living-09-lil-139','Approximation method from adjacent LIL-140; floor profile retained separately.')
for m,t,b,c in [('ratio',2,16,20),('ratio',3,9,15),('ratio',5,5,13),('difference',2,35,37),('difference',4,16,20),('difference',6,9,15)]:lil(143,f'{m} {t}',triangle_given_leg(12,t,m),(12,b,c),'PLANE_GEOMETRY.md#living-09-lil-143')
for a,b,want in [(2,1,(3,4,5)),(3,2,(5,12,13)),(4,2,(12,16,20))]:lil(148,f'{a},{b}',tuple(sorted(right_triangle(a,b))),want,'PLANE_GEOMETRY.md#living-09-lil-148')
lil(170,'side product radicand',side_product_area((14,9,13,12)).radicand,19800,'PLANE_GEOMETRY.md#living-11-lil-170');lil(170,'actual trapezium area',equal_height_area(14,9,12),138,'PLANE_GEOMETRY.md#living-11-lil-170')
for profile,c,di in [('sukshma',F(27489,1250),F(27500,3927)),('sthula',22,7)]:lil(200,profile+' circumference',circle_measures(7,profile)[0],c,'CIRCULAR_GEOMETRY.md#living-06-lil-200');lil(200,profile+' inverse',22/circle_measures(1,profile)[0],di,'CIRCULAR_GEOMETRY.md#living-06-lil-200')
a,b=minor_sagitta(10,6);lil(205,'sagitta',a-rational_root(b.radicand),1,'CIRCULAR_GEOMETRY.md#living-07-lil-205');lil(205,'chord',rational_root(full_chord(10,1).radicand),6,'CIRCULAR_GEOMETRY.md#living-07-lil-205');lil(205,'diameter',diameter_from_chord(6,1),10,'CIRCULAR_GEOMETRY.md#living-07-lil-205')
chords=(42,82,120,154,184,208,226,236,240);chordrows=[]
for i,j in enumerate(chords,1):
    a,k=approximate_minor_arc(240,18,j);lil(213,f'nearest index {i}',(max(F(0),a-i-F(1,2))**2<=k.radicand<=(a-i+F(1,2))**2),True,'CIRCULAR_GEOMETRY.md#living-07-lil-213','Rounded inverse at stated integer resolution.')
    v=approximate_chord(240,18,i);w=approximate_chord(240,754,42*i);chordrows.append(dict(index=i,source=j,normalized=str(v),rounded_length=str(w),normalized_nearest=round(v),rounded_length_nearest=round(w)))
for a,h,u,v in [(144,9,1296,432),(circle_measures(10,'sukshma')[1],5,F(3927,10),F(1309,10)),(circle_measures(10,'sthula')[1],5,F(2750,7),F(2750,21))]:lil(219,'uniform and pointed',pointed_excavation(a,h),(u,v),'SOLID_GEOMETRY.md#living-08-lil-219')
for g,w in [('coarse',600),('fine',F(6000,11)),('awned',F(2000,3))]:lil(228,g,grain_heap_estimate(60,g),w,'SOLID_GEOMETRY.md#living-12-lil-228')
lil(260,'merged and filtered',merged_remainder_candidates(5,10,63,7,14),(14,21,(14,)),'KUTTAKA.md#living-04-lil-260')
for n,ds,c,s in [(262,(2,8),2,110),(262,(3,9,8),6,4440),(262,tuple(range(2,10)),40320,2463999975360),(265,(2,2,1,1),6,9999),(265,(4,8,5,5,5),20,1199988)]:
    lil(n,f'{ds} count',fixed_digit_count(ds),c,f'COMBINATORICS.md#living-04-lil-{n}');lil(n,f'{ds} sum',fixed_digit_sum(ds),s,f'COMBINATORICS.md#living-04-lil-{n}')
for n,w in [(10,3628800),(4,24)]:lil(263,f'{n} distinct emblems',arrangement_count(n,n),w,'COMBINATORICS.md#living-04-lil-263')
def csvout(name,rs):
    with (D/name).open('w',newline='') as f: w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rs for k in r)));w.writeheader();w.writerows(rs)
csvout('cycle15_r9_examples.csv',rows);csvout('cycle15_r9_chord_discrepancy.csv',chordrows);csvout('cycle15_r9_chakravala_comparison.csv',comparison)
report=dict(assertions=dict(counts),offset_states=dict(offsets),comparisons=len(comparison),comparisons_pass=sum(r['status']=='pass' for r in comparison),different_solutions=sum(r.get('same_solution')==False for r in comparison),old_steps=sum(r.get('old_steps',0) for r in comparison),new_steps=sum(r.get('new_steps',0) for r in comparison),example_groups=len(set(r['parent'] for r in rows)),example_checks=len(rows),rising_exact=list(map(str,p)),rising_display=list(map(float,p)))
(D/'cycle15_r9_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

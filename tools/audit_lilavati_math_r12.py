"""Dedicated remaining-locus audit. Expected outputs from local working sources.
Exact arithmetic; modern enumeration is validation only. No text-gate claims.
"""
import sys,csv,json,collections,itertools,math
from pathlib import Path
from fractions import Fraction as F
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R)); D=R/'data'
from src import lilavati_measurements as m,lilavati_arithmetic as a,roots,arithmetic as ar,lilavati_procedures as p,lilavati_root_and_remainder as rr,lilavati_square_constructions as sq,lilavati_proportion_and_geometry as pg,lilavati_math as lm,lilavati_series_and_circle as sc,series,lilavati_progression_and_solids as ps,lilavati_triangle_constructions as tc,lilavati_advanced_triangles as at,lilavati_quadrilateral_measure as qm,lilavati_field_areas as fa,lilavati_timber_heaps as th,lilavati_two_shadow as sh,lilavati_kuttaka_variants as kv,combinatorics as co,zero_retained as zr
from src.karani import rational_root,Karani
from src.kuttaka import kuttaka
rows=[];counts=collections.Counter();current=None

def check(w,n,label,actual,expected):
    assert actual==expected,(w,n,label,actual,expected)
    counts[w]+=1;rows.append(dict(worker=w,locus=f'LIL-{n:03}',case=label,actual=str(actual),expected=str(expected),status='PASS'))
def c(n,label,actual,expected):check(current,n,label,actual,expected)
def fails(n,label,fn):
    try:fn()
    except (ValueError,ZeroDivisionError):c(n,label,True,True)
    else:raise AssertionError(label)
current='W01'
relations=[(2,'currency','kakini','varataka',20),(2,'currency','pana','kakini',4),(2,'currency','dramma','pana',16),(2,'currency','niska','dramma',16),(3,'weight_lil3','gunja','yava',2),(3,'weight_lil3','valla','gunja',3),(3,'weight_lil3','dharana','valla',8),(3,'weight_lil3','gadyanaka','dharana',2),(3,'weight_lil3','ghataka','valla',14),(4,'weight_lil4','masa','gunja',5),(4,'weight_lil4','karsa','masa',16),(4,'weight_lil4','pala','karsa',4),(4,'weight_lil4','suvarna','karsa',1),(5,'length','angula','yavodara',8),(5,'length','hasta','angula',24),(5,'length','danda','hasta',4),(5,'length','krosa','danda',2000),(6,'length','yojana','krosa',4),(6,'length','vamsa','hasta',10),(7,'capacity','cubic_hasta','khari',1),(8,'capacity','khari','drona',16),(8,'capacity','drona','adhaka',4),(8,'capacity','adhaka','prastha',4),(8,'capacity','prastha','kudava',4)]
for n,profile,src,dst,f in relations:
 for v in (0,1,F(7,3),123):
  c(n,f'{v} {src} to {dst}',m.convert_native(v,src,dst,profile=profile),v*f)
  c(n,'inverse',m.convert_native(v*f,dst,src,profile=profile),v)
c(6,'square nivartana',m.nivartana_square_area(),400)
c(6,'yojana in angula',m.convert_native(1,'yojana','angula',profile='length'),768000)
fails(3,'cross profile',lambda:m.convert_native(1,'pala','valla',profile='weight_lil3'))
fails(2,'negative',lambda:m.convert_native(-1,'niska','dramma',profile='currency'))
for i,name in enumerate(m.PLACE_NAMES):c(10 if i<14 else 11,name,m.named_place_value(name),10**i)
current='W02'
c(13,'sum',a.addition_layout([2,5,32,193,18,10,100])[0],360);c(13,'difference',a.subtraction_layout(10000,360)[0],9640)
c(17,'place multiplication',a.multiply_by_places(135,12)[0],1620)
for parts in [(4,8),(10,2),(20,-8)]:c(17,str(parts),a.multiply_by_parts(135,parts),1620)
for d in [2,3,4,6]:c(17,'factor split',a.multiply_by_factor_split(135,12,d),1620)
for n,d in [(1620,12),(540,4),(405,3)]:c(17,'division',a.divide_by_places(n,d)[:2],(135,0))
for n,s in [(9,81),(14,196),(297,88209),(10005,100100025)]:
 c(21,str(n),a.square_by_places(n)[0],s);c(23,str(s),(roots.square_root(s).root,roots.square_root(s).remainder),(n,0))
for n in (4,9):c(23,str(n),roots.square_root(n).root,math.isqrt(n))
for n,v in [(9,729),(27,19683),(125,1953125)]:c(27,'cube',a.cube_by_places(n)[0],v);c(27,'cube root',roots.cube_root(v).root,n)
for x,y in [(4,5),(6,8),(4,10)]:c(21,'split',a.square_by_parts(x,y),(x+y)**2)
current='W03'
# Independent exact rational comparisons; retained zero profile is not rational division.
x,y,h=a.common_denominator(1,63,1,14,7);c(31,'difference',F(y-x,h),F(1,18));x,y,h=a.common_denominator(3,1,1,5);x,y,h=a.common_denominator(x+y,h,1,3);c(31,'sum',F(x+y,h),F(53,15))
c(33,'nested portion',a.fraction_chain(map(F,['1/2','2/3','3/4','1/5','1/16','1/4'])),F(1,1280))
v=sum(map(F,['1/5','1/4','1/3','1/2','1/6']));c(38,'sum and remainder',(v,3-v),(F(29,20),F(31,20)))
for n,fn,left,right,expected in [(40,ar.fraction_multiply,(7,3),(15,7),5),(40,ar.fraction_multiply,(1,2),(1,3),F(1,6)),(42,ar.fraction_divide,(5,1),(7,3),F(15,7)),(42,ar.fraction_divide,(1,6),(1,3),F(1,2))]:c(n,'fraction',F(*fn(left,right)),expected)
for pow,v in [(2,F(49,4)),(3,F(343,8))]:c(44,'power',F(7,2)**pow,v);c(44,'root',a.rational_power_root(v,pow),F(7,2))
c(45,'zero magnitude',(0+5,0**2,0**3,5*0),(5,0,0,0));fails(45,'ordinary division by zero',lambda:ar.fraction_divide((10,1),(0,1)))
for i in range(-40,41):
 z=zr.RetainedZeroTrace(i).add_own_share(F(1,2)).scale(3);c(46,'retained trace',(z.displayed_zero,z.restore_prescribed_sequence()),(0,F(9*i,2)))
c(47,'specified restoration',zr.solve_retained_example(63)[0],14);c(47,'zero roots',(roots.square_root(0).root,roots.cube_root(0).root),(0,0))
current='W04'
ops=[('multiply',3),('self_share',F(3,4)),('divide',7),('self_share',-F(1,3)),('square',None),('subtract',52),('root',None),('add',8),('divide',10)]
c(50,'reverse',p.reverse_operations(2,ops),28);c(50,'forward',(F(28)*3*F(7,4)/7*F(2,3))**2-52,144)
c(52,'trial',p.ishta_scale(3,F(17,4),68),48)
c(53,'lotus',p.ishta_scale(1,1-sum(map(F,['1/3','1/5','1/6','1/4'])),6),120)
c(54,'remaining',a.initial_from_remainder(63,map(F,['1/2','2/9','1/4','6/10'])),540)
c(55,'bees',p.ishta_scale(1,1-F(1,5)-F(1,3)-3*(F(1,3)-F(1,5)),1),15)
for t,expected in [(F(1,2),(1,F(3,2))),(1,(F(7,2),F(57,8))),(2,(F(31,4),F(993,32)))]:c(62,'first construction',sq.square_pair_first(t),expected)
for t,expected in [(1,(1,F(3,2))),(2,(1,F(9,4))),(3,(1,F(19,6))),(F(1,3),(1,F(11,6)))]:c(62,'second construction',sq.square_pair_second(t),expected)
for n,v,k,s,w in [(67,2,-F(7,2),1,16),(68,1240,9,1,961),(69,6,-10,F(7,8),144),(70,10,-4,F(1,2),100),(71,1,-F(1,2),F(1,9),36),(72,1200,18,F(4,3),576)]:
 c(n,'root solution includes original',w in rr.scaled_root_quantity(v,k,s),True);c(n,'independent forward',s*w+k*math.isqrt(w),v)
c(71,'double half',2*rr.scaled_root_quantity(1,-F(1,2),F(1,9))[0],72)
current='W05'
c(89,'exchange',pg.exchanged_quantity(10,16,300,1,30),16);c(91,'principal fruit',pg.split_principal_interest(1000,100,1,5,12),(625,375))
# Source gives equal fruit for three loans; verify proportional allocation directly.
weights=[F(100,35),F(100,30),F(100,20)]; shares=p.allocate_proportion(94,weights);c(93,'principal shares',tuple(shares),(24,28,42));c(93,'fruit',tuple(x*r/100 for x,r in zip(shares,(35,30,20))),(F(42,5),)*3)
for n in range(1,10):
 t,u=sc.accumulated_sums(n);c(118,'sum',(t,u),(sum(range(1,n+1)),sum(sum(range(1,i+1)) for i in range(1,n+1))))
 c(120,'square/cube sums',(series.square_sum(n),series.cube_sum(n)),(sum(i*i for i in range(1,n+1)),sum(i**3 for i in range(1,n+1))))
c(122,'progression',lm.progression_layout(4,5,15),(74,39,585));c(123,'progression',lm.progression_layout(7,5,8),(42,F(49,2),196));c(125,'first',lm.progression_first(105,7,3),6);c(127,'increment',lm.progression_increment(80,7,2),F(22,7));c(129,'count',ps.progression_count(360,3,2),18);c(131,'geometric total',lm.geometric_sum(2,2,30),2147483646)
for n in range(1,4):
 pats=range(2**n);k=[0,0,0]
 for A,B,C,E in itertools.product(pats,repeat=4):k[0 if A==B==C==E else 1 if A==C and B==E else 2]+=1
 c(133,f'four-pada enumeration {n}',ps.metre_class_counts(n),tuple(k))
c(134,'eight positions',ps.metre_class_counts(8),(256,65280,4294901760))
current='W06'
for a0,b0,missing,w in [(3,4,'karna',5),(3,5,'koti',4),(4,5,'bhuja',3)]:c(137,missing,rational_root(ps.right_side_root(a0,b0,missing).radicand),w)
c(139,'squared diagonal',ps.right_side_root(F(13,4),F(13,4)).radicand,F(169,8));c(139,'near root',tc.approximate_fraction_root(F(169,8),100),F(3677,800))
for q in range(1,20):
 v=F(q,7); r=tc.approximate_fraction_root(v,100,'floor'); c(140,'floor interval',r*r<=v<(r+F(1,100*v.denominator))**2,True)
for method,t,b,k in [('ratio',2,16,20),('ratio',3,9,15),('ratio',5,5,13),('difference',2,35,37),('difference',4,16,20),('difference',6,9,15)]:c(143,method,tc.triangle_given_leg(12,t,method),(12,b,k))
for t,w in [(2,(51,68,85)),(4,(75,40,85))]:c(145,'hypotenuse',tc.triangle_given_hypotenuse(85,t),w)
for u in range(2,30):
 for v in range(1,u):
  x,y,z=p.right_triangle(u,v);c(147,'square identity',x*x+y*y,z*z)
for u,v,w in [(2,1,(3,4,5)),(3,2,(5,12,13)),(4,2,(12,16,20))]:c(148,'three sides',tuple(sorted(p.right_triangle(u,v))),w)
c(150,'bamboo',tc.broken_bamboo(32,16),(12,20))
c(152,'meeting',at.equal_path_meeting(9,27),(12,15));c(155,'lotus',at.leg_and_hypotenuse_difference(2,F(1,2)),(F(15,4),F(17,4)));c(157,'journey',at.equal_journey_rise(100,200),(50,250));c(159,'sum',at.legs_from_hypotenuse(17,23),(8,15));c(160,'difference',at.legs_from_hypotenuse(13,7,'difference'),(5,12))
for l,x,y in [(5,3,2),(10,6,4),(15,9,6),(20,12,8)]:c(162,'crossed cords',at.crossed_cords(15,10,l),(6,x,y))
for sides in [(3,6,2,12),(3,6,9)]:c(164,'impossible field',qm.is_aksetra(*sides),True)
c(167,'interior',qm.abadha_measure(14,13,15),(5,9,Karani(144),Karani(7056)));c(168,'exterior',qm.abadha_measure(9,10,17),(-6,15,Karani(64),Karani(1296)))
c(170,'actual area',qm.equal_height_phala(14,9,12,parallel=True),138)
for d,other,area in [(30,40,600),(14,48,336)]:c(174,'rhombus',qm.equal_side_diagonal(25,d),(Karani(other**2),Karani(area**2)))
c(174,'square',qm.equal_diagonal_rectangle(25,25),(Karani(1250),625));c(174,'rectangle',qm.equal_diagonal_rectangle(6,8),(Karani(100),48));c(175,'trapezium',qm.equal_height_phala(22,11,12,parallel=True),198)
for d in (77,80):
    for left,right in ((68,75),(51,40)):
        proj,h2=pg.triangle_components(d,left,right)
        c(176,f'admissible diagonal {d}',0<proj<d and h2>0 and proj*proj+h2==left*left and (d-proj)**2+h2==right*right,True)
current='W07'
chords=(42,82,120,154,184,208,226,236,240)
# Compare rounding with exact rational inequalities; discrepancy is an observed result, not a successful source match.
for C,step,w in [(18,1,(42,82,120,154,184,208,225,236,240)),(754,42,(42,83,120,154,184,208,226,236,240))]:
 c(211,'rounded chord profile',tuple(round(p.approximate_chord(240,C,step*i)) for i in range(1,10)),w)
for i,j in enumerate(chords,1):
 b,k=sc.approximate_minor_arc(240,18,j);c(213,'inverse nearest index',max(F(0),b-i-F(1,2))**2<=k.radicand<=(b-i+F(1,2))**2,True)
for n in (215,216):c(n,'mean volume',sc.sampled_excavation_volume((10,11,12),(6,5,7),(2,4,3)),198)
c(218,'tapered excavation',p.excavation_volume(10,12,5,6,7),490)
c(219,'pointed square',ps.pointed_excavation(144,9),(1296,432))
for profile,expected in [('sukshma',(F(3927,10),F(1309,10))),('sthula',(F(2750,7),F(2750,21)))]:
    c(219,'circular '+profile,ps.pointed_excavation(lm.circle_measures(10,profile)[1],5),expected)
c(222,'brick quantities',ps.brick_course_measure(8,5,3,18,12,3),(120,F(3,64),2560,24))
for row in csv.DictReader((D/'cycle12_native_examples.csv').open()):
 case=row['case'];v=tuple(map(int,row['input'].split(';')))
 if case=='longitudinal':n,actual=224,th.longitudinal_saw_area(*v)
 elif case=='transverse':n,actual=226,th.transverse_saw_area(*v)
 elif case=='lamp height':n,actual=237,p.lamp_height(*v)
 elif case=='ground distance':continue
 else:
  pos,grain=case.split();n={'open':228,'wall':230,'inner':230,'outer':231}[pos];actual=th.grain_heap_estimate(v[0],grain,pos)
 c(n,case,actual,F(row['expected']))
c(233,'shadows',sh.shadow_pair(19,13,12),(F(7,2),F(45,2),F(25,2),F(51,2)))
c(240,'two shadow',sh.two_shadow_height(12,8,12,52),(156,(104,156),(96,144)))
current='W08'
for method in ('dividend','divisor','both'):c(249,method,kv.pair_cancel(100,63,90,method),(18,30))
c(249,'negative offset',kv.complement_subtraction(100,63,90),(45,70));c(251,'plus',kv.offset_reduction(60,13,16),(11,52));c(251,'minus',kv.complement_subtraction(60,13,16),(2,8));c(253,'plus',kv.offset_reduction(5,3,23),(2,11));c(253,'minus',kv.offset_reduction(5,3,-23),(1,-6));c(253,'positive shift',kv.shift_family(5,3,1,-6,2),(7,4))
for divisor in range(1,30):
 for q in range(-4,5):c(254,'divisible offset',kv.offset_reduction(5,divisor,q*divisor),(0,q))
for offset in (0,65):
 for t in range(3):c(255,'solution family',kv.shift_family(5,13,*kv.offset_reduction(5,13,offset),t),(13*t,offset//13+5*t))
z=rr.remainder_unfold(7,13,[60,60,30,12]);r=7
for f,k in zip([60,60,30,12],z):c(258,'remainder level',f*k.multiplier-r,13*k.quotient);r=k.multiplier
c(260,'simultaneous remainders',rr.merged_remainder_candidates(5,10,63,7,14),(14,21,(14,)))
current='W09'
for n,digits,count,total in [(262,(2,8),2,110),(262,(3,9,8),6,4440),(262,tuple(range(2,10)),40320,2463999975360),(265,(2,2,1,1),6,9999),(265,(4,8,5,5,5),20,1199988)]:
 c(n,'count',co.fixed_digit_count(digits),count);c(n,'sum',co.fixed_digit_sum(digits),total)
 vals={sum(d*10**i for i,d in enumerate(reversed(t))) for t in itertools.permutations(digits)};c(n,'independent enumeration',(len(vals),sum(vals)),(count,total))
for n,w in [(10,3628800),(4,24)]:c(263,'distinguished emblems',co.arrangement_count(n,n),w)
c(267,'six distinct digits',co.arrangement_count(9,6),60480);c(267,'enumeration',sum(1 for _ in itertools.permutations(range(1,10),6)),60480)
c(270,'five positions sum 13',co.positive_digit_sum_count(13,5),495);c(270,'enumeration',sum(sum(t)==13 for t in itertools.product(range(1,10),repeat=5)),495)
with (D/'lilavati_r12_checks.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
report={'checks':len(rows),'workers':dict(counts),'checked_loci':sorted({r['locus'] for r in rows}),'failures':[]}
(D/'lilavati_r12_results.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

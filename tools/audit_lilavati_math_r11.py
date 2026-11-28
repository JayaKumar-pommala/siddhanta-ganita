"""R11 independent arithmetic audit. Existing local source dossiers, not fresh collation."""
import sys,csv,json,itertools,math,collections
from pathlib import Path
from fractions import Fraction as F
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R));D=R/'data'
from src import lilavati_mixtures_and_constructions as mx,lilavati_procedures as p,lilavati_proportion_and_geometry as pg,lilavati_math as lm,lilavati_series_and_circle as sc,lilavati_root_and_remainder as rr,lilavati_progression_and_solids as ps,algebra as alg,kuttaka as ku,combinatorics as co
rows=[]; counts=collections.Counter();fail=[];examples=[]
def eq(i,a,b):
 counts[i]+=1
 if a!=b:fail.append([i,str(a),str(b)])
def reject(i,fn,*a,**kw):
 try:fn(*a,**kw)
 except (ValueError,ZeroDivisionError):eq(i,True,True)
 else:eq(i,False,True)
def rec(i,w,loci,fn,cond,proof,complete='',limit=''):
 rows.append(dict(id=i,worker=w,loci=loci,callable=fn,conditions=cond,derivation=proof,proof_complete_loci=complete,limitation=limit))
def ex(i,locus,a,b):
 eq(i,a,b);examples.append(dict(rule=i,locus=locus,actual=str(a),expected=str(b),pass_check=a==b))
rec('N01','W01','096–097','p.filling_time','positive durations; equal vessel; constant inflow','Each stream fills 1/t per time; after T total filling equals T sum(1/t)=1.','096','No physical variable-flow claim.')
for a,b,c in itertools.product(range(1,11),repeat=3):
 t=p.filling_time([a,b,c]);eq('N01',sum(t/x for x in (a,b,c)),1)
ex('N01','097',p.filling_time([1,F(1,2),F(1,3),F(1,6)]),F(1,12));reject('N01',p.filling_time,[0,2])
rec('N02','W01','098–100','mx.commodity_bundle','positive prices, lots, shares; nonnegative budget','Uniform scale preserves all quantity ratios; total scaled share cost equals budget.','098','LIL-099 and 100 electronic numeric discrepancies retained.')
for a,b,c in itertools.product(range(1,8),repeat=3):
 q,k=mx.commodity_bundle(c,[(a,2,3),(b,5,2)]);eq('N02',sum(k),c);eq('N02',q[0]*2,q[1]*3);eq('N02',k,(q[0]*a/2,q[1]*b/5))
ex('N02','099',mx.commodity_bundle(F(13,64),[(1,F(7,2),2),(1,8,1)]),((F(7,12),F(7,24)),(F(1,6),F(7,192))))
ex('N02','100',mx.commodity_bundle(16,[(32,1,1),(F(1,8),1,16),(F(1,8),F(1,2),8)]),((F(4,9),F(64,9),F(32,9)),(F(128,9),F(8,9),F(8,9))))
rec('N03','W01','101–102','mx.equal_gem_values','n>=2; positive residual N_i-ng; nonnegative gift; positive chosen scale','Final value is (N_i-ng)p_i+g sum(p_j). Equal residual products imply equality; choosing product of residuals gives integral prices for integer counts.','101','No unique scale; 596/576 discrepancy retained.')
for ns in itertools.product(range(4,10),repeat=3):
 prices,z=mx.equal_gem_values(ns);eq('N03',tuple((n-2)*prices[i]+sum(prices[j] for j in range(3) if i!=j) for i,n in enumerate(ns)),(z,)*3)
ex('N03','102',mx.equal_gem_values([8,10,100,5],chosen=96),((24,16,1,96),233));ex('N03','102',mx.equal_gem_values([8,10,100,5]),((576,384,24,2304),5592))
rec('N04','W02','103–105','mx.gold_grade; mx.refined_gold','positive masses, nonnegative grade; fixed product under source model','Product sum P equals combined mass times grade. Either final mass or final grade determines the other by division.','103','Idealized source model; no physical refining claim.')
for m,n,g,h in itertools.product(range(1,6),repeat=4):
 lots=[(m,g),(n,h)];a,b,c=mx.gold_grade(lots);eq('N04',(a,b*a,c),(m+n,m*g+n*h,m*g+n*h));eq('N04',mx.refined_gold(lots,mass=2)*2,c);eq('N04',mx.refined_gold(lots,grade=3)*3,c)
lots=[(10,13),(4,12),(2,11),(4,10)];ex('N04','104',mx.gold_grade(lots),(20,12,240));ex('N04','105',mx.refined_gold(lots,mass=16),15);ex('N04','105',mx.refined_gold(lots,grade=16),15)
rec('N05','W02','106–109','mx.unknown_gold_grade; mx.unknown_gold_mass','positive known mass; positive supplied unknown mass for grade; nonnegative result; distinct target and unknown grade for mass','Expand (M+u)T=P+uG and isolate the missing product or mass. G=T leaves mass undetermined or inconsistent.','106;108')
for m,u,g,h in itertools.product(range(1,7),repeat=4):
 t=F(m*g+u*h,m+u);eq('N05',mx.unknown_gold_grade([(m,g)],u,t),h)
 if h!=t:eq('N05',mx.unknown_gold_mass([(m,g)],h,t),u)
reject('N05',mx.unknown_gold_mass,[(1,3)],3,3);ex('N05','107',mx.unknown_gold_grade([(8,10),(2,11)],6,12),15);ex('N05','109',mx.unknown_gold_mass([(3,10),(1,14)],16,12),1)
rec('N06','W02','110–111','mx.two_gold_weights','low < target < high; positive chosen scale','Opposite grade differences cancel when weighted deviations from target are added. Scale remains arbitrary.','110')
for l,t,h in itertools.combinations(range(11),3):
 for k in (F(1,2),1,2):
  a,b=mx.two_gold_weights(l,h,t,k);eq('N06',a*(l-t)+b*(h-t),0)
ex('N06','111',mx.two_gold_weights(10,16,12),(4,2))
rec('N07','W03','177–179','pg.triangle_components; pg.diagonal_from_altitude','positive base, side, altitude; explicit signed foot; rational projection for inverse','Right triangle gives p²=s²-h²; the other diagonal squared is (b-p)²+h². Forward subtraction of two side squares recovers p.','178;179','177 is explanatory and remains partial; nonrational projections retained as hold.')
for a,h,s in [(3,4,5),(5,12,13),(8,15,17),(7,24,25)]:
 for b,k,sign in itertools.product(range(1,25),range(1,5),(-1,1)):
  proj,d2=pg.diagonal_from_altitude(b,s*k,h*k,foot_direction=sign);eq('N07',(proj,d2),(sign*a*k,(b-sign*a*k)**2+(h*k)**2))
  root=math.isqrt(d2.numerator) if d2.denominator==1 else -1
  if root>=0 and root*root==d2:eq('N07',pg.triangle_components(b,s*k,root),(proj,(h*k)**2))
ex('N07','178',pg.triangle_components(75,68,77),(F(144,5),F(308,5)**2));ex('N07','179',pg.diagonal_from_altitude(75,68,F(308,5),foot_direction=1),(F(144,5),5929));reject('N07',pg.diagonal_from_altitude,5,3,4,foot_direction=1)
rec('N08','W03','180–183','pg.quadrilateral_diagonal_exact','two strict triangles on opposite sides of chosen diagonal; rational perpendiculars','Area is sum of triangle areas. Difference of projections and sum of altitudes form the two legs for the other diagonal.','180;181;183','182 full textual bound not established; no promotion of that proof.')
for k in range(1,31):
 b=77*k;res=pg.quadrilateral_diagonal_exact(b,68*k,75*k,51*k,40*k);eq('N08',res,(32*k,45*k,60*k,24*k,(85*k)**2,3234*k*k))
ex('N08','180–183',pg.quadrilateral_diagonal_exact(77,68,75,51,40),(32,45,60,24,7225,3234));reject('N08',pg.quadrilateral_diagonal_exact,100,1,1,1,1)
rec('N09','W03','184–187','pg.parallel_side_geometry','bottom > top >0; side lengths make strict difference-base triangle','Subtract parallel bases; the two lateral sides and their common height form the difference-base triangle. Add the appropriate base segment to recover each diagonal.','184','185 inequality and source rounding still open; examples retain profile distinction.')
for k in range(1,41):
 b,t,l,r=[x*k for x in (60,25,52,39)];z=pg.parallel_side_geometry(b,t,l,r);eq('N09',z,(F(172*k,5),F(38016*k*k,25),5049*k*k,2176*k*k,F(85,2)**2*F(38016,25)*k**4))
rec('N10','W04','188–190','mx.prescribed_diagonal_squares; mx.constructed_quad_from_right_triangles','positive nondegenerate ordered sides; prescribed construction, not arbitrary quadrilateral','For right triangles, products of the original legs yield diagonal candidates. Expand their product using the two right-triangle identities; it equals ac+bd of scaled sides.','189;190','188 configuration-specific derivation not exhaustive.')
triples=[(3,4,5),(5,12,13),(8,15,17),(7,24,25),(20,21,29)]
for (a,b,c),(d,e,f),k in itertools.product(triples,triples,range(1,11)):
 s,ds,h=mx.constructed_quad_from_right_triangles((a*k,b*k,c*k),(d,e,f));sq=mx.prescribed_diagonal_squares(s);eq('N10',sq,tuple(x*x for x in ds));eq('N10',ds[0]*ds[1],s[0]*s[2]+s[1]*s[3]);eq('N10',h,c*k*f)
ex('N10','190',mx.constructed_quad_from_right_triangles((3,4,5),(5,12,13)),((25,39,60,52),(56,63),65))
rec('N11','W04','191–198','mx.sandhi_segments; mx.diagonal_crossing; mx.suchi_extension','positive inward offsets; noncrossed upper points; exact side and diagonal triangles','At each foot, proportional triangles give lower segments. The diagonal intersection solves x q/b=(b-x)p/b. The lateral extensions satisfy x/u=z/h and (b-x)/v=z/k; hence apex z=b/(u/h+v/k).','193;194;195;196;197;198','191–192 compound problem; proof coverage is distinct from full original layout.')
for k in range(1,81):
 B=300*k;h,j=189*k,224*k;u,v=48*k,132*k;side=(195*k,260*k);di=(315*k,280*k)
 feet,perps,lower=mx.sandhi_segments(B,(h,j),side,di,(u,v));eq('N11',(feet,perps,lower),((252*k,168*k),(64*k,99*k),(80*k,165*k)))
 poles,z,(x,y)=mx.diagonal_crossing(B,(h,j),(u,v));eq('N11',(x+y,z),(B,144*k));eq('N11',(z,poles[1]*x/B,poles[0]*y/B),(144*k,)*3)
 (x,y),z,(s,t)=mx.suchi_extension(B,(h,j),(u,v),side);eq('N11',(x+y,x*h/u,y*j/v),(B,z,z));eq('N11',(s*s,t*t),(x*x+z*z,y*y+z*z));eq('N11',(x,y,z),(F(1536*k,17),F(3564*k,17),F(6048*k,17)))
rec('N12','W05','199–203','lm.circle_measures; lm.diameter_from_circumference; sc.alternate_area_and_volume','nonnegative diameter/circumference; named source profile','Substitution proves C=kD, A=CD/4, surface=4A, V=surface*D/6. Inverse division recovers D; rough cube rule equals 11D³/21.','199','Validates profile consistency, not independent geometrical proof of sphere formula or constants.')
for d in range(0,101):
 for pr,k in [('sukshma',F(3927,1250)),('sthula',F(22,7))]:
  c,a,s,v=lm.circle_measures(d,pr);eq('N12',(c,a,s,v),(d*k,d*d*k/4,d*d*k,d**3*k/6));eq('N12',lm.diameter_from_circumference(c,pr),d);eq('N12',sc.alternate_area_and_volume(d,pr),(a,F(11,21)*d**3))
ex('N12','202',lm.circle_measures(7),(F(27489,1250),F(192423,5000),F(192423,1250),F(448987,2500)))
rec('N13','W05','205–209','lm.full_chord; lm.diameter_from_chord; sc.polygon_side','positive diameter; sagitta within diameter; inverse positive sagitta; polygon count 3..9','The diameter split gives half-chord squared = sagitta*(D-sagitta). Inverse follows by division. Polygon table is a prescribed scale, not a proof of exact physical chords.','','206–209 numerical profile only; 205 case verified.')
ex('N13','205',lm.full_chord(10,1).radicand,36);ex('N13','205',lm.diameter_from_chord(6,1),10)
for d in (1,7,2000,120000):
 for n,c in enumerate((103923,84853,70534,60000,52055,45922,41031),3):eq('N13',sc.polygon_side(d,n),F(d*c,120000))
reject('N13',sc.polygon_side,1,10)
rec('N14','W06','074–076;085','rr.source_unit_parts; rr.source_unit_value','explicit integer radices; canonical nonnegative components','Successive quotient and remainder at each radix are exactly inverted by nested divide-and-add.','', 'Mixed-unit arithmetic only; does not exhaust historical valuation questions.')
for num,den in itertools.product(range(0,101),range(1,26)):
 v=F(num,den);a,r=rr.source_unit_parts(v,(16,16,4,20));eq('N14',rr.source_unit_value(a,(16,16,4,20),r),v)
ex('N14','085',rr.source_unit_parts(F(175,192),(16,16,4,20)),((0,14,9,1,6),F(2,3)))
rec('N15','W06','080–087','p.inverse_proportion; p.compound_proportion','nonzero denominator; fixed product or independently proportional factors','Multiply each direct ratio and divide each inverse ratio; conserved product and explicitly assumed proportionality establish results.','','082 alternate ordering and all historical layouts not fully reviewed.')
ex('N15','080',p.inverse_proportion(10,1,15),F(2,3));ex('N15','081',p.inverse_proportion(7,100,5),140)
ex('N15','083',p.compound_proportion(5,[(1,12),(100,16)]),F(48,5));ex('N15','084',p.compound_proportion(F(26,5),[(F(4,3),F(16,5)),(100,F(125,2))]),F(39,5));ex('N15','085',p.compound_proportion(100,[(3,F(1,2)),(8,F(7,2)),(8,1)]),F(175,192));ex('N15','086',p.compound_proportion(100,[(12,8),(16,12),(14,10),(30,14)]),F(50,3));ex('N15','087',p.compound_proportion(8,[(12,8),(16,12),(14,10),(30,14),(1,6)]),8)
for a,b,c in itertools.product(range(1,8),repeat=3):eq('N15',p.inverse_proportion(a,b,c)*c,a*b)
rec('N16','W07','242–247','ku.mutual_divisor; ku.kuttaka','positive integer dividend/divisor and signed integer offset; divisibility gate','Mutual division preserves common divisors; direct enumeration independently confirms reduced least representative and period.','','Complete verse-by-verse quotient ladder and textual ordering remain open.')
for a,b,c in itertools.product(range(1,20),range(1,20),range(-5,6)):
 poss=[x for x in range(b) if (a*x+c)%b==0];eq('N16',ku.mutual_divisor(a,b),math.gcd(a,b))
 if poss:
  z=ku.kuttaka(a,b,c);eq('N16',(z.multiplier,a*z.multiplier+c),(min(poss),b*z.quotient));eq('N16',z.multiplier_step,b//math.gcd(a,b))
 else:reject('N16',ku.kuttaka,a,b,c)
rec('N17','W07','114–116','sc.selection_row','distinct choices; positions distinguished; empty choice counted only where intended','Every subset of n positions occurs exactly once in binary enumeration. Group by count of selected positions.','','Individual applications must be interpreted separately.')
for n in range(0,13):
 hist=collections.Counter(sum(x) for x in itertools.product((0,1),repeat=n));eq('N17',sc.selection_row(n),tuple(hist[i] for i in range(n+1)))
rec('N18','W08','056–059','alg.sum_difference; p.square_difference_pair','known sum/difference; nonzero difference for square-difference inverse','Adding and subtracting equations yields halves. Difference of squares factors as sum times difference.','056;058')
for a in range(1,51):
 for b in range(0,a):
  eq('N18',alg.sum_difference(a+b,a-b),(a,b));eq('N18',p.square_difference_pair(a*a-b*b,a-b),(a,b))
ex('N18','057',alg.sum_difference(101,25),(63,38));ex('N18','059',p.square_difference_pair(400,8),(29,21))
for r in rows:r['checks']=counts[r['id']];r['status']='PASS' if not any(x[0]==r['id'] for x in fail) else 'FAIL'
for name,rrr in [('lilavati_r11_proofs.csv',rows),('lilavati_r11_example_checks.csv',examples)]:
 with (D/name).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rrr[0]));w.writeheader();w.writerows(rrr)
result=dict(checks=sum(counts.values()),counts=dict(counts),failures=fail,example_checks=len(examples),rules=len(rows));(D/'lilavati_r11_results.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2));assert not fail

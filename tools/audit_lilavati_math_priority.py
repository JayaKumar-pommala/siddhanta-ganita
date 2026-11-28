"""Independent exact arithmetic audit of selected LIL rules; no external solver in production."""
import csv, json, sys, math, itertools, collections
from pathlib import Path
from fractions import Fraction as F
R=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(R))
from src import (lilavati_advanced_triangles as at,lilavati_field_areas as fa,lilavati_triangle_constructions as tc,lilavati_procedures as p,lilavati_math as lm,lilavati_series_and_circle as sc,lilavati_progression_and_solids as ps,lilavati_timber_heaps as th,lilavati_two_shadow as sh,lilavati_kuttaka_variants as kv,lilavati_root_and_remainder as rr,series,combinatorics as co)
from src.karani import rational_root
D=R/'data'; counts=collections.Counter(); records=[]; failures=[]
def check(i,actual,expected,case=''):
    counts[i]+=1
    if actual!=expected: failures.append((i,case,str(actual),str(expected)))
def reject(i,fn,*args):
    try: fn(*args)
    except (ValueError,ZeroDivisionError): check(i,True,True,'domain rejection')
    else: check(i,False,True,'domain rejection')
def row(i,loci,source,fn,domain,proof,limit=''):
    records.append(dict(id=i,loci=loci,source=source,callable=fn,conditions=domain,derivation=proof,limitation=limit))
S='research/SERIES.md'; G='research/lilavati/LILAVATI_CYCLE_10.md'; A='research/lilavati/LILAVATI_CYCLE_11.md'; C='research/CIRCULAR_GEOMETRY.md'; V='research/SOLID_GEOMETRY.md'; T='research/lilavati/LILAVATI_CYCLE_12.md'; H='research/SHADOW_MATHEMATICS.md'; K='research/KUTTAKA.md'; B='research/COMBINATORICS.md'; J='research/lilavati/LILAVATI_CYCLE_09.md'
row('M01','112–113',B,'sc.selection_row','integer n≥0; empty selection separately counted','Each r-subset has r predecessors in the (r−1)-row, and each predecessor has n−r+1 extensions. Thus r B_r=(n−r+1) B_(r−1).','Applications 114–116 require separate reading.')
row('M02','117',S,'sc.accumulated_sums','integer n≥0; zero is software boundary','Pair i with n+1−i to obtain S=n(n+1)/2; T_n−T_(n−1)=n(n+1)/2, T_0=0 verifies n(n+1)(n+2)/6.')
row('M03','119',S,'series.square_sum; series.cube_sum','integer n≥0','Successive differences of n(n+1)(2n+1)/6 and [n(n+1)/2]² are n² and n³ respectively; both start at zero.')
row('M04','121',S,'lm.progression_layout; series.progression_sum','positive integer count; fixed difference','Pair first/last, second/penultimate: every pair totals 2a+(n−1)d; n times their half gives total.')
row('M05','124',S,'lm.progression_first','n>0','Subtract (n−1)d/2 from total/n to recover first term.')
row('M06','126',S,'lm.progression_increment','n>1','Subtract first from total/n and divide by (n−1)/2; n=1 leaves difference undetermined.')
row('M07','128',S,'ps.progression_count','positive a,d,S; integer n; exact root','Multiply total by 2d and add (a−d/2)² to obtain (dn+a−d/2)²; positive root gives n.','Only positive increasing profile.')
row('M08','130',S,'lm.geometric_power','integer n≥0; constant multiplier','For odd exponent remove one factor; for even exponent halve and square; reversing the reductions restores r^n by induction.')
row('M09','132',S,'lm.geometric_sum','integer n≥0; r≠1 in stated quotient','Subtract row from r times row: intermediate terms cancel and (r−1)S=a(r^n−1); r=1 is separately derived.')
row('M10','135–136','research/PLANE_GEOMETRY.md','ps.right_side_root','positive perpendicular sides; known hypotenuse greater than leg','Square on diagonal equals sum of the two squares on perpendicular sides; subtract known square for missing leg. Exact radicands preserve irrational cases.')
row('M11','138',J,'tc.square_sum_difference','rational a,b; signed difference','Expanding (a−b)²+2ab gives a²+b²; expanding (a+b)(a−b) gives a²−b².')
row('M12','141',J,'tc.triangle_given_leg(ratio)','a>0,t>1','With c=tk−a, equation c²−k²=a² reduces to (t²−1)k=2at for k>0.')
row('M13','142',J,'tc.triangle_given_leg(difference)','a>0,0<t<a','If c−k=t, then c+k=a²/t; half sum and difference recover the two quantities.')
row('M14','144',J,'tc.triangle_given_hypotenuse(first)','c>0,t>1','Insert a=tk−c into a²+k²=c²; positive k=2ct/(t²+1).')
row('M15','146',J,'tc.triangle_given_hypotenuse(second)','c>0,t>1','Set k=c−q,a=tq; equation a²+k²=c² yields q=2c/(t²+1).')
row('M16','149',J,'tc.broken_bamboo','0<b<S, straight pole level ground','With upper c and lower h, c+h=S and c²−h²=b², hence c−h=b²/S.')
row('M17','151',G,'at.equal_path_meeting','0<h<D; equal path lengths','h²+x²=(D−x)²; cancel x² to obtain x=(D−h²/D)/2. Strict domain gives positive x and diagonal.')
row('M18','153–154',G,'at.leg_and_hypotenuse_difference','0<d<b; straight rigid lotus model','c−k=d and (c−k)(c+k)=b² give half sum/difference. Lotus height above water is d; depth k.')
row('M19','156',G,'at.equal_journey_rise','h,b>0; equal path lengths','r+√((h+r)²+b²)=h+b; squaring gives 2r(b+2h)=2hb. Positive diagonal verifies no extraneous root.')
row('M20','158',G,'at.legs_from_hypotenuse','c>0, positive rational legs; relation sum or difference','(a+b)²+(a−b)²=2c²; known relation determines the other squared; choose positive legs by half sums.','Irrational legs outside callable profile.')
row('M21','161',G,'at.crossed_cords','positive upright heights; level ground; positive separation if given','At crossing ground distance x from height a, y=b x/L=a(1−x/L); solve x=aL/(a+b), y=ab/(a+b).')
row('M22','163',G,'at.admissible_straight_sides','at least three positive lengths; nondegenerate field','The other sides form a path between longest side endpoints; its length must strictly exceed the straight segment for a nondegenerate field. Equality is collinear.','Only length obstruction, not specified shape or area.')
row('M23','165–166',A,'fa.field_triangle','strict triangle inequalities; signed projection','Subtract equations p²+h²=l² and (b−p)²+h²=r² to solve p; h²=l²−p², area²=b²h²/4.')
row('M24','169',A,'fa.side_product_area','strict side admissibility; triangle exact; 4-side rule approximate in general','For triangle substitute p into b²h²/4; factor numerator as (b+l+r)(−b+l+r)(b−l+r)(b+l−r)/16. Four sides do not fix a height.','Four-factor field quantity not certified exact for arbitrary quadrilateral.')
row('M25','171',A,'fa.side_product_area (counterexample only)','nondegenerate quadrilaterals; fixed side lengths','A square of side 5 has area 25. A rhombus with side 5, diagonals 6 and 8 has area 24. Both have four sides 5, proving no unique area from sides.')
row('M26','172',A,'fa.equal_side_diagonals','0<d<2a; equal-sided simple quadrilateral','Diagonals bisect at right angles; a²=(d/2)²+(e/2)² and four right-triangle areas sum to de/2.')
row('M27','173',A,'fa.equal_height_area','positive parallel bases and common perpendicular','Cut into two triangles using one diagonal; areas b h/2 and t h/2 add.')
row('M28','204',C,'sc.minor_sagitta; lm.full_chord; lm.diameter_from_chord','D>0, 0≤J≤D; minor sagitta; inverse D needs s>0','Right triangle from center gives (D/2−s)²+(J/2)²=(D/2)², hence J²=4s(D−s). Smaller sagitta is selected; inverse is D=J²/(4s)+s.')
row('M29','210',C,'p.approximate_chord','D,C>0; 0≤a≤C; approximate model','P=a(C−a) lies in [0,C²/4]; Q=5C²/4−P≥C². J=4DP/Q lies in [0,D]; a↔C−a leaves it unchanged.','Verifies internal model, not exact physical chord.')
row('M30','212',C,'sc.approximate_minor_arc','D,C>0; 0≤J≤D; approximate chord inverse','Cross-multiply J(5C²/4−P)=4DP to solve P, then complete (C/2−a)²=C²/4−P. Unique minor arc; complement is another branch.','No claim of exact physical arc.')
row('M31','214',V,'sc.sampled_excavation_volume','nonempty positive measurement sets; sampled estimate','Arithmetic mean of each dimension has same summed value as original samples; their product is the stated estimate, not an identity for arbitrary terrain.','A product of averages need not equal average of products.')
row('M32','217',V,'p.excavation_volume; ps.pointed_excavation','parallel rectangular cross-sections; dimensions linear; pointed case similar sections','With normalized depth u, width=w+(U−w)u, length=l+(V−l)u. Multiplying gives quadratic area; its exact mean is constant plus half linear coefficient plus one third quadratic coefficient. Rearrangement gives source six-part expression. Pointed U=V=0 reduces to Ah/3.','Independent polynomial validation, not an asserted Sanskrit derivation.')
row('M33','220–221',V,'ps.brick_course_measure','positive lengths; 24 angula/hasta; volume-only model','Convert all three brick lengths before multiplying, so volume conversion is 24³. Construction volume divided by brick volume; courses=height/brick height.','Does not establish tiling or mortar model.')
row('M34','223',T,'th.longitudinal_saw_area','positive dimensions; integer cuts; equal cut paths, linear thickness','For one linear taper, opposite end thicknesses pair to twice mean; area is mean thickness times length. Multiply by cuts and divide by 24².')
row('M35','225',T,'th.transverse_saw_area','positive widths/thickness, integer cuts; equal rectangular cuts','Each cut is rectangle of width × thickness; total is n times area, divided by 24².')
row('M36','227',T,'th.grain_heap_estimate','positive C; grain k=10,11,9; open heap','Stated operation squares one sixth of circumference and multiplies by C/k, so scaling circumference by q scales estimate by q³.','Textual empirical estimate, not an exact general solid theorem.')
row('M37','229',T,'th.grain_heap_estimate','positive C; position multiplier 2,4,4/3','Restore full C by m; apply open rule and take 1/m of full quantity. Result m² C³/(36k).','Numerical layout variants remain separate.')
row('M38','232',H,'sh.shadow_pair','d>e>0; h=12 source; nonnegative shadows; rational-root profile','Let S=sum shadows, K=sum hypotenuses; subtract squares to obtain dS=eK. Adding the height identities gives K²+e²=S²+d²+4h². Substitute K=dS/e to obtain S²=e²(1+4h²/(d²−e²)).','Variable gnomon is derived extension.')
row('M39','234–236',H,'p.lamp_shadow; p.lamp_height','level ground; H>g>0, d>0 for inverse; same units','Similar right triangles yield s/g=(d+s)/H. Thus s(H−g)=gd; solve either variable.')
row('M40','238',T,'th.lamp_ground_distance','H>g>0,s>0','Rearrange s(H−g)=gd to obtain d=s(H−g)/g.')
row('M41','239',H,'sh.two_shadow_height','same ray; unequal positive shadows; tip distance > difference for higher lamp','Tip distances T_i satisfy T_i/s_i=H/g. Their absolute difference is t, so H/g=t/|s₂−s₁| and T_i=t s_i/|s₂−s₁|.')
row('M42','248',K,'kv.pair_cancel','positive integer a,b; common divisor divides c','For reduced A,B,C and d|A,C and e|B,C/d, multiply (A/d)x′+C/(de)=(B/e)y′ by de: A(e x′)+C=B(d y′). Joint period shifts preserve equality.')
row('M43','250',K,'kv.complement_subtraction','positive coefficients; c≥0; compatible offset','If A x+C=B y then A(B−x)−C=B(A−y); normalization shifts both periods.')
row('M44','252',K,'kv.offset_reduction','positive coefficients; integer compatible offset','C=±(qB+r); solve A x±r=B y′ then y=y′±q. Common-factor reduction preserves equality.')
row('M45','256',K,'kv.shift_family','integer solution; positive coefficients','Let g divide a,b maximally. Adding t b/g to x and t a/g to y adds the same abt/g to both sides. Conversely reduced coefficients are coprime, so all solution differences have these periods.')
row('M46','257',K,'kv.fixed_unit','positive a,b; compatible integer offset','After common divisor cancellation, coefficients are coprime. Multiply a unit-offset solution by |C|, then reduce by joint periods; equality and least residue preserved.')
row('M47','259',K,'rr.merged_remainder_candidates','positive multipliers/modulus; canonical remainders','Adding two equations is necessary, not sufficient. Every original solution lies in summed congruence; independently filter each residue to retain precisely common solutions.','Filtering is derived safeguard.')
row('M48','261',B,'co.fixed_digit_count; co.fixed_digit_sum','nonempty distinct digits 1..9','For n fixed distinct digits, multiply successive counts through n. Each digit occurs in each position exactly product(1..n−1) times; multiply the digit sum by that occupancy and by the sum of place values.')
row('M49','264',B,'co.fixed_digit_count; co.fixed_digit_sum','nonempty digits 1..9; repeats allowed','Permutations of distinguishable labels overcount each repeated-value arrangement by product of multiplicity factorials. Symmetry gives equal digit occupancy in every position.')
row('M50','266',B,'co.arrangement_count','distinct objects, integer n,r≥0','Choose each ordered position without replacement; each has one fewer available object. No repetition.')
row('M51','268–269',B,'co.positive_digit_sum_count','positive p, p≤total<p+9; digits 1..9','Remove one from each place. Distribute remaining T−p among p positions; choose p−1 separators from T−1 places. Bound T−p<9 prevents any digit >9.','No extrapolation beyond source bound.')
# Exact independent comparisons. Expected results use direct enumeration, defining equations,
# polynomial coefficient integration or independent identities rather than identical calls.
for n in range(0,61):
 check('M01',sc.selection_row(n),tuple(math.comb(n,k) for k in range(n+1)),str(n))
 check('M02',sc.accumulated_sums(n),(sum(range(1,n+1)),sum(sum(range(1,k+1)) for k in range(1,n+1))))
 check('M03',(series.square_sum(n),series.cube_sum(n)),(sum(k*k for k in range(1,n+1)),sum(k**3 for k in range(1,n+1))))
 for a,d in itertools.product(range(1,6),range(1,5)):
  s=sum(a+k*d for k in range(n));check('M04',series.progression_sum(a,d,n),s)
  if n: check('M04',lm.progression_layout(a,d,n),(a+(n-1)*d,F(s,n),s));check('M05',lm.progression_first(s,n,d),a);check('M07',ps.progression_count(s,a,d),n)
  if n>1:check('M06',lm.progression_increment(s,n,a),d)
 for r in (F(1,2),F(2),F(-2),F(0),F(1)):
  check('M08',lm.geometric_power(r,n),r**n);check('M09',lm.geometric_sum(3,r,n),sum(3*r**k for k in range(n)))
reject('M01',sc.selection_row,-1);reject('M05',lm.progression_first,1,0,1);reject('M06',lm.progression_increment,1,1,1);reject('M07',ps.progression_count,4,1,0);reject('M08',lm.geometric_power,2,-1)
for a,b in itertools.product(range(1,21),repeat=2):
 c2=a*a+b*b;check('M10',ps.right_side_root(a,b).radicand,c2);check('M11',tc.square_sum_difference(a,b),(c2,a*a-b*b))
 for i,fun,args in [('M12',tc.triangle_given_leg,(a,b+1,'ratio')),('M13',tc.triangle_given_leg,(a,F(a,b+1),'difference')),('M14',tc.triangle_given_hypotenuse,(a,b+1,'first')),('M15',tc.triangle_given_hypotenuse,(a,b+1,'second'))]:
  x,y,z=fun(*args);check(i,(x*x+y*y==z*z,min(x,y,z)>0), (True,True))
 h,c=tc.broken_bamboo(a+b,a);check('M16',(h+c,c*c-h*h),(a+b,a*a))
 x,c=at.equal_path_meeting(a,a+b);check('M17',(x+c,c*c-x*x),(a+b,a*a))
 k,c=at.leg_and_hypotenuse_difference(a+b,a);check('M18',(c-k,c*c-k*k),(a,(a+b)**2))
 r,c=at.equal_journey_rise(a,b);check('M19',(r+c,c*c-(a+r)**2),(a+b,b*b))
 x,y,z=p.right_triangle(a+b,a);check('M20',at.legs_from_hypotenuse(z,x+y,'sum'),tuple(sorted((x,y))));check('M20',at.legs_from_hypotenuse(z,abs(x-y),'difference'),tuple(sorted((x,y))))
 h,x,y=at.crossed_cords(a,b,7);check('M21',(x+y,h*7,b*x,a*y),(7,b*x,b*x,h*7))
 for i,j in [(a,b),(b,a)]:
  q,h2=fa.equal_side_diagonals(i,F(i,j+1));check('M26',q.radicand+F(i,j+1)**2,4*i*i);check('M26',h2.radicand,q.radicand*F(i,j+1)**2/4)
 check('M27',fa.equal_height_area(a,b,7),F(7*a,2)+F(7*b,2))
 for s in (F(0),F(a,2),F(a,b+1)):
  chord=lm.full_chord(a,s);part,rad=sc.minor_sagitta(a,rational_root(chord.radicand)) if rational_root(chord.radicand) is not None else (None,None)
  check('M28',chord.radicand,4*s*(a-s))
  if part is not None:check('M28',part-rational_root(rad.radicand),min(s,a-s))
  if s and rational_root(chord.radicand) is not None:check('M28',lm.diameter_from_chord(rational_root(chord.radicand),s),a)
 for ar in (F(0),F(b,3),F(b,2),F(2*b,3),F(b)):
  ch=p.approximate_chord(a,b,ar);check('M29',(0<=ch<=a,ch), (True,p.approximate_chord(a,b,b-ar)))
  base,rad=sc.approximate_minor_arc(a,b,ch);check('M30',base-rational_root(rad.radicand),min(ar,b-ar))
 check('M31',sc.sampled_excavation_volume([a,a+2],[b,b+2],[2,4]),(a+1)*(b+1)*3)
 w,l,u,v,h=a,b,a+2,b+4,3
 # Exact Simpson quadratic mean from independently evaluated three sections.
 check('M32',p.excavation_volume(w,l,u,v,h),F(h,6)*(w*l+4*F(w+u,2)*F(l+v,2)+u*v))
 check('M32',ps.pointed_excavation(a*b,h),(a*b*h,p.excavation_volume(a,b,0,0,h)))
 _,bv,n,courses=ps.brick_course_measure(a,b,3,12,8,6);check('M33',(n*bv,courses*6),(a*b*3,72))
 check('M34',th.longitudinal_saw_area(a,b,72,3),F(3*72*(a+b),1152));check('M35',th.transverse_saw_area(a,b,3),F(a*b*3,576))
 for grain,k in [('coarse',10),('fine',11),('awned',9)]:
  q=th.grain_heap_estimate(a,grain);check('M36',th.grain_heap_estimate(a+b,grain)*a**3,q*(a+b)**3)
  for pos,m in [('wall',F(2)),('inner',F(4)),('outer',F(4,3))]:check('M37',th.grain_heap_estimate(a,grain,pos),q*m*m)
 g,Hh,dist=a,a+b,7; ss=p.lamp_shadow(g,Hh,dist);check('M39',(p.lamp_height(g,dist,ss),ss*(Hh-g)),(Hh,g*dist));check('M40',th.lamp_ground_distance(g,Hh,ss),dist)
 s1,s2=p.lamp_shadow(g,Hh,7),p.lamp_shadow(g,Hh,13);tip=abs((13+s2)-(7+s1));out=sh.two_shadow_height(g,s1,s2,tip);check('M41',(out[0],out[2]),(Hh,(7,13)))
for a,b,c in itertools.product(range(1,16),repeat=3):
 expected=2*max(a,b,c)<a+b+c;check('M22',at.admissible_straight_sides([a,b,c]),expected)
 if expected:
  x,y,h,area=fa.field_triangle(a,b,c);check('M23',(x+y,x*x+h.radicand,y*y+h.radicand,area.radicand),(a,b*b,c*c,a*a*h.radicand/4));check('M24',fa.side_product_area([a,b,c]).radicand,area.radicand)
check('M25',(fa.equal_side_diagonals(5,6)[1].radicand,fa.equal_side_diagonals(5,8)[1].radicand),(576,576));check('M25',fa.side_product_area([5]*4).radicand,625)
# Square is separate exact rectangle of side 5. Rhombus has area 24.
check('M25',fa.equal_height_area(5,5,5),25);check('M25',rational_root(fa.equal_side_diagonals(5,6)[1].radicand),24)
check('M38',sh.shadow_pair(19,13),(F(7,2),F(45,2),F(25,2),F(51,2)))
# Enumerate rational shadows from rational points on the right triangle.
for u,v in itertools.combinations(range(2,21),2):
 s1,s2=F(12*(u*u-1),2*u),F(12*(v*v-1),2*v);k1,k2=F(12*(u*u+1),2*u),F(12*(v*v+1),2*v)
 check('M38',sh.shadow_pair(s2-s1,k2-k1),(s1,s2,k1,k2))
for a,b,c in itertools.product(range(1,15),range(1,15),range(-12,13)):
 g=math.gcd(a,b); candidates=[x for x in range(b//g) if (a*x+c)%b==0]
 if not candidates:
  for i,fn in [('M42',kv.pair_cancel),('M44',kv.offset_reduction),('M46',kv.fixed_unit)]:reject(i,fn,a,b,c)
 else:
  x=candidates[0];want=(x,(a*x+c)//b)
  for method in ('dividend','divisor','both'):check('M42',kv.pair_cancel(a,b,c,method),want)
  check('M44',kv.offset_reduction(a,b,c),want);check('M46',kv.fixed_unit(a,b,c),want)
  z,w=kv.shift_family(a,b,*want,3);check('M45',(a*z+c,b*w,z-x),(b*w,b*w,3*b//g))
  if c<=0:check('M43',kv.complement_subtraction(a,b,-c),want)
for a,b,m in itertools.product(range(1,6),range(1,6),range(1,11)):
 for r,s in itertools.product(range(m),repeat=2):check('M47',rr.merged_remainder_candidates(a,b,m,r,s)[2],tuple(x for x in range(m) if a*x%m==r and b*x%m==s))
for n in range(1,8):
 for r in range(n+2):
  count=sum(1 for _ in itertools.permutations(range(n),r));check('M50',co.arrangement_count(n,r),count)
 ds=tuple(range(1,n+1)); arr=list(itertools.permutations(ds));check('M48',(co.fixed_digit_count(ds),co.fixed_digit_sum(ds)),(len(arr),sum(int(''.join(map(str,d))) for d in arr)))
 for ds in itertools.combinations_with_replacement(range(1,5),n):
  arrangements=set(itertools.permutations(ds));check('M49',(co.fixed_digit_count(ds),co.fixed_digit_sum(ds)),(len(arrangements),sum(int(''.join(map(str,d))) for d in arrangements)))
for n in range(1,6):
 countsums=collections.Counter(map(sum,itertools.product(range(1,10),repeat=n)))
 for t in range(n,n+9):check('M51',co.positive_digit_sum_count(t,n),countsums[t])
reject('M51',co.positive_digit_sum_count,14,5);check('M51',co.positive_digit_sum_count(13,5),495)
for i,fn,args in [('M10',ps.right_side_root,(5,5,'koti')),('M12',tc.triangle_given_leg,(3,1)),('M13',tc.triangle_given_leg,(3,3,'difference')),('M14',tc.triangle_given_hypotenuse,(3,1)),('M16',tc.broken_bamboo,(3,3)),('M17',at.equal_path_meeting,(3,3)),('M18',at.leg_and_hypotenuse_difference,(3,3)),('M19',at.equal_journey_rise,(0,3)),('M20',at.legs_from_hypotenuse,(5,5,'sum')),('M21',at.crossed_cords,(0,5)),('M22',at.admissible_straight_sides,([1,0,2],)),('M23',fa.field_triangle,(2,1,1)),('M24',fa.side_product_area,([2,1,1],)),('M26',fa.equal_side_diagonals,(5,10)),('M27',fa.equal_height_area,(1,0,3)),('M28',sc.minor_sagitta,(5,6)),('M29',p.approximate_chord,(1,1,2)),('M30',sc.approximate_minor_arc,(1,1,2)),('M31',sc.sampled_excavation_volume,([], [1],[1])),('M32',p.excavation_volume,(-1,1,1,1,1)),('M33',ps.brick_course_measure,(1,1,1,1,1,0)),('M34',th.longitudinal_saw_area,(1,1,1,0)),('M35',th.transverse_saw_area,(1,1,0)),('M36',th.grain_heap_estimate,(0,)),('M37',th.grain_heap_estimate,(1,'coarse','invalid')),('M38',sh.shadow_pair,(2,2)),('M39',p.lamp_height,(1,1,0)),('M40',th.lamp_ground_distance,(5,5,1)),('M41',sh.two_shadow_height,(1,2,2,1))]:reject(i,fn,*args)
from src import lilavati_arithmetic as la, arithmetic as ar, roots, lilavati_square_constructions as sq, lilavati_proportion_and_geometry as pg, lilavati_mixtures_and_constructions as mx
AR='research/ARITHMETIC.md'; FR='research/FRACTIONS.md'; RT='research/ROOT_EXTRACTION.md'; PR='research/PROPORTIONAL_MATHEMATICS.md'; MX='research/MIXTURE_MATHEMATICS.md'; L='research/ALGEBRA.md'
row('M52','12',AR,'la.addition_layout; la.subtraction_layout','nonnegative decimal integers; subtraction result nonnegative','At each place column plus carry equals digit plus ten times outgoing carry. Multiplying by place and summing cancels internal carries. Borrow satisfies the analogous signed equality; final borrow zero.')
row('M53','14–16',AR,'la.multiply_by_places; la.multiply_by_parts; la.multiply_by_factor_split','nonnegative positional integers; exact factor divisor; signed parts extension','Distribution across positional digits or additive parts yields a times sum of parts; multiplying factors restores original multiplier. Chosen offset is subtracted as one signed part.')
row('M54','18',AR,'la.divide_by_places','n≥0, integer d>0','At each brought-down digit, v=10r+digit<10d; select quotient digit by subtraction, leaving 0≤r′<d. Induction on prefixes gives n=dq+r.')
row('M55','20',AR,'p.square_shift; la.square_by_parts','exact rational quantities','(n−e)(n+e)=n²−e²; add e² to recover square. For two parts, distribution gives a²+2ab+b².')
row('M56','22',RT,'roots.square_root','nonnegative integer magnitude','When bringing down two places, existing root is 10r; adding digit t increases its square by 20rt+t². Maximal fitting digit leaves nonnegative remainder below next square increment.','Shared AB/LIL arithmetic kernel; not a diplomatic layout.')
row('M57','28–29',RT,'roots.cube_root','nonnegative integer magnitude','Bring down three places; existing root b=10r; incremental cube is 3b²t+3bt²+t³. Maximal digit leaves remainder below next cube increment.','Shared AB/LIL arithmetic kernel; individual stage locators retained.')
row('M58','30',FR,'la.common_denominator','positive denominators; positive exact common divisor','With k dividing b,d, common denominator bd/k gives numerators a(d/k),c(b/k); cross-products verify both rational values unchanged.')
row('M59','32',FR,'la.fraction_chain','finite list of rational portions','Each portion is a fraction of current quantity; successive multiplication gives product of all numerators over product of denominators.')
row('M60','34–36',FR,'la.self_share_chain','rational quantity and signed current shares','Adding own fraction s changes x to x(1+s); repeated application multiplies successive factors, not their sum.','Only own-share profile; mixed notation retains separate review.')
row('M61','37',FR,'ar.fraction_add','integer numerator, positive denominators','Scale to common denominator bd; adding/subtracting numerators gives (ad±bc)/bd.')
row('M62','39',FR,'ar.fraction_multiply','positive denominators','Successive portions multiply; numerator and denominator products preserve rational quantity.')
row('M63','41',FR,'ar.fraction_divide','positive denominators; nonzero divisor numerator','If q=(a/b)/(c/d), multiply q by c/d to recover a/b; q=ad/(bc) with denominator sign normalized.')
row('M64','43',FR,'la.rational_power_root','nonnegative rational perfect square/cube, power 2 or 3','For reduced p/q, root separately when both perfect powers; resulting fraction raised to the power restores p/q. Nonperfect rational results are not manufactured.')
row('M65','48–49',L,'p.reverse_operations','each operation invertible on declared nonnegative rational root branch','For composed f_k∘…∘f_1, apply inverse f_k first, then reverse to f_1. Own-share inverse divides by 1+s, excluding zero; square uses nonnegative branch.','Full signed/irrational inverse not claimed.')
row('M66','51',L,'p.ishta_scale','homogeneous proportional mapping; nonzero trial result','If f(x)=c x, f(t)=ct; t×observed/f(t)=observed/c. Additive or nonlinear operations invalidate the trial scaling.')
row('M67','60','research/ALGEBRA.md','sq.square_pair_first','t>0, 8t²>1','Set a=4t−1/(2t), b=a²/2+1. b²−a²−1=(a²/2)²; b²+a²−1=a²(a²+8)/4, with a²+8=(4t+1/(2t))².')
row('M68','61','research/ALGEBRA.md','sq.square_pair_second','rational t>0','a=1,b=t+1/(2t). b²+a²−1=b² and b²−a²−1=(t−1/(2t))².')
row('M69','63','research/ALGEBRA.md','sq.square_pair_third','rational t>0','a=8t³,b=8t⁴+1; b²±a²−1=16t⁴(2t²±1)².')
row('M70','65–66',L,'rr.scaled_root_quantity','nonzero retained share; nonnegative rational roots','Put u=√x; su²+cu=v. Divide by s then complete square: (u+c/(2s))²=v/s+c²/(4s²); retain nonnegative u.','All rational branches extension; negative discriminant has no real root.')
row('M71','73',PR,'src.algebra.rule_of_three','nonzero reference, comparable quantities','A fixed फल per प्रमाण gives ratio f/p; multiply by इच्छā, so output/pair ratio constant.')
row('M72','77–78',PR,'p.inverse_proportion','positive reference and desired comparable quantities','Constant product p f=i f_new; divide by i. Only inversely related quantities.')
row('M73','79',PR,'p.compound_proportion','positive factor pairs; direct/inverse roles explicit','Successively apply each direct ratio desired/reference and each inverse ratio reference/desired; product gives combined factor.')
row('M74','88',PR,'pg.exchanged_quantity','positive prices/lots; shared monetary unit','Source value q p/a equals target value x r/b, giving x=q p b/(a r).')
row('M75','90',MX,'pg.split_principal_interest','positive reference principal/period; nonnegative interest/time','Accrued interest per principal is I t/(P T); total equals principal times 1+ratio, so split into P T and I t proportions.')
row('M76','92',MX,'pg.equal_interest_allocation','positive reference quantities and time; nonnegative total','For each equal interest E, required capital E P T/(I t). Sum equals total; divide by sum of coefficients to get E.')
row('M77','94–95',MX,'mx.proportional_shares','positive contributions and nonnegative total','Shares equal total times each contribution over sum; adding returns total and ratios agree.')
# Existing native APIs are cross-source shared; verify them against independent arithmetic.
from src.algebra import rule_of_three
for a,b in itertools.product(range(0,60),repeat=2):
 ans,tr=la.addition_layout([a,b,999]);check('M52',ans,a+b+999)
 if a>=b:check('M52',la.subtraction_layout(a,b)[0],a-b)
 check('M53',la.multiply_by_places(a,b)[0],a*b);check('M53',la.multiply_by_parts(a,[b+1,-1]),a*b)
 check('M53',la.multiply_by_factor_split(a,2*b,2),2*a*b)
 if b:check('M54',la.divide_by_places(a,b)[:2],divmod(a,b))
 check('M55',p.square_shift(a,b),a*a);check('M55',la.square_by_parts(a,b),(a+b)**2)
for n in range(0,10001):
 for i,fn,k in [('M56',roots.square_root,2),('M57',roots.cube_root,3)]:
  r=fn(n);check(i,(r.root**k+r.remainder==n,0<=r.remainder<(r.root+1)**k-r.root**k),(True,True))
for a,b,c,d in itertools.product(range(1,8),repeat=4):
 x,y,den=la.common_denominator(a,b,c,d,math.gcd(b,d));check('M58',(F(x,den),F(y,den)),(F(a,b),F(c,d)))
 check('M61',F(*ar.fraction_add((a,b),(c,d))),F(a,b)+F(c,d));check('M61',F(*ar.fraction_add((a,b),(c,d),True)),F(a,b)-F(c,d))
 check('M62',F(*ar.fraction_multiply((a,b),(c,d))),F(a,b)*F(c,d));check('M63',F(*ar.fraction_divide((a,b),(c,d))),F(a,b)/F(c,d))
for a,b in itertools.product(range(1,16),repeat=2):
 x=F(a,b);y=F(b,a+1)
 check('M59',la.fraction_chain([x,y,F(1,3)]),F(a,3*(a+1)))
 q=x+x*y;check('M60',la.self_share_chain(x,[y,F(-1,3)]),q-q/3)
 for k in (2,3):check('M64',la.rational_power_root(x**k,k),x)
 # Compose own-share, square, subtraction and division, then recover.
 v=((x*(1+y))**2-1)/2;check('M65',p.reverse_operations(v,[('self_share',y),('square',None),('subtract',1),('divide',2)]),x)
 check('M66',p.ishta_scale(x,3*x,3*y),y)
 for i,fn in [('M67',sq.square_pair_first),('M68',sq.square_pair_second),('M69',sq.square_pair_third)]:
  if i=='M67' and 8*x*x<=1:reject(i,fn,x);continue
  z,w=fn(x);check(i,(rational_root(w*w+z*z-1) is not None,rational_root(w*w-z*z-1) is not None),(True,True))
 # Exact scaled root equation; choose positive coefficients so unique.
 v=x*x*2+y*x;check('M70',rr.scaled_root_quantity(v,y,2),(x*x,))
 check('M71',rule_of_three(a,b,7)*a,b*7);check('M72',p.inverse_proportion(a,b,7)*7,a*b)
 check('M73',p.compound_proportion(x,direct=[(a,b)],inverse=[(a,b)]),x)
 z=pg.exchanged_quantity(7,a,b,2,3);check('M74',z*2/3,F(7*a,b))
 cap,intr=pg.split_principal_interest(300,a,b,2,7);check('M75',(cap+intr,intr*a*b),(300,cap*14))
 portions,common=pg.equal_interest_allocation(100,[(a,b,2,7),(b,a,3,5)]);check('M76',(sum(portions),portions[0]*14/(a*b),portions[1]*15/(b*a)),(100,common,common))
 s=mx.proportional_shares(200,[a,b]);check('M77',(sum(s),s[0]*b),(200,s[1]*a))
for i,fn,args in [('M52',la.subtraction_layout,(1,2)),('M53',la.multiply_by_factor_split,(2,3,2)),('M54',la.divide_by_places,(2,0)),('M56',roots.square_root,(-1,)),('M57',roots.cube_root,(-1,)),('M58',la.common_denominator,(1,3,1,5,2)),('M63',ar.fraction_divide,((1,2),(0,1))),('M64',la.rational_power_root,(2,2)),('M65',p.reverse_operations,(3,[('multiply',0)])),('M66',p.ishta_scale,(1,0,2)),('M68',sq.square_pair_second,(0,)),('M69',sq.square_pair_third,(0,)),('M70',rr.scaled_root_quantity,(1,1,0)),('M71',rule_of_three,(0,1,2)),('M72',p.inverse_proportion,(1,1,0)),('M73',p.compound_proportion,(1,[(0,1)])),('M75',pg.split_principal_interest,(1,0,1,1,1)),('M76',pg.equal_interest_allocation,(1,[])),('M77',mx.proportional_shares,(1,[0,1]))]:reject(i,fn,*args)

row('M78','19',AR,'la.square_by_places','nonnegative decimal integers','Append digit b to prefix r: a=10r. (a+b)²=a²+2ab+b²; a² is 100 times previous square. Repeat per digit.')
row('M79','24–25',AR,'la.cube_by_places','nonnegative decimal integers','Append digit b to prefix r: a=10r. Expansion a³+3a²b+3ab²+b³; a³ is 1000 times previous cube. Repeating reconstructs the place rule.')
row('M80','26',AR,'la.cube_by_parts; la.cube_of_square_root','rational parts; nonnegative supplied root for square profile','3ab(a+b)+a³+b³=(a+b)³; for N=r², N³=(r³)² by successive multiplication.')
for n in range(1001):
 for i,fn,k in [('M78',la.square_by_places,2),('M79',la.cube_by_places,3)]:
  value,trace=fn(n);check(i,value,n**k)
  for a,b,terms in trace:check(i,sum(terms),(a+b)**k)
 check('M80',la.cube_by_parts(n//2,n-n//2),n**3);check('M80',la.cube_of_square_root(n),n**6)
reject('M78',la.square_by_places,-1);reject('M79',la.cube_by_places,-1);reject('M80',la.cube_of_square_root,-1)

# Chord row: explore one common arc-scale sensitivity, keep source profiles immutable.
source=[42,82,120,154,184,208,226,236,240]
def nearest(v): return (2*v.numerator+v.denominator)//(2*v.denominator)
chord=[]
for label,c,step in [('normalized',F(18),F(1)),('rounded_length',F(754),F(42)),('derived_sensitivity_only',F(25000),F(1391))]:
 vals=[p.approximate_chord(240,c,step*i) for i in range(1,10)]
 chord.append(dict(profile=label,C=str(c),step=str(step),exact=list(map(str,vals)),rounded=list(map(nearest,vals)),matches=sum(nearest(v)==j for v,j in zip(vals,source))))
for rec in records:rec['checks']=counts[rec['id']];rec['status']='PASS' if not any(f[0]==rec['id'] for f in failures) else 'FAIL'
with (D/'lilavati_r10_math_proofs.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
report=dict(rules=len(records),checks=sum(counts.values()),failures=failures,counts=dict(counts),chord=chord,scope='Exact bounded checks and independently derived reasoning; source text and manuscript certification separate.')
(D/'lilavati_r10_math_results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='counts'},ensure_ascii=False,indent=2));assert not failures

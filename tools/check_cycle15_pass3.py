"""Formula-specific third pass. Expected values from independent arithmetic
or earlier working source examples; neither implies new witness collation."""
import csv,sys,math,itertools
from pathlib import Path
from fractions import Fraction as F
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R));D=R/'data'
from src import astronomy_math as a, algebra as al, kuttaka as k, chakravala as ch, karani as ka, combinatorics as co, prosody as pr, lilavati_math as lm, lilavati_procedures as lp, lilavati_arithmetic as ar, arithmetic as basic, lilavati_two_shadow as sh, lilavati_square_constructions as sq, lilavati_kuttaka_variants as kv, lilavati_root_and_remainder as rr, lilavati_proportion_and_geometry as pg, lilavati_mixtures_and_constructions as mx, lilavati_series_and_circle as sc, lilavati_progression_and_solids as ps, lilavati_advanced_triangles as tr, lilavati_field_areas as fa, lilavati_quadrilateral_measure as qm, series, jya, profiles, recurrence
rows=[]
def worker(n):
 for w,lo,hi in [(1,17,59),(2,61,89),(3,102,113),(4,114,126),(5,127,153),(6,154,170),(7,171,187),(8,188,207),(9,215,228)]:
  if lo<=n<=hi:return f'C15-P3-W{w:02}'
 raise ValueError(n)
def check(n,case,actual,expected):
 if actual!=expected:raise AssertionError((n,case,actual,expected))
 rows.append(dict(id=f'FR-{n:03}',worker=worker(n),case=case,actual=str(actual),expected=str(expected),result='PASS'))
def c(n,fn,args,expected):check(n,fn.__name__+repr(args),fn(*args),expected)
def reject(n,fn,args):
 try:fn(*args)
 except (ValueError,ZeroDivisionError):check(n,fn.__name__+' rejects '+repr(args),True,True)
 else:raise AssertionError((n,fn,args))
# Derived relations, not new textual APIs.
check(17,"rounded radius using separately labelled 3927/1250 ratio",round(F(21600,2)/F(3927,1250)),3438)
check(18,'implied ratio rational',F(21600,6876),F(1800,573))
check(20,'chord and radius',2*F(1719),3438)
check(22,'exact 3-4-5 scaled relation',F(3438*3,5)**2+F(3438*4,5)**2,3438**2)
check(29,'complement rational example',ka.rational_root(F(3438**2)-F(3438*3,5)**2),F(3438*4,5))
r=recurrence.recurrence_exact()
for i in range(1,24):check(37,f'loss {i}',(r[i]-r[i-1])-(r[i+1]-r[i]),r[i]/225)
# Astronomy, exact node and direct arithmetic checks.
for s in (9,-9,0):
 _,x,y=a.equinox_latitude(12,s);h=15 if s else 12
 check(61,f'shadow {s}',x,F(3438*s,h));check(62,f'shadow {s}',y,F(3438*12,h))
c(63,a.noon_shadow,(1800,1800),(0,12));reject(63,a.noon_shadow,(5400,0))
c(64,a.day_circle,(0,),3438);c(64,a.day_circle,(5400,),0)
for b in (-12,0,12):c(65,a.ksitijya,(1800,b),F(1719*b,12))
c(66,a.chara_from_ksitijya,(1719,3438),1800);reject(66,a.chara_from_ksitijya,(1,0))
for p in (-1800,0,1800):
 d=a.day_night(p,0);check(67,f'equinox {p}',(d.day,d.night),(10800,10800))
periods=a.rising_periods((100,75,25));check(68,'three increments',periods,(1570,1720,1910,1960,1870,1770,1770,1870,1960,1910,1720,1570))
c(69,a.rising_advance,(0,785,periods),900)
for t,expected in [(659,'below'),(660,'boundary'),(661,'above')]:c(70,a.visibility_by_kalamsa,('jupiter',t),expected)
for x,grasp in [(0,30),(24,16),(40,0),(41,0)]:check(71,f'offset {x}',a.eclipse_geometry(30,50,x,720).grasp,grasp)
e=a.eclipse_geometry(30,50,24,720);check(72,'outer 32/720 day',e.outer_half_nadi,F(8,3));check(72,'partial inner absent',e.inner_half_nadi,None)
c(73,a.solar_nati,(3438,720),(48,F(1719,35),49))
for body,rev in a.YUGA_REVOLUTIONS.items():c(75,a.mean_position,(body,a.YUGA_SAVANA_DAYS,123),123)
for angle,expected in [(0,14),(1800,F(27,2)),(5400,13)]:c(76,a.manda_periphery,(angle,14,13),expected)
for angle in (0,225,1800,2700,5400):
 arc=a.manda_magnitude(angle,14,13);v=abs(jya(angle));check(77,f'ordinate {angle}',jya(arc),v*(14-v/3438)/360)
c(78,a.water_clock_nadi,(60,),60);c(79,a.projection_circles,(30,50,F(1,2)),(49,20,F(15,2)))
c(80,a.three_point_circle,([(2,1),(3,0),(2,-1)],),(2,0,1));reject(80,a.three_point_circle,([(0,0),(1,1),(2,2)],))
check(87,'equatorial composition only; preceding SS 3.42 independent derivation not certified',a.local_rising_periods(0),(1670,1795,1935,1935,1795,1670,1670,1795,1935,1935,1795,1670))
# Algebra, mutual division, cyclic identities, root quantities.
for x in range(1,16):
 for y in range(1,x+1):
  c(102,al.product_difference,(x*y,x-y),(x,y));c(104,al.sum_difference,(x+y,x-y),(x,y))
c(103,al.rule_of_three,(7,100,5),F(500,7));c(105,al.linear_equal,(3,4,1,14),5);reject(105,al.linear_equal,(1,1,1,2))
for A in range(1,13):
 for B in range(1,13):
  for C in (-5,0,5):
   valid=[x for x in range(B) if (A*x+C)%B==0];check(109,f'gcd {A},{B}',k.mutual_divisor(A,B),math.gcd(A,B))
   if valid:check(110,f'least {A},{B},{C}',k.kuttaka(A,B,C).multiplier,valid[0])
   else:reject(110,k.kuttaka,(A,B,C))
for nature in range(2,101):
 if math.isqrt(nature)**2==nature:continue
 p=ch.State(1,1,1-nature);q=ch.State(2,1,4-nature)
 check(111,f'offset {nature}',p.x*p.x-nature*p.y*p.y,p.k)
 for fn in (ch.bhavana,ch.bhavana_difference):
  t=fn(nature,p,q);check(112,f'{fn.__name__} {nature}',(t.x*t.x-nature*t.y*t.y,t.k),(p.k*q.k,p.k*q.k))
 z=ch.chakravala(nature);check(113,f'final {nature}',z.solution.x**2-nature*z.solution.y**2,1)
 for s,t,m in zip(z.states,z.states[1:],z.multipliers):check(113,f'transition {nature},{m}',(t.x*abs(s.k),t.y*abs(s.k),t.k*s.k),(s.x*m+nature*s.y,s.x+s.y*m,m*m-nature))
for x in range(1,9):
 for y in range(1,9):
  for sign in (-1,1):
   z=ka.square_pair(ka.Karani(x),ka.Karani(y,sign));check(114,f'{x},{y},{sign}',z,(F(x+y),ka.Karani(4*x*y,sign)))
   check(115,f'inverse {x},{y},{sign}',ka.square_pair(*ka.root_of_binomial_square(*z)),z)
for n in range(1,16):
 for r in range(n+1):c(116,co.arrangement_count,(n,r),math.perm(n,r));c(117,co.choice_count,(n,r),math.comb(n,r))
c(116,co.fixed_digit_count,([1,1,2,2],),6)
for n in range(1,7):
 for i in range(2**n):
  pattern=''.join('L' if i&(1<<b) else 'G' for b in range(n));c(118,pr.uddishta,(pattern,),i+1);c(119,pr.nashta,(n,i+1),pattern)
 c(120,pr.pattern_count,(n,),2**n)
for r in (-2,0,1,2,3):c(121,lm.geometric_sum,(2,r,7),sum(2*r**i for i in range(7)))
c(122,lm.progression_first,(105,7,3),6)
for profile,ratio in [('sthula',F(22,7)),('sukshma',F(3927,1250))]:
 z=lm.circle_measures(7,profile);check(123,profile,z[0],7*ratio);check(124,profile,z[1:],(49*ratio/4,49*ratio,343*ratio/6))
c(125,lm.full_chord,(10,1),ka.Karani(36));c(125,lm.diameter_from_chord,(6,1),10);c(126,lm.brick_count,(40,3,F(1,8)),960)
# Līlāvatī procedural families.
c(127,lp.square_shift,(19,3),361);c(128,lp.fraction_adjust,(F(1,4),F(1,3)),F(1,3));c(129,lp.reverse_operations,(289,[('multiply',3),('add',2),('square',None)]),5)
c(130,lp.ishta_scale,(3,F(17,4),68),48);c(131,lp.square_difference_pair,(400,8),(29,21));c(132,lp.root_quantity_solutions,(1240,9),(961,))
c(133,al.rule_of_three,(7,100,5),F(500,7));c(133,lp.inverse_proportion,(7,100,5),140);c(134,lp.inverse_proportion,(7,100,5),140);c(135,lp.compound_proportion,(5,[(1,12),(100,16)]),F(48,5));c(136,lp.allocate_proportion,(300,[51,68,85]),(75,100,125));c(137,lp.filling_time,([1,F(1,2),F(1,3),F(1,6)],),F(1,12));c(138,lp.alloy_ratio,(10,16,12),(4,2));c(139,sc.accumulated_sums,(9,),(45,165))
z=lp.right_triangle(3,2);check(140,'right triple sorted',sorted(z),[5,12,13]);x,y,h,A=lp.triangle_measure(14,13,15);check(141,'triangle',(x,y,h.radicand,A.radicand),(5,9,144,7056));check(142,'triangle exact',fa.side_product_area([14,13,15]).radicand,7056)
c(143,lp.approximate_chord,(240,18,1),F(4080,97));c(144,lp.excavation_volume,(10,12,5,6,7),490);c(145,lp.lamp_shadow,(12,66,72),16);c(146,lp.lamp_height,(12,72,16),66)
c(147,basic.fraction_add,((1,3),(1,4)),(7,12));c(147,basic.fraction_multiply,((2,3),(3,5)),(6,15));c(147,basic.fraction_divide,((2,3),(4,5)),(10,12));c(148,sh.shadow_pair,(19,13),(F(7,2),F(45,2),F(25,2),F(51,2)));c(149,lp.lamp_shadow,(12,66,72),16);c(149,lp.lamp_height,(12,72,16),66);c(150,sh.two_shadow_height,(12,8,12,52),(156,(104,156),(96,144)))
c(152,lp.reverse_operations,(8,[('self_share',F(-1,3))]),12);c(153,lp.ishta_scale,(6,15,35),14)
c(154,sq.square_pair_first,(1,),(F(7,2),F(57,8)));c(155,sq.square_pair_second,(2,),(1,F(9,4)));c(156,sq.square_pair_third,(2,),(64,129))
for method in ('dividend','divisor','both'):c(157,kv.pair_cancel,(100,63,90,method),(18,30))
c(158,kv.complement_subtraction,(100,63,90),(45,70));c(159,kv.offset_reduction,(5,3,-23),(1,-6));c(160,kv.fixed_unit,(17,15,5),(5,6));c(161,kv.shift_family,(5,3,1,-6,2),(7,4));check(162,'root 961 included',961 in rr.scaled_root_quantity(1240,9,1),True);c(163,rr.source_unit_parts,(F(182,9),(16,16,4,20)),((20,3,8,3,11),F(1,9)))
r=7
for f,t in zip([60,60,30,12],rr.remainder_unfold(7,13,[60,60,30,12])):check(164,f'remainder step {f}',f*t.multiplier-r,13*t.quotient);r=t.multiplier
c(165,rr.merged_remainder_candidates,(5,10,63,7,14),(14,21,(14,)))
c(166,co.positive_digit_sum_count,(13,5),495);reject(166,co.positive_digit_sum_count,(14,5));c(166,co.fixed_digit_count,([2,2,1,1],),6)
c(167,lp.compound_proportion,(5,[(1,12),(100,16)]),F(48,5));c(168,pg.exchanged_quantity,(10,16,300,1,30),16);c(169,pg.split_principal_interest,(1000,100,1,5,12),(625,375));c(170,pg.equal_interest_allocation,(94,[(100,1,5,7),(100,1,3,10),(100,1,4,5)]),((24,28,42),F(42,5)))
c(171,pg.triangle_components,(75,68,77),(F(144,5),F(308,5)**2));c(172,pg.quadrilateral_diagonal_exact,(77,68,75,51,40),(32,45,60,24,7225,3234));c(173,pg.parallel_side_geometry,(60,25,52,39),(F(172,5),F(38016,25),5049,2176,F(85,2)**2*F(38016,25)))
c(174,mx.proportional_shares,(300,[51,68,85]),(75,100,125));c(175,mx.commodity_bundle,(F(13,64),[(1,F(7,2),2),(1,8,1)]),((F(7,12),F(7,24)),(F(1,6),F(7,192))));c(176,mx.equal_gem_values,([8,10,100,5],1,96),((24,16,1,96),233));lots=[(10,13),(4,12),(2,11),(4,10)];c(177,mx.gold_grade,(lots,),(20,12,240));check(178,'refined grade',mx.refined_gold(lots,mass=16),15);check(178,'refined mass',mx.refined_gold(lots,grade=16),15)
c(179,mx.unknown_gold_grade,([(8,10),(2,11)],6,12),15);c(180,mx.unknown_gold_mass,([(3,10),(1,14)],16,12),1);c(181,mx.two_gold_weights,(10,16,12),(4,2));c(182,mx.prescribed_diagonal_squares,([25,39,60,52],),(3136,3969));c(183,mx.constructed_quad_from_right_triangles,((3,4,5),(5,12,13)),((25,39,60,52),(56,63),65));c(184,mx.commentary_circumradius_squared,([25,39,60,52],),F(4225,4));c(185,mx.sandhi_segments,(300,(189,224),(195,260),(315,280),(48,132)),((252,168),(64,99),(80,165)));c(186,mx.diagonal_crossing,(300,(189,224),(48,132)),((225,400),144,(108,192)));c(187,mx.suchi_extension,(300,(189,224),(48,132),(195,260)),((F(1536,17),F(3564,17)),F(6048,17),(F(6240,17),F(7020,17))))
c(188,sc.selection_row,(6,),tuple(math.comb(6,i) for i in range(7)));c(189,sc.accumulated_sums,(9,),(45,165));c(190,series.square_sum,(9,),285);c(190,series.cube_sum,(9,),2025);c(190,series.progression_sum,(7,5,8),196);c(191,lm.circle_measures,(7,'sthula'),(22,F(77,2),154,F(539,3)));c(192,sc.alternate_area_and_volume,(7,'sthula'),(F(77,2),F(539,3)));h,t=sc.minor_sagitta(10,6);check(193,'sagitta',h-ka.rational_root(t.radicand),1);check(194,'seven coefficients',tuple(sc.polygon_side(2000,i) for i in range(3,10)),tuple(F(x,60) for x in (103923,84853,70534,60000,52055,45922,41031)));c(195,lp.approximate_chord,(240,18,9),240);h,t=sc.approximate_minor_arc(240,18,F(4080,97));check(196,'inverse minor arc',h-ka.rational_root(t.radicand),1)
c(197,sc.sampled_excavation_volume,([10,11,12],[6,5,7],[2,4,3]),198);c(198,lm.progression_increment,(80,7,2),F(22,7));c(199,ps.progression_count,(360,3,2),18);c(200,lm.geometric_sum,(2,2,30),2147483646);c(201,rr.source_unit_parts,(F(2147483646,20480),(16,16,4,20)),((104857,9,9,2,6),F(0)));c(202,ps.metre_class_counts,(8,),(256,65280,4294901760));check(203,'right side square',ps.right_side_root(3,4).radicand,25);c(204,sc.sampled_excavation_volume,([10,11,12],[6,5,7],[2,4,3]),198);c(205,lp.excavation_volume,(10,12,5,6,7),490);c(206,ps.pointed_excavation,(144,9),(1296,432));c(207,ps.brick_course_measure,(8,5,3,18,12,3),(120,F(3,64),2560,24))
c(215,tr.equal_path_meeting,(9,27),(12,15));c(216,tr.leg_and_hypotenuse_difference,(2,F(1,2)),(F(15,4),F(17,4)));c(217,tr.equal_journey_rise,(100,200),(50,250));c(218,tr.legs_from_hypotenuse,(17,23),(8,15));c(219,tr.crossed_cords,(15,10,5),(6,3,2));c(220,tr.admissible_straight_sides,([3,6,9],),False);c(221,tr.pcl_half_sum_legs,(17,23),(8,15));c(223,tr.admissible_straight_sides,([3,4,5],),True)
p,q,h,A=fa.field_triangle(9,10,17);check(224,'signed projection',(p,q,h.radicand,A.radicand),(-6,15,64,1296));check(225,'four-side estimate',fa.side_product_area([14,9,13,12]).radicand,19800);e,A=fa.equal_side_diagonals(25,30);check(226,'rhombus',(e.radicand,A.radicand),(1600,360000));c(227,fa.equal_height_area,(22,11,12),198);c(228,qm.equal_diagonal_rectangle,(6,8),(ka.Karani(100),48))
with (D/'cycle15_r8_formula_checks.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(f'{len(rows)} checks across {len(set(r["id"] for r in rows))} entries')

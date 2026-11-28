"""Formula-specific exact verification and split historical example records.
Synthetic cases are separate from original examples; no new manuscript claims.
"""
import csv,sys
from pathlib import Path
from fractions import Fraction as F
from dataclasses import asdict
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R));D=R/'data'
from src import units as u,prana as p,profiles as profiles,geometry as g,recurrence as rec,declination as dec,astronomy_math as a,calendar_counts as cc,series,plane_geometry as plane,arithmetic as ar,roots,kuttaka as k
from src.jya import jya,koti_jya,utkrama_jya,quadrant_lookup,quadrant_versed_lookup,inverse_jya
from src.lilavati_triangle_constructions import *
from src.lilavati_timber_heaps import *
from src.lilavati_arithmetic import addition_layout,subtraction_layout,common_denominator
from src.lilavati_procedures import lamp_height
from src.lilavati_series_and_circle import accumulated_sums
from src.lilavati_math import progression_first,progression_increment
form=[];examples=[]
def check(n,label,actual,expected):
 assert actual==expected,(n,label,actual,expected)
 form.append(dict(id=f'FR-{n:03d}',case=label,actual=str(actual),expected=str(expected),result='PASS',kind='formula_specific_arithmetic'))
def example(parent,case,actual,expected,source):
 assert actual==expected,(parent,case,actual,expected)
 examples.append(dict(parent=parent,subcase=f'{parent}-R7-{1+sum(x["parent"]==parent for x in examples):02d}',case=case,actual=str(actual),expected=str(expected),source=source,result='PASS'))
check(1,'signed vikala roundtrip',u.kala_to_vikala(u.vikala_to_kala(-91)),-91)
check(1,'one kala',u.kala_to_vikala(1),60)
check(2,'one bhaga',u.degrees_to_kala(1),60)
check(3,'rasi',u.degrees_to_kala(30),1800)
check(4,'bhagana kala, vikala',(u.TURN,u.kala_to_vikala(u.TURN)),(21600,1296000))
check(5,'equal angular sector; not star extent',F(u.TURN,27),800)
check(6,'quadrant',u.QUADRANT,F(u.TURN,4))
check(7,'step and count',(u.STEP,F(u.QUADRANT,u.STEP)),(225,24))
check(8,'signed nonintegral roundtrip',u.kala_to_degrees(u.degrees_to_kala(F(-7,3))),F(-7,3))
check(9,'negative wrap',u.normalize_kala(-1),21599)
check(10,'two vinadi',p.vinadi_to_prana(2),12)
check(11,'nadi and inverse',(p.nadi_to_prana(1),p.prana_to_nadi(540)),(360,F(3,2)))
check(12,'60 nadi',p.nadi_to_prana(60),21600)
check(13,'uniform rotational mapping',p.sidereal_prana_to_rotation_kala(F(19,3)),F(19,3))
check(14,'kalamsa',p.prana_to_time_degrees(150),F(5,2))
check(15,'explicit time model',p.seconds_to_prana(p.prana_to_seconds(F(19,3),'86164.0905'),'86164.0905'),F(19,3))
check(16,'AB 2.10 prescribed diameter',plane.circumference_ab(20000),62832)
check(23,'zero sagitta',g.sagitta_from_jya(0),0)
check(24,'complementary sagittas',g.sagitta_from_jya(0,major=True)+g.sagitta_from_jya(0),6876)
check(25,'sagitta product at diameter',g.jya_from_sagitta(3438)**2,3438**2)
check(26,'sagitta to jya at center',g.jya_from_sagitta(3438),3438)
check(27,'minor and major at jya zero',(g.sagitta_from_jya(0),g.sagitta_from_jya(0,major=True)),(0,6876))
check(28,'stable minor zero',g.sagitta_from_jya(0),0)
check(30,'geometric node 30 degrees, numerical tolerance',abs(g.geometric_table()[8]-1719)<F(1,10**40),True)
check(31,'half-angle from K=-R',g.half_angle_jya(-3438),3438)
check(32,'quarter turn rotates (0,R)',g.rotate_components(0,3438,3438,0)[0],3438)
check(33,'quarter turn complementary',g.rotate_components(0,3438,3438,0)[1],0)
for n in range(25):
 check(34,f'node {n}',n*u.STEP,225*n)
 check(38,f'complement node {n}',koti_jya(n*225),profiles.SS_JYA[24-n])
 check(39,f'versed node {n}',utkrama_jya(n*225),profiles.SS_VERSED[n])
 if n:
  check(35,f'AB first difference {n}',profiles.AB_JYA[n]-profiles.AB_JYA[n-1],profiles.AB_DIFF[n-1])
check(36,'cumulative AB',profiles.accumulate_differences(profiles.AB_DIFF),profiles.AB_JYA)
r=rec.recurrence_exact();check(40,'initial values',r[:2],(0,225))
for n in range(1,24):
 check(41,f'increment {n}',r[n+1]-r[n],r[n]-r[n-1]-r[n]/225)
 check(42,f'cumulative {n}',r[n+1],r[n]+(r[n]-r[n-1]-r[n]/225))
 check(43,f'equivalent {n}',r[n+1],2*r[n]-r[n-1]-r[n]/225)
for n in range(24):
 x=225*n+F(225,2); expected=F(profiles.SS_JYA[n]+profiles.SS_JYA[n+1],2)
 check(45,f'cell {n}',(x//225,x%225),(n,F(225,2)))
 check(46,f'midpoint {n}',quadrant_lookup(x),expected)
 check(47,f'versed midpoint {n}',quadrant_versed_lookup(x),F(profiles.SS_VERSED[n]+profiles.SS_VERSED[n+1],2))
 check(48,f'inverse midpoint {n}',inverse_jya(expected),x)
 for idx,angle,sign in [(51,x,1),(52,10800-x,1),(53,10800+x,-1),(54,21600-x,-1)]:check(idx,f'quadrant {n}',jya(angle),sign*expected)
check(49,'complement',koti_jya(225),jya(5175))
check(50,'versine half turn',utkrama_jya(10800),6876)
check(55,'source constant',dec.MAX_DECLINATION_JYA,1397)
check(56,'ordinate at 1800 kala',jya(dec.declination_ss(1800)),F(1397,2))
check(57,'declination extrema',(dec.declination_ss(5400),dec.declination_ss(16200)),(1440,-1440))
check(60,'shadow triangle 3/4',a.shadow_triangle(3,4),5)
check(74,'received terrestrial days',a.YUGA_SAVANA_DAYS,1577917828)
counts=cc.received_cycle_counts()
for n,(name,val) in enumerate(zip(asdict(counts),[53433336,51840000,1593336,1603000080,25082252]),81):check(n,name,getattr(counts,name),val)
check(86,'supplied motion 60 kala, rising 1800 prana',cc.body_ahoratra(60,1800),21660)
check(88,'equator zero declination',(a.day_night(0,0).day,a.day_night(0,0).night),(10800,10800))
check(90,'decimal places',ar.place_value([3,0,7]),307)
check(91,'square cube',(ar.square(7),ar.cube(7)),(49,343))
check(92,'digit extraction nonperfect',(roots.square_root(157).root,roots.square_root(157).remainder),(12,13))
check(93,'digit extraction nonperfect',(roots.cube_root(130).root,roots.cube_root(130).remainder),(5,5))
check(94,'unreduced cross product',ar.fraction_add((1,3),(1,4)),(7,12))
check(95,'fraction product',ar.fraction_multiply((2,3),(3,5)),(6,15))
check(96,'fraction quotient',ar.fraction_divide((2,3),(-4,5)),(-10,12))
check(97,'signed division',ar.signed_operation(-3,2,'/'),F(-3,2))
check(98,'finite progression',series.progression_sum(7,5,8),sum(7+5*i for i in range(8)))
check(99,'finite square sum',series.square_sum(9),sum(i*i for i in range(1,10)))
check(100,'finite cube sum',series.cube_sum(9),sum(i**3 for i in range(1,10)))
check(101,'pair products',series.pair_product_sum([2,3,4]),26)
check(106,'rope diagonal square',plane.diagonal_squared(3,4),25)
check(107,'finite dvikarani',plane.double_square_side(1),F(577,408))
check(108,'triangle and cyclic square area',(plane.triangle_area_squared(3,4,5),plane.cyclic_quadrilateral_area_squared(4,4,4,4,cyclic=True)),(36,256))
check(208,'alternate squares',square_sum_difference(7,3),(58,40))
check(209,'approximate root policy',approximate_fraction_root(F(2),10,'floor'),F(14,10))
for n,f,args,expected in [(210,triangle_given_leg,(3,3,'ratio'),(3,F(9,4),F(15,4))),(211,triangle_given_leg,(3,1,'difference'),(3,4,5)),(212,triangle_given_hypotenuse,(5,2,'first'),(3,4,5)),(213,triangle_given_hypotenuse,(5,2,'second'),(4,3,5)),(214,broken_bamboo,(32,16),(12,20)),(229,longitudinal_saw_area,(20,16,100,4),F(25,2)),(230,transverse_saw_area,(32,16,9),8),(231,grain_heap_estimate,(60,'coarse','open'),600),(232,grain_heap_estimate,(30,'coarse','wall'),300),(233,lamp_ground_distance,(12,66,16),72)]:check(n,f.__name__,f(*args),expected)
# Individual results in original exercises. Values copied from working source dossiers, not computed as expected values.
parent='E-013-01';source='research/ARITHMETIC.md#living-opening-lil-013'
example(parent,'sum of 2,5,32,193,18,10,100',addition_layout([2,5,32,193,18,10,100])[0],360,source)
example(parent,'subtract sum from 10000',subtraction_layout(10000,360)[0],9640,source)
for n,(s,t) in enumerate([(1,1),(3,4),(6,10),(10,20),(15,35),(21,56),(28,84),(36,120),(45,165)],1):
 actual=accumulated_sums(n);source='research/SERIES.md#living-07-lil-118'
 example('E-118-01',f'n={n} accumulated sum',actual[0],s,source);example('E-118-01',f'n={n} sum of accumulated sums',actual[1],t,source)
for n,(s,t) in enumerate([(1,1),(5,9),(14,36),(30,100),(55,225),(91,441),(140,784),(204,1296),(285,2025)],1):
 source='research/SERIES.md#living-07-lil-120';example('E-120-01',f'n={n} square sum',series.square_sum(n),s,source);example('E-120-01',f'n={n} cube sum',series.cube_sum(n),t,source)
source='research/SERIES.md#living-07-lil-123';last=7+7*5;total=series.progression_sum(7,5,8)
for label,value,expected in [('last',last,42),('central pair average',F(22+27,2),F(49,2)),('total',total,196)]:example('E-123-01',label,value,expected,source)
for name,rows in [('cycle15_r7_formula_checks.csv',form),('cycle15_r7_example_subcases.csv',examples)]:
 with (D/name).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(f'{len(form)} checks across {len({x["id"] for x in form})} formula entries; {len(examples)} historical subcases across {len({x["parent"] for x in examples})} groups')

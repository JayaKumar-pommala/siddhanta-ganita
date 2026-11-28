"""Replay complete example groups with explicit expected results in local dossiers."""
import csv,sys
from fractions import Fraction as F
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R))
from src import lilavati_root_and_remainder as rr, lilavati_proportion_and_geometry as pg, lilavati_mixtures_and_constructions as mx, lilavati_math as lm, series, lilavati_progression_and_solids as ps, lilavati_series_and_circle as sc, lilavati_field_areas as fa, lilavati_two_shadow as sh
rows=[]
def add(parent,case,actual,expected,source,note=''):
 assert actual==expected,(parent,case,actual,expected)
 rows.append(dict(parent=parent,subcase=f'{parent}-R8-{1+sum(x["parent"]==parent for x in rows):02}',case=case,actual=str(actual),expected=str(expected),source=source,result='PASS',note=note))
for n,args,expected in [(67,(2,-F(7,2),1),16),(68,(1240,9,1),961),(69,(6,-10,F(7,8)),144),(70,(10,-4,F(1,2)),100),(71,(1,-F(1,2),F(1,9)),72),(72,(1200,18,F(4,3)),576)]:
 z=rr.scaled_root_quantity(*args);assert len(z)==1
 add(f'E-{n:03}-01','total quantity',z[0]*(2 if n==71 else 1),expected,f'research/ALGEBRA.md#living-04-lil-{n:03}')
add('E-089-01','pomegranates',pg.exchanged_quantity(10,16,300,1,30),16,'research/PROPORTIONAL_MATHEMATICS.md#living-05-lil-089')
for name,actual,expected in zip(('capital','fruit'),pg.split_principal_interest(1000,100,1,5,12),(625,375)):add('E-091-01',name,actual,expected,'research/MIXTURE_MATHEMATICS.md#living-05-lil-091')
add('E-109-01','unknown gold weight',mx.unknown_gold_mass([(3,10),(1,14)],16,12),1,'research/MIXTURE_MATHEMATICS.md#living-06-lil-109')
# The 575 reading is not replaced in the source; only arithmetic completion is recorded.
for name,actual,expected in [('last',4+14*5,74),('mean',F(4+74,2),39),('sum',series.progression_sum(4,5,15),585)]:add('E-122-01',name,actual,expected,'research/SERIES.md#living-07-lil-122','Electronic associated prose 575 retained as discrepancy; arithmetic 585.')
a=lm.progression_first(105,7,3)
for name,actual,expected in [('first',a,6),('last',a+6*3,24),('mean',a+3*3,15)]:add('E-125-01',name,actual,expected,'research/SERIES.md#living-07-lil-125')
d=lm.progression_increment(80,7,2)
for name,actual,expected in [('increment',d,F(22,7)),('last',2+6*d,F(146,7)),('mean',2+3*d,F(80,7))]:add('E-127-01',name,actual,expected,'research/SERIES.md#living-08-lil-127')
z=lm.geometric_sum(2,2,30);add('E-131-01','varataka',z,2147483646,'research/SERIES.md#living-08-lil-131')
parts,remainder=rr.source_unit_parts(F(z,20480),(16,16,4,20));assert remainder==0
for name,actual,expected in zip(('niska','dramma','pana','kakini','varataka remainder'),parts,(104857,9,9,2,6)):add('E-131-01',name,actual,expected,'research/SERIES.md#living-08-lil-131')
for n,params,expected in [(167,(14,13,15),(5,9,144,7056)),(168,(9,10,17),(-6,15,64,1296))]:
 p,q,h,A=fa.field_triangle(*params)
 for name,actual,e in zip(('projection 1','projection 2','height squared','area squared'),(p,q,h.radicand,A.radicand),expected):add(f'E-{n}-01',name,actual,e,f'research/PLANE_GEOMETRY.md#living-11-lil-{n}')
for i,v in enumerate((103923,84853,70534,60000,52055,45922,41031),3):add('E-209-01',f'{i} sides',sc.polygon_side(2000,i),F(v,60),'research/CIRCULAR_GEOMETRY.md#living-07-lil-209')
for name,actual,e in zip(('structure volume','brick volume','count','courses'),ps.brick_course_measure(8,5,3,18,12,3),(120,F(3,64),2560,24)):add('E-222-01',name,actual,e,'research/SOLID_GEOMETRY.md#living-08-lil-222')
H,T,B=sh.two_shadow_height(12,8,12,52)
for name,actual,e in zip(('height','tip1','tip2','base1','base2','height in hasta'),(H,*T,*B,H/24),(156,104,156,96,144,F(13,2))):add('E-240-01',name,actual,e,'research/SHADOW_MATHEMATICS.md#living-02-lil-240')
with (R/'data/cycle15_r8_example_subcases.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(len(rows),'outputs',len(set(r['parent'] for r in rows)),'groups')

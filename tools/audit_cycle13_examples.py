"""Reproduce the explicitly enumerated source examples from cycles 10–12.
The output is a working mathematical evidence table; it does not mutate the
historical master ledger or certify the completeness of the source inventory.
"""
from fractions import Fraction as F
from pathlib import Path
import csv,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from src.lilavati_advanced_triangles import (equal_path_meeting,leg_and_hypotenuse_difference,equal_journey_rise,legs_from_hypotenuse,crossed_cords,pcl_half_sum_legs,admissible_straight_sides)
from src.lilavati_quadrilateral_measure import (is_aksetra,abadha_measure,four_factor_phala,equal_side_diagonal,equal_diagonal_rectangle,equal_height_phala)
from src.lilavati_timber_heaps import (longitudinal_saw_area,transverse_saw_area,grain_heap_estimate,lamp_ground_distance)
from src.lilavati_procedures import lamp_height
from src.karani import Karani
records=[]
def fmt(v):
    if isinstance(v,tuple):return '; '.join(map(fmt,v))
    if isinstance(v,Karani):return ('-' if v.sign<0 else '')+f'√({v.radicand})'
    return str(v)
def check(n,label,inputs,actual,expected,callable_name,notes='',layer='root text and associated layout'):
    assert actual==expected,(n,label,actual,expected)
    batch=10 if n<=163 else 11 if n<=175 else 12
    records.append(dict(locus=f'LIL-{n:03}',case=label,inputs=fmt(inputs),expected=fmt(expected),actual=fmt(actual),implementation=callable_name,source=f'research/lilavati/LILAVATI_CYCLE_{batch}.md#lil-{n}',source_layer=layer,notes=notes,working_result='PASS'))
def main():
    check(152,'meeting distance and travel', (9,27),equal_path_meeting(9,27),(12,15),'equal_path_meeting')
    check(155,'water depth and stem length',(2,F(1,2)),leg_and_hypotenuse_difference(2,F(1,2)),(F(15,4),F(17,4)),'leg_and_hypotenuse_difference')
    check(157,'upward rise and diagonal travel',(100,200),equal_journey_rise(100,200),(50,250),'equal_journey_rise')
    check(159,'legs from sum',(17,23),legs_from_hypotenuse(17,23),(8,15),'legs_from_hypotenuse')
    check(160,'legs from difference',(13,7),legs_from_hypotenuse(13,7,'difference'),(5,12),'legs_from_hypotenuse')
    for l,p,q in [(5,3,2),(10,6,4),(15,9,6),(20,12,8)]:
        check(162,'cord intersection and segments',(15,10,l),crossed_cords(15,10,l),(6,p,q),'crossed_cords')
    check(159,'प.53 supplementary half-scale algorithm',(17,23),pcl_half_sum_legs(17,23),(8,15),'pcl_half_sum_legs','LIL-159 reused; not an independently transmitted commentary example','pre-1500 commentary, PCL प.53')
    for sides in [(3,6,2,12),(3,6,9)]:check(164,'impossible field',sides,is_aksetra(*sides),True,'is_aksetra')
    check(167,'internal perpendicular and area',(14,13,15),abadha_measure(14,13,15),(5,9,Karani(144),Karani(7056)),'abadha_measure')
    check(168,'external perpendicular and area',(9,10,17),abadha_measure(9,10,17),(-6,15,Karani(64),Karani(1296)),'abadha_measure','6 is magnitude; −6 is signed direction')
    check(170,'rough four-factor area',(14,9,13,12),four_factor_phala(14,9,13,12),('अस्फुट',Karani(19800)),'four_factor_phala','printed near 141; exact radical retained')
    check(170,'actual parallel-sided area',(14,9,12),equal_height_phala(14,9,12,parallel=True),138,'equal_height_phala')
    check(170,'triangle example repeated',(14,13,15),four_factor_phala(14,13,15),('स्पष्ट',Karani(7056)),'four_factor_phala','84; UOH typed root prose gives 74, retained as electronic discrepancy')
    for d,other,area in [(30,40,600),(14,48,336)]:check(174,'equal-sided field',(25,d),equal_side_diagonal(25,d),(Karani(other**2),Karani(area**2)),'equal_side_diagonal')
    check(174,'square',(25,25),equal_diagonal_rectangle(25,25),(Karani(1250),625),'equal_diagonal_rectangle')
    check(174,'rectangle',(6,8),equal_diagonal_rectangle(6,8),(Karani(100),48),'equal_diagonal_rectangle')
    check(175,'rough four-factor area',(11,22,13,20),four_factor_phala(11,22,13,20),('अस्फुट',Karani(62920)),'four_factor_phala','recorded rough 250; exact radical between 250 and 251')
    check(175,'actual area',(22,11,12),equal_height_phala(22,11,12,parallel=True),198,'equal_height_phala')
    check(175,'three-piece area sum',(5,6,16,12),(F(5*12,2),6*12,F(16*12,2),F(5*12,2)+6*12+F(16*12,2)),(30,72,96,198),'exact native dissection arithmetic')
    with (ROOT/'data/cycle12_native_examples.csv').open(encoding='utf-8') as f:table=list(csv.DictReader(f))
    for row in table:
        case=row['case'];v=tuple(map(int,row['input'].split(';')));n=228;note=''
        if case=='longitudinal':out=longitudinal_saw_area(*v);fn='longitudinal_saw_area';n=224
        elif case=='transverse':out=transverse_saw_area(*v);fn='transverse_saw_area';n=226
        elif case=='lamp height':out=lamp_height(*v);fn='lamp_height';n=237
        elif case=='ground distance':out=lamp_ground_distance(*v);fn='lamp_ground_distance';n=238
        else:
            pos,grain=case.split();out=grain_heap_estimate(v[0],grain,pos);fn='grain_heap_estimate';n=228 if pos=='open' else 231 if pos=='outer' else 230
            if pos=='outer' and grain=='coarse':note='450; typed carrier 140 recorded separately as discrepancy'
            if pos=='inner' and grain=='fine':note='1500/11 = 136 4/11; corrupted indexed numeric token preserved separately'
        check(n,case,v,out,F(row['expected']),fn,note)
    with (ROOT/'data/cycle13_native_example_checks.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
    print(f'{len(records)} explicit numerical/Boolean case records passed (including one supplementary commentary reuse).')
if __name__=='__main__':main()

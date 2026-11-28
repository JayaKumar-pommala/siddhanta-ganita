"""R7 formula mapping review. Mapping is not independent historical collation."""
import csv, json, importlib, inspect, sys
from pathlib import Path
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R))
D=R/'data'
# Each semicolon-delimited field refers to one FR row, in sequence.
blocks={1:'''units.kala_to_vikala units.vikala_to_kala;units.degrees_to_kala;units.KALA_PER_DEGREE;units.TURN units.VIKALA_PER_KALA;units.TURN;units.QUADRANT;units.STEP units.QUADRANT;units.degrees_to_kala units.kala_to_degrees;units.normalize_kala;prana.vinadi_to_prana;prana.nadi_to_prana;prana.nadi_to_prana;prana.sidereal_prana_to_rotation_kala;prana.prana_to_time_degrees;prana.prana_to_seconds prana.seconds_to_prana;plane_geometry.circumference_ab;DERIVED;DERIVED;REF;DERIVED;REF;DERIVED;geometry.sagitta_from_jya;geometry.sagitta_from_jya;geometry.jya_from_sagitta;geometry.jya_from_sagitta;geometry.sagitta_from_jya;geometry.sagitta_from_jya;DERIVED;geometry.geometric_table;geometry.half_angle_jya;geometry.rotate_components;geometry.rotate_components;units.STEP;profiles.AB_DIFF;profiles.accumulate_differences;DERIVED;profiles.TableProfile;profiles.TableProfile;recurrence.recurrence_exact;recurrence.recurrence_exact;recurrence.recurrence_exact;recurrence.recurrence_exact;REF;jya.quadrant_lookup;jya.quadrant_lookup;jya.quadrant_versed_lookup;jya.inverse_jya;jya.koti_jya;jya.utkrama_jya;jya.jya;jya.jya;jya.jya;jya.jya;declination.MAX_DECLINATION_JYA;declination.declination_ss;declination.declination_ss;REF;REF''',
60:'''astronomy_math.shadow_triangle;astronomy_math.equinox_latitude;astronomy_math.equinox_latitude;astronomy_math.noon_shadow;astronomy_math.day_circle;astronomy_math.day_night;astronomy_math.day_night;astronomy_math.day_night;astronomy_math.rising_periods;astronomy_math.rising_advance;astronomy_math.visibility_by_kalamsa;astronomy_math.eclipse_geometry;astronomy_math.eclipse_geometry;astronomy_math.solar_nati;astronomy_math.YUGA_SAVANA_DAYS;astronomy_math.mean_position;astronomy_math.manda_magnitude;astronomy_math.manda_magnitude;astronomy_math.water_clock_nadi;astronomy_math.projection_circles;astronomy_math.three_point_circle;calendar_counts.received_cycle_counts;calendar_counts.received_cycle_counts;calendar_counts.received_cycle_counts;calendar_counts.received_cycle_counts;calendar_counts.received_cycle_counts;calendar_counts.body_ahoratra;astronomy_math.local_rising_periods;astronomy_math.day_night;HOLD''',
90:'''arithmetic.place_value;arithmetic.square arithmetic.cube;roots.square_root;roots.cube_root;arithmetic.fraction_add;arithmetic.fraction_multiply;arithmetic.fraction_divide;arithmetic.signed_operation;series.progression_sum;series.square_sum;series.cube_sum;series.pair_product_sum;algebra.product_difference;algebra.rule_of_three;algebra.sum_difference;algebra.linear_equal;plane_geometry.diagonal_squared;plane_geometry.double_square_side;plane_geometry.triangle_area_squared plane_geometry.cyclic_quadrilateral_area_squared;kuttaka.mutual_divisor kuttaka.kuttaka;kuttaka.kuttaka;chakravala.State;chakravala.bhavana;chakravala.chakravala;karani.square_pair;karani.root_of_binomial_square;combinatorics.arrangement_count combinatorics.fixed_digit_count;combinatorics.choice_count;prosody.uddishta;prosody.nashta;prosody.pattern_count;lilavati_math.geometric_sum;lilavati_math.progression_first;lilavati_math.circle_measures;lilavati_math.circle_measures;lilavati_math.full_chord lilavati_math.diameter_from_chord;lilavati_math.brick_count''',
127:'''lilavati_procedures.square_shift;lilavati_procedures.fraction_adjust;lilavati_procedures.reverse_operations;lilavati_procedures.ishta_scale;lilavati_procedures.square_difference_pair;lilavati_procedures.root_quantity_solutions;algebra.rule_of_three lilavati_procedures.inverse_proportion;lilavati_procedures.inverse_proportion;lilavati_procedures.compound_proportion;lilavati_procedures.allocate_proportion;lilavati_procedures.filling_time;lilavati_procedures.alloy_ratio;lilavati_series_and_circle.accumulated_sums;lilavati_procedures.right_triangle;lilavati_procedures.triangle_measure;lilavati_field_areas.side_product_area;lilavati_procedures.approximate_chord;lilavati_procedures.excavation_volume lilavati_progression_and_solids.pointed_excavation;lilavati_procedures.lamp_shadow;lilavati_procedures.lamp_height;lilavati_arithmetic.common_denominator arithmetic.fraction_add arithmetic.fraction_multiply arithmetic.fraction_divide''',
151:'TEXT_ONLY',166:'combinatorics.arrangement_count combinatorics.fixed_digit_count combinatorics.positive_digit_sum_count',190:'series.square_sum series.cube_sum series.progression_sum lilavati_math.progression_first lilavati_math.progression_increment',
208:'''lilavati_triangle_constructions.square_sum_difference;lilavati_triangle_constructions.approximate_fraction_root;lilavati_triangle_constructions.triangle_given_leg;lilavati_triangle_constructions.triangle_given_leg;lilavati_triangle_constructions.triangle_given_hypotenuse;lilavati_triangle_constructions.triangle_given_hypotenuse;lilavati_triangle_constructions.broken_bamboo''',222:'HOLD',229:'''lilavati_timber_heaps.longitudinal_saw_area;lilavati_timber_heaps.transverse_saw_area;lilavati_timber_heaps.grain_heap_estimate;lilavati_timber_heaps.grain_heap_estimate;lilavati_procedures.lamp_height lilavati_timber_heaps.lamp_ground_distance'''}
manual={}
for start,block in blocks.items():
 for i,s in enumerate(block.split(';'),start):
  assert i not in manual;manual[i]=s
rows=list(csv.DictReader((D/'cycle15_formula_crosswalk.csv').open()))
result=[]
for r in rows:
 i=int(r['id'][3:]); old=r['resolved_candidates']; targets=manual.get(i)
 if targets is None:
  assert old,r['id'];targets=' '.join(f'{p.split(":")[0].removeprefix("src/").removesuffix(".py")}.{Path(R/p.split(":")[0]).read_text().splitlines()[int(p.split(":")[1])-1].split("def ")[1].split("(")[0]}' for p in old.split(';'))
 if targets in ('REF','DERIVED','HOLD','TEXT_ONLY'):
  state={'REF':'REFERENCE_ONLY','DERIVED':'DERIVED_RELATION_NO_DEDICATED_API','HOLD':'UNRESOLVED_PROCEDURE','TEXT_ONLY':'TEXTUAL_PROFILE_ONLY'}[targets];loc=''; targets=''
 else:
  locs=[]; kinds=[]
  for target in targets.split():
   m,n=target.split('.'); obj=getattr(importlib.import_module('src.'+m),n); kinds.append(callable(obj))
   locs.append('src/'+m+'.py'+(':'+str(inspect.getsourcelines(obj)[1]) if callable(obj) else '#'+n))
  state='CALLABLE_CANDIDATE' if any(kinds) else 'CONSTANT_OR_DATA';loc=';'.join(locs)
 result.append(dict(id=r['id'],heading=r['heading'],register_line=r['register_line'],register_cells=r['register_cells'],previous_mapping=old,targets=targets,locations=loc,classification=state,scope='Mapping reviewed; complete formula/conditions/variants/examples not certified.'))
with (D/'cycle15_r7_formula_mapping.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(result[0]));w.writeheader();w.writerows(result)
from collections import Counter
print(Counter(r['classification'] for r in result))
print('Total',len(result))

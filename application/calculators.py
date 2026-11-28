"""Curated, bounded entry points into the preserved mathematical engine."""
from importlib import import_module
from fractions import Fraction
from decimal import Decimal
from dataclasses import is_dataclass, fields
import json
import re

# name, module.function, category, source, example positional args, keyword args
SPECS = [
('Positional addition','lilavati_arithmetic.addition_layout','Arithmetic','LIL 12–13',[[2,5,32,193,18,10,100]],{}),
('Positional subtraction','lilavati_arithmetic.subtraction_layout','Arithmetic','LIL 12–13',[10000,360],{}),
('Positional multiplication','lilavati_arithmetic.multiply_by_places','Arithmetic','LIL 14–15',[135,12],{}),
('Positional division','lilavati_arithmetic.divide_by_places','Arithmetic','LIL 18',[88209,297],{}),
('Positional square','lilavati_arithmetic.square_by_places','Arithmetic','LIL 19',[297],{}),
('Square by parts','lilavati_arithmetic.square_by_parts','Arithmetic','LIL 20',[290,7],{}),
('Positional cube','lilavati_arithmetic.cube_by_places','Arithmetic','LIL 24–25',[125],{}),
('Cube by parts','lilavati_arithmetic.cube_by_parts','Arithmetic','LIL 26',[100,25],{}),
('Square root and remainder','roots.square_root','Arithmetic','AB 2.4; LIL root procedures',[15625],{}),
('Cube root and remainder','roots.cube_root','Arithmetic','AB 2.5; LIL root procedures',[1953125],{}),
('Fraction chain','lilavati_arithmetic.fraction_chain','Fractions','LIL 32',[["1/2","1/3","1/4"]],{}),
('Self-share adjustment','lilavati_procedures.fraction_adjust','Fractions','LIL fraction procedures',["1/4","1/3"],{}),
('Reverse operations','lilavati_procedures.reverse_operations','Algebra','LIL व्यस्तविधि',[289,[["multiply",3],["add",2],["square",None]]],{}),
('Trial scaling','lilavati_procedures.ishta_scale','Algebra','LIL इष्टकर्म',[6,15,35],{}),
('Square difference pair','lilavati_procedures.square_difference_pair','Algebra','LIL वर्गसंक्रमण',[400,8],{}),
('Inverse proportion','lilavati_procedures.inverse_proportion','Proportions','LIL त्रैराशिक',[7,100,5],{}),
('Proportional allocation','lilavati_procedures.allocate_proportion','Proportions','LIL मिश्रक',[300,[51,68,85]],{}),
('Combined filling time','lilavati_procedures.filling_time','Proportions','LIL परिपूर्ति',[[1,"1/2","1/3","1/6"]],{}),
('Alloy ratio','lilavati_procedures.alloy_ratio','Proportions','LIL 110–111',[10,16,12],{}),
('Progression sum','series.progression_sum','Series','LIL श्रेढी',[3,2,9],{}),
('Accumulated sums','lilavati_series_and_circle.accumulated_sums','Series','LIL 117–118',[9],{}),
('Square sum','series.square_sum','Series','LIL वर्गसंकलित',[9],{}),
('Cube sum','series.cube_sum','Series','LIL घनसंकलित',[9],{}),
('Geometric series','lilavati_math.geometric_sum','Series','LIL गुणोत्तर',[2,2,30],{}),
('Right triangle construction','lilavati_procedures.right_triangle','Geometry','LIL जात्यक्षेत्र',[3,2],{}),
('Triangle measurement','lilavati_procedures.triangle_measure','Geometry','LIL 165–167',[14,13,15],{}),
('Diagonal from altitude','lilavati_proportion_and_geometry.diagonal_from_altitude','Geometry','LIL 177–179',[75,68,"308/5"],{'foot_direction':1}),
('Circle measures','lilavati_math.circle_measures','Geometry','LIL 199–200',[7],{'profile':'sthula'}),
('Diameter from circumference','lilavati_math.diameter_from_circumference','Geometry','LIL 199',[22],{'profile':'sthula'}),
('Approximate chord','lilavati_procedures.approximate_chord','Geometry','LIL जीवा rule',[240,18,1],{}),
('Excavation volume','lilavati_procedures.excavation_volume','Geometry','LIL खातव्यवहार',[10,12,5,6,7],{}),
('Longitudinal saw area','lilavati_timber_heaps.longitudinal_saw_area','Measurement','LIL 224',[20,16,100,4],{}),
('Grain heap','lilavati_timber_heaps.grain_heap_estimate','Measurement','LIL 228',[60],{'grain':'coarse','position':'open'}),
('Lamp shadow','lilavati_procedures.lamp_shadow','Shadows','LIL छायाव्यवहार',[1,"7/2",3],{}),
('Lamp height','lilavati_procedures.lamp_height','Shadows','LIL छायाव्यवहार',[1,3,"6/5"],{}),
('Native unit conversion','lilavati_measurements.convert_native','Measurement','LIL 2–8',[1,'yojana','hasta'],{'profile':'length'}),
('Named decimal place','lilavati_measurements.named_place_value','Measurement','LIL 10–11',['परार्ध'],{}),
('Mutual divisor','kuttaka.mutual_divisor','Number theory','LIL कुट्टक',[84,30],{}),
('Kuttaka','kuttaka.kuttaka','Number theory','LIL कुट्टक',[17,29,3],{}),
('Chakravala','chakravala.chakravala','Number theory','बीजगणित 70–75',[61],{'small_kshepa':True}),
('Arrangements','combinatorics.arrangement_count','Counting','LIL अङ्कपाश',[5,3],{}),
('Selections','combinatorics.choice_count','Counting','LIL अङ्कपाश',[12,4],{}),
('Positive digit sums','combinatorics.positive_digit_sum_count','Counting','LIL 268–270',[13,5],{}),
('Metre pattern classes','lilavati_progression_and_solids.metre_class_counts','Counting','LIL 133–134',[8],{}),
('Jya ordinate','jya.jya','Astronomical math','SS 2.29–33',[1440],{}),
('Koti-jya ordinate','jya.koti_jya','Astronomical math','SS 2.29–30',[1440],{}),
('Inverse jya','jya.inverse_jya','Astronomical math','SS 2.31–32',[1397],{}),
('Native cycle counts','calendar_counts.received_cycle_counts','Astronomical math','SS 1.34–39',[],{}),
]

def function(target):
    module, name=target.split('.')
    return getattr(import_module('src.'+module),name)

def metadata():
    import inspect
    return [dict(id=i,name=n,target=t,category=c,source=s,args=a,kwargs=k,signature=str(inspect.signature(function(t))),description=inspect.getdoc(function(t)) or '') for i,(n,t,c,s,a,k) in enumerate(SPECS)]

def encode(x):
    if isinstance(x,(Fraction,Decimal)): return str(x)
    if is_dataclass(x): return {f.name:encode(getattr(x,f.name)) for f in fields(x)}
    if isinstance(x,dict): return {str(k):encode(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)): return [encode(v) for v in x]
    if isinstance(x,int) and not isinstance(x,bool) and abs(x)>2**53-1: return str(x)
    if x is None or isinstance(x,(str,int,float,bool)): return x
    return str(x)

def bounded(x, depth=0):
    if depth>5: raise ValueError('Input nesting limit exceeded')
    if isinstance(x,bool) or x is None: return
    if isinstance(x,int):
        if abs(x)>10**12: raise ValueError('Numeric magnitude limit: 10^12')
    elif isinstance(x,str):
        if len(x)>80: raise ValueError('String length limit: 80')
        # Rational strings are bounded before entering engine.
        if not re.fullmatch(r"[+-]?\d+(?:/\d+|\.\d+)?",x):
            if re.fullmatch(r"[+-]?\d+(?:\.\d+)?[eE][+-]?\d+",x): raise ValueError("Use plain decimal or fraction, not exponent notation")
            return
        try: f=Fraction(x)
        except (ValueError,ZeroDivisionError): return
        if abs(f.numerator)>10**12 or f.denominator>10**12: raise ValueError('Rational input exceeds magnitude limit')
    elif isinstance(x,(list,dict)):
        if len(x)>40: raise ValueError('At most 40 items per collection')
        for y in (x.values() if isinstance(x,dict) else x): bounded(y,depth+1)
    else: raise ValueError('Use exact integers or quoted rational/decimal strings; not floating point JSON numbers')

def run(i,args,kwargs):
    if type(i) is not int or not 0<=i<len(SPECS): raise ValueError('Unknown calculator')
    if not isinstance(args,list) or not isinstance(kwargs,dict): raise ValueError('Expected args array and kwargs object')
    bounded(args); bounded(kwargs)
    name,target,category,source,example_args,example_kwargs=SPECS[i]
    if len(args)!=len(example_args) or set(kwargs)!=set(example_kwargs): raise ValueError("Use the displayed argument count and keyword names")
    # Restrict count-driven algorithms and potentially long cyclic runs.
    if target=='chakravala.chakravala' and (not args or not 2<=args[0]<=1000): raise ValueError('Workbench supports D=2..1000')
    if target in {'series.square_sum','series.cube_sum','lilavati_series_and_circle.accumulated_sums','combinatorics.arrangement_count','combinatorics.choice_count','combinatorics.positive_digit_sum_count','lilavati_progression_and_solids.metre_class_counts'} and any(type(x) is not int or abs(x)>1000 for x in args): raise ValueError('Count inputs limited to 1000')
    if target=='lilavati_math.geometric_sum' and (len(args)!=3 or type(args[2]) is not int or not 0<=args[2]<=100): raise ValueError('Geometric term count limited to 100')
    return {'source':source,'implementation':'src/'+target.replace('.','/',1).split('/')[0]+'.py','result':encode(function(target)(*args,**kwargs))}

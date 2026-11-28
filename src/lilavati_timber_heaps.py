"""लीलावती 223–231, 237–238: क्रकच, राशि and छाया measurements.

The 576 divisor is 24², because the source uses 24 अङ्गुल per हस्त.
Heap coefficients are source-specific approximations, not exact universal
physical volumes. No customary prices or conversion to modern units is
inferred. All numerical outputs are exact Fractions within the stated model.
See research/lilavati/LILAVATI_CYCLE_12.md for source and original examples.
"""
from fractions import Fraction as F


def longitudinal_saw_area(root_thickness, tip_thickness, length, cuts):
    """LIL-223–224: mean end thickness × length × cut count / 576.

    Inputs are अङ्गुल; output square हस्त of cut surface. Equal-length
    cuts, linear end-thickness model. Count is the number of cut paths,
    not the number of resulting boards. Example 20,16,100,4 -> 25/2.
    """
    a,b,l=map(F,(root_thickness,tip_thickness,length))
    if min(a,b,l)<=0 or type(cuts) is not int or cuts<1:
        raise ValueError('positive dimensions and integral cut count required')
    return (a+b)*l*cuts/(2*576)


def transverse_saw_area(width, thickness, cuts):
    """LIL-225–226: rectangular transverse cut area × count / 576.

    Inputs अङ्गुल, result square हस्त. Equal rectangular cut areas only.
    No volume or price is returned. Example 32,16,9 -> 8.
    """
    w,t=map(F,(width,thickness))
    if min(w,t)<=0 or type(cuts) is not int or cuts<1:
        raise ValueError('positive dimensions and integral cut count required')
    return w*t*cuts/576


def grain_heap_estimate(circumference, grain='coarse', position='open'):
    """LIL-227–231: native estimated heap quantity in cubic हस्त.

    Grain type ananu (coarse), anu (fine), or shuka (awned) determines
    height as full circumference divided by 10, 11 or 9 respectively.
    Square one sixth of full circumference and multiply by this height.
    For a wall, inside corner or outside corner, reconstruct full
    circumference by factors 2,4,4/3 and divide final quantity by that
    factor. This is the source's fixed shape model; not a general heap
    volume or modern bulk-density calculation. Example open 60 -> 600
    for coarse grain; wall 30 -> 300.
    """
    c=F(circumference)
    div={'coarse':10,'fine':11,'awned':9}; mult={'open':F(1),'wall':F(2),'inner':F(4),'outer':F(4,3)}
    if c<=0 or grain not in div or position not in mult: raise ValueError('invalid circumference, grain or position')
    m=mult[position]; full=c*m; h=full/div[grain]
    return (full/6)**2*h/m


def lamp_ground_distance(gnomon, lamp_height, shadow):
    """LIL-238: recover ground separation from lamp height and shadow.

    Multiply छाया by the difference of lamp and gnomon heights; divide
    by gnomon height. All lengths in same unit, positive, lamp higher
    than the gnomon. Example g=12,H=66,s=16 -> 72 अङ्गुल = 3 हस्त.
    The inverse height calculation at LIL-236 is already implemented in
    src.lilavati_procedures.lamp_height. Assumes straight rays, level ground.
    """
    g,h,s=map(F,(gnomon,lamp_height,shadow))
    if not 0<g<h or s<=0: raise ValueError('positive shadow and lamp higher than gnomon required')
    return s*(h-g)/g

"""लीलावती 164–175: आबाधा, लम्ब, स्पष्ट/अस्फुट फल.

This module preserves exact rational radicands. A quadrilateral's four sides
alone do not specify its area (LIL-171). The four-factor expression of 169
is labelled अस्फुट for a general quadrilateral; the three-sided version
is exact. See research/lilavati/LILAVATI_CYCLE_11.md for source and examples.
"""
from fractions import Fraction as F
from .karani import Karani
from .lilavati_proportion_and_geometry import triangle_components


def field_triangle(base, left, right):
    """LIL-165–168: signed base segments, height and area as Karani.

    Inputs are positive lengths satisfying strict triangle inequalities.
    First signed segment is from the left endpoint toward the right.
    A negative segment indicates an exterior perpendicular. Return
    (left segment, right segment, height root, area root). Example:
    (14,13,15) -> (5,9,√144,√7056).
    """
    b=F(base)
    p,h2=triangle_components(b,left,right)
    return p,b-p,Karani(h2),Karani(b*b*h2/4)


def side_product_area(sides):
    """LIL-169: four-factor area expression, with three or four sides.

    Three sides: the fourth factor is the half perimeter itself.
    Four sides: return the textual अस्फुट quantity, not an asserted
    actual area. All sides positive, strict length admissibility.
    Returns exact Karani of the four-factor product.
    """
    v=tuple(map(F,sides))
    if len(v) not in (3,4) or min(v)<=0 or 2*max(v)>=sum(v):
        raise ValueError('require admissible three or four sides')
    s=sum(v)/2; product=F(1) if len(v)==4 else s
    for x in v: product*=s-x
    return Karani(product)


def equal_side_diagonals(side, diagonal):
    """LIL-172–174: second diagonal and area for equal-sided quadrilateral.

    All four sides have length a and one diagonal d lies strictly between
    zero and 2a. Returns (other diagonal root, area root); area is half
    the diagonal product. Example (25,30) -> (√1600,√360000).
    """
    a,d=map(F,(side,diagonal))
    if a<=0 or not 0<d<2*a: raise ValueError('nondegenerate rhombus required')
    q=4*a*a-d*d
    return Karani(q),Karani(d*d*q/4)


def equal_height_area(bottom, top, height):
    """LIL-173,175: average parallel sides times common perpendicular.

    Positive dimensions, parallel straight bases and equal perpendiculars.
    No general four-sided area inference. Example 22,11,12 -> 198.
    """
    b,t,h=map(F,(bottom,top,height))
    if min(b,t,h)<=0: raise ValueError('positive lengths required')
    return (b+t)*h/2

"""लीलावती 151–163 — advanced जात्य and crossed-cord constructions.

Continuous numbering is the Āpaṭe/Śarma indexed Sanskrit witness. See
research/lilavati/LILAVATI_CYCLE_10.md for source locators and assumptions.
All quantities are exact Fraction values, in one consistent native length
unit. The arithmetic realizes the textual operations; guards and explicit
output conventions are editorial. No modern trigonometry is required.
"""
from fractions import Fraction as F
from .karani import rational_root


def equal_path_meeting(height, initial_distance):
    """LIL-151–152: स्तम्भ and अहिबिलान्तर, equal path lengths.

    With height h and original horizontal distance D, the horizontal
    meeting distance x is half of D minus h²/D. The diagonal path is
    D-x. Return (x, diagonal), requiring D>h>0 for a nondegenerate path.
    Example: 9,27 -> 12,15. Equal speed, straight paths, level ground.
    """
    h,d=map(F,(height,initial_distance))
    if not 0<h<d: raise ValueError('require 0 < height < initial distance')
    x=(d-h*h/d)/2
    return x,d-x


def leg_and_hypotenuse_difference(leg, difference):
    """LIL-153–155: known भुजा b and कर्ण–कोटि difference d.

    Divide b² by d, then halve the sum and difference with d. Return
    (कोटि, कर्ण). Positive height requires b>d>0. For a rigid lotus
    stem, d is its visible height and b its displacement at water level.
    Example b=2,d=1/2 -> (15/4,17/4). No bending/stretching is modeled.
    """
    b,d=map(F,(leg,difference))
    if not 0<d<b: raise ValueError('require 0 < difference < given leg')
    s=b*b/d
    return (s-d)/2,(s+d)/2


def equal_journey_rise(height, horizontal):
    """LIL-156–157: upward rise before a direct diagonal journey.

    Let h be original height and b the ground distance. The first path
    is h+b; the second is rise r plus a diagonal from h+r. The source
    prescribes r=hb/(b+2h). Return (rise, diagonal), with h,b>0.
    Example h=100,b=200 -> (50,250). Assumes equal path lengths.
    """
    h,b=map(F,(height,horizontal))
    if min(h,b)<=0: raise ValueError('positive height and distance required')
    r=h*b/(b+2*h)
    return r,h+b-r


def legs_from_hypotenuse(hypotenuse, relation, mode='sum'):
    """LIL-158–160: recover the two legs using a sum or a difference.

    In sum mode, delta²=2c²-s²; in difference mode, sum²=2c²-d².
    Return ascending rational legs. A nonrational auxiliary root is
    explicitly outside this executable profile, not outside the verse.
    Example (17,23,'sum')->(8,15); (13,7,'difference')->(5,12).
    """
    c,v=map(F,(hypotenuse,relation))
    if c<=0 or v<0 or mode not in ('sum','difference'):
        raise ValueError('invalid relation')
    r=rational_root(2*c*c-v*v)
    if r is None: raise ValueError('no exact rational auxiliary root')
    s,d=(v,r) if mode=='sum' else (r,v)
    if s<=d: raise ValueError('positive legs required')
    return (s-d)/2,(s+d)/2


def crossed_cords(first_height, second_height, distance=None):
    """LIL-161–162: cords from the foot of each upright to the other top.

    Height is ab/(a+b). If distance L is supplied, return additionally
    ground segments from the foot of upright a and upright b, respectively:
    aL/(a+b), bL/(a+b). Independent of L when only height is asked.
    Example 15,10,5 -> (6,3,2). Both poles vertical on level ground.
    """
    a,b=map(F,(first_height,second_height))
    if min(a,b)<=0: raise ValueError('positive upright heights required')
    h=a*b/(a+b)
    if distance is None: return h
    l=F(distance)
    if l<=0: raise ValueError('positive separation required')
    return h,a*l/(a+b),b*l/(a+b)


def admissible_straight_sides(sides):
    """LIL-163: अक्षेत्र criterion for straight-sided fields.

    Each side must be positive and the longest strictly less than the sum
    of all others. Equality is degenerate. This checks only the stated
    length obstruction, not the shape, area or cyclicity of a field.
    """
    vals=tuple(map(F,sides))
    if len(vals)<3 or min(vals)<=0: raise ValueError('at least three positive sides required')
    return 2*max(vals)<sum(vals)


def pcl_half_sum_legs(hypotenuse, leg_sum):
    """PCL supplementary प.53 (printed p.82), not Bhāskara's root rule.

    Half the squared कर्ण less squared half of दोःकोटियोग; extract
    the exact rational root and subtract/add it to the half-sum.
    Output ascending positive legs; irrational root outside profile.
    See research/collation/PCL_CYCLE_10.md for A's omission.
    """
    c,s=map(F,(hypotenuse,leg_sum))
    if c<=0 or s<=0:
        raise ValueError('positive hypotenuse and leg sum required')
    half=s/2
    root=rational_root(c*c/2-half*half)
    if root is None or root>=half:
        raise ValueError('positive rational legs required')
    return half-root,half+root

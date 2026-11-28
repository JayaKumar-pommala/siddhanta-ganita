"""लीलावती 138–150: alternate squares, approximate roots and जात्य.

Continuous source numbers are used; see research/lilavati/LILAVATI_CYCLE_09.md.
All lengths are positive rational quantities in a common unit. The formulas
are arithmetic realizations of the root text, with explicit domain checks.
No modern trigonometry or floating-point root extraction is used.
"""
from fractions import Fraction as F
from .roots import square_root


def square_sum_difference(a, b):
    """LIL-138: return (a²+b², a²−b²) using the alternate product rules.

    Square the difference and add twice the product; multiply sum by
    difference. The second output is signed. Inputs are exact rationals.
    """
    a,b=map(F,(a,b))
    return (a-b)**2+2*a*b,(a+b)*(a-b)


def approximate_fraction_root(value, scale, rounding='nearest'):
    """LIL-140: approximate the root of numerator/denominator by scaling.

    Form numerator × denominator × scale², extract integer root, then
    divide by denominator × scale. The explicit nearest rounding policy
    reproduces the worked example 3677/800; floor is retained separately.
    The verse does not prescribe a universal rounding tie convention.
    Nearest is selected by comparing 4N with (2r+1)², no float needed.
    Return an exact rational approximation, not an exact surd.
    """
    v=F(value)
    if v<0 or type(scale) is not int or scale<=0 or rounding not in ('nearest','floor'):
        raise ValueError('nonnegative rational, positive integer scale, valid rounding required')
    n=v.numerator*v.denominator*scale*scale
    r=square_root(n).root
    if rounding=='nearest' and 4*n>(2*r+1)**2:
        r+=1
    return F(r,v.denominator*scale)


def triangle_given_leg(leg, chosen, method='ratio'):
    """LIL-141–142: given भुजा and an इष्ट, return (भुजा, कोटि, कर्ण).

    ratio: k=2*a*t/(t²−1), c=t*k−a with t>1.
    difference: k=(a²/t−t)/2, c=(a²/t+t)/2, 0<t<a.
    These are different native parameterizations; do not force identical
    results for identical t. Rational output need not be integral.
    """
    a,t=map(F,(leg,chosen))
    if a<=0: raise ValueError('positive leg required')
    if method=='ratio' and t>1:
        k=2*a*t/(t*t-1); c=t*k-a
    elif method=='difference' and 0<t<a:
        k=(a*a/t-t)/2; c=(a*a/t+t)/2
    else: raise ValueError('invalid parameter or method')
    return a,k,c


def triangle_given_hypotenuse(hypotenuse, chosen, method='first'):
    """LIL-144,146: two legs from known कर्ण and chosen t>1.

    first: k=2*c*t/(t²+1), a=t*k−c; return (a,k,c).
    second: q=2*c/(t²+1), k=c−q, a=t*q; return (a,k,c).
    The same two leg lengths occur with exchanged labels. The t>1 guard
    ensures positive lengths in both profiles; no integrality is asserted.
    """
    c,t=map(F,(hypotenuse,chosen))
    if c<=0 or t<=1: raise ValueError('positive hypotenuse, chosen > 1 required')
    if method=='first':
        k=2*c*t/(t*t+1); a=t*k-c
    elif method=='second':
        q=2*c/(t*t+1); k=c-q; a=t*q
    else: raise ValueError('unknown method')
    return a,k,c


def broken_bamboo(total, ground):
    """LIL-149–150: recover lower upright and upper broken portion.

    Assumes a straight original pole of length total, no stretching, level
    ground, the upper segment reaches ground at distance ground from base.
    Compute d=ground²/total, then halve total−d and total+d. Returns
    (upright, fallen segment). Original example (32,16) -> (12,20).
    """
    s,b=map(F,(total,ground))
    if not 0<b<s: raise ValueError('0 < ground distance < total required')
    d=b*b/s
    return (s-d)/2,(s+d)/2

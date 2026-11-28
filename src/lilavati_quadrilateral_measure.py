"""LIL-163–175: क्षेत्र, आबाधा, लम्ब and explicit area profiles.

Native operations are rendered with exact Fraction and Karani values.
All sides use one length unit; फल is in its square. Domain checks are
implementation safeguards, not inserted words of the Sanskrit text.
See research/lilavati/LILAVATI_CYCLE_11.md for witnesses and examples.
"""
from fractions import Fraction as F
from .karani import Karani


def _sides(sides):
    s = tuple(map(F, sides))
    if len(s) not in (3, 4) or min(s) <= 0:
        raise ValueError('three or four positive lengths required')
    return s


def is_aksetra(*sides):
    """LIL-163/164: अक्षेत्र if largest side >= sum of remaining sides.

    True includes the equal (zero-area) case. False means a nondegenerate
    simple configuration can exist, not that any chosen arrangement is valid.
    """
    s = _sides(sides)
    return 2 * max(s) >= sum(s)


def abadha_measure(base, left, right):
    """LIL-165–168: signed आबाधे, exact लम्ब and स्पष्ट फल.

    Form the sum times signed difference of the slant sides divided by भू;
    subtract/add this quantity to the base, then halve. Left/right sides
    touch the corresponding base endpoints. Negative projection records
    विपरीत दिशा, not a negative physical length. Return (left projection,
    right projection, Karani(height²), Karani(area²)).
    """
    b,l,r = _sides((base,left,right))
    if is_aksetra(b,l,r):
        raise ValueError('aksetra: nondegenerate triangle required')
    delta = (r+l)*(r-l)/b
    x,y = (b-delta)/2,(b+delta)/2
    h2 = l*l-x*x
    return x,y,Karani(h2),Karani(b*b*h2/4)


def four_factor_phala(*sides):
    """LIL-169–170: four copies of half the side sum, remove sides.

    Return (profile, Karani(product)); three sides give स्पष्ट, retaining
    one unchanged half-sum. Four sides always return अस्फुट profile per
    root rule, even when an additional special configuration makes it exact.
    Never use this output as the actual general quadrilateral area.
    """
    s = _sides(sides)
    if is_aksetra(*s):
        raise ValueError('aksetra: no nondegenerate field')
    half = sum(s)/2
    factors = [half-a for a in s] + [half]*(4-len(s))
    p = F(1)
    for a in factors:
        p *= a
    return ('स्पष्ट' if len(s)==3 else 'अस्फुट'),Karani(p)


def equal_side_diagonal(side, chosen_diagonal):
    """LIL-172/173: तुल्यचतुर्भुज, one chosen श्रुति.

    For a simple nondegenerate equal-sided quadrilateral, subtract the
    chosen diagonal square from four side squares. Return other diagonal
    and स्पष्ट area as Karani values. Requires 0 < diagonal < 2*side.
    """
    a,p = map(F,(side,chosen_diagonal))
    if a<=0 or not 0<p<2*a:
        raise ValueError('nondegenerate equal-sided field required')
    q2=4*a*a-p*p
    return Karani(q2),Karani(p*p*q2/4)


def equal_diagonal_rectangle(width,length):
    """LIL-173/174: समश्रुति square or आयत rectangle (not any equal diagonals).

    Return both-diagonals' common Karani and exact भुजकोटिघात area.
    Caller supplies the rectangular perpendicular arrangement.
    """
    w,l=map(F,(width,length))
    if min(w,l)<=0: raise ValueError('positive perpendicular sides required')
    return Karani(w*w+l*l),w*l


def equal_height_phala(bottom,top,height,*,parallel):
    """LIL-173/175: समानलम्बे, half भूमि+मुख times common लम्ब.

    Requires caller to assert parallel=True; both heights must refer to
    perpendicular distance between the same parallel lines. May include
    an overhanging मुख. No general quadrilateral inference from sides.
    """
    b,m,h=map(F,(bottom,top,height))
    if parallel is not True or min(b,m,h)<=0:
        raise ValueError('positive parallel bases and common height required')
    return (b+m)*h/2

"""LIL 2–8, 10–11: source-profile native unit relations, no SI conversion.
See research/MEASUREMENT_SYSTEMS.md#living-opening-lil-002 through 008
and research/ARITHMETIC.md#living-opening-lil-010. The graph is an editorial
implementation of the working readings, not a new attested algorithm.
"""
from fractions import Fraction as F
from types import MappingProxyType

# Factors are expressed in the smallest named unit of each separate profile.
UNIT_PROFILES = MappingProxyType({
    'currency': MappingProxyType(dict(varataka=1,kakini=20,pana=80,dramma=1280,niska=20480)),
    'weight_lil3': MappingProxyType(dict(yava=1,gunja=2,valla=6,dharana=48,gadyanaka=96,ghataka=84)),
    'weight_lil4': MappingProxyType(dict(gunja=1,masa=5,karsa=80,pala=320,suvarna=80)),
    'length': MappingProxyType(dict(yavodara=1,angula=8,hasta=192,danda=768,krosa=1536000,yojana=6144000,vamsa=1920)),
    'capacity': MappingProxyType(dict(kudava=1,prastha=4,adhaka=16,drona=64,khari=1024,cubic_hasta=1024)),
})
PLACE_NAMES = tuple('एक दश शत सहस्र अयुत लक्ष प्रयुत कोटि अर्बुद अब्ज खर्व निखर्व महापद्म शङ्कु जलधि अन्त्य मध्य परार्ध'.split())

def convert_native(value, source, target, *, profile):
    """Exact named-unit conversion; nonnegative magnitude, one profile only.
    Suvarna is the gold-specific karsa in LIL 4; no other material is implied.
    The capacity/cubic_hasta relation is the stated Magadha grain measure.
    """
    try:
        p=UNIT_PROFILES[profile]; a,b=p[source],p[target]
    except KeyError as exc:
        raise ValueError('unknown unit or profile; cross-profile conversion prohibited') from exc
    v=F(value)
    if v<0: raise ValueError('nonnegative magnitude required')
    return v*a/b

def named_place_value(name):
    """LIL 10–11: successive names each tenfold; exact Sanskrit labels."""
    try: i=PLACE_NAMES.index(name)
    except ValueError as exc: raise ValueError('unknown named place in LIL 10–11') from exc
    value=1
    for _ in range(i): value*=10
    return value

def nivartana_square_area(side_vamsa=20):
    """LIL 6: square interpretation only, not an arbitrary four-sided tract."""
    side=F(side_vamsa)
    if side<=0: raise ValueError('positive square side required')
    return side*side

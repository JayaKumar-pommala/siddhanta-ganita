"""SS 13.3–15 bounded textual construction checklist, not a CAD design."""
from .units import rational

def globe_construction_plan(globe_diameter):
    d=rational(globe_diameter)
    if d<=0: raise ValueError('positive chosen globe diameter required')
    return {'chosen_globe_diameter': d, 'chosen_globe_radius':d/2,
            'stages':(('13.3–4','पृथिवीगोल, दण्ड, आधारकक्षाद्वय, वैषुवती'),
                      ('13.5–7','भगणांशाङ्गुल, क्रान्ति, विक्षेप, राशिकक्षा'),
                      ('13.8–9','अभिजित्, सप्तर्षि, अगस्त्य, ब्रह्म'),
                      ('13.10–11','अयन, विषुव, तिर्यग्ज्या'),
                      ('13.12–13','क्रान्तिकक्षा, अपमण्डल, विक्षेप'),
                      ('13.14–15','मध्य, अन्त्या, चरदलज्या, क्षितिजमण्डल')),
            'unresolved':('ring dimension semantics','star ring coordinates','tolerances','physical assembly and validation')}

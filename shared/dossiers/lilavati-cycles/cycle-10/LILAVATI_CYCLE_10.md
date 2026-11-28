# लीलावती — Cycle 10: working mathematical review

**Evidence:** root text as represented in the two Sanskrit electronic witnesses below. Selected Sanskrit incipits/terms are editorial working readings, not a full diplomatic transcription or final पदच्छेद/अन्वय. The continuous numbering is the existing repository convention; the UOH typed witness has corrupt characters and occasional mismatched numbers. No modern translation or later commentary is treated as authority. Independent linguistic verification, direct manuscript verification and eligible commentary collation remain open. Original Sanskrit primary; pre-1500 commentary supplementary; 1500–1600 hold; post-1600 reference only. Mathematical reasoning below is an independently derived explanation of the textual rule, not a quotation from a commentator.

- [Indexed Sanskrit text](https://sa.wikisource.org/wiki/लीलावती_2) — indexed lines 676–730; UOH root loci 151–163, printed pagination approximately 142–150.
- [University of Hyderabad Sanskrit typed edition](https://sanskrit.uohyd.ac.in/Corpus/Typed-Texts/typed-books/lilavti2-5-09/lilavati.html) — compare root verses and numerical layouts; commentary date/identity not adjudicated here.
- Baseline: `siddhanta-ganita-v1-dossiers-through-cycle09.zip`, exact Library artifact; all 136 existing tests passed before changes.

![Technical reconstruction](../../../../assets/images/cycle10-crossed-cords.svg)

<a id="lil-151"></a>
## LIL-151 — स्तम्भस्य वर्गः

**Selected Sanskrit terms:** स्तम्भ, अहि-बिल-अन्तर, शोध्य. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Divide the square of the pole height by the original horizontal distance to the hole; subtract the quotient from that distance and halve. The result locates the meeting point from the hole.

**भावार्थ and mathematical realization:** For height h and initial distance D, the horizontal meeting distance x obeys D−x = diagonal. Squaring gives h²+x²=(D−x)²; cancelling x² gives x=(D−h²/D)/2. Require D>h>0.

**Implementation:** `equal_path_meeting` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-152"></a>
## LIL-152 — अस्ति स्तम्भतले बिलम्

**Selected Sanskrit terms:** स्तम्भ, शिखण्डी, अहि, साम्येन गत्योः. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** A peacock descends diagonally from a nine-hasta pole while a snake approaches the foot from 27 hasta away at equal speed. Find their meeting distance from the hole.

**भावार्थ and mathematical realization:** x=(27−81/27)/2=12; diagonal=15. Both travel 15; 9²+12²=15².

**Implementation:** `equal_path_meeting` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-153"></a>
## LIL-153 — भुजाद् वर्गितात्

**Selected Sanskrit terms:** भुजा, कोटि-कर्ण-अन्तर, अर्ध. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Divide the square of the supplied leg by the difference of the hypotenuse and other leg; add/subtract that difference and halve.

**भावार्थ and mathematical realization:** With known b and difference d, (c−k)(c+k)=b², so c+k=b²/d and k=(b²/d−d)/2, c=(b²/d+d)/2. Positive nondegenerate lengths require 0<d<b.

**Implementation:** `leg_and_hypotenuse_difference` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-154"></a>
## LIL-154 — पद्मतन्मज्जनस्थानमध्यम्

**Selected Sanskrit terms:** पद्म, मज्जनस्थान, नल, अम्भस्. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** In the lotus problem, the displacement of the tip is the horizontal leg, the visible portion is the difference of stem length and water depth, and the submerged vertical stem is the depth.

**भावार्थ and mathematical realization:** A straight inextensible stem in level water has c=k+d; apply 153. This is a geometric idealization, not a botanical bending model.

**Implementation:** `leg_and_hypotenuse_difference` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-155"></a>
## LIL-155 — कमलकलिकाग्रम्

**Selected Sanskrit terms:** वितस्ति, हस्तयुग्म, जलगाम्भीर्य. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** The lotus projects one vitasti above the water and is submerged at a displacement of two hasta; find water depth.

**भावार्थ and mathematical realization:** Using 1 vitasti = 1/2 hasta, k=(4/(1/2)−1/2)/2=15/4 hasta; c=17/4.

**Implementation:** `leg_and_hypotenuse_difference` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-156"></a>
## LIL-156 — तालोच्छ्रिति

**Selected Sanskrit terms:** ताल, सरस्-अन्तर, उड्डीन. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Multiply tree height by the horizontal separation; divide by the separation increased by twice the height. This gives the upward rise before the diagonal journey.

**भावार्थ and mathematical realization:** Equal lengths h+b=r+sqrt((h+r)²+b²). Cancelling terms after squaring yields r=hb/(b+2h). Require positive dimensions.

**Implementation:** `equal_journey_rise` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-157"></a>
## LIL-157 — वृक्षाद्धस्तशतोच्छ्रयात्

**Selected Sanskrit terms:** वृक्ष, वापी, कपि, उड्डीनमान. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Two monkeys traverse equal total lengths to a pond: one descends and traverses the ground, the other first rises then takes a diagonal. Height 100, horizontal separation 200.

**भावार्थ and mathematical realization:** r=100×200/(200+200)=50; diagonal 250; vertical leg 150; both total journeys 300.

**Implementation:** `equal_journey_rise` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-158"></a>
## LIL-158 — कर्णस्य वर्गात् द्विगुणात्

**Selected Sanskrit terms:** कर्ण, दोः-कोटि-योग, मूल. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** From twice the squared hypotenuse subtract the squared sum of the legs; take the root and use sum and difference halving to recover the legs.

**भावार्थ and mathematical realization:** (a−b)²=2c²−(a+b)². For difference input, exchange the sum and difference in the identity. Rational-output profile rejects irrational auxiliary root; exact karani extension remains open.

**Implementation:** `legs_from_hypotenuse` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-159"></a>
## LIL-159 — दश सप्ताधिकः कर्णः

**Selected Sanskrit terms:** कर्ण, युति, पृथक्. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Given hypotenuse 17 and sum 23, find both legs.

**भावार्थ and mathematical realization:** 2×289−529=49; root 7; legs (23−7)/2=8 and (23+7)/2=15.

**Implementation:** `legs_from_hypotenuse` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-160"></a>
## LIL-160 — दोःकोट्योरन्तरम्

**Selected Sanskrit terms:** अन्तर, कर्ण, भुजकोटी. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Given difference 7 and hypotenuse 13, recover both legs.

**भावार्थ and mathematical realization:** 2×169−49=289; root 17; legs (17−7)/2=5 and (17+7)/2=12. The difference-input arrangement is a working reconstruction supported by the original example.

**Implementation:** `legs_from_hypotenuse` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-161"></a>
## LIL-161 — अन्योन्यमूलाग्रगसूत्र

**Selected Sanskrit terms:** वेणु, सूत्र, अवलम्ब, कुखण्ड. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** For cords drawn between the foot of each upright pole and the top of the other, divide the product of pole heights by their sum to get the crossing height. Multiply each height by ground separation and divide by the sum for the ground segments.

**भावार्थ and mathematical realization:** For a at left and b at right, the crossing height is h=ab/(a+b); base segments from the left and right feet are aL/(a+b) and bL/(a+b). Derived by equating the two proportional heights, b*x/L and a*(L−x)/L. Requires vertical poles, straight cords, level base.

**Implementation:** `crossed_cords` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-162"></a>
## LIL-162 — पञ्चदशदशकरोच्छ्रयवेण्वोः

**Selected Sanskrit terms:** वेणु, अज्ञात-मध्य-भूमि, लम्ब. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Two poles of 15 and 10 hasta have unknown separation; find the perpendicular height of the crossing cords.

**भावार्थ and mathematical realization:** 15×10/25=6. The accompanying layout gives separations 5, 10, 15, 20 and segments (3,2),(6,4),(9,6),(12,8); height always 6.

**Implementation:** `crossed_cords` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-163"></a>
## LIL-163 — अक्षेत्रम्

**Selected Sanskrit terms:** ऋजु-भुज, इतर-भुज-युति, तुल्या. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** If the sum of all the other straight sides is less than or equal to one side, the proposed field is not a nondegenerate field.

**भावार्थ and mathematical realization:** A longest side L requires sum(other sides)>L. Equality is a collapsed configuration. 3,6,9 fails; 3,4,5 passes. Example 164 belongs to Cycle 11; the criterion alone does not determine area or shape.

**Implementation:** `admissible_straight_sides` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

## Remaining research

Supplementary परमेश्वर formulas प.50–51 were not retrieved in a verified readable edition during this inline run. They remain pending; no rule is invented. The historical master ledger has not been updated.

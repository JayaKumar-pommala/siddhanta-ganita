# लीलावती — Cycle 10: working mathematical review

**Evidence:** root text as represented in the two Sanskrit electronic witnesses below. Full numbered root passages are now supplied as editorial normalized Devanagari working readings, with selected पदच्छेद/पदार्थ and procedural अन्वय; not a diplomatic transcription or final linguistic edition. The continuous numbering is the existing repository convention; the UOH typed witness has corrupt characters and occasional mismatched numbers. No modern translation or later commentary is treated as authority. Independent linguistic verification and direct manuscript verification remain open. Selected eligible commentary pages have now been visually reviewed, with the separate supplementary dossier linked below. Original Sanskrit primary; pre-1500 commentary supplementary; 1500–1600 hold; post-1600 reference only. Mathematical reasoning below is an independently derived explanation of the textual rule, not a quotation from a commentator.

- [Indexed Sanskrit text](https://sa.wikisource.org/wiki/लीलावती_2) — indexed lines 676–730; UOH root loci 151–163, printed pagination 141–152.
- [University of Hyderabad Sanskrit typed edition](https://sanskrit.uohyd.ac.in/Corpus/Typed-Texts/typed-books/lilavti2-5-09/lilavati.html) — compare root verses and numerical layouts; commentary date/identity not adjudicated here.
- Baseline: `siddhanta-ganita-v1-dossiers-through-cycle09.zip`, exact Library artifact; all 136 existing tests passed before changes.

![Technical reconstruction](../../assets/images/cycle10-crossed-cords.svg)

<a id="lil-151"></a>
## LIL-151 — स्तम्भस्य वर्गः

**मूलपाठ — normalized working reading:**

स्तम्भस्य वर्गोऽहिबिलान्तरेण भक्तः फलं व्यालबिलान्तरालात् ।
शोध्यं तदर्धप्रमितैः करैः स्याद्बिलाग्रतो व्यालकलापियोगः ॥

**पदच्छेद / पदार्थ (selected):** स्तम्भस्य वर्गः — square of height; अहि-बिल-अन्तरेण भक्तः — divided by the snake–hole distance; शोध्यम् — subtract; तदर्ध — halve the remainder.

**Locator:** indexed witness lines 676–677; UOH 141–142; PCL 80, §92.

**Selected Sanskrit terms:** स्तम्भ, अहि-बिल-अन्तर, शोध्य. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Divide the square of the pole height by the original horizontal distance to the hole; subtract the quotient from that distance and halve. The result locates the meeting point from the hole.

**भावार्थ and mathematical realization:** For height h and initial distance D, the horizontal meeting distance x obeys D−x = diagonal. Squaring gives h²+x²=(D−x)²; cancelling x² gives x=(D−h²/D)/2. Require D>h>0.

**Implementation:** `equal_path_meeting` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="lil-152"></a>
## LIL-152 — अस्ति स्तम्भतले बिलम्

**मूलपाठ — normalized working reading:**

अस्ति स्तम्भतले बिलं तदुपरि क्रीडाशिखण्डी स्थितः ।
स्तम्भे हस्तनवोच्छ्रिते त्रिगुणिते स्तम्भप्रमाणान्तरे ।
दृष्ट्वाहिं बिलमाव्रजन्तमपतत्तिर्यक्स तस्योपरि ।
क्षिप्रं ब्रूहि तयोर्बिलात्कतिकरैः साम्येन गत्योर्युतिः ॥

**पदच्छेद / पदार्थ (selected):** क्रीडाशिखण्डी — tame/play peacock; हस्त-नव-उच्छ्रिते — nine hasta high; त्रिगुणिते — threefold; तिर्यक् — diagonally; साम्येन गत्योः — equality of speeds.

**Locator:** indexed witness lines 681–685; UOH 142 (root printed/typed 142, explanatory label 152); PCL 80, §93.

**Selected Sanskrit terms:** स्तम्भ, शिखण्डी, अहि, साम्येन गत्योः. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** A peacock descends diagonally from a nine-hasta pole while a snake approaches the foot from 27 hasta away at equal speed. Find their meeting distance from the hole.

**भावार्थ and mathematical realization:** x=(27−81/27)/2=12; diagonal=15. Both travel 15; 9²+12²=15².

**Implementation:** `equal_path_meeting` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="lil-153"></a>
## LIL-153 — भुजाद् वर्गितात्

**मूलपाठ — normalized working reading:**

भुजाद्वर्गितात्कोटिकर्णान्तराप्तं द्विधा कोटिकर्णान्तरेणोनयुक्तम् ।
तदर्धे क्रमात्कोटिकर्णौ भवेतामिदं धीमतावेद्य सर्वत्र योज्यम् ॥

**पदच्छेद / पदार्थ (selected):** भुजात् वर्गितात् — from squared भुजा; कोटि-कर्ण-अन्तर-आप्तम् — quotient by the difference; द्विधा — twice set down; ऊन-युक्तम् — diminished and augmented; अर्धे — halves.

**Locator:** indexed witness lines 687–688; UOH 143; PCL 80, §94.

**Selected Sanskrit terms:** भुजा, कोटि-कर्ण-अन्तर, अर्ध. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Divide the square of the supplied leg by the difference of the hypotenuse and other leg; add/subtract that difference and halve.

**भावार्थ and mathematical realization:** With known b and difference d, (c−k)(c+k)=b², so c+k=b²/d and k=(b²/d−d)/2, c=(b²/d+d)/2. Positive nondegenerate lengths require 0<d<b.

**Implementation:** `leg_and_hypotenuse_difference` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="lil-154"></a>
## LIL-154 — पद्मतन्मज्जनस्थानमध्यम्

**मूलपाठ — normalized working reading:**

सखे पद्मतन्मज्जनस्थानमध्यं भुजः कोटिकर्णान्तरं पद्मदृश्यम् ।
नलः कोटिरेतन्मितं स्याद्यदम्भो वदैवं समानीय पानीयमानम् ॥

**पदच्छेद / पदार्थ (selected):** पद्म-तत्-मज्जन-स्थान-मध्यम् — distance from lotus to immersion point; पद्म-दृश्यम् — exposed part; नलः — stem; पानीय-मानम् — water depth.

**Locator:** indexed witness lines 690–691; UOH 144; PCL 81, §95.

**Selected Sanskrit terms:** पद्म, मज्जनस्थान, नल, अम्भस्. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** In the lotus problem, the displacement of the tip is the horizontal leg, the visible portion is the difference of stem length and water depth, and the submerged vertical stem is the depth.

**भावार्थ and mathematical realization:** A straight inextensible stem in level water has c=k+d; apply 153. This is a geometric idealization, not a botanical bending model.

**Implementation:** `leg_and_hypotenuse_difference` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="lil-155"></a>
## LIL-155 — कमलकलिकाग्रम्

**मूलपाठ — normalized working reading:**

चक्रक्रौञ्चाकुलितसलिले क्वापि दृष्टं तडागे
तोयादूर्ध्वं कमलकलिकाग्रं वितस्तिप्रमाणम् ।
मन्दं मन्दं चलितमनिलेनाहतं हस्तयुग्मे
तस्मिन्मग्नं गणक कथय क्षिप्रमम्भःप्रमाणम् ॥

**पदच्छेद / पदार्थ (selected):** वितस्ति-प्रमाणम् — a span; हस्त-युग्मे — two hasta; अनिलेन — by wind; मग्नम् — immersed.

**Locator:** indexed witness lines 694–697; UOH 144–145; PCL 81, §95 explanatory prose.

**Selected Sanskrit terms:** वितस्ति, हस्तयुग्म, जलगाम्भीर्य. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** The lotus projects one vitasti above the water and is submerged at a displacement of two hasta; find water depth.

**भावार्थ and mathematical realization:** Using 1 vitasti = 1/2 hasta, k=(4/(1/2)−1/2)/2=15/4 hasta; c=17/4.

**Implementation:** `leg_and_hypotenuse_difference` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="lil-156"></a>
## LIL-156 — तालोच्छ्रिति

**मूलपाठ — normalized working reading:**

द्विनिघ्नतालोच्छ्रितिसंयुतं यत्सरोन्तरं तेन विभाजितायाः ।
तालोच्छ्रितेस्तालसरोन्तरघ्न्या उड्डीनमानं खलु लभ्यते तत् ॥

**पदच्छेद / पदार्थ (selected):** द्वि-निघ्न-ताल-उच्छ्रिति — twice tree height; सरः-अन्तरम् — distance to pool; घ्न्या — multiplied; उड्डीन-मानम् — upward displacement.

**Locator:** indexed witness lines 698–699; UOH 146; PCL 81–82, §96 and supplementary प.52.

**Selected Sanskrit terms:** ताल, सरस्-अन्तर, उड्डीन. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Multiply tree height by the horizontal separation; divide by the separation increased by twice the height. This gives the upward rise before the diagonal journey.

**भावार्थ and mathematical realization:** Equal lengths h+b=r+sqrt((h+r)²+b²). Cancelling terms after squaring yields r=hb/(b+2h). Require positive dimensions.

**Implementation:** `equal_journey_rise` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="lil-157"></a>
## LIL-157 — वृक्षाद्धस्तशतोच्छ्रयात्

**मूलपाठ — normalized working reading:**

वृक्षाद्धस्तशतोच्छ्रयाच्छतयुगे वापीं कपिः कोऽप्यगादुत्तीर्याथ परो द्रुतं श्रुतिपथेनोड्डीय किंचिद्द्रुमात् ।
जातैवं समता तयोर्यदि गतावुड्डीनमानं कियद्विद्वंश्चेत्सुपरिश्रमोऽस्ति गणिते क्षिप्रं तदाचक्ष्व मे ॥

**पदच्छेद / पदार्थ (selected):** हस्त-शत-उच्छ्रयात् — from 100-hasta height; शत-युगे — two hundreds; श्रुति-पथेन — along diagonal; समता — equality.

**Locator:** indexed witness lines 703–705; UOH 147; PCL 81–82, §97.

**Selected Sanskrit terms:** वृक्ष, वापी, कपि, उड्डीनमान. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Two monkeys traverse equal total lengths to a pond: one descends and traverses the ground, the other first rises then takes a diagonal. Height 100, horizontal separation 200.

**भावार्थ and mathematical realization:** r=100×200/(200+200)=50; diagonal 250; vertical leg 150; both total journeys 300.

**Implementation:** `equal_journey_rise` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="lil-158"></a>
## LIL-158 — कर्णस्य वर्गात् द्विगुणात्

**मूलपाठ — normalized working reading:**

कर्णस्य वर्गाद्द्विगुणाद्विशोध्यो दोःकोटियोगः स्वगुणोऽस्य मूलम् ।
योगो द्विधा मूलविहीनयुक्तः स्यातां तदर्धे भुजकोटिमाने ॥

**पदच्छेद / पदार्थ (selected):** कर्णस्य वर्गात् द्विगुणात् — from double the hypotenuse square; दोः-कोटि-योगः स्वगुणः — sum squared; मूल — root; विहीन-युक्त — subtract/add.

**Locator:** indexed witness lines 707–708; UOH 148; PCL 82, §98 and supplementary प.53.

**Selected Sanskrit terms:** कर्ण, दोः-कोटि-योग, मूल. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** From twice the squared hypotenuse subtract the squared sum of the legs; take the root and use sum and difference halving to recover the legs.

**भावार्थ and mathematical realization:** (a−b)²=2c²−(a+b)². For difference input, exchange the sum and difference in the identity. Rational-output profile rejects irrational auxiliary root; exact karani extension remains open.

**Implementation:** `legs_from_hypotenuse` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="lil-159"></a>
## LIL-159 — दश सप्ताधिकः कर्णः

**मूलपाठ — normalized working reading:**

दश सप्ताधिकः कर्णस्त्र्यधिका विंशतिः सखे ।
भुजकोटियुतिर्यत्र तत्र ते मे पृथग्वद ॥

**पदच्छेद / पदार्थ (selected):** दश सप्त-अधिकः — 17; त्रि-अधिका विंशतिः — 23; पृथक् — separately.

**Locator:** indexed witness lines 712–714; UOH 148 (example label 149, explanatory label 159); PCL §98 rule, p82, not separate example.

**Selected Sanskrit terms:** कर्ण, युति, पृथक्. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Given hypotenuse 17 and sum 23, find both legs.

**भावार्थ and mathematical realization:** 2×289−529=49; root 7; legs (23−7)/2=8 and (23+7)/2=15.

**Implementation:** `legs_from_hypotenuse` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="lil-160"></a>
## LIL-160 — दोःकोट्योरन्तरम्

**मूलपाठ — normalized working reading:**

दोःकोट्योरन्तरं शैलाः कर्णो यत्र त्रयोदश ।
भुजकोटी पृथक् तत्र वदाशु गणकोत्तम ॥

**पदच्छेद / पदार्थ (selected):** शैलाः — seven; त्रयोदश — thirteen; अन्तरम् — difference.

**Locator:** indexed witness lines 716–719; UOH 149; PCL §98 rule only; no independent example identified.

**Selected Sanskrit terms:** अन्तर, कर्ण, भुजकोटी. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Given difference 7 and hypotenuse 13, recover both legs.

**भावार्थ and mathematical realization:** 2×169−49=289; root 17; legs (17−7)/2=5 and (17+7)/2=12. The difference-input arrangement is a working reconstruction supported by the original example.

**Implementation:** `legs_from_hypotenuse` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="lil-161"></a>
## LIL-161 — अन्योन्यमूलाग्रगसूत्र

**मूलपाठ — normalized working reading:**

अन्योन्यमूलाग्रगसूत्रयोगाद्वेण्वोर्वधे योगहृतेऽवलम्बः ।
वंशौ स्वयोगेन हृतावभीष्टभूघ्नौ च लम्बोभयतः कुखण्डे ॥

**पदच्छेद / पदार्थ (selected):** अन्योन्य-मूल-अग्र-ग-सूत्र — cords from each base to opposite top; वध — product; योग-हृत — divided by sum; अभीष्ट-भू-घ्नौ — multiplied by chosen ground distance; कु-खण्डे — two ground segments.

**Locator:** indexed witness lines 721–722; UOH 149–150; PCL 83, §99 and supplementary प.54.

**Selected Sanskrit terms:** वेणु, सूत्र, अवलम्ब, कुखण्ड. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** For cords drawn between the foot of each upright pole and the top of the other, divide the product of pole heights by their sum to get the crossing height. Multiply each height by ground separation and divide by the sum for the ground segments.

**भावार्थ and mathematical realization:** For a at left and b at right, the crossing height is h=ab/(a+b); base segments from the left and right feet are aL/(a+b) and bL/(a+b). Derived by equating the two proportional heights, b*x/L and a*(L−x)/L. Requires vertical poles, straight cords, level base.

**Implementation:** `crossed_cords` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="lil-162"></a>
## LIL-162 — पञ्चदशदशकरोच्छ्रयवेण्वोः

**मूलपाठ — normalized working reading:**

पञ्चदशदशकरोच्छ्रयवेण्वोरज्ञातमध्यभूमिकयोः ।
इतरेतरमूलाग्रगसूत्रयुतेर्लम्बमानमाचक्ष्व ॥

**पदच्छेद / पदार्थ (selected):** अज्ञात-मध्य-भूमिकयोः — unknown distance between bases; सूत्र-युतेः — from cord intersection; लम्ब-मानम् — height of perpendicular.

**Locator:** indexed witness lines 725–728; UOH 150–151; PCL §99 rule, no separate numerical example identified.

**Selected Sanskrit terms:** वेणु, अज्ञात-मध्य-भूमि, लम्ब. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Two poles of 15 and 10 hasta have unknown separation; find the perpendicular height of the crossing cords.

**भावार्थ and mathematical realization:** 15×10/25=6. The accompanying layout gives separations 5, 10, 15, 20 and segments (3,2),(6,4),(9,6),(12,8); height always 6.

**Implementation:** `crossed_cords` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="lil-163"></a>
## LIL-163 — अक्षेत्रम्

**मूलपाठ — normalized working reading:**

धृष्टोद्दिष्टमृजुभुजक्षेत्रं यत्रैकबाहुतः स्वल्पा ।
तदितरभुजयुतिरथवा तुल्या ज्ञेयं तदक्षेत्रम् ॥

**पदच्छेद / पदार्थ (selected):** ऋजु-भुज-क्षेत्रम् — straight-sided field; एक-बाहुतः — than one side; तद्-इतर-भुज-युतिः — sum of other sides; स्वल्पा अथवा तुल्या — smaller or equal; अक्षेत्रम् — non-field.

**Locator:** indexed witness lines 729–730; UOH 151–152; PCL 83, §100 (incipit स्वल्पेत्यादिना).

**Selected Sanskrit terms:** ऋजु-भुज, इतर-भुज-युति, तुल्या. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** If the sum of all the other straight sides is less than or equal to one side, the proposed field is not a nondegenerate field.

**भावार्थ and mathematical realization:** A longest side L requires sum(other sides)>L. Equality is a collapsed configuration. 3,6,9 fails; 3,4,5 passes. Example 164 belongs to Cycle 11; the criterion alone does not determine area or shape.

**Implementation:** `admissible_straight_sides` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

## Source and variant audit

The Sanskrit Wikisource segmented electronic text derives from the indexed edition; it is not a separate handwritten witness. UOH typed root and numerical layouts corroborate the mathematical operations; apparent corruption and displaced numbering are not silently adopted. Normalizations above are editorial (sandhi, punctuation, correction of obvious encoding corruption), not new manuscript readings. In 155, हस्त-आर्रयुग्मे in the indexed text is represented as हस्तयुग्मे in UOH; in 157 the indexed शत-आर्रयुगे is rendered शतयुगे from UOH; in 160 indexed आर्रयैलास् corresponds to UOH शैलाः; in 163 indexed सु-अल्पा versus the normalized स्वल्पा supported by explanatory prose. In 156 indexed apparatus notes खल versus खलु. UOH has corrupted आकृतियाँ such as पट्न for पद्म, and numerical-label mismatches for 152 and 159; preserve those as electronic-witness discrepancies, not proven manuscript variants. The 157 reading श्रुतिपथेन is retained in the working transcription; UOH's later commentary discusses श्रुतिपथात् versus श्रुतिपथेति, not adopted as authority. LIL-160 is a difference-input example; a supplementary explicit rule in UOH commentary is not Bhāskara's root verse.

The independent [परमेश्वर supplementary review](../collation/PCL_CYCLE_10.md) records the actual readable edition (printed pp.77–84), including supplementary प.50–54, separate from the root. It resolves the page/verse-number confusion and keeps प.50–51 executable interpretation open. Printed commentary corroboration is not direct manuscript collation. No historical ledger gates have been promoted.

## Remaining research

Direct folio collation, independent complete Sanskrit proofreading, full padaccheda/padartha and contextual prose inventory, and mathematically unambiguous readings of commentary प.50–51 are pending. Explicitly distinguish rational executable domain from full करणी semantics. Triangle area proper is LIL-165–169 (Cycle 11), not silently attributed to LIL-151–163.

# लीलावती — Cycle 12: mathematical review and normalized root text

**Evidence:** root text as represented in the two Sanskrit electronic witnesses below. Each locus now includes a complete working normalized root reading assembled from the two electronic carriers; this is not a diplomatic transcription, critical edition, or independently proofread final पदच्छेद/अन्वय. The continuous numbering is the existing repository convention; the UOH typed witness has corrupt characters and occasional mismatched numbers. No modern translation or later commentary is treated as authority. The commentary evidence below is supplementary only. Independent linguistic verification, direct manuscript verification and complete eligible commentary collation remain open. Selected परमेश्वर passages have been visually inspected in the printed critical edition. Original Sanskrit primary; pre-1500 commentary supplementary; 1500–1600 hold; post-1600 reference only. Mathematical reasoning below is an independently derived explanation of the textual rule, not a quotation from a commentator.

- [Indexed Sanskrit text](https://sa.wikisource.org/wiki/लीलावती_2) — indexed lines 960–998, 1016–1022; UOH root loci 223–231, 237–238, printed pagination 230–239, 245–246.
- [University of Hyderabad Sanskrit typed edition](https://sanskrit.uohyd.ac.in/Corpus/Typed-Texts/typed-books/lilavti2-5-09/lilavati.html) — compare root verses and numerical layouts; commentary date/identity not adjudicated here.
- Baseline: `siddhanta-ganita-v1-dossiers-through-cycle09.zip`, exact Library artifact; all 136 existing tests passed before changes.

![Technical reconstruction](../../assets/images/cycle12-saw-and-heaps.svg)

<a id="lil-223"></a>
## LIL-223 — पिण्डयोगदलम्

**मूलपाठ — working normalized reading** (printed p. 230; UOH 1895–1905; indexed 962–963):

> पिण्डयोगदलमग्रमूलयोर्दैर्घ्यसंगुणितमङ्गुलात्मकम् ।  
> दारुदारणपथैः समाहतं षट्स्वरेषु विहृतं करात्मकम् ॥  

**Selected पदच्छेद / पदार्थ:** अग्रमूलयोः पिण्डयोगदलम् — अग्र and मूल thicknesses, their sum halved; दैर्घ्यसंगुणितम् — multiply by length; दारुदारणपथैः — by the cut-path count; षट्-स्वर-इषु — 576 (units first).

**Selected Sanskrit terms:** पिण्ड, अग्र-मूल, दैर्घ्य, दारुदारणपथ, षट्स्वरेषु. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Take mean thickness at the ends, multiply by length and the number of sawing paths; divide by 576 to express the cut measurement in square hasta.

**भावार्थ and mathematical realization:** A=(t0+t1)Ln/(2×576); 24 angula per hasta implies 576 square angula per square hasta. Equal paths and linear thickness assumption. This is cut-face area, not timber volume.

**Implementation:** `longitudinal_saw_area` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** normalized working root-text review; numerical reasoning and test coverage where applicable. Independent proofreading, manuscript and exhaustive commentary gates not certified.

<a id="lil-224"></a>
## LIL-224 — दारुदारणपथेषु चतुर्षु

**मूलपाठ — working normalized reading** (printed p. 231; UOH 1907–1925; indexed 967–969):

> मूले नखाङ्गुलमितोऽथ नृपाङ्गुलोऽग्रे  
> पिण्डः शताङ्गुलमितं किल यस्य दैर्घ्यम् ।  
> तद्दारुदारणपथेषु चतुर्षु किं स्याद्  
> हस्तात्मकं वद सखे गणितं द्रुतं मे ॥  

**Selected पदच्छेद / पदार्थ:** नख = 20, नृप = 16 (confirmed by numerical layout); चतुर्षु = four; दैर्घ्यम् = length.

**Selected Sanskrit terms:** मूल, अग्र, पिण्ड, चतुर्षु. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** The thicknesses at the root and tip are 20 and 16 angula, length 100, four cutting paths. Find the sawing measurement.

**भावार्थ and mathematical realization:** 18×100×4/576=25/2 square hasta.

**Implementation:** `longitudinal_saw_area` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** normalized working root-text review; numerical reasoning and test coverage where applicable. Independent proofreading, manuscript and exhaustive commentary gates not certified.

<a id="lil-225"></a>
## LIL-225 — कर्मकारजनसंप्रतिपत्त्या

**मूलपाठ — working normalized reading** (printed p. 231–232; UOH 1916–1934; indexed 971–973):

> छिद्यते तु यदि तिर्यगुक्तवत्पिण्डविस्तृतिहतेः फलं तदा ।  
> इष्टकाचितिदृषच्चितिखातकाकचव्यवहृतौ खलु मूल्यम् ।  
> कर्मकारजनसंप्रतिपत्त्या तन्मृदुत्वकठिनत्ववशेन ॥  

**Selected पदच्छेद / पदार्थ:** तिर्यक् — across; पिण्ड-विस्तृति-हतेः — from thickness times width; कर्मकारजनसंप्रतिपत्त्या — by agreement with workers; मृदुत्व-कठिनत्व — softness and hardness. इष्टका-चिति, दृषद्-चिति, खात, क्रकच — brickwork, stonework, excavation, sawing.

**Selected Sanskrit terms:** तिर्यक्, पिण्ड-विस्तृति-हति, मूल्यम्, मृदुत्व-कठिनत्व. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** For transverse cuts use the product of thickness and width with the stated measurement operation. Work prices are determined by agreement with workers and material softness/hardness.

**भावार्थ and mathematical realization:** Area per transverse cut w*t; total nwt/576. No fixed price or volume is inferred. The later commentary is not used as authority.

**Implementation:** `transverse_saw_area` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** normalized working root-text review; numerical reasoning and test coverage where applicable. Independent proofreading, manuscript and exhaustive commentary gates not certified.

<a id="lil-226"></a>
## LIL-226 — छेदेषु तिर्यङ् नवसु

**मूलपाठ — working normalized reading** (printed p. 233; UOH 1944–1948; indexed 976–978):

> यद्विस्तृतिर्दन्तमिताङ्गुलानि पिण्डस्तथा षोडश यत्र काष्ठे ।  
> छेदेषु तिर्यङ् नवसु प्रचक्ष्व किं स्यात्फलं तत्र करात्मकं मे ॥  

**Selected पदच्छेद / पदार्थ:** दन्तमित = 32; षोडश = 16; नवसु छेदेषु = nine cuts.

**Selected Sanskrit terms:** विस्तृति, पिण्ड, छेद. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Nine transverse cuts through timber of breadth 32 and thickness 16 angula. Find the measurement in hasta.

**भावार्थ and mathematical realization:** 32×16×9/576=8 square hasta.

**Implementation:** `transverse_saw_area` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** normalized working root-text review; numerical reasoning and test coverage where applicable. Independent proofreading, manuscript and exhaustive commentary gates not certified.

<a id="lil-227"></a>
## LIL-227 — अनणुषु दशमांशः

**मूलपाठ — working normalized reading** (printed p. 233–234; UOH 1950–1951,1964–1965; indexed 981–982):

> अनणुषु दशमांशोऽणुष्वथैकादशांशः  
> परिधिनवमभागः शूकिधान्येषु वेधः ।  
> भवति परिधिषष्ठे वर्गिते वेधनिघ्ने  
> घनगणितकराः स्युर्मागधास्ताश्च खार्यः ॥  

**Selected पदच्छेद / पदार्थ:** अनणुषु — coarse grain; अणुषु — fine grain; शूकिधान्येषु — awned grain; वेधः — height; परिधि-षष्ठे वर्गिते — square one sixth of circumference; वेध-निघ्ने — multiply by height. घनगणितकराः — cubic hasta; मागधाः खार्यः — Magadha khari.

**Selected Sanskrit terms:** अनणु, अणु, शूकिधान्य, परिधि, वेध, षष्ठ. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** The source uses height equal to a tenth, eleventh, or ninth of the circumference for coarse, fine, or awned grain respectively. Square the sixth part of circumference and multiply by height.

**भावार्थ and mathematical realization:** With circumference C, height C/k, estimated quantity (C/6)²(C/k), k=10,11,9. The text gives cubic hasta and the stated Magadha khari equivalence in this model. No modern conversion or universal density assertion.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** normalized working root-text review; numerical reasoning and test coverage where applicable. Independent proofreading, manuscript and exhaustive commentary gates not certified.

<a id="lil-228"></a>
## LIL-228 — समभुवि किल राशिः

**मूलपाठ — working normalized reading** (printed p. 235–236; UOH 1974,1992–2008; indexed 985–987):

> समभुवि किल राशिर्यः स्थितः स्थूलधान्य-  
> परिधिपरिमितिः स्याद्धस्तषष्टिर्यदीया ।  
> प्रवद गणक खार्यः किंमिताः सन्ति तस्मिन्  
> अथ पृथगणुधान्यैः शूकधान्यैश्च शीघ्रम् ॥  

**Selected पदच्छेद / पदार्थ:** समभुवि — on level ground; हस्तषष्टि — sixty hasta; पृथक् — separately.

**Selected Sanskrit terms:** राशि, स्थूलधान्य, हस्तषष्टि, खारी. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** For a heap on level ground with circumference 60 hasta, find the three grain quantities.

**भावार्थ and mathematical realization:** Heights 6,60/11,20/3; quantities 600,6000/11=545 5/11,2000/3=666 2/3.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** normalized working root-text review; numerical reasoning and test coverage where applicable. Independent proofreading, manuscript and exhaustive commentary gates not certified.

<a id="lil-229"></a>
## LIL-229 — भित्त्यन्तर्बाह्यकोण

**मूलपाठ — working normalized reading** (printed p. 237; UOH 2015–2026; indexed 988–989):

> द्विवेदसत्रिभागैकनिघ्नात्तु परिधेः फलम् ।  
> भित्त्यन्तर्बाह्यकोणस्थराशेः स्वगुणभाजितम् ॥  

**Selected पदच्छेद / पदार्थ:** द्वि = 2, वेद = 4, सत्रिभागैक = 1+1/3; निघ्नात् परिधेः = from multiplied circumference; स्वगुणभाजितम् = divided by its own multiplier.

**Selected Sanskrit terms:** भित्ति, अन्तःकोण, बाह्यकोण, स्वगुण. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** For heaps against a wall, in an inner corner, or against an outer corner, multiply the measured circumference by the prescribed factors, use the full heap rule, then divide by the respective factor.

**भावार्थ and mathematical realization:** Factors m=2,4,4/3. For measured C use full C*m; quantity V(C*m)/m. This is the textual fixed sector arrangement, not arbitrary corner angles.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** normalized working root-text review; numerical reasoning and test coverage where applicable. Independent proofreading, manuscript and exhaustive commentary gates not certified.

<a id="lil-230"></a>
## LIL-230 — भित्तिलग्नस्य राशेः

**मूलपाठ — working normalized reading** (printed p. 238; UOH 2029–2030; indexed 993–994):

> परिधिर्भित्तिलग्नस्य राशेस्त्रिंशत्करः किल ।  
> अन्तःकोणस्थितस्यापि तिथितुल्यकरः सखे ॥  

**Selected पदच्छेद / पदार्थ:** भित्तिलग्न — touching wall; त्रिंशत् = 30; तिथि = 15; अन्तःकोण — inner corner.

**Selected Sanskrit terms:** भित्ति, त्रिंशत्, अन्तःकोण. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** The wall heap circumference is 30 hasta, and the inner-corner circumference is 15.

**भावार्थ and mathematical realization:** Both correspond to the source model full circumference 60. Coarse: 300 and 150; fine: 3000/11 and 1500/11; awned: 1000/3 and 500/3.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** normalized working root-text review; numerical reasoning and test coverage where applicable. Independent proofreading, manuscript and exhaustive commentary gates not certified.

<a id="lil-231"></a>
## LIL-231 — बहिर्कोणस्थितस्य

**मूलपाठ — working normalized reading** (printed p. 238–239; UOH 2031–2046,2050 onward; indexed 996–998):

> बहिष्कोणस्थितस्यापि पञ्चघ्ननवसंमितः ।  
> तेषामाचक्ष्व मे क्षिप्रं घनहस्तान् पृथक् पृथक् ॥  

**Selected पदच्छेद / पदार्थ:** बहिष्कोण — outer corner; पञ्चघ्ननव = 5×9=45; घनहस्तान् — cubic hasta.

**Selected Sanskrit terms:** बाह्यकोण, पञ्चघ्ननव, घनहस्त. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Outer-corner circumference 45 hasta; calculate the separate cubic quantities of all three grain types.

**भावार्थ and mathematical realization:** Full circumference 45×4/3=60. Coarse 450; fine 4500/11=409 1/11; awned 500. The indexed fine inner-corner prose has a suspicious denominator; exact rule yields 136 4/11, not 136 4/1. Retain as provisional transcription inconsistency.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** normalized working root-text review; numerical reasoning and test coverage where applicable. Independent proofreading, manuscript and exhaustive commentary gates not certified.

<a id="lil-237"></a>
## LIL-237 — प्रदीपशङ्क्वन्तरभूः

**मूलपाठ — working normalized reading** (printed p. 245; UOH 2165–2169; indexed 1018–1020):

> प्रदीपशङ्क्वन्तरभूस्त्रिहस्ता छायाङ्गुलैः षोडशभिः समा चेत् ।  
> दीपोच्छ्रितिः स्यात् कियती वदाशु प्रदीपशङ्क्वन्तरमुच्यतां मे ॥  

**Selected पदच्छेद / पदार्थ:** प्रदीप-शङ्कु-अन्तर-भूः — ground separation; त्रिहस्ता — three hasta; छाया — shadow; षोडशभिः — sixteen; दीपोच्छ्रितिः — lamp height.

**Selected Sanskrit terms:** प्रदीप, शङ्कु, छाया, दीपोच्छ्रिति. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Given ground separation three hasta and shadow sixteen angula, determine lamp height; then recover the ground separation. The supplied gnomon is twelve angula.

**भावार्थ and mathematical realization:** Using g=12, d=72, s=16 in angula, H=g+gd/s=66 angula=11/4 hasta. Existing lamp_height implements 236; 238 reverses it.

**Implementation:** `lamp_height / lamp_ground_distance` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** normalized working root-text review; numerical reasoning and test coverage where applicable. Independent proofreading, manuscript and exhaustive commentary gates not certified.

<a id="lil-238"></a>
## LIL-238 — विशङ्कुदीपोच्छ्रयसंगुणा भा

**मूलपाठ — working normalized reading** (printed p. 245–246; UOH 2171,2184–2186; indexed 1021–1022):

> विशङ्कुदीपोच्छ्रयसंगुणा भा शङ्कूद्धृता दीपनरान्तरं स्यात् ॥  

**Selected पदच्छेद / पदार्थ:** वि-शङ्कु-दीप-उच्छ्रय — lamp height minus gnomon height; संगुणा भा — multiply shadow; शङ्कु-उद्धृता — divide by gnomon; दीप-नर-अन्तर — ground interval.

**Selected Sanskrit terms:** विशङ्कु, दीपोच्छ्रय, भा, दीपनरान्तर. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Multiply the shadow by the lamp height diminished by gnomon height, and divide by the gnomon height to recover separation.

**भावार्थ and mathematical realization:** d=s(H−g)/g=16(66−12)/12=72 angula=3 hasta. Straight-ray model, same units, lamp higher than gnomon.

**Implementation:** `lamp_ground_distance` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** normalized working root-text review; numerical reasoning and test coverage where applicable. Independent proofreading, manuscript and exhaustive commentary gates not certified.

## Remaining research

### Numerical and textual apparatus (not manuscript variants)

| Locus | Indexed electronic carrier | UOH typed carrier | Treatment |
|---|---|---|---|
| 223 | corrupt number word; numerical layout 576 | षटस्तरेषु in verse, षटस्वरेषु 576 in prose | Working षट्स्वरेषु; 576 confirmed by both numerical layouts and 24². |
| 224 | corrupt encoded numerals; layout 20,16 | भूले / नखाङगुल / नृपाङगुल | Working मूले; preserve 20,16 from layouts. |
| 225 | क्राकच / तद् | काकच / तन्मृदुत्व | Root reading remains provisional. No universal labour tariff inferred. |
| 226 | 512 | 512 in layout; 612 in typed commentary at line 1959 | 32×16=512; preserve 612 as an electronic discrepancy. |
| 227 | शूकि, मागध | षूकि, माहध in typed root | Working शूकि, मागध, supported by context and other carrier. |
| 228 | शूकधान्यैः | शकधान्यैः | Working शूक; grain labels follow 227. |
| 229 | corrupt वेद encoding | द्विवेदसत्रिभागैक | Numeric layout and prose agree 2,4,4/3. |
| 230–231 | 450; 136_4_1 | 140 for coarse outer in line 2040; fine inner 136 4/11 | Formula and other layout support 450 and 136 4/11 respectively. No silent emendation of carrier. |
| 237–238 | segmented words, शङ्कु-उद्धृता | corrupted conjuncts, स्याय् | Normalize conjuncts and sandhi; exact example agrees. |

Other punctuation and obvious conjunct/visarga issues have been normalized for reading; this is not an exhaustive apparatus. The typed commentary बुद्धिविलासिनी is on hold (1545 date reported in baseline registry); लीलावतीविवरण identity and date unconfirmed. Neither is authority for the adopted formula. The two electronic carriers may descend from related editions; no independence asserted.

### Native derivation and worked table

For a linear thickness along the saw path, partition the cut into a rectangle of the lesser thickness and a triangular excess: total thickness-equivalent is the mean of the two ends. Convert each of the two lengths from अङ्गुल to हस्त by 24; the combined divisor is 576. For transverse equal cuts the rectangle is पिण्ड × विस्तृति. Unequal cut dimensions require individually summing the areas (derived extension, not an additional root rule). Neither area determines volume or wage. In 225 the agreed price also depends on material hardness; no numeric rate is given.

For heaps the prescribed वेध is C/k. The root directly prescribes the square of C/6 multiplied by वेध. For wall sectors the reconstructed C is shared, then the result is divided by the matching multiplier. This derivation uses only the source operations; it assumes the specified configurations and measured curved portion (not the arc plus wall edges). At equal reconstructed circumference the three sector quantities are half, quarter and three quarters of the open result. The approximate heap height is an input model, not a universal property of real grain. The cubic result also expresses the regional मागध खारी equivalence defined at LIL-007, not a mass or a contemporary conversion.

| Configuration | Measured circumference (हस्त) | Reconstructed circumference | Coarse घनहस्त | Fine घनहस्त | Awned घनहस्त |
|---|---:|---:|---:|---:|---:|
| Open | 60 | 60 | 600 | 6000/11 | 2000/3 |
| Wall | 30 | 60 | 300 | 3000/11 | 1000/3 |
| Inner corner | 15 | 60 | 150 | 1500/11 | 500/3 |
| Outer corner | 45 | 60 | 450 | 4500/11 | 500 |

For the shadow example, the two perpendicular heights correspond to the two ground lengths in the same straight-ray construction. त्रैराशिक: g:s = (H−g):d. Thus H=g+gd/s and d=s(H−g)/g. The 12 अङ्गुल शङ्कु is supplied by the numerical layout, not by an explicit number in verse 237. All quantities must use the same linear unit. 237 invokes the earlier 236 rule; 238 gives its inverse. See the [shadow reconstruction](../../assets/images/cycle12-shadow.svg).

The fine-grain inner-corner and coarse outer-corner discrepancies remain electronic witness questions. No manuscript variant is asserted. The historical master ledger has not been updated.

<a id="cycle12-paramesvara"></a>
## Eligible supplementary Sanskrit commentary — परमेश्वर

[Anil Narayanan N., *Critical Edition of Parameśvara’s Commentary on Līlāvatī*, University of Calicut, 2017](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content). The edition dates the composition approximately 1430 CE (printed p. 2, PDF index 10). This is an eligible early commentary in a modern printed carrier. Visually inspected PDF indices 107–109 and 111 (printed pp. 98–100 and 102). The numbers in that edition are commentary pratīka numbers, not the continuous LIL root numbering. The Sanskrit excerpts below are selected working readings; apparatus notes are separate from inspected manuscripts (no manuscript images were independently read).

| Continuous locus | Commentary number | Printed page | Selected Sanskrit and independently derived meaning |
|---|---:|---:|---|
| 223 | 136 | 98–99 | पिण्डयोगदलम्; षट्स्वरेषुभिर्विभजेत्. It specifies end thickness in अङ्गुल, half their sum, length, number of paths and the divisor. भिन्नभागस्य मानम्: the measure of the split portion. |
| 225 | 137 | 99 | छिद्यते; पिण्डमानं विस्तृतिहतम्. The cross-cut uses thickness times breadth, multiplied by the paths and divided by 576; agreement of workers and material properties determine price. |
| 227 | 138 | 99 | अनणुषु; परिधेर्दशमांशतुल्यो वेधः; परिधेरेकादशांशतुल्यो वेधः; परिधेर्नवांशतुल्यो वेधः. Confirms the three height rules, square of one sixth of perimeter, cubic hasta, and equivalent Magadha खारी. Grain examples in this commentary include व्रीहि, प्रियङ्गु and श्यामाक, and awned नीवार; keep these separate from the later commentaries’ examples. |
| 229 | 139 | 99–100 | द्विवेदेति. Reconstruct the whole circumference from the measured wall-adjacent arc: double and divide the result by two; inner corner quadruple and divide by four; outer corner multiply by one plus one third and divide by that same factor. |
| 236 (context for 237) | 143 | 102 | छायोद्धृत. Product of gnomon and ground interval divided by shadow gives height above gnomon; the apparatus reports C explicitly adds the gnomon to obtain total lamp height (note 555). Keep this reported apparatus reading separate. |
| 238 | 144 | 102 | विशङ्कुदीपोच्छ्रयेति; शङ्कुहीनदीपोच्छ्रयनिहतां छायां शङ्कुना विभजेत्. Confirms inverse ground interval by multiplying shadow by the excess lamp height, then dividing by gnomon. |

The edition explains 234 by त्रैराशिक and a line through the lamp top, gnomon top and shadow end (pratīka 142, p.102); this supplies the original commentary's proportional reasoning for the inverse pair. Example loci 224, 226, 228, 230–231 and 237 are not independently attested as separately quoted examples in these selected commentary passages; their figures were checked in the two root-text carriers. The pre-1500 commentary gate is therefore **partial**, not a claim of exhaustive collation. Apparatus note 538 reports A adds मूल्यम्; 539 reports T कर्तव्यम् in place of कल्प्यम्. These are reported readings of the edition, not new direct folio evidence.

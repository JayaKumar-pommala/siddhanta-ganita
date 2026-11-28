# घनगणित — Solid geometry, excavation and construction

Mathematics-first dossier. See the [research index](RESEARCH_INDEX.md).

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Keep sampled excavation estimation distinct from the three-area exact construction and pointed volume. Brick-volume and course quotients are not physical packing guarantees.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [lilavati_math](../src/lilavati_math.py) · [lilavati_procedures](../src/lilavati_procedures.py) · [lilavati_series_and_circle](../src/lilavati_series_and_circle.py) · [lilavati_progression_and_solids](../src/lilavati_progression_and_solids.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Consolidated formula rows

Copied from the [cycle formula register](../docs/LILAVATI_CYCLE_FORMULAS.md), retaining its source-specific conditions. The Cycle 09 table has a different third-column meaning (formula/condition rather than callable).

**07 · Counting, accumulation, circle, sphere and inverse arc**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 214–216 | `V=mean(lengths) mean(widths) mean(depths)` | `sampled_excavation_volume`; native estimate, not exact theorem for arbitrary terrain |

**08 · Inverse accumulation, four-pāda counts, perpendicular geometry and solid measures**

| Locus | Native operations and domain | Callable |
|---|---|---|
| 214–216 | Mean of measurements separately, multiply three equalized dimensions | Existing `sampled_excavation_volume` (estimation) |
| 217–218 | `h[wl+uv+(w+u)(l+v)]/6` for corresponding linear dimensions of parallel rectangular sections | Existing `excavation_volume` |
| 217,219 | `V_uniform=Ah; V_pointed=Ah/3` for similar linearly tapering sections | `pointed_excavation` |
| 220–222 | `V=LWH; v=bl×bw×bh/24³; N=V/v; courses=24H/bh` (structure in hasta, bricks in angula) | `brick_course_measure`, volume quotient, not tiling guarantee |

### Linked constructions

![lilavati excavation](../assets/images/lilavati-excavation.svg)

![excavation sections](../assets/images/excavation-sections.svg)

![brick courses](../assets/images/brick-courses.svg)

![globe measures](../assets/images/globe-measures.svg)

### Sanskrit locus studies, examples and reasoning

<a id="living-07-lil-214"></a>
#### LIL-214 — खात, estimated excavation volume · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 214. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ:** विस्तार width; दैर्घ्य length; वेध depth; सममिति equalized measurement; घनहस्त cubic हस्त. Working rule: average measurements taken at several locations separately for width, length and depth; multiply the equalized measurements for volume. Early commentary p.97 explicitly prescribes equal-interval sampling. This is a native measurement estimate for an irregular excavation, not an exact theorem for arbitrary correlated cross-sections. `sampled_excavation_volume()` requires positive measurements and nonempty sample sets. The existing separate frustum method is not substituted for this rule.

<a id="living-07-lil-215"></a>
#### LIL-215 — First half of original excavation problem · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 215. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The problem gives three measured lengths 10,11,12 हस्त and widths 6,5,7; it continues in LIL-216 with depths 2,4,3. Use the contextual second locus only to solve the incomplete question; it does not increase the counted target inventory. Means 11,6,3 produce 198 cubic हस्त, agreeing with the subsequent prose. Native example plus 1,000 constructed mean-volume checks pass. Retain 215–216 cross-locus link for the next review.

<a id="living-08-lil-216"></a>
#### LIL-216 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/B-ondemand-08.md); continuous locus 216. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> यस्य खातस्य वेधोऽपि द्विचतुस्त्रिकरः सखे ।
> तत्र खाते कियन्तः स्युर्घनहस्ताः प्रचक्ष्व मे ॥

**पदार्थ:** खात — excavation; वेध — depth; द्वि-चतुर्-त्रि — two, four, three; कर/हस्त — native length unit; घनहस्त — cubic hasta. **अनुवाद:** The depths of this excavation are two, four and three hastas; tell me how many cubic hastas are in it.

**भावार्थ:** Continues LIL-215, which gives lengths 10,11,12 and widths 6,5,7 at three locations. The procedure from LIL-214 equalizes each dimension separately by averaging. Mean dimensions are 11,6,3; volume estimate 198. This is the specified native estimation rule, not exact for arbitrary geometry. The LIL-216 prose prints those values. Cycle 07 already checked the same example, so it is an overlapping confirmation rather than a new corpus locus.

<a id="living-08-lil-217"></a>
#### LIL-217 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/B-ondemand-08.md); continuous locus 217. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> मुखजतलजतद्युतिजक्षेत्रफलैक्यं हृतं षड्भिः ।
> क्षेत्रफलं सममेवं वेधहतं घनफलं स्पष्टम् ॥
> समखातफलत्र्यंशः सूचीखाते फलं भवति ॥

**पदार्थ:** मुखज — arising from mouth dimensions; तलज — from bottom dimensions; तद्युतिज — formed from the sums of the corresponding dimensions; क्षेत्रफलैक्य — sum of areas; षड्भिः — by six; वेध — depth; समखात — uniform excavation; सूचीखात — pointed excavation.

**अनुवाद:** Add the areas generated by the mouth, the bottom and the sums of their corresponding dimensions, and divide by six. This is the equalized area; multiply by depth for the volume. The volume of the pointed excavation is one-third of the corresponding uniform excavation.

**भावार्थ:** For mouth rectangle `(w,l)` and bottom `(u,v)` of parallel sections, the third area is `(w+u)(l+v)`, not the sum of the two areas. For a pointed excavation, the reference uniform excavation is defined from the mouth area and full depth. Commentary p.98 confirms the separate computations of three areas and division by six, then the pointed-case division by three. No general formula for arbitrary side profiles follows from endpoint dimensions alone.

**गणित:** `V=h[wl+uv+(w+u)(l+v)]/6`; for a pointed solid of mouth area `A`, `V_uniform=A h`, `V_pointed=A h/3`. **उपपत्ति (derived arithmetic):** dividing the third area by four gives the area of the rectangle with averaged corresponding dimensions. Expanding the sum yields `h(2wl+2uv+wv+ul)/6`. For rectangular linear taper the construction can be decomposed into the bottom prism, two direction-dependent wedge parts and corner pointed contributions. In the limiting case `u=v=0`, the same expression becomes `hwl/3`, verifying native-to-native consistency. The square-mouth proof and numerical examples are independent editorial reasoning, not a historical claim about a particular manuscript diagram. The existing `excavation_volume()` is reused; the new `pointed_excavation()` accepts a mouth area, making square and circle profiles available without duplicating their computations.

![Tapered excavation](../shared/dossiers/lilavati-cycles/cycle-08/assets/excavation-sections.svg)

<a id="living-08-lil-218"></a>
#### LIL-218 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/B-ondemand-08.md); continuous locus 218. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> मुखे दशद्वादशहस्ततुल्यं विस्तारदैर्घ्यं तु तले तदर्धम् ।
> यस्याः सखे सप्तकरश्च वेधः का खातसंख्या वद तत्र वाप्याम् ॥

**पदार्थ:** वापी — reservoir; मुख — top; तल — bottom; तदर्ध — half those dimensions; सप्तकर — seven hastas depth. **अनुवाद:** A reservoir is ten by twelve hastas at its mouth, half those dimensions at the bottom, and seven hastas deep. Tell its excavation volume.

**उदाहरण:** Mouth area 120, bottom area 30, sum-dimension area 15×18=270. Total 420; divide by six to obtain 70; multiply by seven to obtain **490 cubic hastas**. The companion diagram labels the three distinct area inputs, so the formula cannot be confused with an arithmetic mean of the two face areas. This repeats the earlier LIL study example without changing its value.

<a id="living-08-lil-219"></a>
#### LIL-219 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/B-ondemand-08.md); continuous locus 219. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> खातेऽथ तिग्मकरतुल्यचतुर्भुजे च किं स्यात्फलं नवमितः किल यत्र वेधः ।
> वृत्ते तथैव दशविस्तृतिपञ्चवेधे सूचीफलं वद तयोश्च पृथक्पृथङ्मे ॥

**पदार्थ:** तिग्मकर — Sun, here twelve by the numerical context and accompanying prose; चतुर्भुज — four-sided field; नवमित — nine; वृत्त — circular field; दशविस्तृति — diameter ten; पञ्चवेध — depth five; सूचीफल — pointed volume.

**अनुवाद:** Give the volume for the stated square-sided excavation, nine deep, and likewise for a circular one ten across and five deep; state their pointed volumes separately.

**उदाहरण and interpretation:** The numerical layout clarifies the square side as twelve. Uniform square volume `12×12×9=1296`; pointed 432. For the circular excavation, keep the two earlier circumference profiles independent. With सूक्ष्म `C/D=3927/1250`, area `3927/50`, uniform `3927/10`, pointed `1309/10`. With स्थूल `22/7`, area `550/7`, uniform `2750/7`, pointed `2750/21`. These match the source prose. The labels refer to textual approximation profiles, not exact physical measurements. The same `pointed_excavation()` accepts either area; no modern circular constant is imported.

<a id="living-08-lil-220"></a>
#### LIL-220 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/B-ondemand-08.md); continuous locus 220. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> उच्छ्रयेण गुणितं चितेः किल क्षेत्रसम्भवफलं घनं भवेत् ।
> इष्टकाघनहृते घने चितेरिष्टकापरिमितिश्च लभ्यते ॥
> इष्टकोच्छ्रयहृतोच्छ्रितेश्चितेः स्युः स्तराश्च दृषदां चितेरपि ॥

**पदार्थ:** चिति — built-up structure; उच्छ्रय/उच्छ्रिति — height; इष्टका — brick; घन — volume; परिमिति — count/measure; स्तर — course; दृषद् — stone. **अनुवाद:** Multiply the area of the structure by its height for the volume; dividing this by the volume of one brick gives the number of bricks. Divide structure height by brick height for the courses; likewise for a stone construction.

**गणित:** `V=LWH`, `v=bl×bw×bh`, `count=V/v`, `courses=H/bh` in consistent units. The commentary p.98 explicitly distinguishes individual brick volume and height and explains the rows called स्तर. For the source example brick dimensions are given in अङ्गुल and structure dimensions in हस्त: each dimension must be converted before volume multiplication. This is a volume quotient; it does not prove that a particular arrangement tiles the dimensions without cutting, gaps or mortar. Fractional count/course outputs are preserved as arithmetic quantities, not rounded to a construction procurement quantity. `brick_course_measure()` integrates the existing `brick_count()` calculation with explicit unit handling and course return.

<a id="living-08-lil-221"></a>
#### LIL-221 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/B-ondemand-08.md); continuous locus 221. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> अष्टादशाङ्गुलं दैर्घ्यं विस्तारो द्वादशाङ्गुलः ।
> उच्छ्रितिस्त्र्यङ्गुला यासामिष्टकास्ताश्चितौ किल ॥

**पदार्थ:** अष्टादश — eighteen; द्वादश — twelve; त्रि — three; अङ्गुल — the smaller unit. **अनुवाद:** The bricks in the structure measure eighteen aṅgulas in length, twelve in width and three in height.

**उदाहरण:** `1 हस्त=24 अङ्गुल` under the earlier native unit definitions. Thus a brick measures `3/4 × 1/2 × 1/8` हस्त and occupies `3/64` cubic हस्त. Do not divide the brick volume by 24 just once; the conversion ratio is cubed because the three dimensions are independently converted. The statement continues into the next locus.

<a id="living-08-lil-222"></a>
#### LIL-222 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/B-ondemand-08.md); continuous locus 222. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> यद्विस्तृतिः पञ्चकरा अष्टहस्तं दैर्घ्यं च यस्यां त्रिकरोच्छ्रितिश्च ।
> तस्यां चितौ किं फलमिष्टकानां संख्या च का ब्रूहि कति स्तराश्च ॥

**पदार्थ:** पञ्चकर — five hastas; अष्टहस्त — eight hastas; त्रिकरोच्छ्रिति — three hastas high; फल — measure; संख्या — count; स्तर — courses. **अनुवाद:** For this structure, five hastas wide, eight long and three high, tell the volume, how many bricks and how many courses.

**उदाहरण:** Ground area `5×8=40`, structure volume 120, brick volume `3/64`, count `120×64/3=2560`, courses `3/(1/8)=24`. All four quantities agree exactly with the transmitted numerical layout. The prose extends the method to stone structures. The diagram represents the unit conversion and volume quotient; it does not assert a physical brick placement plan.

![Brick and courses](../shared/dossiers/lilavati-cycles/cycle-08/assets/brick-courses.svg)

**Evidence boundary:** Seven loci reviewed (LIL-216 was previously reviewed at the example level). Independent root witnesses, full diplomatic manuscript transcriptions and independent grammatical proofing remain pending. Printed commentary p.98 has been inspected, not handwritten folios. [Code](../shared/dossiers/lilavati-cycles/cycle-08/src/lilavati_progression_and_solids.py) · [Tests](../shared/dossiers/lilavati-cycles/cycle-08/tests/test_cycle08.py).


## Cycle 12 — consolidated working research

Source and apparatus: [Cycle 12 dossier](lilavati/LILAVATI_CYCLE_12.md). Historical gates remain open.

<a id="living-12-lil-227"></a>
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

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root reading supplied; independent proofreading, manuscript and eligible commentary gates not certified.

<a id="living-12-lil-228"></a>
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

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root reading supplied; independent proofreading, manuscript and eligible commentary gates not certified.

<a id="living-12-lil-229"></a>
## LIL-229 — भित्त्यन्तर्बाह्यकोण

**मूलपाठ — working normalized reading** (printed p. 237; UOH 2015–2026; indexed 988–989):

> द्विवेदसत्रिभागैकनिघ्नात्तु परिधेः फलम् ।  
> भित्त्यन्तर्बाह्यकोणस्थराशेः स्वगुणभाजितम् ॥  

**Selected पदच्छेद / पदार्थ:** द्वि = 2, वेद = 4, सत्रिभागैक = 1+1/3; निघ्नात् परिधेः = from multiplied circumference; स्वगुणभाजितम् = divided by its own multiplier.

**Selected Sanskrit terms:** भित्ति, अन्तःकोण, बाह्यकोण, स्वगुण. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** For heaps against a wall, in an inner corner, or against an outer corner, multiply the measured circumference by the prescribed factors, use the full heap rule, then divide by the respective factor.

**भावार्थ and mathematical realization:** Factors m=2,4,4/3. For measured C use full C*m; quantity V(C*m)/m. This is the textual fixed sector arrangement, not arbitrary corner angles.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root reading supplied; independent proofreading, manuscript and eligible commentary gates not certified.

<a id="living-12-lil-230"></a>
## LIL-230 — भित्तिलग्नस्य राशेः

**मूलपाठ — working normalized reading** (printed p. 238; UOH 2029–2030; indexed 993–994):

> परिधिर्भित्तिलग्नस्य राशेस्त्रिंशत्करः किल ।  
> अन्तःकोणस्थितस्यापि तिथितुल्यकरः सखे ॥  

**Selected पदच्छेद / पदार्थ:** भित्तिलग्न — touching wall; त्रिंशत् = 30; तिथि = 15; अन्तःकोण — inner corner.

**Selected Sanskrit terms:** भित्ति, त्रिंशत्, अन्तःकोण. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** The wall heap circumference is 30 hasta, and the inner-corner circumference is 15.

**भावार्थ and mathematical realization:** Both correspond to the source model full circumference 60. Coarse: 300 and 150; fine: 3000/11 and 1500/11; awned: 1000/3 and 500/3.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root reading supplied; independent proofreading, manuscript and eligible commentary gates not certified.

<a id="living-12-lil-231"></a>
## LIL-231 — बहिर्कोणस्थितस्य

**मूलपाठ — working normalized reading** (printed p. 238–239; UOH 2031–2046,2050 onward; indexed 996–998):

> बहिष्कोणस्थितस्यापि पञ्चघ्ननवसंमितः ।  
> तेषामाचक्ष्व मे क्षिप्रं घनहस्तान् पृथक् पृथक् ॥  

**Selected पदच्छेद / पदार्थ:** बहिष्कोण — outer corner; पञ्चघ्ननव = 5×9=45; घनहस्तान् — cubic hasta.

**Selected Sanskrit terms:** बाह्यकोण, पञ्चघ्ननव, घनहस्त. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Outer-corner circumference 45 hasta; calculate the separate cubic quantities of all three grain types.

**भावार्थ and mathematical realization:** Full circumference 45×4/3=60. Coarse 450; fine 4500/11=409 1/11; awned 500. The indexed fine inner-corner prose has a suspicious denominator; exact rule yields 136 4/11, not 136 4/1. Retain as provisional transcription inconsistency.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root reading supplied; independent proofreading, manuscript and eligible commentary gates not certified.

**Eligible supplementary commentary:** परमेश्वर’s pratīkas 138–139 (pp. 99–100) independently confirm the three height ratios, regional volume equivalence and sector multipliers. [Detailed Sanskrit evidence and apparatus](lilavati/LILAVATI_CYCLE_12.md#cycle12-paramesvara). No direct manuscript or exhaustive collation claimed.

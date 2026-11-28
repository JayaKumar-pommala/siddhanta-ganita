# छायागणितम् — Shadow mathematics

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [SS 3.8](SANSKRIT_VERSES.md#ss-3-8), [SS 3.20](SANSKRIT_VERSES.md#ss-3-20), [SS 3.21](SANSKRIT_VERSES.md#ss-3-21), [SS 3.22](SANSKRIT_VERSES.md#ss-3-22). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## Three sides of the shadow construction

SS 3.8 explicitly states the square-root operation for the शङ्कु, छाया and कर्ण. On a plane with the upright gnomon perpendicular to the ground, the shadow forms the second side and the ray segment forms the hypotenuse. Define g>0, s≥0, H≥g in one common length unit. H=√(g²+s²); s=√(H²−g²); g=√(H²−s²). For a signed shadow the sign belongs to direction, not to the length square.

![Gnomon shadow and hypotenuse](../assets/images/shadow-latitude.svg)

| शङ्कु | छाया | कर्ण | Verification |
|---:|---:|---:|---|
| 12 | 9 | 15 | 144+81=225 |
| 5 | 12 | 13 | 25+144=169 |
| 12 | 0 | 12 | shadow vanishes in the ideal construction |

## Noon procedure

SS 3.20–22 provide the calculation of नतांश and the proportional lengths. The former includes direction and a preceding correction context. In the bounded software implementation, latitude and declination use the explicit signed convention z=φ−δ; z is the supplied departure of the Sun from the zenith at noon. Compute j=J(z), k=K(z); the two numerators are g j and g R. Divide each by k to obtain signed shadow s and hypotenuse H. With φ=1800, δ=0 and g=12, the ordinates are 1719 and 2978: s=10314/1489≈6.926797, H=20628/1489≈13.853593. These are tabular proportional outputs, not a separate square-root closure guarantee. The exact geometry identity and rounded table arithmetic must remain distinct.

When the prescribed noon object is on or below the horizon, no finite illuminated noon shadow is returned. The iterative solar correction mentioned in 3.20 is not implemented by this shadow kernel. The second clause of 3.22 belongs to a following calculation and is not treated as an independent implemented formula.

## Observation requirements

An actual measurement needs a level surface, a vertical gnomon, consistent units, true noon for the procedure and a direction observation. Off-noon or tilted-shadow inversion is not inferred from this limited chapter selection. The [latitude chapter](LATITUDE_CALCULATIONS.md) applies the special equinoctial construction. 

**API:** [`src/astronomy_math.py`](../src/astronomy_math.py) `shadow_triangle`, `noon_shadow`. Tests check a perfect square, sign behaviour, and invalid geometric inputs.

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Use the prescribed proportional geometry and distinguish shadow difference, hypotenuse difference and lamp-to-tip separation. The variable gnomon version is derived; 576 belongs to the standard 12-aṅgula example.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [lilavati_procedures](../src/lilavati_procedures.py) · [lilavati_two_shadow](../src/lilavati_two_shadow.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Consolidated formula rows

Copied from the [cycle formula register](../docs/LILAVATI_CYCLE_FORMULAS.md), retaining its source-specific conditions. The Cycle 09 table has a different third-column meaning (formula/condition rather than callable).

**01–02 · छायाव्यवहार and fractional arithmetic**

| Locus / rule | Native arithmetic realization | Callable / scope |
|---|---|---|
| 232–233 छायान्तर | `S=e√(1+4h²/(d²−e²)); s1=(S−d)/2; s2=(S+d)/2; K=Sd/e; k1=(K−e)/2; k2=(K+e)/2` | `shadow_pair`; d>e>0; nonnegative shadows, exact rational branch; h=12 in root, variable h derived |
| 234–238 छाया | `s=gb/(H−g); H=g+gb/s` | `lamp_shadow`, `lamp_height`; common units, lamp higher than gnomon |
| 239–240 दीपौच्च | `d=abs(s2−s1); T_i=t s_i/d; H=g T_i/s_i; b_i=T_i−s_i` | `two_shadow_height`; same ray and positive unequal shadows, t is tip separation |

### Linked constructions

![two shadow](../assets/images/two-shadow.svg)

![lilavati lamp](../assets/images/lilavati-lamp.svg)

### Sanskrit locus studies, examples and reasoning

<a id="living-01-lil-232"></a>
#### LIL-232 — दोः छाययोः पुनरानयनम् · Cycle 01

**Evidence:** [Cycle 01 — original report](../shared/dossiers/lilavati-cycles/cycle-01-manual/B-manual-20261127.md); continuous locus 232. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Key reading: रसाद्रीषवः (576), वर्गविश्लेष (difference of squares), कर्णान्तर (hypotenuse difference), भान्तर (shadow difference), दले (halves). रस=6, अद्रि=7, इषु=5, positional order 576. Working procedural translation: divide 576 by the difference of squares of the shadow and hypotenuse differences; add one, take the root, multiply by the hypotenuse difference; subtract and add the shadow difference, respectively, and halve to obtain the two shadows. The standard gnomon is 12 अङ्गुल; 576 = 4×12². The generalization to another gnomon is derived, not a root-text prescription. Edition report: GRETIL records a Śarma ending stambha-bhe versus stas prabhe; preserve as reported until scanned editions are compared.

Let d be the positive shadow difference, e the positive hypotenuse difference, h the common gnomon, S the sum of shadows, K the sum of hypotenuses. The right-triangle relationships give K e=S d. Adding the two individual squared-hypotenuse equations yields (K²+e²-S²-d²)/2=2h². Substitute K=Sd/e, giving S=e√(1+4h²/(d²-e²)). Thus shadows are (S−d)/2 and (S+d)/2. Both must be nonnegative; require d>e>0. Zero differences are degenerate and not covered. For the exact rational branch a rational square root must exist. No modern comparison formula substituted.

<a id="living-01-lil-233"></a>
#### LIL-233 — original example · Cycle 01

**Evidence:** [Cycle 01 — original report](../shared/dossiers/lilavati-cycles/cycle-01-manual/B-manual-20261127.md); continuous locus 233. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The numeral expressions नन्दचन्द्र (19) and विश्व (13) give d=19 and e=13. Difference of squares =192. 576/192=3, add one =4, root=2, multiply by 13 =26; halves of 26−19 and 26+19 are 7/2 and 45/2. Their hypotenuses are 25/2 and 51/2; differences and common gnomon square check exactly. The numerical prose confirms all four quantities. The concluding praise of the solver invokes व्यक्त and अव्यक्त computation; the translation is not a claim of a named modern algebraic method. The two edition-based endings of the praise differ; preserve rather than harmonize. The later commentary also gives a distinct sum-based example; do not treat it as a root-text rule.

<a id="living-01-lil-234"></a>
#### LIL-234 · Cycle 01

**Evidence:** [Cycle 01 — original report](../shared/dossiers/lilavati-cycles/cycle-01-manual/B-manual-20261127.md); continuous locus 234. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Key terms: शङ्कु (gnomon), प्रदीपतल (lamp base), अन्तर (distance), विनरदीपशिखौच्च्य (lamp flame height less gnomon height), छाया (shadow). Multiply gnomon height g by base separation b and divide by excess height H−g: s=gb/(H−g). This follows from proportional sides of two right triangles sharing the same ray. Requires level base, vertical gnomon, lamp higher than gnomon, and shadow pointing away from lamp. All lengths must be in the same unit. Preserve the prior implementation lamp_shadow without modification.

<a id="living-01-lil-235"></a>
#### LIL-235 · Cycle 01

**Evidence:** [Cycle 01 — original report](../shared/dossiers/lilavati-cycles/cycle-01-manual/B-manual-20261127.md); continuous locus 235. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Original data: base separation 3 हस्त, flame 3½ हस्त, gnomon 12 अङ्गुल = ½ हस्त. Result s=(½×3)/(3½−½)=½ हस्त=12 अङ्गुल. The edition's numerical layout confirms the answer. The diagram should use the same scale horizontally and vertically; do not conflate lamp-to-gnomon distance with lamp-to-shadow-tip distance.

<a id="living-01-lil-236"></a>
#### LIL-236 · Cycle 01

**Evidence:** [Cycle 01 — original report](../shared/dossiers/lilavati-cycles/cycle-01-manual/B-manual-20261127.md); continuous locus 236. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Reverse procedure: multiply gnomon by separation, divide by its shadow, then add gnomon height. H=g+gb/s. GRETIL reports छायाहृते / छायोद्धृते and an ending variation; do not harmonize. Conditions s>0 and g,b>0. Linked LIL-237 gives s=16 अङ्गुल=2/3 हस्त, b=3 हस्त, g=½ हस्त: H=11/4 हस्त. LIL-238 returns separation 3 by reversing the rule. Existing lamp_height verified.

<a id="living-02-lil-239"></a>
#### LIL-239 — two shadow tips · Cycle 02

**Evidence:** [Cycle 02 — original report](../shared/dossiers/lilavati-cycles/cycle-02/B-ondemand-02.md); continuous locus 239. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

छायाग्र = shadow tip; अन्तर = separation; भा = shadow; प्रमाणान्तर = difference in measured lengths; भूः = ground distance in this procedure; शङ्कु = gnomon; दीपशिखौच्च्य = flame height. The text requires multiplying each shadow by tip separation and dividing by the difference of shadows, then multiplying the resulting ground distance by gnomon height and dividing by that shadow. Let positive unequal shadows s1,s2 lie on the same ray from a fixed lamp on level ground, with gnomon height g; tip separation t>0. Then T_i=t*s_i/|s2-s1| and H=g*T_i/s_i. The native proportions express equal height-to-shadow ratios. T_i measures lamp base to **tip**, not gnomon base; gnomon base distance is T_i-s_i. Require H>g and a consistent common unit. परमेश्वर p.103 explicitly distinguishes tip-to-lamp-ground distance and gives two त्रैराशिक steps. The apparatus n.558 reports A's additional explanation involving decrease/increase of shadow. Preserve the additional passage as commentary apparatus, not root text. See [diagram](../shared/dossiers/lilavati-cycles/cycle-02/two-shadow.svg).

<a id="living-02-lil-240"></a>
#### LIL-240 — original numerical example · Cycle 02

**Evidence:** [Cycle 02 — original report](../shared/dossiers/lilavati-cycles/cycle-02/B-ondemand-02.md); continuous locus 240. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Gnomon 12 अङ्गुल, shadows 8 and 12 अङ्गुल, moving the gnomon by 2 हस्त=48 अङ्गुल along the shadow direction. Tip separation is 48+4=52. Distances to tips 104 and 156; distances to gnomon bases 96 and 144; lamp height 156 अङ्गुल=6½ हस्त. Both root numerical layouts support the result. The independent reconstruction uses the already implemented single-shadow rule to check both configurations. In `check_cycle.py`, 1,600 positive input configurations additionally reproduce the two-shadow relation exactly. Equal shadows cannot determine the height by this rule. Code in the patch is an isolated documented function, not yet merged.

### Remaining accessible-dossier gaps

LIL-237–238 are explicitly discussed in the [LIL-236 Cycle 01 note](#living-01-lil-236), including the 11/4 lamp height and recovery of separation 3. Independent standalone verse reviews are pending. Existing selected earlier passages, figure evidence, and any inaccessible scheduled findings are not erased; consult the historical ledger and crosswalk. Do not mark these complete.


## Cycle 12 — consolidated working research

Source and apparatus: [Cycle 12 dossier](lilavati/LILAVATI_CYCLE_12.md). Historical gates remain open.

<a id="living-12-lil-237"></a>
## LIL-237 — प्रदीपशङ्क्वन्तरभूः

**मूलपाठ — working normalized reading** (printed p. 245; UOH 2165–2169; indexed 1018–1020):

> प्रदीपशङ्क्वन्तरभूस्त्रिहस्ता छायाङ्गुलैः षोडशभिः समा चेत् ।  
> दीपोच्छ्रितिः स्यात् कियती वदाशु प्रदीपशङ्क्वन्तरमुच्यतां मे ॥  

**Selected पदच्छेद / पदार्थ:** प्रदीप-शङ्कु-अन्तर-भूः — ground separation; त्रिहस्ता — three hasta; छाया — shadow; षोडशभिः — sixteen; दीपोच्छ्रितिः — lamp height.

**Selected Sanskrit terms:** प्रदीप, शङ्कु, छाया, दीपोच्छ्रिति. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Given ground separation three hasta and shadow sixteen angula, determine lamp height; then recover the ground separation. The supplied gnomon is twelve angula.

**भावार्थ and mathematical realization:** Using g=12, d=72, s=16 in angula, H=g+gd/s=66 angula=11/4 hasta. Existing lamp_height implements 236; 238 reverses it.

**Implementation:** `lamp_height / lamp_ground_distance` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root reading supplied; independent proofreading, manuscript and eligible commentary gates not certified.

<a id="living-12-lil-238"></a>
## LIL-238 — विशङ्कुदीपोच्छ्रयसंगुणा भा

**मूलपाठ — working normalized reading** (printed p. 245–246; UOH 2171,2184–2186; indexed 1021–1022):

> विशङ्कुदीपोच्छ्रयसंगुणा भा शङ्कूद्धृता दीपनरान्तरं स्यात् ॥  

**Selected पदच्छेद / पदार्थ:** वि-शङ्कु-दीप-उच्छ्रय — lamp height minus gnomon height; संगुणा भा — multiply shadow; शङ्कु-उद्धृता — divide by gnomon; दीप-नर-अन्तर — ground interval.

**Selected Sanskrit terms:** विशङ्कु, दीपोच्छ्रय, भा, दीपनरान्तर. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Multiply the shadow by the lamp height diminished by gnomon height, and divide by the gnomon height to recover separation.

**भावार्थ and mathematical realization:** d=s(H−g)/g=16(66−12)/12=72 angula=3 hasta. Straight-ray model, same units, lamp higher than gnomon.

**Implementation:** `lamp_ground_distance` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root reading supplied; independent proofreading, manuscript and eligible commentary gates not certified.

**Eligible supplementary commentary:** परमेश्वर’s pratīkas 142–144 (p. 102) explain the straight-line proportional procedure and inverse rule; the 237 example is not separately quoted in this selected passage. [Detailed Sanskrit evidence and apparatus](lilavati/LILAVATI_CYCLE_12.md#cycle12-paramesvara). No direct manuscript or exhaustive collation claimed.

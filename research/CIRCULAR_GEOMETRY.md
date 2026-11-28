# वृत्तगणितम् — Circular geometry

[Research index](RESEARCH_INDEX.md) · [Complete Sanskrit anthology](SANSKRIT_VERSES.md) · [Formula register](../docs/FORMULAS.md)

**Evidence policy.** Original Sanskrit is primary. Pre-1500 Sanskrit commentary is supplementary when actually checked; uncertain and 1500–1600 dating is held, post-1600 is reference only. All derivations below distinguish the textual prescription from derived arithmetic and engineering. Figures are newly authored explanations, not manuscript illustrations. Modern comparisons are outside the native procedure.

**Primary loci:** [AB 2.9](SANSKRIT_VERSES.md#ab-2-9), [AB 2.10](SANSKRIT_VERSES.md#ab-2-10), [AB 2.11](SANSKRIT_VERSES.md#ab-2-11), [AB 2.17](SANSKRIT_VERSES.md#ab-2-17). See each linked मूलश्लोक for the full quotation, translation, lexical notes, working अन्वय or procedural sense and source status.

## Full chord, half-chord and two sagittas

The full chord AB connects two points on a circle. Its midpoint M is on the perpendicular from center O. Let J=MB, K=OM, R=OB. A diameter through M cuts the circle into two segments whose sagittas V1=R−K and V2=R+K satisfy V1+V2=2R. The first half of AB 2.17 supplies the relation J²+K²=R²; the second gives J²=V1V2. The geometry of the two arcs is essential: taking just one sagitta squared is not the stated product.

![Two complementary sagittas and half-chord](../assets/images/sagitta-proof.svg)

**उपपत्ति (derived proof):** substitute K=R−V1 into J²=R²−K². Expand to 2RV1−V1²=V1(2R−V1). For exact lengths R=5, V1=2, V2=8, K=3 and J=4, both expressions produce 16. In the native scale R=3438, V1=1719 produces √8864883≈2977.395338, while the ordinary table gives J(3600)=2978. The exact geometric expression is not used to rewrite the tabular witness.

## Circumference and diameter

AB 2.10 explicitly calls the circumference approximate (आसन्न). With diameter 20000 the prescribed arithmetic is (100+4)×8+62000=62832. If the circumference is assigned 21600 units, proportionality gives diameter 21600×20000/62832 and radius 21600×10000/62832≈3437.738732 (rounded to 3438). The derivation is supported by the recorded early सूर्यदेव commentary; the root numerical rule is distinct from the scaled-radius derivation.

![Traditional radius and circumference](../assets/images/trijya-3438.png)

## Subdivision from a regular figure

AB 2.9 gives the full chord of one sixth of the circumference as the radius. Bisecting the chord gives the half-chord at half that arc: 1800 कला → R/2=1719. For a square inscribed in the circle, equal perpendicular components give J²=K²=R²/2 at 2700 कला. AB 2.11 gives the triangle/quadrilateral construction prescription; early commentary supplies supporting geometric examples. A **derived** iterative construction starts with J(1800)=R/2, computes K=√(R²−J²), then halves the argument with J_new=√[R(R−K)/2]. Three halvings give 225 कला. Exact component rotations can generate further points; their algebraic representation in code is derived, not a distinct Sanskrit verse.

## Branches and numerical closure

For an input half-chord J, minor sagitta is R−√(R²−J²), major sagitta R+√(R²−J²). A given length J does not select one branch. Use the stable expression J²/(R+√(R²−J²)) for the minor branch near zero; this rationalization is an engineering expression of the same geometry. The rounded table obeys its prescribed discrete values, not every continuous identity: 1719²+2978²−3438²=3601. Never force exact closure in the textual profile.

**API:** [`src/geometry.py`](../src/geometry.py) provides the square-root reconstruction, half-angle and component rotation. [`tests/test_native.py`](../tests/test_native.py) checks the geometry. See the [proof register](MATHEMATICAL_PROOFS.md) for the derivation of half-angle and rotation.

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Maintain सूक्ष्म and स्थूल circumference profiles; distinguish full chord from half-chord. The direct approximate chord and inverse are reversible only within the unrounded approximation. Keep seventh chord 226 and alternative calculations separately.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [geometry](../src/geometry.py) · [lilavati_math](../src/lilavati_math.py) · [lilavati_procedures](../src/lilavati_procedures.py) · [lilavati_series_and_circle](../src/lilavati_series_and_circle.py) · [lilavati_mixtures_and_constructions](../src/lilavati_mixtures_and_constructions.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Consolidated formula rows

Copied from the [cycle formula register](../docs/LILAVATI_CYCLE_FORMULAS.md), retaining its source-specific conditions. The Cycle 09 table has a different third-column meaning (formula/condition rather than callable).

**06 · Mixtures, gems, gold, and special quadrilateral / सूची construction**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| Commentary p.56 (pp.93–94) | `R²=ABC/[(T−2a)(T−2b)(T−2c)(T−2d)]` | `commentary_circumradius_squared`; eligible commentary-only profile, not arbitrary quadrilateral |

**07 · Counting, accumulation, circle, sphere and inverse arc**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 199–203 | `C/D=3927/1250` or `22/7`; `area=CD/4; surface=CD; volume=CD²/6` | Existing `circle_measures`; separate textual profiles |
| 203 | `area=D²×3927/5000` or `D²×11/14`; rough volume `D³/2+(D³/2)/21=11D³/21` | `alternate_area_and_volume`; rough volume independent of area profile |
| 204 | `s=D/2−√[(D²−J²)/4]` | `minor_sagitta`; full chord J, exact Karani representation |
| 206–209 | `side=D×N/120000`; N=(103923,84853,70534,60000,52055,45922,41031) | `polygon_side`; 3–9 sides only |
| 210 | `P=a(C−a); J=4DP/(5C²/4−P)` | Existing `approximate_chord`; full chord; स्थूल |
| 212 | `P=(5C²/4)J/(4D+J); a=C/2−√(C²/4−P)` | `approximate_minor_arc`; inverse of same approximate model; exact symbolic root, no hidden rounding |

### Linked constructions

![circle arc](../assets/images/circle-arc.svg)

![polygon coefficients](../assets/images/polygon-coefficients.svg)

![globe measures](../assets/images/globe-measures.svg)

![lilavati chord](../assets/images/lilavati-chord.svg)

### Sanskrit locus studies, examples and reasoning

<a id="living-06-lil-199"></a>
#### LIL-199 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 199. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The two textual circumference multipliers are 3927/1250 (सूक्ष्म) and 22/7 (स्थूल, व्यवहारयोग्य). Preserve both profiles. Divide by chosen multiplier for inverse diameter. The more precise adjective differs in the electronic edition's reported Sharma reading (सुसूक्ष्म); no change in constants. No modern circle constant is required for the calculations. Already implemented in `src/lilavati_math.py`; no duplicate routine added. Commentary p.94 confirms reversing multiplication and division for inverse diameter.

<a id="living-06-lil-200"></a>
#### LIL-200 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 200. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Diameter 7 yields circumference 27489/1250 =21 1239/1250 under the first profile or 22 under the second. Circumference 22 yields inverse diameter 27500/3927=7 11/3927 or exactly 7 respectively. These two profiles remain separate; do not mix a forward result of one with the inverse of another. Computation exact.

<a id="living-07-lil-201"></a>
#### LIL-201 — Three measures from circumference and diameter · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 201. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ:** वृत्तक्षेत्र plane circle; परिधि circumference; व्यास diameter; पाद quarter; फल measured area; गोलपृष्ठ sphere surface; घन volume. Working rule: multiply circumference by one quarter of diameter; multiply that area by four for the outer surface of a sphere of the same diameter; multiply the latter by diameter and divide by six for volume. If C is the circumference from either source profile in 199 and D its diameter, plane area A=CD/4, sphere area B=4A, volume V=BD/6. These are native dependencies, not calculations from an imported constant. Commentary pp.94–95 distinguishes the surface measure from the volume measure. Existing `circle_measures()` retained. [Diagram](../shared/dossiers/lilavati-cycles/cycle-07/assets/circle-arc.svg).

<a id="living-07-lil-202"></a>
#### LIL-202 — Original diameter seven example · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 202. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Using the सूक्ष्म ratio 3927/1250 from 199, C=27489/1250=21+1239/1250, A=192423/5000=38+2423/5000, B=192423/1250=153+1173/1250, V=448987/2500=179+1487/2500. All four transmitted values agree with exact arithmetic. Electronic apparatus notes an alternative numeric field in the Āpaṭe reading of circumference; retain apparatus separately without emending the printed page on the basis of arithmetic alone. The rough ratio 22/7 gives distinct results: C=22, A=77/2, B=154, V=539/3.

<a id="living-07-lil-203"></a>
#### LIL-203 — Direct area and rough sphere volume · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 203. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Working rule: multiply squared diameter by 3927 and divide by 5000 for the more precise plane area; alternatively multiply by 11 and divide by 14 for the rough practical area. For the sphere, halve the cubed diameter and increase that half by its twenty-first part. Paramēśvara p.95 confirms that this is half of the cubed diameter, not the cube of the radius. Thus Vrough=D³/2+(D³/2)/21=11D³/21. Both alternative area rules coincide with the respective LIL-199–201 profiles; the alternative sphere rule is the rough one even when the precise area is requested. `alternate_area_and_volume()` explicitly distinguishes this mixed profile; the precise volume remains available through `circle_measures`. For D=7, Vrough=539/3; it differs from Vprecise=448987/2500 by 539/7500. No modern π is substituted.

<a id="living-07-lil-204"></a>
#### LIL-204 — Recovering शर, जीवा and व्यास · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 204. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ:** शर or बाण sagitta; जीवा here full chord; व्यास diameter; दलित halved; मूल root. For D, full chord J and smaller sagitta H, the three procedures are H=(D−√((D+J)(D−J)))/2; J=2√(H(D−H)); D=J²/(4H)+H. The first selects the minor segment; the larger sagitta D−H is a derived companion. The third requires H>0. Reasoning: the half-chord, centre-to-chord perpendicular and radius form a right triangle; its relation (J/2)²=H(D−H) gives the three equivalent calculations. Paramēśvara pp.95–96 explicitly distinguishes full जीवा from अर्धज्या. New `minor_sagitta()` retains a rational part and an exact करणी; existing forward and diameter procedures preserved.

<a id="living-07-lil-205"></a>
#### LIL-205 — Original chord example · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 205. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

D=10, J=6. Sum=16, difference=4, product=64, root=8, sagitta=(10−8)/2=1. From H=1, J=2√9=6; from J=6 and H=1, D=9+1=10. All three original results reproduced. Tests examine 1,325 integer diameter/chord configurations, with exact forward/inverse checks whenever the resulting sagitta is rational and nonzero. Do not apply an inverse divide-by-sagitta step to a degenerate zero segment.

<a id="living-07-lil-206"></a>
#### LIL-206 — Regular polygon numerical coefficients I · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 206. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ:** समत्र्यस्र etc. regular polygon; भुजा side. The first four encoded numerators (in the received electronic reading) are 103923, 84853, 70534 and 60000, for 3–6 sides. The divisor is supplied in 208. Numerical words encode lengths in a diameter reference scale, not angles. The source apparatus reports wording variants in the first numeral expression; keep them separate. No new decoding from uninspected script is asserted.

<a id="living-07-lil-207"></a>
#### LIL-207 — Regular polygon numerical coefficients II · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 207. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The next three recorded numerators are 52055, 45922, 41031 for 7–9 sides. The electronic apparatus reports alternative number-word expressions in Śarma's edition for the first and last of these. Preserve the recorded numerical profile; do not infer a divergent value merely from a changed word without checking its numerical meaning.

<a id="living-07-lil-208"></a>
#### LIL-208 — Common divisor and domain · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 208. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Multiply the diameter by the prescribed numerator, divide by 120000. This gives a side of the corresponding inscribed regular polygon from triangle through nonagon. P.96 of the early commentary identifies the side as a full chord. The native table has a seven-entry domain; no extra coefficients generated using modern trigonometry. `polygon_side()` returns an exact fraction. [Polygon diagram](../shared/dossiers/lilavati-cycles/cycle-07/assets/polygon-coefficients.svg).

<a id="living-07-lil-209"></a>
#### LIL-209 — Original diameter 2000 example · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 209. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

| Sides | Numerator | Source result as exact mixed fraction |
|---:|---:|---:|
|3|103923|1732 + 1/20|
|4|84853|1414 + 13/60|
|5|70534|1175 + 17/30|
|6|60000|1000|
|7|52055|867 + 7/12|
|8|45922|765 + 11/30|
|9|41031|683 + 17/20|

All seven numerical layouts reproduced exactly as numerator/60. The associated prose directs additional chord generation to another discussion; that is not a warrant to extend this table without a distinct source. Scaling and monotonic-order checks are included for 100 diameters.

<a id="living-07-lil-210"></a>
#### LIL-210 — स्थूलजीवा from a known arc · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 210. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ:** चाप arc; परिधि circumference; प्रथमाख्य first intermediate; जीवा full chord. P=a(C−a), Q=5C²/4−P, J=4DP/Q. The explicit rough profile is separate from the Siddhānta table. For a between 0 and C, P is nonnegative, Q positive. Replacing a by C−a yields the same chord. At half circumference J=D. Paramēśvara p.96 explicitly says the full chord is intended. The already implemented `approximate_chord()` is reused. No modern trigonometric approximation is used as production logic.

<a id="living-07-lil-211"></a>
#### LIL-211 — Nine chord values and intermediate precision · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 211. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Original D=240. The text simplifies circumference to 754 and its eighteenth part to 42; it also gives the normalized circumference 18 and arc indices 1..9. The transmitted chord row is 42,82,120,154,184,208,226,236,240. The following independently evaluated values deliberately retain each route's unrounded fractions until display.

| Arc index | Transmitted J | C=18, a=index | C=754, a=42×index |
|---:|---:|---:|---:|
|1|42|42.0618557|42.1714573|
|2|82|82.3592493|82.5667632|
|3|120|120.0000000|120.2863581|
|4|154|154.0401146|154.3785415|
|5|184|183.5294118|183.8857823|
|6|208|207.5675676|207.9015854|
|7|226|225.3658537|225.6330758|
|8|236|236.3076923|236.4622753|
|9|240|240.0000000|239.9978892|

The seventh normalised nearest integer is 225, whereas the rounded-length route gives 226. Conversely, the second rounded-length nearest integer is 83 instead of 82. No single nearest-integer policy across these two routes establishes the historical arithmetic layout. This is a precision-sensitive discrepancy, not proven corruption. Preserve source row unchanged; do not silently force all results to match.

<a id="living-07-lil-212"></a>
#### LIL-212 — धनुरानयन, the independent inverse · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 212. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ:** मौर्विका bowstring/full chord; धनुः arc; वृत्तिदल half circumference; पद root. The native inverse computes P=(5C²/4)J/(4D+J), then a=C/2−√(C²/4−P). P.97 of Paramēśvara explicitly treats this as an approximate arc from an approximate chord. This is the smaller-arc branch; the larger is C−a, derived from the same symmetry. Algebraic reasoning (editorial): J(5C²/4−P)=4DP, hence recover P, then a(C−a)=P implies (C/2−a)²=C²/4−P. This inverts the preceding approximation exactly for unrounded data, not an exact physical-circle measurement. `approximate_minor_arc()` returns the rational part and करणी separately. It never rounds a source input or replaces the prescribed root by a modern inverse trigonometric function. [Diagram](../shared/dossiers/lilavati-cycles/cycle-07/assets/circle-arc.svg).

<a id="living-07-lil-213"></a>
#### LIL-213 — Original inverse examples · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md); continuous locus 213. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Given the nine rounded chords of LIL-211 and normalized C=18, the source gives recovered indices 1..9. Retain exact root expressions; approximate displays for orientation only:

| Chord | Recovered minor arc (decimal display) | Nearest index |
|---:|---:|---:|
|42|0.998503|1|
|82|1.990820|2|
|120|3.000000|3|
|154|3.998743|4|
|184|5.017521|5|
|208|6.020619|6|
|226|7.044336|7|
|236|7.959033|8|
|240|9.000000|9|

For first entry P=2835/167, approximately 16.976; the source arithmetic rounds intermediate P to 17 to obtain an exact square 64 and arc 1. Thus the original integer results are reproduced at their stated resolution, not falsely asserted as exact rational inverses of rounded chord data. Tests verify all nine rounding intervals by squared inequalities, and test exact inverse of the unrounded rule across integer arc inputs. Associated prose concludes क्षेत्रव्यवहार.

### Supplementary commentary-only four-vertex circle rule

[Cycle 06 report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md)

See [Source report](../shared/dossiers/lilavati-cycles/cycle-06/S-ondemand-06.md#supplementary-circle-construction) for the early commentary's supplementary four-vertex circle rule, printed pp.93–94, p.56 in its supplementary verse numbering. For the prescribed special quadrilateral (25,39,60,52), radius squared 4225/4; half-diameter 65/2. The code deliberately exposes this in a separate commentary-named function. This is not a statement that arbitrary four-sided figures admit a circle through all vertices.

The 15 target loci are at working-review depth. LIL-187 alternative irrational roots are preserved as radicands/approximations rather than claimed as exact rational lengths. All new direct manuscript and independent Sanskrit proofreading gates remain open. Cross-text verification requires a separate batch; the root prose itself attributes a diagonal rule to Brahmagupta and earlier mathematicians but no new exact BSS passage is asserted here.

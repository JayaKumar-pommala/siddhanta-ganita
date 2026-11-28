# उदाहरणानि — Worked native numerical examples

[Research index](RESEARCH_INDEX.md) · [Sanskrit anthology](SANSKRIT_VERSES.md) · [Proofs](MATHEMATICAL_PROOFS.md) · [Algorithm register](NATIVE_ALGORITHMS.md)

These cases are selected, reproducible native arithmetic examples. They are not claims of observational accuracy, historical dates or a completed manuscript collation. The input values not given as textual constants are explicitly illustrative. All expected arithmetic is checked by [`tools/check_documentation_examples.py`](../tools/check_documentation_examples.py); the results are stored in [research_example_checks.json](../data/research_example_checks.json). Exact fractions are retained where possible. Finite square-root evaluations are checked to a declared tolerance.

## 1. Time and angle, SS 1.11–12, 1.28, AB 1.6

For three नाडी: 3×60=180 विनाडी, then 180×6=1080 प्राण. The specified uniform stellar rotation gives 1080 कला, or 18 भाग by the native subdivision. One turn: 12×30×60=21600 कला. For the stated time-angle procedure 720 प्राण/60=12 कालांश. These are distinct from the separate sunrise-based day count.

## 2. Sanskrit numeral and tabular values, AB 1.2, 1.12; SS 2.15–27

मखि=25+2×100=225; भखि=24+2×100=224; the first two cumulative values are 225 and 449. धकि=19+100=119. All 24 differences sum to 3438. The ordinary ordinate at A=3600 is 2978; at A=1800 it is 1719. Thus the complementary ordinate at 1800 is 2978 and the versed ordinate is 460. At A=2250 the versed ordinate is 3438−2728=710. The separate lexical question at SS 2.24 does not change this arithmetic.

## 3. Forward and inverse, SS 2.31–33

For A=1440, divide by 225 to get n=6 and r=90. Use 1315 and 1520; Δ=205. The addition 90×205/225=82 gives 1397. To recover the arc subtract 1315, multiply 82 by 225 and divide by 205; add 90 to 1350. For A=1000, n=4, r=100, Δ=215, J=890+100×215/225=8870/9. The versed computation uses 117 and 182 and yields 1313/9. Inverting J returns 1000. Signed J(7200)=2978 and K(7200)=−1719 by quadrant folding.

![Interpolation example](../assets/images/jya-interpolation.svg)

## 4. Circle and sagitta, AB 2.9–11, 2.17

For the exact illustrative circle R=5, V1=2,V2=8: J=√(2×8)=4 and K=3. For native scale R=3438, V1=1719, V2=5157: J=√8864883≈2977.395338; the tabular value at 3600 is 2978. Their distinction is preserved. The squared closure residual of the rounded pair is 3601. AB 2.10 gives C=62832 for D=20000; proportional radius at C=21600 is 216000000/62832≈3437.738732, rounded to 3438. The unrounded experimental recurrence gives endpoint 3375.407295 instead of the prescribed 3438; no correction is applied to force equality.

![Exact two-sagitta example](../assets/images/sagitta-proof.svg)

## 5. Cycle month and day counts, SS 1.34–39

Terrestrial days = 1582237828−4320000=1577917828. Lunar months=57753336−4320000=53433336. Solar months=12×4320000=51840000. Their difference=1593336. The lunar day count is 30×53433336=1603000080; subtract the terrestrial days to obtain 25082252. These are counts over the given युग; a per-date calendar algorithm is not established here.

## 6. Declination and day circle, SS 2.28, 2.60–63

At λ=1800, J=1719, so the declination ordinate is 1397×1719/3438=1397/2. This lies between 671 and 890. Inverse: 675+225×(698.5−671)/219=102675/146 कला. At λ=5400 the result is 1440 कला. With δ=1800, day-circle radius is 3438−460=2978. If C=300 and A=21600, day=10800+600=11400, night=10800−600=10200. The complete signed table-composition example for φ=1800, δ=1440 is in [spherical mathematics](SPHERICAL_MATHEMATICS.md); its exact rational sum is 21600.

## 7. Shadow and अक्ष, SS 3.8, 3.12–14, 3.20–22

Take g=12, s=9. H=√(144+81)=15. अक्षज्या=10314/5=2062.8; लम्बज्या=13752/5=2750.4. Inverse of the former gives 134985/61 कला for northward equinoctial noon shadow. For the separate noon-shadow prediction with φ=1800, δ=0: J=1719, K=2978; s=12×1719/2978=10314/1489, H=12×3438/2978=20628/1489. This uses the rounded table components rather than exact geometric closure.

![Shadow example](../assets/images/shadow-latitude.svg)

## 8. Local rising periods and visibility, SS 3.43–48, 9.5–9

Supply illustrative चरखण्ड (100,80,20). The first three durations are (1570,1715,1915); the next three are (1955,1875,1770). Reverse the six for the remaining signs. Total=21600. At the reference durations, start at मेष zero and advance by 1670 प्राण: the result is exactly 1800 कला. For Jupiter the stated threshold is 660 प्राण; the code reports equality as `boundary`. It does not assume a physical visibility forecast. The computed twelve-sign table at φ=1800 is in [rising and setting](RISING_AND_SETTING.md).

![Reference and local rising durations](../assets/images/local-rising-periods.svg)

## 9. Eclipse contact and अवनति, SS 4.10–13, 5.10–12

Supply diameters 30,50 and relative motion 720 कला/day. S=40,D=10. For x=0, outer half-duration 40×60/720=10/3 नाडी, inner half-duration 10×60/720=5/6. At x=6, inner root √(100−36)=8 gives 2/3 नाडी. At x=15 the linear ग्रास is 25 and inner contact does not exist. At x=41 there is no overlap. For the separate supplied दृक्क्षेप=1719 and relative motion 720, the three अवनति magnitudes are 24,1719/70,49/2 कला. Direction and actual local event calculation remain separate.

![Fixed contact geometry](../assets/images/eclipse-contacts.svg)

## 10. ग्रहगणित, SS 1.53–54, 2.38–39

With zero origin and elapsed one day, solar mean arc is 21600×4320000/1577917828=23328000000/394479457 कला. A full cycle returns any given normalized origin. A reverse node follows the negative revolution count. For illustrative anomaly A=1800 and endpoints e=30,o=40, j=1719, p=35. The scaled भुज component is 1719×35/360=1337/8; the first interpolation interval has slope 1, so its inverse arc is also 1337/8 कला. This is magnitude only; the correction sequence is not inferred.

## 11. Instruments and projection, SS 13.23, 6.2–3, 6.14–16

Five calibrated water-vessel sinkings give 5 नाडी, or 1800 प्राण. With diameters 30 and 50 and drawing scale 1, radii are 49,40,15. With scale 2, radii are **49,80,30**, since the first radius is fixed in अङ्गुल and the scale applies to the other two radii. For points (0,1),(1,0),(0,−1), the two perpendicular-bisector lines meet at (0,0); radius squared=1. These are the arithmetic subproblems, not a physical instrument test or full projection of an actual eclipse.

![Three reference circles](../assets/images/projection-circles.svg)

## Executable check

From the repository root:

```bash
python tools/check_documentation_examples.py
python -m unittest discover -s tests -v
```

The example script checks 45 arithmetic cases; the original unit suite remains separate. Modern reference comparisons are run independently by `python -m validation.compare`, not used to set the native expected results.

## Original example cross-reference — Cycles 01–09

Selected original examples; the full locus notes include other numerical cases. Not a claim that every example in the work has been closed.

| Example | Result / reference |
|---|---|
| Fraction operations | Original fraction division exercises; [worked example](FRACTIONS.md#living-01-lil-042) |
| Reverse operations | Unknown 28; [worked example](ALGEBRA.md#living-02-lil-050) |
| Square construction | 8,9 yield square sum/difference diminished by one; [worked example](ALGEBRA.md#living-03-lil-063) |
| Kuttaka | 100x+90=63y gives (18,30); [worked example](KUTTAKA.md#living-03-lil-249) |
| Root example | 7x/8−10√x=6, x=144; [worked example](ALGEBRA.md#living-04-lil-069) |
| Digit sums | Five positive positions sum 13: 495; [worked example](COMBINATORICS.md#living-04-lil-270) |
| Compound proportion | 50/3; [worked example](PROPORTIONAL_MATHEMATICS.md#living-05-lil-086) |
| Equal fruit | 24,28,42; each accrual 42/5; [worked example](MIXTURE_MATHEMATICS.md#living-05-lil-093) |
| Gem exchange | 24,16,1,96; common holding 233; [worked example](MIXTURE_MATHEMATICS.md#living-06-lil-102) |
| Gold grades | Total weight 20, product sum 240, grade 12; [worked example](MIXTURE_MATHEMATICS.md#living-06-lil-104) |
| Special quadrilateral | Diagonals 56 and 63; alternate construction 65; [worked example](PLANE_GEOMETRY.md#living-06-lil-190) |
| Accumulation | Nine-term register; last accumulated total 165; [worked example](SERIES.md#living-07-lil-118) |
| Polygon table | All seven coefficient examples for diameter 2000; [worked example](CIRCULAR_GEOMETRY.md#living-07-lil-209) |
| Inverse chord | Nine rounded chords recover integer indices approximately; [worked example](CIRCULAR_GEOMETRY.md#living-07-lil-213) |
| Inverse count | 360, start 3, increment 2 gives 18; [worked example](SERIES.md#living-08-lil-129) |
| Four-pāda patterns | 256 + 65280 + 4294901760 = 4294967296; [worked example](PROSODY_MATHEMATICS.md#living-08-lil-134) |
| Brick measurement | 2560 bricks, 24 courses; [worked example](SOLID_GEOMETRY.md#living-08-lil-222) |
| Scaled root | √(169/8) ≈ 3677/800; [worked example](ROOT_EXTRACTION.md#living-09-lil-140) |
| Broken bamboo | 32 original length, 16 ground separation gives 12 and 20; [worked example](PLANE_GEOMETRY.md#living-09-lil-150) |
| Two-shadow height | Lamp height 156; [worked example](SHADOW_MATHEMATICS.md#living-02-lil-240) |


## Cycle 13 integration — working mathematical evidence

All 272 numbered slots now have working reviews. This is not a complete critical edition or all-example audit.

## Cycles 10–12: verified accessible procedures

| Loci | Native arithmetic realization | Conditions and implementation |
|---|---|---|
| 151–152 | x=(D−h²/D)/2 | Equal paths, D>h>0; `equal_path_meeting` |
| 153–155 | k=(b²/d−d)/2, c=(b²/d+d)/2 | 0<d<b; `leg_and_hypotenuse_difference` |
| 156–157 | r=hb/(b+2h) | Positive height and horizontal length; `equal_journey_rise` |
| 158–160 | Auxiliary square 2c²−s² or 2c²−d²; halve sum/difference | Positive legs, rational auxiliary root for this API; `legs_from_hypotenuse` |
| 161–162 | h=ab/(a+b); segments aL/(a+b), bL/(a+b) | Uprights on level ground; `crossed_cords` |
| 163–164 | longest side < sum of other sides | Positive lengths; `admissible_straight_sides` |
| 165–168 | p=(b²+l²−r²)/(2b), q=b−p, h²=l²−p², A=bh/2 | Signed segments; `field_triangle` |
| 169–170 | √[s(s−a)(s−b)(s−c)] (triangle); √∏(s−side) (four sides) | Three sides exact; four sides labelled अस्फुट in general; `side_product_area` |
| 172–174 | e²=4a²−d²; A=de/2 | Equal sides and 0<d<2a; `equal_side_diagonals` |
| 173–175 | A=h(b+t)/2 | Parallel sides and common perpendicular; `equal_height_area` |
| 223–226 | Mean thickness × length × cuts /576; width × thickness × cuts /576 | Inputs angula; outputs square hasta; `longitudinal_saw_area`, `transverse_saw_area` |
| 227–231 | h=C/k, Q=(C/6)²h; wall multipliers 2,4,4/3 | Source-specific heap estimate, not general volume; `grain_heap_estimate` |
| 237–238 | D=s(H−g)/g | Level ground and H>g>0; `lamp_ground_distance` |

Sources: [Cycle 10](lilavati/LILAVATI_CYCLE_10.md), [Cycle 11](lilavati/LILAVATI_CYCLE_11.md), [Cycle 12](lilavati/LILAVATI_CYCLE_12.md). Historical evidence remains partial; the enhanced scheduled commentary output is not present in this build.

## Cycle 10 — native numerical layouts

| Example | Inputs (native length units) | Original result |
|---|---|---|
| 152 | 9, 27 | 12 (diagonal 15) |
| 155 | 2, 1/2 | 15/4 (stem 17/4) |
| 157 | 100, 200 | 50 (diagonal 250) |
| 159 | 17, 23 | 8,15 |
| 160 | 13, 7 | 5,12 |
| 162 | 15,10; separation unspecified | 6 |
| 162 prose | separation 5,10,15,20 | (3,2),(6,4),(9,6),(12,8); height 6 throughout |

[Detailed evidence](lilavati/LILAVATI_CYCLE_10.md).


## Cycle 12 — original worked results

Saw 25/2 and 8 square hasta; twelve heap estimates across four placements and three grains; lamp height 66 angula and distance 72 angula. [Exact native table](../data/cycle12_native_examples.csv); [full derivations](lilavati/LILAVATI_CYCLE_12.md).

# उपपत्तिः — Mathematical reasoning and proof register

[Research index](RESEARCH_INDEX.md) · [Sanskrit anthology](SANSKRIT_VERSES.md) · [Native algorithms](NATIVE_ALGORITHMS.md)

This register gives independent arithmetic and geometric reasoning for the already collected Sanskrit rules. A root-text prescription is distinguished from its derivation. The proofs below are newly written explanations unless specifically identified as a quotation. They do not claim to reproduce an unexamined Sanskrit commentary. All lengths have consistent units; all arcs are in कला unless otherwise specified. R=3438 denotes the adopted tabular त्रिज्या; J, K, V denote ordinary, complementary and versed ordinates. Mathematical letters are explanatory notation for the native quantities.

## 1. Units, circle and table size

**Root text:** [SS 1.11–12](SANSKRIT_VERSES.md#ss-1-11), [SS 1.28](SANSKRIT_VERSES.md#ss-1-28), [SS 2.15–16](SANSKRIT_VERSES.md#ss-2-15), [AB 1.6](SANSKRIT_VERSES.md#ab-1-6).

From 60 कला per भाग and 30 भाग per राशि, 1 राशि = 1800 कला. Twelve राशि give 21600 कला. One eighth of a राशि is 225 कला. The quarter-circle contains three राशि = 5400 कला, so 5400/225=24 prescribed intervals. Separately, 6 प्राण per विनाडी, 60 विनाडी per नाडी and 60 नाडी per नाक्षत्र अहोरात्र give 21600 प्राण. AB 1.6 provides the direct rotation correspondence. The counts coincide; the dimensions do not. The zero node is a mathematical boundary of the table, not a twenty-fifth nonzero textual entry.

![24 native half-chord divisions](../assets/images/jya-24-table.png)

## 2. Radius by proportional circumference

**Root:** [AB 2.10](SANSKRIT_VERSES.md#ab-2-10); [SS 2.22](SANSKRIT_VERSES.md#ss-2-22). **Commentary support:** previously recorded सूर्यदेव, pp. 47 and related passages.

AB gives an approximate circumference 62832 for a diameter 20000. For circumference C on the native scale, an equivalent diameter is C×20000/62832. Half this diameter gives C×10000/62832. For C=21600 the exact rational expression is 216000000/62832 ≈ 3437.738732. Rounding to the adopted integer scale gives 3438, also independently the last ordinate of the stated SS table. This is not a modern formula substituted for the stated arithmetic ratio.

![Traditional radius construction](../assets/images/trijya-3438.png)

## 3. Chord, perpendicular and complementary sagittas

**Root:** [AB 2.17](SANSKRIT_VERSES.md#ab-2-17).

A diameter perpendicular to a chord at its midpoint M divides it into equal halves. Let O be the center, J the half-chord, K the distance from O to M and R the radius. The right triangle gives J²+K²=R². The two sagittas V1 and V2 along that diameter have sum 2R. Choose V1=R−K and V2=R+K. Then:

$$
J^2=R^2-K^2=(R-K)(R+K)=V_1V_2=V_1(2R-V_1).
$$

Both arcs share the same chord; swapping their sagittas leaves the product unchanged. Inverse calculation gives two possible sagittas R±√(R²−J²). The correct branch must be selected. At J=0 the possibilities are 0 and 2R; at J=R both give R. Example R=5,J=4,K=3,V1=2,V2=8; the product 16 equals the half-chord square exactly. No rounded table is required for this proof.

![Geometric proof for the two sagittas](../assets/images/sagitta-proof.svg)

## 4. Half-arc construction

**Root:** [AB 2.9](SANSKRIT_VERSES.md#ab-2-9), [AB 2.11](SANSKRIT_VERSES.md#ab-2-11), [AB 2.17](SANSKRIT_VERSES.md#ab-2-17). **Status:** derived arithmetic construction supported by the triangle, quadrilateral and sagitta framework.

One sixth of the complete circumference subtends the full chord of length R. Its half is J(1800)=R/2. Now consider the bow whose full central arc is 2A. The sagitta of that bow is V=R−K(A). Construct the half-arc of A using the chord from the original arc midpoint to one endpoint. Its length squared, by perpendicular components, is V²+J(A)². By the square relation this is (R−K)²+R²−K²=2R(R−K). Half of this chord has squared length R(R−K)/2. Hence:

$$
J(A/2)=\sqrt{\frac{R(R-K(A))}{2}}.
$$

At R=3438 and A=1800, use K(A)=√(R²−(R/2)²) in exact geometry. Halve three times to obtain the geometric 225-कला ordinate. This geometric computation is separate from the source's initial tabular ordinate 225 and from the recurrence. A square's diagonal and equal components independently supply J(2700)=R/√2. Exact geometry is not silently used to replace the rounded integer nodes.

## 5. Derived component rotation

**Status:** derived geometrical operation, not an additional quoted Sanskrit rule. [`src/geometry.py`](../src/geometry.py).

For two radius-length directed vectors with components (K_a,J_a) and (K_b,J_b), resolve the latter along and perpendicular to the former. The scaled component pairs after the two directed turns are (K_a K_b−J_a J_b)/R and (J_a K_b+K_a J_b)/R. The sum of their squares is ((K_a²+J_a²)(K_b²+J_b²))/R², equal to R² for exact geometric inputs. If the input components are rounded tabular ordinates, the algebraic cancellation still holds but the two square sums may not equal R². Therefore exact rational multiplication does not turn approximate inputs into exact geometry.

## 6. Cumulative and complementary tables

**Root:** [AB 1.12](SANSKRIT_VERSES.md#ab-1-12), [SS 2.22–27](SANSKRIT_VERSES.md#ss-2-22).

Define d[n]=J[n]−J[n−1]. Summing from n=1 to m telescopes to J[m]−J[0]; with J[0]=0 this is precisely J[m]. The adopted 24 differences sum to 3438. The received SS rule subtracts reversed ordinary nodes: V[n]=R−J[24−n]. It implies V[0]=0 and V[24]=R. Its successive differences are J[25−n]−J[24−n]=d[25−n]. Thus the versed increments are the ordinary increments in reverse order. This verifies the whole table without assuming a continuous function. It also means the 1006/1007 manuscript-apparatus discrepancy must be kept separate rather than normalized silently. The compound दिङ्नागास् at SS 2.24 requires renewed lexical witness verification; the adopted 710 is the complement of J[14]=2728.

## 7. Recurrence as an explicit research profile

**Root:** [SS 2.15–16](SANSKRIT_VERSES.md#ss-2-15), [AB 2.12](SANSKRIT_VERSES.md#ab-2-12). **Status:** interpretation under audit, not an asserted exact historical reconstruction.

Starting with J[0]=0, d[1]=225, let d[n+1]=d[n]−J[n]/225 and J[n+1]=J[n]+d[n+1]. Substitute d[n]=J[n]−J[n−1] to get J[n+1]=2J[n]−J[n−1]−J[n]/225. The first update gives d[2]=224 and J[2]=449. Next d[3]=224−449/225; J[3]=671+1/225. The resulting exact rational endpoint is about 3375.407295. It is not equal to the independently prescribed table endpoint. No invented rounding rule or fitted parameter is introduced.

## 8. Inverse interpolation and uniqueness within a quadrant

**Root:** [SS 2.31–33](SANSKRIT_VERSES.md#ss-2-31).

The forward rule is y=J[n]+rΔ/225 where Δ=J[n+1]−J[n]>0 and 0≤r≤225. Multiply the difference y−J[n] by 225 and divide by Δ to recover r. Since Δ is positive, each interior ordinate is matched by exactly one r; at shared nodes use a consistent interval convention. Then A=225n+r. The inverse of this piecewise-linear function is exact in rational arithmetic. It is not necessarily the inverse of the separate geometric square-root construction. For a full circle, the quadrant must be specified because different arcs can have the same half-chord magnitude.

![Forward and inverse on one interval](../assets/images/jya-interpolation.svg)

## 9. Shadow and latitude proportions

**Root:** [SS 3.8](SANSKRIT_VERSES.md#ss-3-8), [SS 3.12–14](SANSKRIT_VERSES.md#ss-3-12), [SS 3.20–22](SANSKRIT_VERSES.md#ss-3-20).

A vertical gnomon g and horizontal shadow s form a right triangle of hypotenuse H=√(g²+s²). Scale the triangle so that the hypotenuse becomes R: side magnitudes become Rg/H and Rs/H. In exact geometry their square sum is R² because the original square sum is H². The equinoctial rule labels those ordinates लम्बज्या and अक्षज्या. The inverse table then recovers the arcs approximately in that separate profile. Conversely, given the prescribed noon arc z, scale the native component triangle by g/K(z) to obtain the shadow gJ(z)/K(z) and hypotenuse gR/K(z). A zero K prevents this scaling; the nonilluminated case is rejected. An exact physical shadow and the tabular result need not close exactly after interpolation.

![Shadow construction](../assets/images/shadow-latitude.svg)

## 10. Day-circle duration and rising-period conservation

**Root:** [SS 2.59–63](SANSKRIT_VERSES.md#ss-2-59), [SS 3.43–48](SANSKRIT_VERSES.md#ss-3-43).

H=R−V(δ). With the twelve-unit equinoctial shadow B, form X=J(δ)B/12, Q=RX/H, C=J⁻¹(Q). Add and subtract C from the quarter duration A/4. The doubled lengths are A/2+2C and A/2−2C; summing eliminates C and yields A. Opposite C interchanges the two durations. For the current local rising profile, write reference e1,e2,e3 and three increments c1,c2,c3. The first six durations are e1−c1,e2−c2,e3−c3,e3+c3,e2+c2,e1+c1. Their sum is 2(e1+e2+e3)=10800. The reversed six supply the same total. With strictly positive periods the cumulative coordinate is strictly increasing, giving a unique lagna arc modulo the full turn. This reasoning does not supply an epoch, sunrise or moving-body अहोरात्र independently.

![Day-circle geometry](../assets/images/day-circle.svg)

## 11. Eclipse contact roots

**Root:** [SS 4.10–13](SANSKRIT_VERSES.md#ss-4-10).

For the supplied fixed circular geometry, let a,b be diameters, S=(a+b)/2, D=abs(a−b)/2 and x the perpendicular departure. At external contact the center separation equals S. Resolve into two perpendicular components: along-path length squared is S²−x². At internal contact the separation is D, giving D²−x². If x exceeds the relevant separation, no real along-path length exists. Divide the root by relative daily motion v and multiply by 60 to obtain the half duration in नाडी. This calculation is for prescribed geometry, not full iterative timed contacts; no area-overlap formula is implied.

![Contact right triangle](../assets/images/eclipse-contacts.svg)

## 12. Mean planetary cycles

**Root:** [SS 1.34](SANSKRIT_VERSES.md#ss-1-34), [SS 1.53–54](SANSKRIT_VERSES.md#ss-1-53).

If N is an integral revolution count in D elapsed days, multiplication by elapsed d gives Nd/D revolutions. One full revolution contains 21600 कला. A supplied origin A0 and cyclic reduction yield the returned mean arc. For d=D, the added term is the integer N times a whole revolution, so the return equals the initial cyclic arc. Negative N encodes the explicitly reversed पात rule. This is arithmetic closure, not confirmation of the absolute epoch or any unimplemented correction sequence.

## 13. Three-point circle construction

**Root:** [SS 6.14–16](SANSKRIT_VERSES.md#ss-6-14). **Status:** derived arithmetic representation of the मत्स्य construction.

Two equal-radius circles centered at endpoints of a segment intersect at two points when their radius exceeds half the segment length. Both intersections are equidistant from the endpoints, so their joining line is the perpendicular bisector. The center of any circle through those two endpoints lies on that line. For three distinct noncollinear points use adjacent pairs, yielding two distinct nonparallel bisectors and hence one center.

In coordinates P_i=(x_i,y_i), expand the equal squared distances from O=(u,v). Subtract the equation for point 1 from point i to obtain

$$
2(x_i-x_1)u+2(y_i-y_1)v=x_i^2+y_i^2-x_1^2-y_1^2.
$$

The two equations for i=2,3 determine u,v whenever their determinant is nonzero. The squared radius is (u−x_1)²+(v−y_1)². For the example (0,1),(1,0),(0,−1), they give u=v=0 and radius squared 1. If the determinant is zero, reject the input rather than choose an arbitrary circle.

![Matsya construction with intersecting circles](../assets/images/matsya-construction.svg)

## Proof boundaries

The original texts provide mathematical instructions, identities and parameters. This register gives derivations and geometric explanations of those instructions, not a claim that all these symbolic proofs occur verbatim in the sources. The [collation register](collation/MANUSCRIPT_COLLATION.md) governs which historical readings are accepted; this document does not close any manuscript or commentary acquisition gap. Independent modern comparison remains separate in the validation directory.

## Upapatti register — Cycles 01–09

These are explanatory reconstructions from the archived native procedures, not claims of verbatim historical proofs. For each full derivation and conditions, follow the linked locus.

### Square and difference

(a−b)²+2ab=a²+b²; (a+b)(a−b)=a²−b². LIL-138 states both relations; the prime experiment is derived.

[Detailed source, reasoning and example](PLANE_GEOMETRY.md#living-09-lil-138).

### Common denominator and fractional division

After equalizing denominators, division is division of numerators. Exchanging numerator and denominator of the divisor yields the same arithmetic; nonzero divisor required.

[Detailed source, reasoning and example](FRACTIONS.md#living-01-lil-041).

### Trial scaling

Scaling the trial value t by v/f(t) restores v when the calculation is proportional. Nonlinear procedures are excluded by the commentary.

[Detailed source, reasoning and example](ALGEBRA.md#living-03-lil-051).

### Square-pair constructions

For a=8t³, b=8t⁴+1, b²±a²−1=(8t⁴±4t²)². Other two constructions remain documented separately.

[Detailed source, reasoning and example](ALGEBRA.md#living-03-lil-063).

### Root quantity

Set u=√x; after division by nonzero s, complete the square of u+c/(2s). Check admissible nonnegative roots before squaring.

[Detailed source, reasoning and example](ALGEBRA.md#living-04-lil-065).

### Combined remainders

Adding original equations gives a necessary condition, not generally sufficient; for 5x≡7 and 10x≡14 mod 63 the combined family has step 21, valid family step 63.

[Detailed source, reasoning and example](KUTTAKA.md#living-04-lil-259).

### Equal fruit

Choose weights inversely proportional to each accrual coefficient. Scaling their sum to the capital total makes each product of capital and coefficient equal.

[Detailed source, reasoning and example](MIXTURE_MATHEMATICS.md#living-05-lil-092).

### Gem exchange

Each merchant finishes with (N_i−ng)p_i+gΣp_j; choosing equal residual products makes all final holdings equal.

[Detailed source, reasoning and example](MIXTURE_MATHEMATICS.md#living-06-lil-101).

### Gold grade

Within the stated model, P=Σm_i g_i and grade=P/Σm_i. Inverse unknowns follow from preserving the same product sum; do not infer experimental metallurgy.

[Detailed source, reasoning and example](MIXTURE_MATHEMATICS.md#living-06-lil-103).

### Second diagonal

Two triangles with a shared base and opposite-side heights give second diagonal squared (p−q)²+(h+k)² and area b(h+k)/2.

[Detailed source, reasoning and example](PLANE_GEOMETRY.md#living-05-lil-180).

### Inverse progression

2dS+(a−d/2)²=(dn+a−d/2)². The stated positive-increment domain makes the root restore n uniquely.

[Detailed source, reasoning and example](SERIES.md#living-08-lil-128).

### Four-pāda counting

All m⁴ formal quadruples partition into m equal, m²−m alternating unequal pairs and m⁴−m² remaining quadruples.

[Detailed source, reasoning and example](PROSODY_MATHEMATICS.md#living-08-lil-133).

### Inverse chord

Solve the rational approximation for P=a(C−a), then take the minor-arc root C/2−√(C²/4−P). Exact reversal only for unrounded inputs in this approximation.

[Detailed source, reasoning and example](CIRCULAR_GEOMETRY.md#living-07-lil-212).

### Broken bamboo

With S=h+c and b²=c²−h², difference c−h=b²/S. Halves of sum plus/minus difference give c,h.

[Detailed source, reasoning and example](PLANE_GEOMETRY.md#living-09-lil-149).

### Three-area excavation

The stated rectangular-section formula uses upper, lower and summed-dimension areas; exact only for the prescribed linear variation, separate from sampled excavation.

[Detailed source, reasoning and example](SOLID_GEOMETRY.md#living-08-lil-217).

### Two shadows

Let sums S,K and differences d,e satisfy Ke=Sd; the right-triangle equations give S=e√(1+4h²/(d²−e²)). Exact rational branch only, with d>e>0.

[Detailed source, reasoning and example](SHADOW_MATHEMATICS.md#living-01-lil-232).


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

## Cycle 10 — derivation register (editorial, not attributed to root author)

- 151–152: equal paths imply c+x=D and c²−x²=h². Thus (c−x)D=h² and संक्रामण yields x.
- 153–155: कर्ण−कोटि=d and कर्ण²−कोटि²=b²; sum=b²/d. Half sum/difference gives both. Lotus depth is कोटि, not total stem.
- 156–157: (h+b−r)²=(h+r)²+b². Cancel equal squares and divide 2: hb=r(b+2h). Positive h,b give 0<r<h and a positive diagonal.
- 158–160: योगवर्ग+अन्तरवर्ग=2(भुजावर्ग+कोटिवर्ग)=2कर्णवर्ग. The sum and difference determine the two legs by halving. PCL प.53 uses the same identity at quarter scale, separate witness layer.
- 161–162: the common लम्ब arises from two त्रैराशिक relations b·x/L=a·(L−x)/L. Solve for base parts and substitute; L cancels. Orientation of x is from the foot of first (a) pole. The source chooses arbitrary ground distance after finding height.
- 163: the chain of remaining sides cannot span a longer side; equality collapses the straight-sided boundary. Only the length condition is checked, not area or shape.

[Root proof and examples](lilavati/LILAVATI_CYCLE_10.md) · [Eligible commentary](collation/PCL_CYCLE_10.md).


## Cycle 12 — procedural reasoning

For a linear thickness along the saw path, partition the cut into a rectangle of the lesser thickness and a triangular excess: total thickness-equivalent is the mean of the two ends. Convert each of the two lengths from अङ्गुल to हस्त by 24; the combined divisor is 576. For transverse equal cuts the rectangle is पिण्ड × विस्तृति. Unequal cut dimensions require individually summing the areas (derived extension, not an additional root rule). Neither area determines volume or wage. In 225 the agreed price also depends on material hardness; no numeric rate is given.

For heaps the prescribed वेध is C/k. The root directly prescribes the square of C/6 multiplied by वेध. For wall sectors the reconstructed C is shared, then the result is divided by the matching multiplier. This derivation uses only the source operations; it assumes the specified configurations and measured curved portion (not the arc plus wall edges). At equal reconstructed circumference the three sector quantities are half, quarter and three quarters of the open result. The approximate heap height is an input model, not a universal property of real grain. The cubic result also expresses the regional मागध खारी equivalence defined at LIL-007, not a mass or a contemporary conversion.

| Configuration | Measured circumference (हस्त) | Reconstructed circumference | Coarse घनहस्त | Fine घनहस्त | Awned घनहस्त |
|---|---:|---:|---:|---:|---:|
| Open | 60 | 60 | 600 | 6000/11 | 2000/3 |
| Wall | 30 | 60 | 300 | 3000/11 | 1000/3 |
| Inner corner | 15 | 60 | 150 | 1500/11 | 500/3 |
| Outer corner | 45 | 60 | 450 | 4500/11 | 500 |

For the shadow example, the two perpendicular heights correspond to the two ground lengths in the same straight-ray construction. त्रैराशिक: g:s = (H−g):d. Thus H=g+gd/s and d=s(H−g)/g. The 12 अङ्गुल शङ्कु is supplied by the numerical layout, not by an explicit number in verse 237. All quantities must use the same linear unit. 237 invokes the earlier 236 rule; 238 gives its inverse. See the [shadow reconstruction](../assets/images/cycle12-shadow.svg).

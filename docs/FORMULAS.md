# Formula register — सिद्धान्त गणित v1

Complete derivations, original Sanskrit verses, numerical ledgers and source witnesses: [Sanskrit dossier](../research/SANSKRIT_TRIGONOMETRY_ICRE.md). This register consolidates the equations used in the dossier and package; it does not claim modern symbolic notation is quoted verbatim in Sanskrit.

**Notation:** A, λ, δ in कला unless specified; n = table index; R = 3438; J = ज्या, K = कोटिज्या, V = उत्क्रमज्या / sagitta. P = प्राण, T = chosen day duration in seconds. θ in radians only for continuous geometry equations. Distinguish full central bow angle 2θ from tabular argument θ.

## Angular scale and time

![Rotation](../assets/images/prana-kala.png)

| Rule | Formula | Basis |
|---|---|---|
| विकला / कला | 1 कला = 60 विकला | SS 1.28 |
| भाग / कला | 1 भाग = 60 कला | SS 1.28 |
| राशि | 30 × 60 = 1800 कला | SS 1.28 |
| भगण | 12 × 1800 = 21600 कला = 1296000 विकला | SS 1.28 |
| Equal नक्षत्र sector | 21600 / 27 = 800 कला | Derived equal sector; not star extent |
| Quadrant | 21600 / 4 = 5400 कला | Derived |
| Step | 1800 / 8 = 225 कला; 5400 / 225 = 24 | SS 2.15–16 |
| Degree conversion | A = 60d; d = A/60 | Derived from SS 1.28 |
| Wrap | A mod 21600 | Engine |
| विनाडी | 6 प्राण | SS 1.11 |
| नाडी | 60 विनाडी = 360 प्राण | SS 1.11 |
| नाक्षत्र अहोरात्र | 60 नाडी = 21600 प्राण | SS 1.12 |
| Uniform rotation | angular increment in कला = P | AB 1.6; SS 1.11–12 |
| कालांश | D = P/60 | SS 9.5, specified rising-time interval |
| Explicit seconds | s = PT/21600; P = 21600s/T | Engine; T > 0 |

3438 प्राण at T=86400 gives 13752 s; T=86164.0905 gives about 13714.45 s. The first is nominal civil scaling, the second an illustrative sidereal scale, not an epoch-specific conversion.

## Circle and bow geometry

![Bow](../assets/images/dhanus-jya-shara.png)

| Rule | Formula | Basis |
|---|---|---|
| Circumference approximation | C/D = ((104×8)+62000)/20000 = 3.1416 | AB 2.10 |
| Radius from circumference | R = C/(2π); C=21600 ⇒ R≈3438 | Derived |
| π implied by rounded radius | π≈21600/(2×3438) | Derived |
| Modern radian equivalent | 21600/(2π)≈3437.74677 कला | Validation/derived |
| Full chord | AB = 2J | Geometry |
| Bow arc length | L = 2Rθ | Continuous geometry |
| Right triangle | J² + K² = R² | AB 2.17 |
| Sagitta | V = R − K | Derived |
| Complementary sagittas | V and 2R−V | AB 2.17 |
| Product of sagittas | J² = V(2R−V) | AB 2.17 |
| Half-chord from sagitta | J = √[V(2R−V)] | Derived |
| Sagitta from half-chord | V = R ± √(R²−J²) | Derived; minus minor arc, plus major |
| Stable minor branch | V = J²/(R+√(R²−J²)) | Derived computational form |
| Complementary geometry | K = √(R²−J²) for first quadrant | Derived |
| 30° sine | J(30°) = R/2 | AB 2.9 |
| Half-angle | J(θ/2) = √[R(R−K(θ))/2] | Derived |
| Rotation J | J(a+b) = [J(a)K(b)+K(a)J(b)]/R | Derived |
| Rotation K | K(a+b) = [K(a)K(b)−J(a)J(b)]/R | Derived |

![Radius](../assets/images/trijya-3438.png)

Exact geometric closure does not hold for every rounded textual node; e.g. 1719² + 2978² − 3438² = 3601. The geometric profile never overwrites the textual table.

## Tabular trigonometry and recurrence

![Quadrant](../assets/images/jya-24-table.png)

| Rule | Formula | Basis |
|---|---|---|
| Node argument | A[n] = 225n | SS 2.15–16 |
| First difference | d[n] = J[n] − J[n−1] | AB 1.12 |
| Cumulative reconstruction | J[n] = sum of d[1..n], J[0]=0 | AB 1.12 |
| Second-difference loss | d[n−1] − d[n] | Derived |
| Complementary node | K[n] = J[24−n] | SS 2.29–30 |
| Versed node | V[n] = R−J[24−n] | SS 2.22–27 |
| Recurrence initial values | J[0]=0, J[1]=d[1]=225 | SS 2.15–16 reconstruction |
| Recurrence increment | d[n+1] = d[n]−J[n]/225 | Same, research only |
| Recurrence cumulative | J[n+1] = J[n]+d[n+1] | Same |
| Equivalent recurrence | J[n+1] = 2J[n]−J[n−1]−J[n]/225 | Derived |
| Modern exact recurrence coefficient | 2(1−cos(π/48)) | Validation only |
| Interpolation cell | n=floor(A/225), r=A−225n | SS 2.31–32 |
| Forward | J(A)=J[n]+r(J[n+1]−J[n])/225 | SS 2.31–32 |
| Versed forward | V(A)=V[n]+r(V[n+1]−V[n])/225 | SS 2.32 |
| Inverse | A=225n+225(y−J[n])/(J[n+1]−J[n]) | SS 2.33 |
| Full-circle cosine | K(A)=J(5400−A) | Engine signed extension |
| Full-circle versed sine | V(A)=R−K(A) | Engine signed extension |

For A=5400 return J[24] directly; inverse endpoints ±R return ±5400. For signed full-circle sine, normalize a=A mod 21600 and fold:

| Interval | Result (Q = quadrantal lookup) |
|---|---|
| 0 ≤ a ≤ 5400 | Q(a) |
| 5400 < a ≤ 10800 | Q(10800−a) |
| 10800 < a ≤ 16200 | −Q(a−10800) |
| 16200 < a < 21600 | −Q(21600−a) |

## Declination and comparison

| Rule | Formula | Basis |
|---|---|---|
| Maximum declination sine | Jmax = 1397 | SS 2.28 |
| Ecliptic-point declination ordinate | Jδ = 1397 J(λ)/3438 | SS 2.28 |
| Declination angle | δ = inverse_jya(Jδ) | SS 2.28, 2.33 |
| Modern comparison | Jref(A)=3438 sin(πA/10800) | Validation only |
| Node or sampled error | Jnative−Jref; max absolute error | Validation only |

Example: J(1440)=1315+90(1520−1315)/225=1397. Inverse returns 1440. At λ=1800, Jδ=698.5 and δ≈11°43′15.2″. The equinoctial origin and zero ecliptic latitude assumptions are required.

## Complete tables

- [25-row canonical ledger including zero, all differences, complementary and versed sines, modern reference and residual](../research/SANSKRIT_TRIGONOMETRY_ICRE.md#6-complete-numerical-ledger) · [CSV](../data/jya_ledger.csv)
- [All recurrence and geometry reconstruction nodes](../data/reconstruction.csv)
- [Sanskrit numerical discrepancies](../data/numeric_discrepancies.csv)
- [Validation results](../data/validation_report.json)

![ICRE architecture](../assets/images/icre-architecture.png)

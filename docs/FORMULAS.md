# Formula register — सिद्धान्त गणित v1

Complete derivations, original Sanskrit verses, numerical ledgers and source witnesses: [Sanskrit anthology (194 root passage groups)](../research/SANSKRIT_VERSES.md), [Sanskrit dossier](../research/SANSKRIT_TRIGONOMETRY.md). This register consolidates the equations used in the dossier and package; it does not claim modern symbolic notation is quoted verbatim in Sanskrit.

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
| Modern radian equivalent | 21600/(2π)≈3437.74677 कला | Separate reference only |
| Full chord | AB = 2J | Geometry |
| Bow arc length | L = 2Rθ | Separate continuous-geometry comparison |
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

- [25-row canonical ledger including zero, all differences, complementary and versed sines, modern reference and residual](../research/SANSKRIT_TRIGONOMETRY.md#6-complete-numerical-ledger) · [CSV](../data/jya_ledger.csv)
- [All recurrence and geometry reconstruction nodes](../data/reconstruction.csv)
- [Sanskrit numerical discrepancies](../data/numeric_discrepancies.csv)
- [Validation results](../data/validation_report.json)


## Expanded mathematical astronomy — native formula register

Original Sanskrit, independent working translations, detailed explanations and witness qualifications: [ASTRONOMICAL_MATHEMATICS.md](../research/ASTRONOMICAL_MATHEMATICS.md). T = text rule; D = composition or derivation; E = engineering convention. The formulas below are arithmetic transcription of the cited procedures, not modern replacements. R=3438, J=ज्या, K=कोटिज्या, V=उत्क्रमज्या.

| Rule | Native arithmetic | Locus / status |
|---|---|---|
| Shadow hypotenuse | H=√(g²+s²) | SS 3.8 T |
| Equinoctial अक्षज्या | Rs/H | SS 3.13–14 T |
| Equinoctial लम्बज्या | Rg/H | SS 3.13–14 T |
| Noon shadow / hypotenuse | gJ(z)/K(z), gR/K(z), z=φ−δ in signed convention | SS 3.20–22 T/E |
| Day-circle radius | H=R−V(δ) | SS 2.60 T |
| क्षितिज्या | X=J(δ)B/12 | SS 2.61 T |
| चर | C=J⁻¹(RX/H) | SS 2.61–62 T |
| Day and night | A/2+2C, A/2−2C | SS 2.62–63 T/E |
| Local rising durations | e−c, reverse(e+c), then reverse first six | SS 3.44–45 T; received profile e=(1670,1795,1935) |
| Rising fraction | (remaining time / sign duration)×1800 कला | SS 3.46–48 T |
| Visibility threshold | abs(lagna interval in प्राण)/60 vs stated कालांश | SS 9.5–9 T; equality E |
| ग्रास | min(a,max(0,(a+b)/2−abs(x))) | SS 4.10–11 T/E |
| स्थित्यर्ध / विमर्दार्ध | 60√(((a±b)/2)²−x²)/v, when radicand nonnegative | SS 4.12–13 T |
| अवनति | Xv/(15R), X/70, 49X/R, separately | SS 5.10–11 T |
| Terrestrial cycle days | 1582237828−4320000=1577917828 | SS 1.34,39 T/D |
| Mean motion | (origin+21600*d*N/B) modulo 21600 | SS 1.53–54 T/E |
| Variable periphery | e+(o−e)abs(J)/R | SS 2.38 T |
| मान्द magnitude | J⁻¹(abs(J)*periphery/360) | SS 2.39 T |
| Calibrated water vessel | 60 sinkings = one अहोरात्र; 1 sinking = 1 नाडी | SS 13.23 T/D |
| Drawing circle radii | 49, (a+b)*scale/2, a*scale/2 | SS 6.2–3 T/E |
| Three-point path | intersect two perpendicular bisectors via squared-distance differences | SS 6.14–16 D |

The completed kernel boundaries and open work are listed in the [milestone ledger](../data/milestone_status.csv).


## Additional contextual rules (not implemented by this supplement)

| Rule | Native arithmetic or scope | Verse |
|---|---|---|
| Lunar months | 57753336−4320000=53433336 | [SS 1.35](../research/SANSKRIT_VERSES.md#ss-1-35) |
| Solar months | 12×4320000=51840000 | [SS 1.39](../research/SANSKRIT_VERSES.md#ss-1-39) |
| Intercalary month count | 53433336−51840000=1593336 | [SS 1.35, 1.38](../research/SANSKRIT_VERSES.md#ss-1-38) |
| Lunar day count | 30×53433336=1603000080 | [SS 1.37](../research/SANSKRIT_VERSES.md#ss-1-37) |
| Tithi-loss count | 1603000080−1577917828=25082252 | [SS 1.36–38](../research/SANSKRIT_VERSES.md#ss-1-36) |
| Body-specific अहोरात्र | 21600 + motion×rising_prana/1800; inputs to be established | [SS 2.59](../research/SANSKRIT_VERSES.md#ss-2-59) |
| Reference rising intervals | successive differences of the prescribed arcs; preceding 3.42 is required | [SS 3.43](../research/SANSKRIT_VERSES.md#ss-3-43) |
| Equatorial duration | 30 नाडी day and 30 नाडी night | [SS 12.56](../research/SANSKRIT_VERSES.md#ss-12-56) |
| Instrument ring construction | scale, directional offsets, star and horizon circles; construction audit required | [SS 13.3–15](../research/SANSKRIT_VERSES.md#ss-13-3) |

These cycle identities and contextual rules are documented, not promoted to new software APIs. See [verse inventory](../data/verse_inventory.csv) and [milestone status](../data/milestone_status.csv).

## Expanded research and proofs

See the [research index](../research/RESEARCH_INDEX.md), [mathematical proof register](../research/MATHEMATICAL_PROOFS.md), [checked examples](../research/NUMERICAL_EXAMPLES.md) and [algorithm register](../research/NATIVE_ALGORITHMS.md). The fixed वलन radius of 49 अङ्गुल in `projection_circles` is not rescaled; the scale applies only to the two apparent-diameter-derived radii.

## General mathematical rules (mathematics-first batch)

For the full Sanskrit, scope and derivation see [General mathematics corpus](../research/GENERAL_MATHEMATICS.md) and [API](GENERAL_MATH_API.md).

| Native operation | Formula / arithmetic realization | Basis |
|---|---|---|
| दशगुणस्थान | next place = 10 × previous | AB 2.2 |
| वर्ग, घन | a², a³ | AB 2.3 |
| वर्गमूल | increment 2bd+d², b=10r | AB 2.4 derived digit procedure |
| घनमूल | increment 3b²d+3bd²+d³ | AB 2.5 derived digit procedure |
| भिन्न सङ्कलित / व्यवकलित | (ad±bc)/bd | BSS 12.2 |
| भिन्न प्रत्युत्पन्न | ac/bd | BSS 12.3 |
| भिन्न भागहार | ad/bc, nonzero divisor | BSS 12.4 |
| धन–ऋण | signed arithmetic, ordinary nonzero divisor profile | BSS 18.30–35 |
| श्रेढी | n(a+(n−1)d/2) | AB 2.19 |
| वर्गचिति | n(n+1)(2n+1)/6 | AB 2.22 |
| घनचिति | [n(n+1)/2]² | AB 2.22 |
| संवर्ग | ((sum a)²−sum a²)/2 | AB 2.23 |
| two factors | t²=4P+D²; (t±D)/2 | AB 2.24 |
| त्रैराशिक | फल × इच्छा / प्रमाण | AB 2.26 |
| सङ्क्रमण | (S±D)/2 | BSS 18.36 |
| एकवर्णसमीकरण | (d−b)/(a−c) | BSS 18.43 first clause |
| rope diagonal | a²+b² (squared length) | BaudhSS 0.12 |
| द्विकरणी | a(1+1/3+1/12−1/408) | BaudhSS 1.12; ApastSS 1.6 |
| सूक्ष्मफल | product of four half-sum-minus-side factors (area squared); cyclic guard for quadrilateral | BSS 12.21 |

Zero-denominator textual rules are recorded independently, not overwritten by a software domain convention.


## Advanced native mathematics

[Root-text loci and explanations](../research/ADVANCED_MATHEMATICS.md). Symbols express source operations or separately labelled derivations.

| Rule | Formula / procedure | Source |
|---|---|---|
| Feasibility | g divides a,b,c for a x+c=b y | [कुट्टक](../research/KUTTAKA.md) |
| Quotient ascent | (u,v) → (q u+v,u), starting (C,0); parity sign and reduction | same |
| वर्गप्रकृति | x²−D y²=k | [चक्रवाल](../research/CHAKRAVALA.md) |
| भावना | (x u+D y v, x v+y u, k l) | same |
| Cyclic reduction | ((xm+Dy)/abs(k),(x+ym)/abs(k),(m²−D)/k) | same |
| करणी square | u+v ± root(4uv) | [करणी](../research/KARANI.md) |
| करणी inverse | (S±root(S²−C))/2 for cross radicand C | same |
| Arrangements | descending product, divided by repeated multiplicity products where applicable | [अङ्कपाश](../research/COMBINATORICS.md) |
| Unordered choices | descending product / ascending product; GSS OCR provisional | [गणितसारसङ्ग्रह](../research/GANITASARASANGRAHA.md) |
| उद्दिष्ट | one + successive doubled weights at L positions | [छन्दोगणित](../research/PROSODY_MATHEMATICS.md) |
| नष्ट | even row → L, halve; odd → G, add one and halve | same |
| सङ्ख्या | repeated doubling of one | same |
| गुणोत्तर | a(r^n−1)/(r−1), constant ratio case separately derived | [लीलावती](../research/LILAVATI_ADDITIONAL_MATH.md) |
| Inverse progression | a=S/n−(n−1)d/2 | same |
| Circle | C=d × ratio; separate profiles 3927/1250 and 22/7 | same |
| Globe | A=Cd/4, surface=4A, volume=surface×d/6 | same |
| Chord | c=2root(s(d−s)); d=c²/(4s)+s | same |
| Brick count | area×height / single brick volume | same |

## Additional independent लीलावती rules

[Detailed source passages, examples and domains](../research/LILAVATI_STUDY.md).

| Rule | Source | Formula |
|---|---|---|
| वर्ग — square by chosen offset | [parikarma 9](../research/LILAVATI_STUDY.md#lil-study-parikarma-9) | `(u+v)^2=u^2+2uv+v^2; n²=(n−e)(n+e)+e²` |
| भागानुबन्ध / भागापवाह | [fractions 17–18](../research/LILAVATI_STUDY.md#lil-study-fractions-17-18) | `v=a/b; share=c/d; v_new=a(d+c)/(bd) with signed c` |
| व्यस्तविधि — inverse operations | [reverse 23–24](../research/LILAVATI_STUDY.md#lil-study-reverse-23-24) | `v←v−a, v+a, v/a, va, √v, v² or v/(1+c/d), according to the forward operation` |
| इष्टकर्म — chosen trial | [ishta 25](../research/LILAVATI_STUDY.md#lil-study-ishta-25) | `x=x0 y/y0` |
| वर्गसंक्रमण — recover from differences | [sankramana 26](../research/LILAVATI_STUDY.md#lil-study-sankramana-26) | `s=(a²−b²)/d; a=(s+d)/2; b=(s−d)/2` |
| मूलगुणक — quantity and its root | [mulagunaka 31](../research/LILAVATI_STUDY.md#lil-study-mulagunaka-31) | `u²+cu=v; (u+c/2)²=v+c²/4; x=u²` |
| त्रैराशिक — three quantities | [proportion 33](../research/LILAVATI_STUDY.md#lil-study-proportion-33) | `f_new=f×i/p; inverse f_new=f×p/i` |
| व्यस्तत्रैराशिक — inverse proportion | [proportion 34](../research/LILAVATI_STUDY.md#lil-study-proportion-34) | `p f=i f_new` |
| पञ्चराशिकादि — compound proportion | [proportion 35](../research/LILAVATI_STUDY.md#lil-study-proportion-35) | `f_new=f×Π(i/p)direct×Π(p/i)inverse` |
| प्रक्षेपक — proportional allocation | [mishra unnumbered-after-36](../research/LILAVATI_STUDY.md#lil-study-mishra-unnumbered-after-36) | `s_i=T w_i/Σw` |
| वापीपरिपूर्ति — simultaneous filling | [mishra 40](../research/LILAVATI_STUDY.md#lil-study-mishra-40) | `T=1/(Σ1/t_i)` |
| सुवर्ण — mixing two grades | [suvarna 46](../research/LILAVATI_STUDY.md#lil-study-suvarna-46) | `w_low:w_high=(high−target):(target−low)` |
| सङ्कलितैक्य — sum of successive sums | [shredhi 50](../research/LILAVATI_STUDY.md#lil-study-shredhi-50) | `S=n(n+1)/2; A=S(n+2)/3` |
| जात्यत्रिभुज — construction of three sides | [kshetra 7](../research/LILAVATI_STUDY.md#lil-study-kshetra-7) | `(2pq)²+(p²−q²)²=(p²+q²)²` |
| आबाधा / लम्ब — triangle measurement | [kshetra 16–17](../research/LILAVATI_STUDY.md#lil-study-kshetra-16-17) | `x=(b²+l²−r²)/(2b); y=b−x; h²=l²−x²; area²=b²h²/4` |
| चतुर्भुज — limit of side-only area rules | [kshetra 18–19](../research/LILAVATI_STUDY.md#lil-study-kshetra-18-19) | `Triangle: A²=s(s−a)(s−b)(s−c), derived with fourth side zero; general quadrilateral: underdetermined` |
| स्थूलजीवा — direct approximate chord | [kshetra 47 (arc rule)](../research/LILAVATI_STUDY.md#lil-study-kshetra-47-arc-rule) | `P=a(C−a); chord=4DP/(5C²/4−P)` |
| खात — excavation and pointed volume | [khata 50–51](../research/LILAVATI_STUDY.md#lil-study-khata-50-51) | `V=h[wl+uv+(w+u)(l+v)]/6` |
| छाया — lamp shadow | [chaya unnumbered-before-59](../research/LILAVATI_STUDY.md#lil-study-chaya-unnumbered-before-59) | `s=h d/(H−h)` |
| दीपौच्च — recover lamp height | [chaya 59](../research/LILAVATI_STUDY.md#lil-study-chaya-59) | `H=h+h d/s` |


## लीलावती opening arithmetic supplement

See [loci 1–54](../research/lilavati/OPENING_LOCUS_AUDIT.md) for formulas, conditions and examples, including the independent multiplication layouts, reduced common-denominator operation and successive remainder calculation. Zero-denominator expressions are separately documented as textual forms.


---

## Integrated manual-cycle formulas (01–07)

The complete supplement below is also available as [LILAVATI_CYCLE_FORMULAS.md](LILAVATI_CYCLE_FORMULAS.md).

This supplement records the actual integrated arithmetic and preserves the distinction between root text, eligible supplementary commentary, and editorial derivation or domain restriction. Continuous locus numbering follows the worker dossiers. Exact expressions and approximations remain separate; no modern mathematical rule is adopted as textual authority. The original reports include worked examples, Sanskrit phrases, source links, and the unresolved variants. See [all cycle reports](../research/lilavati/RESEARCH_CYCLE_INDEX.md) and [public implementation register](IMPLEMENTATION_REGISTER.md).

## 01–02 · छायाव्यवहार and fractional arithmetic

[Cycle 01 shadow report](../shared/dossiers/lilavati-cycles/cycle-01-manual/B-manual-20261127.md) · [Cycle 02 report](../shared/dossiers/lilavati-cycles/cycle-02/B-ondemand-02.md) · [Source](../src/lilavati_two_shadow.py) · [Tests](../tests/test_manual_shadow_cycles.py).

| Locus / rule | Native arithmetic realization | Callable / scope |
|---|---|---|
| 37–42 भिन्नपरिकर्म | Common denominator, addition/subtraction, product and divisor exchange | Existing fraction routines; see [general API](GENERAL_MATH_API.md) |
| 232–233 छायान्तर | `S=e√(1+4h²/(d²−e²)); s1=(S−d)/2; s2=(S+d)/2; K=Sd/e; k1=(K−e)/2; k2=(K+e)/2` | `shadow_pair`; d>e>0; nonnegative shadows, exact rational branch; h=12 in root, variable h derived |
| 234–238 छाया | `s=gb/(H−g); H=g+gb/s` | `lamp_shadow`, `lamp_height`; common units, lamp higher than gnomon |
| 239–240 दीपौच्च | `d=abs(s2−s1); T_i=t s_i/d; H=g T_i/s_i; b_i=T_i−s_i` | `two_shadow_height`; same ray and positive unequal shadows, t is tip separation |
| 45–47 शून्यपरिकर्म | Retained-multiplier sequence described in text/commentary | Textual profile only; no unrestricted zero-division API |
| 48–50 व्यस्तविधि | Reverse operations in reverse order | Existing `reverse_operations`; principal admissible branch, no unrestricted inverse |

![Two-shadow construction](../assets/images/two-shadow.svg)

Original examples: shadow pair `(7/2,45/2,25/2,51/2)` for differences 19,13; lamp height 156 for gnomon 12, shadows 8,12 and tip separation 52.

## 03 · वर्गकर्म and स्थिरकुट्टक

[Square constructions](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md) · [Integer procedures](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md) · [Square code](../src/lilavati_square_constructions.py) · [Integer code](../src/lilavati_kuttaka_variants.py) · [Tests](../tests/test_cycle03.py).

| Locus | Formula / operation | Callable / domain |
|---|---|---|
| 51–54 इष्टकर्म | `x=t v/f(t)` | Existing `ishta_scale`; only proportional procedure, nonzero f(t) |
| 60 | `a=(8t²−1)/(2t); b=a²/2+1` | `square_pair_first`; t>0, 8t²>1 |
| 61 | `a=1; b=t+1/(2t)` | `square_pair_second`; t>0 |
| 63 | `a=8t³; b=8t⁴+1` | `square_pair_third`; t>0 |
| 248–249 अपवर्तन | For reduced `Ax+C=By`, divide A,C by d, B,C/d by e; solve `(A/d)x'+C/(de)=(B/e)y'`; restore `x=e x', y=d y'`, normalize together | `pair_cancel`; common divisibility and selected cancellation profiles |
| 250 | `Ax−C=By` via `(B−x,A−y)` from positive offset solution | `complement_subtraction`; C≥0 |
| 252–255 | `C=sign(C)(qB+r)`; solve signed r, restore quotient by `sign(C)q` | `offset_reduction` |
| 257 | Unit-offset solution scaled by absolute reduced offset, then joint period reduction | `fixed_unit` |
| 256 | `(x,y)→(x+t B,y+t A)` with A,B reduced by common divisor | `shift_family` |

All three square constructions satisfy `b²±a²−1` rational-square conditions on the API domain. They are constructions, not a prime generator. Original integer equation `100x+90=63y` yields `(18,30)` through four cancellation routes.

![Cancellation paths](../assets/images/kuttaka-cancellation.svg)

## 04 · मूलगुणक, unit subdivisions and combined remainders

[Worker A](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md) · [Worker B](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md) · [Source audit](../shared/dossiers/lilavati-cycles/cycle-04/S-ondemand-04.md) · [Code](../src/lilavati_root_and_remainder.py) · [Tests](../tests/test_cycle04.py).

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 65–66 | `sx+c√x=v; u=√x; (u+c/(2s))²=v/s+c²/(4s²)` | `scaled_root_quantity`; s≠0; admissible rational roots; all-branches policy editorial |
| 74–76 | Extract whole part q; multiply remainder by next native subdivision radix; repeat | `source_unit_parts`; exact unit layouts, no modern conversions |
| 258 | Solve `factor*x−r=denominator*q` for each prescribed stage; carry x to next stage | `remainder_unfold`; editorial generic reconstruction, periods retained |
| 259–260 | `(a+b)x−(r+s)=m y`; test both `ax mod m=r` and `bx mod m=s` | `merged_remainder_candidates`; filtering is derived safeguard; summed equation alone may be insufficient |
| 261–270 | Products of successive counts; divide repeated multiplicity products; digit-sum count only when `S<n+9` | Existing [combinatorics](../src/combinatorics.py); boundary extension is validation only |

![Combined remainder candidates](../assets/images/combined-remainders.svg)
![Digit-sum boundary](../assets/images/digit-sum-bound.svg)
![Root construction](../assets/images/root-completion.svg)

Original examples: `7x/8−10√x=6` gives x=144; joint remainders 7 and 14 for multipliers 5 and 10 modulo 63 give x=14 modulo 63, rather than all candidates from the combined equation.

## 05 · Proportion, exchange and quadrilateral geometry

[Worker A](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md) · [Worker B](../shared/dossiers/lilavati-cycles/cycle-05/B-ondemand-05.md) · [Code](../src/lilavati_proportion_and_geometry.py) · [Tests](../tests/test_cycle05.py).

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 79–87 | `f×product(i/p)direct×product(p/i)inverse` | Existing `compound_proportion`; repeated त्रैराशिक |
| 88–89 | `q p b/(a r)` (quantity q, source price p per lot a, target price r per lot b) | `exchanged_quantity` |
| 90–91 | `M PT/(PT+It), M It/(PT+It)` | `split_principal_interest`; proportional accrual, not compounding |
| 92–93 | `w_i=P_i T_i/(I_i t_i); common=M/Σw; portions_i=common w_i` | `equal_interest_allocation`; positive rates and times |
| 178–180 | `p=(b²+l²−r²)/(2b); h²=l²−p²` | `triangle_components`; valid triangle; signed projection |
| 180–183 | `D₂²=(p−q)²+(h+k)²; A=b(h+k)/2` | `quadrilateral_diagonal_exact`; opposite-side triangles, rational heights; no generic side-only formula |
| 184–185 | `p,h²` from triangle on base b−t; diagonals² `(p+t)²+h²,(b−p)²+h²`; area² `((b+t)/2)²h²` | `parallel_side_geometry`; b>t>0 |

![Equal accrual](../assets/images/equal-interest.svg)
![Diagonal reconstruction](../assets/images/diagonal-77-85.svg)

Original examples: 1000 splits into 625 and 375; total 94 splits into 24,28,42 with equal accrual 42/5. Selected diagonal 77 yields second diagonal 85 and area 3234.

## 06 · Mixtures, gems, gold, and special quadrilateral / सूची construction

[Worker A](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md) · [Worker B](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md) · [Source audit](../shared/dossiers/lilavati-cycles/cycle-06/S-ondemand-06.md) · [Code](../src/lilavati_mixtures_and_constructions.py) · [Tests](../tests/test_cycle06.py).

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 94–95 | `T w_i/Σw` | `proportional_shares` |
| 98–100 | `c_i=p_i s_i/q_i; k=budget/Σc; quantities=k s_i; costs=k c_i` | `commodity_bundle` |
| 101–102 | `r_i=N_i−ng; p_i=K/r_i; final=K+gΣp_i` | `equal_gem_values`; positive residuals, K chosen or product of residuals |
| 103–104 | `m=Σm_i; P=Σm_i g_i; grade=P/m` | `gold_grade` |
| 103–105 | `m_final g_final=P` | `refined_gold`; idealized native mathematical model only |
| 106–107 | `g_unknown=((m+u)t−P)/u` | `unknown_gold_grade` |
| 108–109 | `m_unknown=(mt−P)/(g−t)` | `unknown_gold_mass`; g≠t |
| 110–111 | `w_low=k(high−target); w_high=k(target−low)` | `two_gold_weights`; positive scale, strictly interior target |
| 188 | `A=ab+cd; B=ad+bc; C=ac+bd; diagonal²=(BC/A,AC/B)` | `prescribed_diagonal_squares`; specially constructed configuration |
| 189–190 | Right triples `(p,q,h),(r,s,k)` → sides `(rh,pk,sh,qk)`, diagonals `(ps+qr,pr+qs)`, alternate hk | `constructed_quad_from_right_triangles` |
| Commentary p.56 (pp.93–94) | `R²=ABC/[(T−2a)(T−2b)(T−2c)(T−2d)]` | `commentary_circumradius_squared`; eligible commentary-only profile, not arbitrary quadrilateral |
| 193–194 | `P_i=b−o_i; lower_height_i=o_i h_(1−i)/P_(1−i); lower_diagonal_i=o_i D_(1−i)/P_(1−i)` | `sandhi_segments`; interior feet, verified right-triangle lengths |
| 195 | `p=bh/(b−u), q=bk/(b−v); z=pq/(p+q); base parts=(bz/q,bz/p)` | `diagonal_crossing` |
| 196–198 | `w=uk/h; den=w+v; z=bk/den; base parts=(bw/den,bv/den); lengths=(az/h,cz/k)` | `suchi_extension`; extension-apex geometry |

![Gem exchanges](../assets/images/gem-exchange.svg)
![सूची construction](../assets/images/suchi-construction.svg)

Original examples: gems (8,10,100,5) with K=96 produce values (24,16,1,96), equal holdings 233; four gold lots yield mass 20 and grade 12. Right triples (3,4,5) and (5,12,13) yield diagonals 56,63; supplementary circle radius 65/2. The textual interpolation reports and numeric variants are retained in the source audit, not silently resolved.

## 07 · Counting, accumulation, circle, sphere and inverse arc

[Worker A](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md) · [Worker B](../shared/dossiers/lilavati-cycles/cycle-07/B-ondemand-07.md) · [Code](../src/lilavati_series_and_circle.py) · [Tests](../tests/test_cycle07.py).

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 112–116 | `B₀=1; B_r=B_(r−1)(n−r+1)/r` | `selection_row`; all-light at zero, nonempty applications exclude it |
| 117–118 | `S=n(n+1)/2; T=S(n+2)/3` | `accumulated_sums`; zero boundary derived |
| 119–126 | Existing sums of squares/cubes; `L=a+(n−1)d; M=(a+L)/2; total=nM` and reverse rules | Existing `series`, `lilavati_math` |
| 199–203 | `C/D=3927/1250` or `22/7`; `area=CD/4; surface=CD; volume=CD²/6` | Existing `circle_measures`; separate textual profiles |
| 203 | `area=D²×3927/5000` or `D²×11/14`; rough volume `D³/2+(D³/2)/21=11D³/21` | `alternate_area_and_volume`; rough volume independent of area profile |
| 204 | `s=D/2−√[(D²−J²)/4]` | `minor_sagitta`; full chord J, exact Karani representation |
| 206–209 | `side=D×N/120000`; N=(103923,84853,70534,60000,52055,45922,41031) | `polygon_side`; 3–9 sides only |
| 210 | `P=a(C−a); J=4DP/(5C²/4−P)` | Existing `approximate_chord`; full chord; स्थूल |
| 212 | `P=(5C²/4)J/(4D+J); a=C/2−√(C²/4−P)` | `approximate_minor_arc`; inverse of same approximate model; exact symbolic root, no hidden rounding |
| 214–216 | `V=mean(lengths) mean(widths) mean(depths)` | `sampled_excavation_volume`; native estimate, not exact theorem for arbitrary terrain |

![Counting and accumulated sums](../assets/images/selection-and-sums.svg)
![Polygon coefficient profile](../assets/images/polygon-coefficients.svg)
![Forward and inverse chord](../assets/images/circle-arc.svg)

The transmitted seventh chord 226 remains independent from the normalized and rounded-length calculations; do not overwrite the source table. The direct approximate arc and chord rules invert one another for unrounded inputs in their stated domain.

## 08 · Inverse accumulation, four-pāda counts, perpendicular geometry and solid measures

[Full Sanskrit dossier](../research/lilavati/LILAVATI_CYCLE_08.md) · [Early commentary/source audit](../shared/dossiers/lilavati-cycles/cycle-08/S-ondemand-08.md) · [Code](../src/lilavati_progression_and_solids.py) · [Tests](../tests/test_cycle08.py).

| Locus | Native operations and domain | Callable |
|---|---|---|
| 127 | `d=(S/n−a)/((n−1)/2)`; n>1 | Existing `progression_increment` |
| 128–129 | `Q=2dS+(d/2−a)^2; n=(√Q−a+d/2)/d`; positive a,d,S, exact positive integer n | `progression_count` |
| 130–132 | Odd decrement records multiplication, even halving records square; reverse marker execution produces P; `a(P−1)/(r−1)`, r≠1 | Existing `geometric_power`, `geometric_sum`; r=1 separate derived case |
| 131 | Native denomination ratios 16,16,4,20 from niṣka down to varāṭaka | Existing `source_unit_parts` |
| 133–134 | `m=2^n` through native power; counts `(m,m²−m,m⁴−m²)` for stated four-pāda model | `metre_class_counts` |
| 135–136 | `K²=B²+C²`, `C²=K²−B²`, `B²=K²−C²`; positive perpendicular sides | `right_side_root` (exact Karani) |
| 214–216 | Mean of measurements separately, multiply three equalized dimensions | Existing `sampled_excavation_volume` (estimation) |
| 217–218 | `h[wl+uv+(w+u)(l+v)]/6` for corresponding linear dimensions of parallel rectangular sections | Existing `excavation_volume` |
| 217,219 | `V_uniform=Ah; V_pointed=Ah/3` for similar linearly tapering sections | `pointed_excavation` |
| 220–222 | `V=LWH; v=bl×bw×bh/24³; N=V/v; courses=24H/bh` (structure in hasta, bricks in angula) | `brick_course_measure`, volume quotient, not tiling guarantee |

Original examples: 80 yojanas in seven terms starting at 2 gives increment 22/7. For 360 dramma, start 3, increment 2: count 18. The geometric examples yield 2,147,483,646 and 2186. Eight syllabic positions per pāda yield 256, 65,280 and 4,294,901,760 formal patterns. The original tapered excavation gives 490 cubic hastas; square pointed volume 432; circular pointed profiles 1309/10 and 2750/21. Structure 8×5×3 hastas and brick 18×12×3 angulas: volume 120, individual volume 3/64, number 2560, courses 24.

![Inverse progression](../assets/images/progression-count-18.svg)
![Metre classes](../assets/images/metre-classes.svg)
![Excavation areas](../assets/images/excavation-sections.svg)
![Brick courses](../assets/images/brick-courses.svg)

**Evidence boundary:** Commentary pp.74–77 and 98 inspected; reported variants preserved, independent manuscript/proofreading gates remain open. No modern constants or procedures used to replace native calculations.

## Status

Every callable newly supplied by cycles 01–08 is present in the root `src/` directory, with its test files. Existing implementations remain unchanged. See [validation](VALIDATION.md). The formula register is comprehensive for the accessible software snapshot, not a claim that all original Sanskrit rules or examples have been discovered, implemented or collated. The latest scheduled coordinator's underlying artifacts are unavailable and have not been reconstructed from its summary.

## Cycle 09 — जात्य and आसन्नमूल

[Source and worked examples](../research/lilavati/LILAVATI_CYCLE_09.md) · [Native code](../src/lilavati_triangle_constructions.py). The following are separate source-specific arithmetic profiles.

| Locus | Procedure | Formula and condition |
|---|---|---|
| 138 | वर्गयोग, वर्गान्तर | (a−b)²+2ab; (a+b)(a−b) |
| 140 | आसन्नमूल | r/(qk), r approximate integer root of pqk²; p/q ≥ 0, k positive integer; nearest versus floor explicitly chosen |
| 141 | Fixed leg a | k=2at/(t²−1), c=tk−a; t>1 |
| 142 | Fixed leg a | u=a²/t; k=(u−t)/2,c=(u+t)/2; 0<t<a |
| 144 | Fixed hypotenuse c | k=2ct/(t²+1), a=tk−c; t>1 |
| 146 | Alternate fixed hypotenuse | q=2c/(t²+1), k=c−q,a=tq; t>1 |
| 149 | Broken pole | d=b²/S, h=(S−d)/2, c=(S+d)/2; 0<b<S and level ground |

![Fixed leg](../assets/images/cycle09-triangle-fixed-leg.svg)

![Broken bamboo](../assets/images/cycle09-bamboo.svg)

The [derived prime experiment](../research/NUMBER_THEORY_CYCLE_09.md) is a separate comparison/validation investigation and not a historical formula.

## Living subject formula dossiers

[Complete living dossier index and all 272 locus slots](../research/LIVING_DOSSIER_INDEX.md) · [Evidence crosswalk](../data/living_dossier_evidence.csv) · [Commentary and variant audit](../research/collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Number theory (derived experiments separate)](../research/NUMBER_THEORY.md).

This documentation consolidation incorporates the actual available opening and cycle passage studies into permanent topics without changing the native formulas, source readings or master historical ledger. The original cycle archives remain available. See the index for explicitly uncovered loci.

## Cycle 10 — supplementary formula register

| Locus | Original or supplementary procedure | Formula / scope | Callable |
|---|---|---|---|
| 151–152 | स्तम्भ–अहिबिलान्तर | x=(D−h²/D)/2; c=D−x; D>h>0 | `equal_path_meeting` |
| 153–155 | कोटिकर्णान्तर; पद्म | k=(b²/d−d)/2, c=(b²/d+d)/2; 0<d<b | `leg_and_hypotenuse_difference` |
| 156–157 | उड्डीनमान | r=hb/(b+2h); c=h+b−r; h,b>0 | `equal_journey_rise` |
| 158–160 | भुजकोटियोग/अन्तर | auxiliary root of 2c²−v², sum/difference halving; positive rational legs | `legs_from_hypotenuse` |
| 161–162 | अन्योन्यमूलाग्रगसूत्र | h=ab/(a+b); x=aL/(a+b), y=bL/(a+b) | `crossed_cords` |
| 163 | अक्षेत्र | 2 max(sides)<sum(sides); positive straight sides | `admissible_straight_sides` |
| PCL प.53, not root | अर्धयोग | legs=S/2±√(c²/2−S²/4); positive rational legs | `pcl_half_sum_legs` |
| PCL प.50–51 | आसन्नमूल supplements | text and variants inspected, operation unresolved | None (hold) |

[Cycle dossier](../research/lilavati/LILAVATI_CYCLE_10.md).


## Cycle 11 — क्षेत्रफल

| Loci | Native arithmetic realization | Conditions and implementation |
|---|---|---|
| 163–164 | longest side < sum of other sides | Positive lengths; `admissible_straight_sides` |
| 165–168 | p=(b²+l²−r²)/(2b), q=b−p, h²=l²−p², A=bh/2 | Signed segments; `field_triangle` |
| 169–170 | √[s(s−a)(s−b)(s−c)] (triangle); √∏(s−side) (four sides) | Three sides exact; four sides labelled अस्फुट in general; `side_product_area` |
| 172–174 | e²=4a²−d²; A=de/2 | Equal sides and 0<d<2a; `equal_side_diagonals` |
| 173–175 | A=h(b+t)/2 | Parallel sides and common perpendicular; `equal_height_area` |
| 173–174 | A=bh for perpendicular rectangle, diagonal²=b²+h² | `equal_diagonal_rectangle`; perpendicular sides required |

[Cycle 11 dossier](../research/lilavati/LILAVATI_CYCLE_11.md). The recovered worker API explicitly distinguishes स्पष्ट/अस्फुट and checks the parallel-base assertion.


## Cycle 12 — क्रकच, राशि, छाया

| Loci | Native operations | Conditions and output |
|---|---|---|
| 223–224 | (t₀+t₁)Ln/(2×576) | Equal cut paths; linear thickness; square hasta |
| 225–226 | wtn/576 | Equal transverse rectangular cuts; square hasta; price not supplied |
| 227–228 | (C/6)²(C/k) | k=10,11,9; native grain-heap estimate in cubic hasta |
| 229–231 | ((mC)/6)²(mC/k)/m | m=2,4,4/3; wall/inner/outer |
| 237–238 | H=g+gd/s; d=s(H−g)/g | Same length unit, positive shadow, H>g; 236 forward, 238 inverse |

[Detailed source, derivation, examples and variants](../research/lilavati/LILAVATI_CYCLE_12.md).

## Cycle 13 register inventory

[Structural row inventory](../data/cycle13_formula_inventory.csv) indexes the tables above; an explicit callable match is navigation, not certification of historical source equivalence. Exhaustive independent source/formula/example audit remains open. The separately sourced प.50–51 readings remain a hold; प.53 is implemented under commentary-only provenance.

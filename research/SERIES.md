# श्रेढीगणित — Series

[General Sanskrit source corpus](GENERAL_MATHEMATICS.md) · [Research roadmap](MATHEMATICS_ROADMAP.md)

Selected source-based rules; not the complete historical domain.

## श्रेढी — accumulated progression

[Original Sanskrit, translation and lexical notes — AB 2.19](GENERAL_MATHEMATICS.md#general-ab-2-19)

The rule can cover a block after preceding terms. The code exposes the contiguous block by passing its actual first term. Reversing the order pairs each term with a term whose sum is constant, giving the endpoint form independently of the compact wording.

**Formula:** S = n[a+(n−1)d/2] = n(a+last)/2. For p prior terms, a is replaced by a+pd.

**Worked example:** 3,7,11,15,19 sum to 55; mean 11. Starting after two terms gives 11,15,19 with sum 45.

**Implementation:** `src/series.py: progression_sum`.

## वर्गचिति एवं घनचिति

[Original Sanskrit, translation and lexical notes — AB 2.22](GENERAL_MATHEMATICS.md#general-ab-2-22)

For n consecutive integers beginning at one, the three factors are n, n+1 and 2n+1. Subtracting the expression for n−1 leaves n². Similarly the difference between successive squared triangular sums is n³. These are arithmetic derivations, not claims that the verse supplies a particular proof.

**Formula:** Σk² = n(n+1)(2n+1)/6; Σk³ = [n(n+1)/2]².

**Worked example:** n=5: squares 55, cubes 225.

**Implementation:** `src/series.py: square_sum, cube_sum`.

## संवर्ग — pairwise products

[Original Sanskrit, translation and lexical notes — AB 2.23](GENERAL_MATHEMATICS.md#general-ab-2-23)

Expansion of the square of a sum includes each product of distinct terms twice. The subtraction removes each individual square; halving counts each pair once.

**Formula:** Σ(i<j) aᵢaⱼ = ((Σa)²−Σa²)/2.

**Worked example:** 2,3,4: (81−29)/2=26 = 6+8+12.

**Implementation:** `src/series.py: pair_product_sum`.

![Technical construction](../assets/images/progression.svg)



## Cycle 08 research

[Inverse गच्छ recovery and गुणोत्तर validation](lilavati/LILAVATI_CYCLE_08.md).

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Forward and reverse progression, accumulated sums, square/cube totals and odd-decrement/even-halving power procedures are distinct. Inverse count requires an admissible integral term count. Preserve the 575/585 variant and exact calculated result.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [series](../src/series.py) · [lilavati_math](../src/lilavati_math.py) · [lilavati_series_and_circle](../src/lilavati_series_and_circle.py) · [lilavati_progression_and_solids](../src/lilavati_progression_and_solids.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Consolidated formula rows

Copied from the [cycle formula register](../docs/LILAVATI_CYCLE_FORMULAS.md), retaining its source-specific conditions. The Cycle 09 table has a different third-column meaning (formula/condition rather than callable).

**07 · Counting, accumulation, circle, sphere and inverse arc**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 117–118 | `S=n(n+1)/2; T=S(n+2)/3` | `accumulated_sums`; zero boundary derived |
| 119–126 | Existing sums of squares/cubes; `L=a+(n−1)d; M=(a+L)/2; total=nM` and reverse rules | Existing `series`, `lilavati_math` |

**08 · Inverse accumulation, four-pāda counts, perpendicular geometry and solid measures**

| Locus | Native operations and domain | Callable |
|---|---|---|
| 127 | `d=(S/n−a)/((n−1)/2)`; n>1 | Existing `progression_increment` |
| 128–129 | `Q=2dS+(d/2−a)^2; n=(√Q−a+d/2)/d`; positive a,d,S, exact positive integer n | `progression_count` |
| 130–132 | Odd decrement records multiplication, even halving records square; reverse marker execution produces P; `a(P−1)/(r−1)`, r≠1 | Existing `geometric_power`, `geometric_sum`; r=1 separate derived case |
| 131 | Native denomination ratios 16,16,4,20 from niṣka down to varāṭaka | Existing `source_unit_parts` |

### Linked constructions

![progression](../assets/images/progression.svg)

![geometric progression](../assets/images/geometric-progression.svg)

![progression count 18](../assets/images/progression-count-18.svg)

![selection and sums](../assets/images/selection-and-sums.svg)

### Sanskrit locus studies, examples and reasoning

<a id="living-07-lil-117"></a>
#### LIL-117 — संकलित and संकलितैक्य · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 117. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ:** पद number of terms; सङ्कलित successive accumulated total; सङ्कलितैक्य sum of those totals. Working rule: halve the number of terms, multiply by that number plus one; then multiply that result by the number plus two and divide by three. Sₙ=n(n+1)/2; Tₙ=Sₙ(n+2)/3. Distinguish Tₙ from the square sum. Derived check: Tₙ−Tₙ₋₁=n(n+1)/2 and T₀=0, establishing the recurrence for the cumulative sums. Paramēśvara p.72 describes accumulating each row in succession. `accumulated_sums()` preserves the two outputs.

<a id="living-07-lil-118"></a>
#### LIL-118 — Original nine-term register · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 118. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

For n=1..9 the associated prose lists both columns. Each row reproduced exactly.

| n | संकलित | संकलितैक्य |
|---:|---:|---:|
|1|1|1|
|2|3|4|
|3|6|10|
|4|10|20|
|5|15|35|
|6|21|56|
|7|28|84|
|8|36|120|
|9|45|165|

<a id="living-07-lil-119"></a>
#### LIL-119 — कृतियोग, घनैक्य · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 119. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ:** कृति square; घन cube; ऐक्य aggregate. Multiply संकलित by twice the term count plus one, divide by three for the squares. Square the संकलित for cubes. Uₙ=Sₙ(2n+1)/3, Vₙ=Sₙ². Derived verification: consecutive differences Uₙ−Uₙ₋₁=n² and Vₙ−Vₙ₋₁=n³. Existing `square_sum` and `cube_sum` APIs suffice; not a new prime test or new rule for generating primes. Paramēśvara pp.72–73 corroborates the procedures.

<a id="living-07-lil-120"></a>
#### LIL-120 — Original square and cube registers · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 120. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

| n | Square sum | Cube sum |
|---:|---:|---:|
|1|1|1|
|2|5|9|
|3|14|36|
|4|30|100|
|5|55|225|
|6|91|441|
|7|140|784|
|8|204|1296|
|9|285|2025|

All values reproduced by the existing native procedures and independent finite sums, including the four sums in LIL-117–120 for 301 input counts.

<a id="living-07-lil-121"></a>
#### LIL-121 — Last, middle and accumulated amount · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 121. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ:** मुख first term; चय increment; पद or गच्छ term count; अन्त्यधन final term; मध्यधन middle amount; सर्वधन total. For first a, increment d, count n: L=a+(n−1)d; M=(a+L)/2; S=nM. Pair first and last, next and penultimate: each paired sum is a+L. For an even count the middle is the average of the two central terms, not a term at an invented integer position. Early commentary p.73 explicitly explains the even-count case. Existing `progression_sum()` retained.

<a id="living-07-lil-122"></a>
#### LIL-122 — Fifteen days of donations · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 122. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Original inputs a=4 द्रम्म, d=5, n=15. Last 74, middle 39, total **585**. The electronic associated prose reads 575; preserve this value as the transmitted electronic annotation, not the adopted result. A previous source-worker report provisionally read handwritten 585, but that image was not newly inspected in this cycle. The arithmetic independently proves 39×15=585. Do not assign the electronic error to any manuscript without inspection.

<a id="living-07-lil-123"></a>
#### LIL-123 — Even count · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 123. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

First 7, increment 5, eight terms. Last 42, middle 49/2, total 196. The two central terms 22 and 27 average to 49/2. The associated prose explicitly addresses the absence of one central day; this agrees with the early commentary p.73.

<a id="living-07-lil-124"></a>
#### LIL-124 — Recover मुख · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 124. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Working rule: divide the total by गच्छ and subtract half of (n−1) times चय. a=S/n−(n−1)d/2. This reverses the arithmetic in LIL-121. For positive n the first term is determined; `progression_first()` already implements this. Commentary p.74 explains the intermediate मध्यधन.

<a id="living-07-lil-125"></a>
#### LIL-125 — Original reverse example · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 125. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Total 105, count 7, increment 3. Middle=15, subtract 9 to obtain first=6; last=24. Verify 7×15=105. All quantities retained exactly.

<a id="living-07-lil-126"></a>
#### LIL-126 — Recover चय · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 126. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Working rule: divide the total by count, subtract the first term, divide by half the count diminished by one: d=(S/n−a)/((n−1)/2). n≥2 required to determine a unique increment; with n=1 the data cannot determine it. Contextual example LIL-127 (not counted as a new reviewed target): first daily distance 2, total distance 80, count 7. d=22/7; last=146/7; middle=80/7. Existing `progression_increment()` retained. All three directions of the progression operation checked against 1,900 independently constructed integer progressions.

<a id="living-08-lil-127"></a>
#### LIL-127 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/A-ondemand-08.md); continuous locus 127. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> प्रथममगमदह्ना योजने यो जनेशस्तदनु ननु कयासौ ब्रूहि यातोऽध्ववृद्ध्या ।
> अरिकरिहरणार्थं योजनानामशीत्या रिपुनगरमवाप्तः सप्तरात्रेण धीमन् ॥

**पदार्थ / पदच्छेद:** प्रथमम् — initially; अह्ना — in a day; योजने — two yojanas (dual); अध्ववृद्ध्या — increase in travel distance; अशीत्या — with eighty; सप्तरात्रेण — in seven nights. **प्रक्रियार्थ:** The ruler travels two yojanas on the first day and reaches the destination eighty yojanas away in seven days; find the regular daily increment. The reference to the hostile city is the narrative setting, not a mathematical condition.

**अनुवाद:** A ruler first travelled two yojanas in a day. Tell by what regular increase in distance he travelled, reaching the enemy's city eighty yojanas away in seven nights.

**भावार्थ:** The unknown is चय, not the total. The mean daily distance is 80/7; subtract the initial 2 and divide by half of the count diminished by one. The context assumes a constant increment and the count is the number of daily terms.

**गणित:** `d=(80/7−2)/3=22/7`; final distance `2+6×22/7=146/7`. The exact sum of the seven daily quantities is 80. No conversion of योजन is made. The already implemented `progression_increment` is reused; commentary p.74 confirms the dual and the fractional result.

<a id="living-08-lil-128"></a>
#### LIL-128 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/A-ondemand-08.md); continuous locus 128. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> श्रेढीफलादुत्तरलोचनघ्नाच्चयार्धवक्त्रान्तरवर्गयुक्तात् ।
> मूलं मुखोनं चयखण्डयुक्तं चयोद्धृतं गच्छमुदाहरन्ति ॥

**पदार्थ:** श्रेढीफल — aggregate; उत्तर — increment; लोचन — two eyes, encoding two; चयार्ध — half increment; वक्त्र/मुख — initial amount; अन्तरवर्ग — square of difference; मूल — root; गच्छ — term count.

**अनुवाद:** Multiply the total of the progression by twice its increment and add the square of the difference between half the increment and the initial term. Take the root, diminish it by the initial term, add half the increment, and divide by the increment; this is the count.

**भावार्थ and गणित:** Given `S,a,d`, first set `b=d/2`; compute `Q=2dS+(b−a)^2`; then `n=(√Q−a+b)/d`. This is a native reconstruction in the order of operations of the verse. For the executable profile, `S,a,d>0` and n must be a positive integer. The square-root step is evaluated with the existing native integer extraction on numerator and denominator; no decimal approximation is imposed.

**उपपत्ति (editorial derivation):** From the earlier source rule `S=n[a+(n−1)d/2]`, multiplying by `2d` gives `2dS=(dn)^2+2dn(a−d/2)`. Completing the square gives `2dS+(a−d/2)^2=(dn+a−d/2)^2`. For positive first term, increment and integral n≥1 the latter linear quantity is positive, so the prescribed root restores n uniquely. The commentary p.74 explains the square relationship and gives a supplementary formulation (प.49); this derivation does not claim its editorial algebraic notation is a quotation.

**Implementation:** `progression_count()` in [cycle 08 source](../shared/dossiers/lilavati-cycles/cycle-08/src/lilavati_progression_and_solids.py). Constant or decreasing rows are outside the newly implemented source-specific contract. A non-square discriminant or fractional count is explicitly rejected, not rounded.

![Inverse term-count construction](../shared/dossiers/lilavati-cycles/cycle-08/assets/progression-count-18.svg)

<a id="living-08-lil-129"></a>
#### LIL-129 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/A-ondemand-08.md); continuous locus 129. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> द्रम्मत्रयं यः प्रथमेऽह्नि दत्त्वा दातुं प्रवृत्तो द्विचयेन तेन ।
> शतत्रयं षष्ट्यधिकं द्विजेभ्यो दत्तं कियद्भिर्दिवसैर्वदाशु ॥

**पदार्थ:** द्रम्मत्रय — three dramma; द्विचय — increment two; षष्ट्यधिकशतत्रय — 360; दिवस — day. **अनुवाद:** Having given three dramma on the first day and continuing to give with an increment of two, in how many days did he give 360 to the recipients?

**उदाहरण:** `S=360, a=3, d=2`. Half increment 1, difference from first term −2, square 4. Twice the increment times total 1440; radicand 1444. Root 38; `(38−3+1)/2=18`. The final term is 37 and the middle amount 20; their original layout agrees with `18×20=360`. The example checks both count and total.

<a id="living-08-lil-130"></a>
#### LIL-130 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/A-ondemand-08.md); continuous locus 130. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> विषमे गच्छे व्येके गुणकः स्थाप्यः समेऽर्धिते वर्गः ।
> गच्छक्षयान्तमन्त्याद्व्यस्तं गुणवर्गजं फलं यत्तत् ।
> व्येकं व्येकगुणोद्धृतमादिगुणं स्याद्गुणोत्तरे गणितम् ॥

**पदार्थ:** विषम — odd; सम — even; व्येक — diminished by one; अर्धित — halved; वर्ग — square; अन्त्याद् व्यस्तम् — from the end in reversed order; गुणोत्तर — multiplicative progression.

**अनुवाद:** When the count is odd, subtract one and place a multiplication marker; when even, halve it and place a square marker. Continue until the count is exhausted, and execute the recorded operations in reverse order. Diminish the resulting power by one, divide by the multiplier diminished by one, and multiply by the initial amount to obtain the progression sum.

**गणनाविधि:** To compute the power of multiplier r, repeatedly replace odd n by n−1 and even n by n/2. Record multiplication by r or squaring, respectively. Starting with 1, replay the markers from last to first. The result `P` gives the sum `a(P−1)/(r−1)` for r≠1. The existing constant-row case r=1 is a separately derived software extension. No use of a modern power algorithm as textual authority. The exact `geometric_power` and `geometric_sum` functions already implement this procedure; avoid duplicate code. परमेश्वर pp.75–76 explicitly describes the marker sequence and reverse operations.

<a id="living-08-lil-131"></a>
#### LIL-131 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/A-ondemand-08.md); continuous locus 131. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> पूर्वं वराटकयुगं येन द्विगुणोत्तरं प्रतिज्ञातम् ।
> प्रत्यहमर्थिजनाय स मासे निष्कान्ददाति कति ॥

**पदार्थ:** वराटकयुग — two varāṭakas; द्विगुणोत्तर — twice the previous term; प्रत्यहम् — each day; मास — month; निष्क — native larger currency denomination.

**अनुवाद:** One promises to give two varāṭakas initially, doubling the gift each day. How much, in niṣkas, does he give in a month?

**उदाहरण:** The source prose uses 30 days. `2(2^30−1)/(2−1)=2147483646` varāṭakas. Native unit ratios (LIL-2) are 20 varāṭakas per kākiṇī, 4 kākiṇīs per paṇa, 16 paṇas per dramma, 16 drammas per niṣka. Decompose with successive remainders: 104857 निष्क, 9 द्रम्म, 9 पण, 2 काकिणी, 6 वराटक. No modern currency equivalence is inferred. The existing `source_unit_parts` independently recovers the exact layout.

<a id="living-08-lil-132"></a>
#### LIL-132 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/A-ondemand-08.md); continuous locus 132. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> आदिर्द्विकं सखे वृद्धिः प्रत्यहं त्रिगुणोत्तरा ।
> गच्छः सप्तदिनं यत्र गणितं तत्र किं वद ॥

**पदार्थ:** आदिः — initial amount; त्रिगुणोत्तरा — tripling; सप्तदिन — seven days; गणितम् — aggregate. **अनुवाद:** With an initial amount of two and each succeeding daily amount three times the preceding one, tell the total for seven days.

**उदाहरण:** `2+6+18+54+162+486+1458=2186`, or `2(3^7−1)/(3−1)=2186`. The sum and power procedures are checked separately.

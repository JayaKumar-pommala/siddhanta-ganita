# अङ्कपाश — arrangements and selections

Original Sanskrit is primary. Eligible pre-1500 CE Sanskrit commentary supplements it; 1500–1600 and uncertain compositions are on hold; post-1600 reference only. Modern notation is an editorial representation of the arithmetic; modern methods are isolated to comparison and validation. All translations here are independent working renderings, not a critical edition. Textually stated, derived, and engineering decisions remain distinct. No new direct manuscript transcriptions or early commentary collation are claimed. OCR is not frozen as a verified reading. Sanskrit public-domain root passages only are reproduced, not modern commentary or translations.

![Technical diagram](../assets/images/ankapasha.svg)

<a id="advanced-lil-ankapasha-76"></a>
### लीलावती — ankapasha 76 — Fixed distinct digits and total

**मूलपाठः** (as retrieved; witness-local numbering)

> स्थानान्तमेकादिचयाङ्कघातः संख्याविभेदा नियतैः स्युरङ्कैः ।
> भक्तोऽङ्कमित्याऽङ्कसमासनिघ्नः स्थानेषु युक्तो मितिसंयुतिः स्यात् ॥७६॥

**पदविभाग / पदार्थ (selected):** स्थानान्त — up to number of places; एकादिचय — succession from one; घात — product; अङ्कसमास — sum of digits.

**अनुवादः — working translation:** The product of successive integers beginning with one up to the number of places gives the numerical arrangements of fixed distinct digits. Divided by the number of digits and multiplied by their sum, the result placed in all places gives the sum of arrangements.

**भावार्थः / प्रक्रियार्थः:** Each digit occurs equally often at every place. Count arrangements and multiply the aggregate digit occupancy by the positional values. Leading zero is excluded in this executable profile.

**गणितसूत्रम् / derived notation:** N=1×2×…×n; sum=(N/n)(sum of digits)(1+10+…+10^(n−1)).

**उदाहरणम्:** 3,9,8: six arrangements; total 4440.

**Implementation:** src/combinatorics.py: fixed_digit_count, fixed_digit_sum

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic लीलावती ३ numbering 76; UoH typed edition gives 261. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-ankapasha-77"></a>
### लीलावती — ankapasha 77 — Repeated digits

**मूलपाठः** (as retrieved; witness-local numbering)

> यावत् स्थानेषु तुल्याऽङ्कास्तद्भेदैस्तु पृथक् कृतैः ।
> प्राग्भेदा विहृता भेदास्तत् संख्यैक्यं च पूर्व्ववत् ॥७७॥

**पदविभाग / पदार्थ (selected):** तुल्याङ्क — equal digits; प्राग्भेद — earlier count; विहृत — divided; संख्यैक्य — sum.

**अनुवादः — working translation:** For each group of equal digits divide the earlier arrangement count by its separately computed number of arrangements; their total value is computed as before.

**भावार्थः / प्रक्रियार्थः:** Swapping equal symbols does not generate a different row. Divide once per multiplicity group; counting and place occupancy remain separate.

**गणितसूत्रम् / derived notation:** N=n!/(m1! m2! …), factorial notation here shorthand for successive product.

**उदाहरणम्:** 1,1,2,2 → six distinct numbers, total 9999.

**Implementation:** src/combinatorics.py: fixed_digit_count, fixed_digit_sum

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic witness 77; UoH typed edition 264. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-ankapasha-unnumbered-before-78"></a>
### लीलावती — ankapasha unnumbered-before-78 — Different digits chosen from an inventory

**मूलपाठः** (as retrieved; witness-local numbering)

> स्थानान्तमेकापचितान्तिमाङ्क-घातोऽसमाङ्कैश्च मितिप्रभेदाः ।

**पदविभाग / पदार्थ (selected):** एकापचित — decreasing by one; अन्तिमाङ्क — last/upper digit; असमाङ्क — unequal digits; घात — product.

**अनुवादः — working translation:** The product beginning at the largest allowed digit and decreasing by one up to the number of places gives the arrangements of distinct digits.

**भावार्थः / प्रक्रियार्थः:** For each successive place one option is removed. This counts ordered arrangements, not unordered choices. The example specifies six places excluding zero.

**गणितसूत्रम् / derived notation:** P(n,r)=n(n−1)…(n−r+1).

**उदाहरणम्:** 9×8×7×6×5×4=60480.

**Implementation:** src/combinatorics.py: arrangement_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Unnumbered half-verse in electronic witness; UoH typed edition 266. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-ankapasha-78"></a>
### लीलावती — ankapasha 78 — Fixed digit sum

**मूलपाठः** (as retrieved; witness-local numbering)

> निरेकमङ्कैक्यमिदं निरेकस्थानान्तमेकापचितं विभक्तम् ।
> रूपादिभिस्तन्निहतेः समाः स्युः संख्याविभेदाः नियतेऽङ्कयोगे ॥७८॥

**पदविभाग / पदार्थ (selected):** निरेक — less one; अङ्कैक्य — digit total; स्थान — places; रूपादि — integers starting one.

**अनुवादः — working translation:** Decrease the digit sum by one, and write successive decreasing values up to one fewer than the places. Divide by successive integers beginning with one; the product gives the number of arrangements with prescribed digit sum.

**भावार्थः / प्रक्रियार्थः:** The positive digits split a total into ordered nonempty parts. There are total−1 internal gaps and places−1 cuts. The following verse states the bound ensuring the decimal digit cap is not exceeded.

**गणितसूत्रम् / derived notation:** C(total−1,places−1).

**उदाहरणम्:** Total 13, five places: 12×11×10×9/(1×2×3×4)=495.

**Implementation:** src/combinatorics.py: positive_digit_sum_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-ankapasha-79"></a>
### लीलावती — ankapasha 79 — Validity bound

**मूलपाठः** (as retrieved; witness-local numbering)

> नवान्वितस्थानक-संख्यकाया ऊनेऽङ्कयोगे कथितं तु वेद्यम् ।
> संक्षिप्तमुक्तं पृथुताभयेन नान्तोऽस्ति यस्माद् गणितार्णवस्य ॥७९॥

**पदविभाग / पदार्थ (selected):** नवान्वित — augmented by nine; ऊन — less; अङ्कयोग — digit sum; गणितार्णव — ocean of mathematics.

**अनुवादः — working translation:** The stated rule is to be known when the digit sum is less than the number of places plus nine. It is stated briefly to avoid excessive length, for the ocean of mathematics has no end.

**भावार्थः / प्रक्रियार्थः:** If each digit is at least one, the largest possible single digit is total−places+1. The bound keeps it at most nine. Beyond the bound the simple rule counts inadmissible digits.

**गणितसूत्रम् / derived notation:** places≤total<places+9.

**उदाहरणम्:** For five places, 13 is admitted, 14 rejected by this profile.

**Implementation:** src/combinatorics.py: positive_digit_sum_count

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.


## Count versus total

The fixed-digit arrangement profile assumes nonzero digits. For 3,9,8 the six distinct arrangements are 398,389,938,983,839,893; sum 4440. For repeated 1,1,2,2 the six rows sum to 9999. For six choices from nine distinct digits, the order matters and 60480 is not the unordered selection count.

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Keep counts distinct from sums of arrangements. Count empty selections only where specified; the positive digit-sum rule has the explicit bound S < n+9. The extension beyond the bound is independent validation.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [combinatorics](../src/combinatorics.py) · [lilavati_series_and_circle](../src/lilavati_series_and_circle.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Consolidated formula rows

Copied from the [cycle formula register](../docs/LILAVATI_CYCLE_FORMULAS.md), retaining its source-specific conditions. The Cycle 09 table has a different third-column meaning (formula/condition rather than callable).

**04 · मूलगुणक, unit subdivisions and combined remainders**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 261–270 | Products of successive counts; divide repeated multiplicity products; digit-sum count only when `S<n+9` | Existing [combinatorics](../src/combinatorics.py); boundary extension is validation only |

**07 · Counting, accumulation, circle, sphere and inverse arc**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 112–116 | `B₀=1; B_r=B_(r−1)(n−r+1)/r` | `selection_row`; all-light at zero, nonempty applications exclude it |

### Linked constructions

![ankapasha](../assets/images/ankapasha.svg)

![choice count](../assets/images/choice-count.svg)

![digit sum bound](../assets/images/digit-sum-bound.svg)

![selection and sums](../assets/images/selection-and-sums.svg)

### Sanskrit locus studies, examples and reasoning

<a id="living-07-lil-112"></a>
#### LIL-112 — Descending and ascending rows · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 112. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ:** अङ्क numbers; व्यस्त reverse order; भाज्य divide; गुणन multiply. Arrange n through 1 against 1 through n; successively multiply the quotient of corresponding entries into the preceding result. In notation, B₀=1 and Bᵣ=Bᵣ₋₁(n−r+1)/r. The next two verses state applications. The actual rule is not an enumeration of ordered arrangements. Reasoning (derived): choosing an additional item from the n−r+1 unused items of a choice of r−1 counts each r-item choice r times, so divide by r. This proves the operation without assuming a modern named counting formula as textual authority. See `selection_row()`.

<a id="living-07-lil-113"></a>
#### LIL-113 — Common procedure · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 113. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ:** भेद distinctions; साधारण common; छन्दश्चिति collection of metrical patterns. Successive results count the groups having one, two, three and further selected characteristics. Paramēśvara p.71 explains the same calculation applies to गुरु counts and taste selections. Index zero in the software is the all-light case shown in 115, not a claim that the positive-choice sequence starts at zero in the original verse.

<a id="living-07-lil-114"></a>
#### LIL-114 — Applications beyond metre · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 114. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Working translation: the counting method also applies to architectural varieties (मूषावहन, खण्डमेरु) and to combinations of tastes in medicine; details are omitted to avoid excessive length. These examples make the mathematical procedure general. No independent reconstruction of architecture or medical doctrine is asserted. The precise architectural sense of मूषा is retained as a lexical research question.

<a id="living-07-lil-115"></a>
#### LIL-115 — छन्दश्चिति original example · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 115. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The example asks for the total variations and the separate groups of गुरु counts in one pāda of the stated six-position model. Rows n=6: 1,6,15,20,15,6,1, total 64. The associated prose explicitly uses four six-position pādas and gives 16,777,216 patterns for 24 positions. This is the particular prosodic counting model in this passage; do not silently substitute the familiar Vedic three-pāda description of Gāyatrī. The total can be generated by summing the native row, or independently verified by doubling per position. The zero-guru case is one, so the sum differs from the nonempty taste problem. [Diagram](../shared/dossiers/lilavati-cycles/cycle-07/assets/selection-and-sums.svg).

<a id="living-07-lil-116"></a>
#### LIL-116 — Eight and six distinct characteristics · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 116. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Two examples apply the same rule to eight architectural choices and six tastes. For eight, positive choice counts 8,28,56,70,56,28,8,1 sum to 255. For six, 6,15,20,15,6,1 sum to 63. Neither includes the empty choice. Treat all choices as distinct; no repetitions or taste dosages are counted. This is counting mathematics, not medical advice. Associated prose marks the end of मिश्रव्यवहार and beginning of श्रेढीव्यवहार. The tests independently enumerate binary choices at sizes 0–12.

<a id="living-04-lil-261"></a>
#### LIL-261 — नियताङ्क and स्थान · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 261. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Fixed distinct digits in n places: multiply 1 through n to obtain count C; multiply C by digit sum and divide by n; enter that contribution in every place to obtain the sum of all arrangements. In symbols, C=product(1..n), place contribution W=C*sum(digits)/n, total W*(1+10+...+10^(n−1)). Reasoning: each digit appears in each position equally often by exchanging positions; there is a successive product through (n−1) for each specified digit, namely (n−1)! (notation editorial). Native code already implements this using repeated products and exact rationals. Commentary p.109 gives same rule; p.110 explains entering the result into the unit, tens, hundreds positions.

<a id="living-04-lil-262"></a>
#### LIL-262 — three original arrangement examples · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 262. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

2,8: count 2, sum 110 (28+82). 3,9,8: count 6, sum 4440. Digits 2 through 9: 8 places, count 40320, digit sum 44, contribution per place 221760, total 2463999975360. All were independently enumerated (40,320 in the largest example). Commentary p.110 and electronic prose report the third total. Existing code preserved.

<a id="living-04-lil-263"></a>
#### LIL-263 — मूर्तिभेद · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 263. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The problem counts arrangements of ten distinct emblems in ten hands, and four in four hands. Counts 1×…×10=3628800 and 1×2×3×4=24. Mathematical assumption: hands are distinguished, all emblems are distinct, each occurs once. This is not an enumeration of religious images in history. Commentary pp.110–111 supports the counts.

<a id="living-04-lil-264"></a>
#### LIL-264 — तुल्याङ्क · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 264. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

For repeated equal digits, divide the prior distinct-label count by each equal group's arrangement count. For multiplicities m_i, C=n!/(product m_i!) in editorial notation. Relabelling identical digits creates duplicate representations, so each actual arrangement has exactly product m_i! labelled preimages. The total follows the same equal-position contribution rule. Commentary p.111 describes multiple separate repeated-digit groups and their product. Existing `fixed_digit_count` and `fixed_digit_sum` suffice.

<a id="living-04-lil-265"></a>
#### LIL-265 — repeated-digit numerical examples · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 265. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

(2,2,1,1): 24/(2×2)=6, sum 9999. (4,8,5,5,5): 120/6=20; contribution 20×27/5=108; total 1199988. Both lists from the root-text prose have exactly the expected count and sum; verified independently by generating all permutations and removing duplicates in validation only. University typed root prose lines 2762–2769 supports these values. Commentary p.111 gives the multiplicity argument, with a printed numeral field that merits a separate visual check (see source report). No silent normalization of printed commentary.

<a id="living-04-lil-266"></a>
#### LIL-266 — असमाङ्क · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 266. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

For a fixed number of places occupied by distinct digits chosen from the permitted inventory, multiply successively decreasing available counts. With n available and r places, C=n(n−1)…(n−r+1). Here the original next example excludes zero and uses nine digits. Commentary p.112 explains the decreasing choices. General inventory support in `arrangement_count` is an editorial generalization of the operation, not a new textual domain.

<a id="living-04-lil-267"></a>
#### LIL-267 — स्थानषट्कस्थितैः · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 267. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Six distinct nonzero digits: 9×8×7×6×5×4=60480. Root-text prose and University typed root text agree; compare commentary printed p.112, which appears to have an inconsistent numeral in parentheses (source report). All 60,480 ordered selections may be independently enumerated in validation; the native computation does not require generating them.

<a id="living-04-lil-268"></a>
#### LIL-268 — नियते अङ्कयोगे · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 268. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

For a fixed sum S and k places, reduce S by one and set k−1 successive decreasing numbers; divide by 1,2,…,k−1 respectively and multiply. Thus C=product_{i=1..k−1}(S−i)/i. This counts positive digit arrangements only in the stated bound (next verse). Derived reasoning: represent S units as a row and choose k−1 separating gaps among S−1 to make k positive parts. This is an editorial combinatorial proof, not a claim of a historical separator illustration. If S<k there are no positive arrangements. Existing `positive_digit_sum_count` uses exact successive products. Commentary p.112 describes the product rule.

<a id="living-04-lil-269"></a>
#### LIL-269 — नवान्वितस्थानक · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 269. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The condition is S<k+9; the work is intentionally concise because mathematics has no end. Reason: when S≤k+8, even the largest possible positive part, S−(k−1), is ≤9. At S=k+9, parts of 10 become possible in the unrestricted count and must be excluded. This is a mathematical proof of the stated bound, not a claim that the text gives the proof in this notation. The code rejects values beyond the stated bound, rather than silently importing a different counting rule. See [digit-sum boundary diagram](../shared/dossiers/lilavati-cycles/cycle-04/assets/digit-sum-bound.svg). Printed p.113 provides an alternate reading in apparatus footnote 590; this is kept separately pending careful transcription.

<a id="living-04-lil-270"></a>
#### LIL-270 — पञ्चस्थान, sum 13 · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 270. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

k=5, S=13: (12×11×10×9)/(1×2×3×4)=495. Since 13<14, all five positive parts are single decimal digits. At sum 14 unrestricted count is 715; five invalid arrangements contain a 10 and four 1s, leaving 710. This last number is an editorial independent boundary test, not a new Līlāvatī rule. Complete enumeration of 1..9 digits for lengths one through five validates the existing textual procedure within its bound. Root-text numerical prose and University typed root text lines 2806–2816 give 495; the early commentary print p.113 appears to have a discrepant numeric annotation. See source audit.

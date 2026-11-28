# कुट्टक — integer equations

Original Sanskrit is primary. Eligible pre-1500 CE Sanskrit commentary supplements it; 1500–1600 and uncertain compositions are on hold; post-1600 reference only. Modern notation is an editorial representation of the arithmetic; modern methods are isolated to comparison and validation. All translations here are independent working renderings, not a critical edition. Textually stated, derived, and engineering decisions remain distinct. No new direct manuscript transcriptions or early commentary collation are claimed. OCR is not frozen as a verified reading. Sanskrit public-domain root passages only are reproduced, not modern commentary or translations.

![Technical diagram](../assets/images/kuttaka-ladder.svg)

<a id="advanced-lil-kuttaka-63"></a>
### लीलावती — kuttaka 63 — Common divisor and feasibility

**मूलपाठः** (as retrieved; witness-local numbering)

> भाज्यो हारः क्षेपकश्चापवर्त्त्यः केनाऽप्यादौ सम्भवे कुट्टकार्थम् ।
> येनच्छिन्नौ भाज्य हारौ न तेन क्षेपकश्चेद् दुष्टमुद्दिष्टमेव ॥६३॥

**पदविभाग / पदार्थ (selected):** भाज्य — dividend; हार — divisor; क्षेपक — added quantity; अपवर्त्य — reduce by a common divisor; दुष्ट — unsatisfiable specification.

**अनुवादः — working translation:** For कुट्टक, reduce the dividend, divisor and offset by a common factor if possible. If the offset is not divisible by the factor dividing the dividend and divisor, the proposed problem is defective.

**भावार्थः / प्रक्रियार्थः:** A shared divisor of both coefficients necessarily divides their difference or sum of multiples. This is a feasibility test before constructing a multiplier. Rejection is mathematical, not a failure of search.

**गणितसूत्रम् / derived notation:** a x + c = b y; if g divides both a,b but not c, no integer pair exists.

**उदाहरणम्:** 6x+5=9y is impossible because 3 does not divide 5.

**Implementation:** src/kuttaka.py: kuttaka

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-kuttaka-64"></a>
### लीलावती — kuttaka 64 — Mutual division

**मूलपाठः** (as retrieved; witness-local numbering)

> परस्परं भाजितयोर्ययोर्यः शेषस्तयोः स्यादपवर्त्तनं सः ।
> तेनापवर्त्तेन विभाजितौ यौ तौ भाज्यहारौ दृढसंज्ञितौ स्तः ॥६४॥

**पदविभाग / पदार्थ (selected):** परस्परम् — mutually; शेष — remainder; अपवर्तन — common divisor; दृढ — reduced quantities.

**अनुवादः — working translation:** The remainder reached through mutual division of the two is their common divisor. Divided by it, dividend and divisor receive the designation दृढ.

**भावार्थः / प्रक्रियार्थः:** Repeat division using the previous divisor and remainder until the final nonzero remainder. The reduced pair has no shared factor other than unity. The text is read together with the following instruction.

**गणितसूत्रम् / derived notation:** (a,b) → (b, a mod b); A=a/g, B=b/g.

**उदाहरणम्:** 221,195 → 195,26 → 26,13 → 13,0; reduce to 17,15.

**Implementation:** src/kuttaka.py: mutual_divisor

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-kuttaka-65"></a>
### लीलावती — kuttaka 65 — Quotient ladder

**मूलपाठः** (as retrieved; witness-local numbering)

> मिथौ भजेत्तौ दृढ भाज्य हारौ यावद् विभाज्ये भवतीह रूपम् ।
> फलान्यधोऽधस्तदधो निवेश्यः क्षेपस्तथान्ते खमुपान्तिमेन ॥६५॥

**पदविभाग / पदार्थ (selected):** मिथः — mutually; रूपम् — one; फलानि — quotients; अधोऽधः — one below another; खम् — zero.

**अनुवादः — working translation:** Mutually divide the reduced dividend and divisor until unity is reached. Write the quotients one below another; beneath them set the offset, and finally zero, with the penultimate [entry used in the next operation].

**भावार्थः / प्रक्रियार्थः:** The quotient stack is a finite representation of the division history. Stop before the final division by unity in the implementation; verse 66 describes how to rebuild the quantities.

**गणितसूत्रम् / derived notation:** For A=17,B=15,C=5, stack is [1,7,5,0].

**उदाहरणम्:** 17=1×15+2; 15=7×2+1.

**Implementation:** src/kuttaka.py: kuttaka

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-kuttaka-66"></a>
### लीलावती — kuttaka 66 — Rebuild the pair

**मूलपाठः** (as retrieved; witness-local numbering)

> स्वोर्द्धे हतेऽन्त्येन युते तदन्त्यं त्यजेन्मुहुः स्यादिति राशियुग्मम् ।
> ऊर्ध्वो विभाज्येन दृढेन तष्टः फलं गुणः स्यादधरो हरेण ॥६६॥

**पदविभाग / पदार्थ (selected):** ऊर्ध्व — above; अन्त्य — last; राशियुग्म — pair of quantities; तष्ट — reduced remainder; गुण — multiplier.

**अनुवादः — working translation:** Multiply the upper entry by its relevant neighbor and add the last; discard the last, repeatedly, until a pair remains. Reduce the upper by the reduced dividend and the lower by the divisor to obtain quotient and multiplier.

**भावार्थः / प्रक्रियार्थः:** The ascending operation uses the same quotients in reverse order. The stack representation stores (upper,lower) and does not silently swap their mathematical roles.

**गणितसूत्रम् / derived notation:** (u,v) ← (q u+v,u).

**उदाहरणम्:** (5,0) → (35,5) → (40,35); reduce to quotient 6, multiplier 5.

**Implementation:** src/kuttaka.py: kuttaka

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.


<a id="advanced-lil-kuttaka-67"></a>
### लीलावती — kuttaka 67 — Parity reversal

**मूलपाठः** (as retrieved; witness-local numbering)

> एवं तदैवात्र यदा समास्ताः स्युर्लब्धयश्चेद् विषमास्तदानीम् ।
> यथागतौ लब्धिगुणौ विशोध्यौ स्वतक्षणाच्छेषमितौ तु तौ स्तः ॥६७॥

**पदविभाग / पदार्थ (selected):** सम — even; विषम — odd; लब्धि — quotient; गुण — multiplier; विशोध्य — subtract.

**अनुवादः — working translation:** This holds directly when the number of quotients is even; if odd, subtract the obtained quotient and multiplier from their respective reducing quantities to obtain the required remainders.

**भावार्थः / प्रक्रियार्थः:** Parity controls the sign of the reconstructed offset. Software normalization uses the equivalent least nonnegative remainder and recomputes the exact quotient. It also supports signed offsets.

**गणितसूत्रम् / derived notation:** x ≡ v (even) or −v (odd) modulo B.

**उदाहरणम्:** 7x+1=3y: ladder [2], raw multiplier 1, reversed multiplier 2, quotient 5.

**Implementation:** src/kuttaka.py: kuttaka

**Source and evidence:** [Sanskrit witness](https://sa.wikisource.org/wiki/लीलावती_३); Electronic root reading; selected lexical notes are editorial, not critical. No new eligible commentary or direct handwritten folio verified.


## उपपत्ति and solution family

The quotient recurrence reverses each mutual-division equation. Once the common divisor g divides the offset, a reduced pair A,B has no shared divisor. The returned pair satisfies A x+C=B y. All pairs are (x+tB,y+tA), for integer t. Normalizing x to 0…B−1 yields the least nonnegative multiplier. For 221x+65=195y the full family is (5+15t,6+17t).

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Mutual division, signed offsets, quotient/parity, cancellations and स्थिरकुट्टक form separate profiles. Combined remainder candidates require rechecking both original conditions; this safeguard is derived rather than quoted.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [kuttaka](../src/kuttaka.py) · [lilavati_kuttaka_variants](../src/lilavati_kuttaka_variants.py) · [lilavati_root_and_remainder](../src/lilavati_root_and_remainder.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Consolidated formula rows

Copied from the [cycle formula register](../docs/LILAVATI_CYCLE_FORMULAS.md), retaining its source-specific conditions. The Cycle 09 table has a different third-column meaning (formula/condition rather than callable).

**03 · वर्गकर्म and स्थिरकुट्टक**

| Locus | Formula / operation | Callable / domain |
|---|---|---|
| 248–249 अपवर्तन | For reduced `Ax+C=By`, divide A,C by d, B,C/d by e; solve `(A/d)x'+C/(de)=(B/e)y'`; restore `x=e x', y=d y'`, normalize together | `pair_cancel`; common divisibility and selected cancellation profiles |
| 250 | `Ax−C=By` via `(B−x,A−y)` from positive offset solution | `complement_subtraction`; C≥0 |
| 252–255 | `C=sign(C)(qB+r)`; solve signed r, restore quotient by `sign(C)q` | `offset_reduction` |
| 257 | Unit-offset solution scaled by absolute reduced offset, then joint period reduction | `fixed_unit` |
| 256 | `(x,y)→(x+t B,y+t A)` with A,B reduced by common divisor | `shift_family` |

**04 · मूलगुणक, unit subdivisions and combined remainders**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 258 | Solve `factor*x−r=denominator*q` for each prescribed stage; carry x to next stage | `remainder_unfold`; editorial generic reconstruction, periods retained |
| 259–260 | `(a+b)x−(r+s)=m y`; test both `ax mod m=r` and `bx mod m=s` | `merged_remainder_candidates`; filtering is derived safeguard; summed equation alone may be insufficient |

### Linked constructions

![kuttaka ladder](../assets/images/kuttaka-ladder.svg)

![kuttaka cancellation](../assets/images/kuttaka-cancellation.svg)

![combined remainders](../assets/images/combined-remainders.svg)

### Sanskrit locus studies, examples and reasoning

<a id="living-02-lil-242"></a>
#### LIL-242 — admissibility of कुट्टक · Cycle 02

**Evidence:** [Cycle 02 — original report](../shared/dossiers/lilavati-cycles/cycle-02/B-ondemand-02.md); continuous locus 242. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

भाज्य = initial dividend a, हार = divisor b, क्षेपक = signed additive quantity c, अपवर्तन = common cancellation, दुष्ट = inadmissible problem. If a common divisor of a and b does not divide c, no integer solution exists. For a*x+c=b*y, subtraction gives c=b*y-a*x and every common divisor must divide c. The printed commentary p.104 introduces this as finding the multiplier yielding division without remainder. No generalized modern solver used.

<a id="living-02-lil-243"></a>
#### LIL-243 — mutual division · Cycle 02

**Evidence:** [Cycle 02 — original report](../shared/dossiers/lilavati-cycles/cycle-02/B-ondemand-02.md); continuous locus 243. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

दृढ = reduced, परस्परभाजन = repeated mutual division, शेष = remainder. Common divisibility is preserved by replacing a pair (u,v) with (v,u-qv), since each common divisor divides their difference and the original u is recovered by addition. The last nonzero remainder supplies the common divisor. Divide all quantities by it, if permitted; reduced dividend and divisor are coprime. Existing `src/kuttaka.py::mutual_divisor` supplies the native computation.

<a id="living-02-lil-244"></a>
#### LIL-244–246 — quotient ladder and parity · Cycle 02

**Evidence:** [Cycle 02 — original report](../shared/dossiers/lilavati-cycles/cycle-02/B-ondemand-02.md); continuous locus 244–246. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

फलानि अधः अधः = place quotients in descending order, क्षेप then zero below them; उपान्तिम = penultimate entry; तष्ट = remainder/reduction. Ascend by multiplying the upper entry by the bottom-adjacent entry, adding the last entry, and dropping the latter, repeatedly. Reduction uses the respective reduced quantities; odd quotient-count requires complementary residues. The existing API tracks the quotients and ascent independently. The proof of the parity operation uses each step's remainder equation: exchanging two successive entries reverses the sign of the residual relation; the accumulated reversal is odd/even with the number of quotient steps. The normalized multiplier is verified against the original divisibility equation; all integer solutions are obtained by adding reduced b and a to multiplier and quotient respectively. No new claims of textual proof or linguistic proofreading.

<a id="living-02-lil-247"></a>
#### LIL-247 — original quotient ladder · Cycle 02

**Evidence:** [Cycle 02 — original report](../shared/dossiers/lilavati-cycles/cycle-02/B-ondemand-02.md); continuous locus 247. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

221,195,65 divide by 13 → 17,15,5. Quotients 1,7, then bottom entries 5,0. Ascent gives (40,35); reduction yields quotient 6 and multiplier 5. Verify 221×5+65=195×6=1170. General family x=5+15t, y=6+17t. The existing module already implements this rule; test rather than duplicate it. A new API implementation is unnecessary. `check_cycle.py` exhaustively validates a bounded grid including inadmissible examples, using explicit enumeration as independent check.

<a id="living-03-lil-248"></a>
#### LIL-248 — pairwise अपवर्तन · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md); continuous locus 248. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** युति — additive offset; भाज्य — dividend; भाजक — divisor; समपवर्तित — cancelled by a common factor. **Translation:** the multiplier obtained by the कुट्टक rule remains the multiplier when the additive offset and dividend are cancelled together; when the offset and divisor are cancelled, the resulting multiplier must be multiplied by the cancellation factor. **Procedure and proof:** after all-common cancellation, gcd(A,B)=1. If d divides A and C, solve (A/d)x+C/d=B y′; restore y=d y′. If e divides B and C, solve A x′+C/e=(B/e)y; restore x=e x′. These preserve the equation exactly; coprime reduced coefficients ensure the corresponding divisibility of the recovered variable. The two cancellations may be applied in sequence with explicit restoration. Commentary p.106 explains the separate reductions and the need to restore the multiplier or quotient correctly. Greatest common divisor is an implementation choice; valid smaller cancellation factors are not forbidden. `pair_cancel`.

<a id="living-03-lil-249"></a>
#### LIL-249 — one problem, four procedures · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md); continuous locus 249. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Translation:** find the multiplier of 100 so that, after adding or removing 90, division by 63 leaves no remainder. The additive case is solved directly or by three reduced layouts. Original numerical prose gives:

| Route | Reduced a,b,c | Reduced x,y | Restored x,y |
|---|---|---|---|
| Direct | 100,63,90 | 18,30 | 18,30 |
| Dividend and offset ÷10 | 10,63,9 | 18,3 | 18,30 |
| Divisor and offset ÷9 | 100,7,10 | 2,30 | 18,30 |
| Both in sequence | 10,7,1 | 2,3 | 18,30 |

All satisfy 100×18+90=63×30=1890. See [the restoration diagram](../shared/dossiers/lilavati-cycles/cycle-03/assets/kuttaka-cancellation.svg). The subtractive case follows in 250. The UoH electronic layout contains an inconsistent क्षेप annotation at the end of p.258 (10 in a preliminary line versus 90 in the full numerical layout); preserve the source discrepancy as an annotation candidate, not a root variant. The index and actual stated problem support 90.

<a id="living-03-lil-250"></a>
#### LIL-250 — change addition to subtraction · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md); continuous locus 250. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Key terms:** योगज — obtained for addition; वियोगज — obtained for subtraction; तक्षण — respective modulus/period. **Translation:** subtract the addition-derived multiplier and quotient from their respective periods to obtain the subtraction-derived pair. From Ax+C=By, A(B−x)−C=B(A−y). For example (18,30)→(45,70) for 100x−90=63y. The periods are B and A after common cancellation. If x=0, the complementary representative B is valid but can be shifted to 0 by the same period adjustment on both variables. Commentary p.106–107 explicitly explains complementing both, not just the multiplier. `complement_subtraction`.

<a id="living-03-lil-251"></a>
#### LIL-251 — second addition/subtraction example · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md); continuous locus 251. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Translation:** find separately the multiplier of sixty so that adding or removing sixteen gives a quantity exactly divisible by thirteen. Addition: x=11,y=52. Subtraction: x=2,y=8. Check 660+16=676=13×52 and 120−16=104=13×8. The quoted numerical prose contains an intermediate parity-dependent pair; the final results are not interchanged. Both verified.

<a id="living-03-lil-252"></a>
#### LIL-252 — coupled reduction and offset division · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md); continuous locus 252. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** गुणलब्ध्योः — of multiplier and quotient; समं — equal; हरतष्ट — reduced by divisor; धनक्षेप — positive offset; शुद्धि — subtractive quantity. **Translation:** use the same reduction count in the two quantities; when the positive offset has been reduced by the divisor, obtain multiplier and quotient as before, adding the quotient from offset division to the resulting quotient; in subtraction remove that amount. Commentary p.107 (local 150) explains explicitly that the same multiple of each respective period must be subtracted. This prevents a common implementation error: from (23,46) in the equation 5x+23=3y, subtract seven copies of (3,5) to obtain (2,11). Independent residues (2,1) would violate the equation. With |C|=qB+r, first solve Ax±r=B y′, then y=y′±q. `offset_reduction` and shared `_normalize`.

<a id="living-03-lil-253"></a>
#### LIL-253 — original large-offset example · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md); continuous locus 253. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Translation:** determine the multiplier of five for which adding or subtracting twenty-three leaves no remainder on division by three. 23=7×3+2. Solve plus two: (2,4); restore y=4+7=11. Solve minus two: (1,1); restore y=1−7=−6. Thus the signed pair for subtraction is (1,−6), with positive solution (7,4) obtained by adding two periods (3,5). The root numerical prose explicitly includes the negative quotient and subsequent positive adjustment. This is not a contradictory arithmetic result. Check 5×2+23=33; 5×7−23=12.

<a id="living-03-lil-254"></a>
#### LIL-254 — zero or divisible offset · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md); continuous locus 254. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** क्षेपाभाव — absence of offset; हरोद्धृत — divided by divisor; शून्य — zero. **Translation:** if the offset is absent or exactly divisible by the divisor, take zero as the multiplier and the offset divided by the divisor as the quotient. Verify x=0, y=c/b. This is a zero multiplier in a divisible integer equation, not a division by zero. Commentary p.107 local 151 confirms the distinction.

<a id="living-03-lil-255"></a>
#### LIL-255 — original zero-offset examples · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md); continuous locus 255. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Translation:** find a multiplier of five such that adding zero, or sixty-five, yields a quantity divisible by thirteen. With c=0: (0,0),(13,5),(26,10). With c=65: (0,5),(13,10),(26,15). Source explicitly accepts zero and also gives positive alternatives. No need to force a positive multiplier in the normalization function.

<a id="living-03-lil-256"></a>
#### LIL-256 — many solution pairs · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md); continuous locus 256. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** इष्टाहत — multiplied by a chosen quantity; स्वस्वहर — each respective divisor/period. **Translation:** add the desired multiple of the respective periods to multiplier and quotient to obtain many such pairs. For a reduced equation, (x+B t,y+A t) is a solution for integer t; direct substitution verifies the property. The formula is editorial notation for the source rule. Existing `KuttakaResult` exposes both periods; new `shift_family` supplies a separate explicit operation. Commentary p.107 local 153 names the procedure.

<a id="living-03-lil-257"></a>
#### LIL-257 — स्थिरकुट्टक · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/B-ondemand-03.md); continuous locus 257. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** रूपक्षेप — unit addition; रूपविशुद्धि — unit subtraction; अभीप्सित — desired; स्वहारतष्ट — reduction by own respective periods. **Translation:** obtain multiplier and quotient for a unit addition or unit subtraction; multiply both by the desired offset magnitude, and reduce by their respective periods. Commentary p.107 local 154 and p.108 explicitly treats this as reusing the unit procedure, with proportional scaling. The matched subtraction counts must remain equal, as established in 252. For 17x+1=15y the pair (7,8) gives for offset +5 the scaled pair (35,40) and reduced pair (5,6). For 17x−1=15y the pair (8,9), scaling by five gives (40,45), reduced to (10,11). The same base ladder is used; no modular inverse library replaces it. New `fixed_unit` function. The subsequent astronomical application at 258 is left for later contextual study rather than making it the project priority.

<a id="living-04-lil-258"></a>
#### LIL-258 — विकलावशेष and the remainder ladder · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 258. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The text applies कुट्टक to reverse successive subdivisions: use the remainder as शुद्धि (subtracting offset), 60 as भाज्य, terrestrial days as हार; the quotient gives the unit at the current level and multiplier supplies the remainder for the next. Repeat with 60, 30, 12, then the supplied revolution parameter. It also describes related intercalary and lost-day applications. The mathematical core is the repeated equation f*x−r=M*q, without requiring a new planetary model. If f and M share a divisor, multiple residue representatives or no solution may occur; branch and range selection require additional evidence. New `remainder_unfold` is explicitly only a least-residue mathematical demonstration preserving periods, not a full inverse of historical astronomy. Commentary p.108 explains this chain and points to other examples rather than presenting them here. No dates or planetary constants introduced.

<a id="living-04-lil-259"></a>
#### LIL-259 — संशलिष्टकुट्टक · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 259. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** एक हर — same divisor; गुणैक्य — sum of multipliers; अग्रैक्य — sum of remainders. Where two multipliers differ but divisor is common, use their sum as dividend and sum of remainders as offset (with subtraction sign for remainder equations). Given a*x≡r and b*x≡s modulo M, the derived combined equation is (a+b)x≡r+s. Summation follows directly from the Sanskrit instruction, but converse need not hold. The native combined solution is kept, then independently checked against the two original conditions. The filter is editorial validation, not asserted to be an extra Sanskrit rule. Commentary pp.108–109 discusses same divisor and same unknown; different divisors are referred to a different method, not introduced here. See [candidate filter diagram](../shared/dossiers/lilavati-cycles/cycle-04/assets/combined-remainders.svg).

<a id="living-04-lil-260"></a>
#### LIL-260 — original example · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/B-ondemand-04.md); continuous locus 260. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Multipliers 5 and 10, divisor 63, remainders 7 and 14. Summed equation 15x−21=63y gives x=14, period 21. In one original modulus cycle candidates 14,35,56 have pairs of remainders (7,14),(49,35),(28,56). Only 14 satisfies both. Therefore all positive solutions x=14+63t with t≥0, and 14 is the text's example result. Distinction: the sum of raw remainders may exceed divisor; the exact summed offset is used, without silently changing the original values. Test `merged_remainder_candidates` exhaustively against direct enumeration for small positive integers.

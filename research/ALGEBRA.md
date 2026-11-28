# बीजगणित — Elementary algebra

[General Sanskrit source corpus](GENERAL_MATHEMATICS.md) · [Research roadmap](MATHEMATICS_ROADMAP.md)

Selected source-based rules; not the complete historical domain.

## संवर्ग और अन्तर — two unknown magnitudes

[Original Sanskrit, translation and lexical notes — AB 2.24](GENERAL_MATHEMATICS.md#general-ab-2-24)

The sum of two magnitudes has square equal to four times their product plus the square of their difference. Once the sum is known, the halves give the two factors. This kernel returns exact rational results only.

**Formula:** t²=4P+D²; x=(t+D)/2; y=(t−D)/2.

**Worked example:** Product 48, difference 2: t²=196, t=14, factors 8 and 6.

**Implementation:** `src/algebra.py: product_difference`.

## त्रैराशिक — proportional procedure

[Original Sanskrit, translation and lexical notes — AB 2.26](GENERAL_MATHEMATICS.md#general-ab-2-26)

Keep the three roles distinct: प्रमाण fixes the reference quantity, फल states its corresponding result, and इच्छा is the target quantity. The procedure presumes a constant proportional relation.

**Formula:** इच्छाफल = फल × इच्छा / प्रमाण.

**Worked example:** If 5 measures cost 12, 8 measures cost 96/5.

**Implementation:** `src/algebra.py: rule_of_three`.

## सङ्क्रमण — sum and difference

[Original Sanskrit, translation and lexical notes — BSS 18.36](GENERAL_MATHEMATICS.md#general-bss-18-36)

The first case determines two quantities from their sum and difference. The second first recovers the sum by factoring the difference of squares and requires a nonzero difference. The implementation directly covers the first case.

**Formula:** x=(S+D)/2; y=(S−D)/2. If D≠0, S=(x²−y²)/D.

**Worked example:** S=14,D=2 gives 8,6. With square difference 28 and D=2, the same sum is recovered.

**Implementation:** `src/algebra.py: sum_difference`.

## एकवर्णसमीकरण — equal expressions

[Original Sanskrit, translation and lexical notes — BSS 18.43](GENERAL_MATHEMATICS.md#general-bss-18-43)

Only the linear first clause is implemented: moving terms from equal expressions leaves a single coefficient of the unknown. The second clause concerns arranging terms for further equation solving and does not by itself establish the full quadratic procedure.

**Formula:** a x+b=c x+d ⇒ x=(d−b)/(a−c), a≠c.

**Worked example:** 3x+2=x+10 → x=4. Equal coefficients are explicitly classified.

**Implementation:** `src/algebra.py: linear_equal (first clause)`.

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Reverse operations, trial scaling, sum/difference and three square constructions, and scaled-root equations are kept separate. Trial scaling assumes proportionality; root extraction must respect the chosen branch and stated domain.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [algebra](../src/algebra.py) · [lilavati_procedures](../src/lilavati_procedures.py) · [lilavati_square_constructions](../src/lilavati_square_constructions.py) · [lilavati_root_and_remainder](../src/lilavati_root_and_remainder.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Consolidated formula rows

Copied from the [cycle formula register](../docs/LILAVATI_CYCLE_FORMULAS.md), retaining its source-specific conditions. The Cycle 09 table has a different third-column meaning (formula/condition rather than callable).

**01–02 · छायाव्यवहार and fractional arithmetic**

| Locus / rule | Native arithmetic realization | Callable / scope |
|---|---|---|
| 48–50 व्यस्तविधि | Reverse operations in reverse order | Existing `reverse_operations`; principal admissible branch, no unrestricted inverse |

**03 · वर्गकर्म and स्थिरकुट्टक**

| Locus | Formula / operation | Callable / domain |
|---|---|---|
| 51–54 इष्टकर्म | `x=t v/f(t)` | Existing `ishta_scale`; only proportional procedure, nonzero f(t) |
| 60 | `a=(8t²−1)/(2t); b=a²/2+1` | `square_pair_first`; t>0, 8t²>1 |
| 61 | `a=1; b=t+1/(2t)` | `square_pair_second`; t>0 |
| 63 | `a=8t³; b=8t⁴+1` | `square_pair_third`; t>0 |

**04 · मूलगुणक, unit subdivisions and combined remainders**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 65–66 | `sx+c√x=v; u=√x; (u+c/(2s))²=v/s+c²/(4s²)` | `scaled_root_quantity`; s≠0; admissible rational roots; all-branches policy editorial |

### Linked constructions

![lilavati reverse](../assets/images/lilavati-reverse.svg)

![root completion](../assets/images/root-completion.svg)

### Sanskrit locus studies, examples and reasoning

<a id="living-opening-lil-048"></a>
#### LIL-048 — Inverse procedure · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 048. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 232–233; index Lil_48, lines 225–226.

**मूलपाठः — Working Sanskrit reading**

> छेदं गुणं गुणं च्छेदं वर्गं मूलं पदं कृतिम् । ऋणं स्वं स्वमृणं कुर्याद् दृश्ये राशिप्रसिद्धये ॥

**अनुवादः — Translation**

Exchange division with multiplication, square with root and negative with positive, to recover a quantity from the observed result.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

व्यस्तविधि reverses the order of operations. Inversion of square in this API restricts to the nonnegative rational branch and does not claim general uniqueness.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-02-lil-048"></a>
#### LIL-048 — व्यस्तविधि · Cycle 02

**Evidence:** [Cycle 02 — original report](../shared/dossiers/lilavati-cycles/cycle-02/A-ondemand-02.md); continuous locus 048. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

छेद = divisor, गुण = multiplier, वर्ग = square, मूल/पद = root, ऋण = subtraction here, स्व = addition here. The reverse operation sequence exchanges divide/multiply, square/root and addition/subtraction. परमेश्वर p.47 gives the corresponding inverse actions on the visible result. This is operational inversion, not a license to reverse noninvertible operations. The existing rational implementation `src/lilavati_procedures.py::reverse_operations` explicitly chooses a nonnegative exact root branch. The source itself does not establish all signed or irrational branches.

<a id="living-opening-lil-049"></a>
#### LIL-049 — Inverse self-share · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 049. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 234–235; index Lil_49, lines 228–229.

**मूलपाठः — Working Sanskrit reading**

> अथ स्वांशाधिको ने तु लवाढ्योनो हरो हरः । अंशस्त्वविकृतस्तत्र विलोमे शेषमुक्तवत् ॥

**अनुवादः — Translation**

In reversing a quantity increased or diminished by its own share, use the denominator increased or diminished by the numerator as divisor, with the appropriate numerator unchanged in the fraction rule.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

Undo x(1+a/b) by multiplying result by b/(b+a); b+a must not be zero. W3 spacing अधिको ने noted. Existing reverse_operations.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-02-lil-049"></a>
#### LIL-049 — स्वांशाधिक / स्वांशोन · Cycle 02

**Evidence:** [Cycle 02 — original report](../shared/dossiers/lilavati-cycles/cycle-02/A-ondemand-02.md); continuous locus 049. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

For a quantity increased by its own a/b part, the fractional portion is obtained by dividing the observed quantity by b+a and multiplying by a; for decrease use b-a. Then undo the addition/subtraction respectively. परमेश्वर pp.47–48 explains with three quarters and removal of four fifths: first divide by 7 or 1 to get one elementary part, not three or four parts; multiply to recover the specified portion. Derived check: for original x, observed z=x(b±a)/b; recovered x=zb/(b±a), provided b>0 and b±a is nonzero. This explicitly identifies the scope of the numerator-preserving step. Compare `reverse_operations` self_share branch.

<a id="living-opening-lil-050"></a>
#### LIL-050 — Original inverse example · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 050. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 237–240; index Lil_50, lines 232–234.

**मूलपाठः — Working Sanskrit reading**

> यस्त्रिघ्नस्त्रिभिरन्वितः स्वचरणैर्भक्तस्ततः सप्तभिः स्वत्र्यंशेन विवर्जितः स्वगुणितो हीनो द्विपञ्चाशता । तन्मूलेऽष्टयुते हृते च दशभिर्जातं द्वयं ब्रूहि तं राशिं वेत्सि हि चञ्चलाक्षि विमलां बाले विलोमक्रियाम् ॥

**अनुवादः — Translation**

Triple the unknown, add three quarters of the resulting amount, divide by seven, remove a third, square, subtract 52, extract root, add eight and divide by ten; the result is two. Find the unknown.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

Reverse 2→20→12→144→196→14→21→147→84→28. Scope of the three quarters follows the prose example, not a fraction of the initial number. Test reproduces 28.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-02-lil-050"></a>
#### LIL-050 — original example · Cycle 02

**Evidence:** [Cycle 02 — original report](../shared/dossiers/lilavati-cycles/cycle-02/A-ondemand-02.md); continuous locus 050. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The continuous index gives the operation sequence: ×3, increase by its own three quarters, ÷7, remove its own third, square, subtract 52, take root, add 8, ÷10; visible result 2. The reverse procedure: 2→20→12→144→196→14→21→147→84→28. The forward sequence from 28 reproduces every intermediate value in reverse order. Exact arithmetic checks in `check_cycle.py`. The branch is positive throughout. This is an existing example reverified, not a new numerical record unless the coordinator confirms it is missing.

<a id="living-opening-lil-051"></a>
#### LIL-051 — Chosen trial · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 051. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 242–243; index Lil_51, lines 236–237.

**मूलपाठः — Working Sanskrit reading**

> उद्देशकालापवदिष्टराशिः क्षुण्णो हृतोंऽशै रहितो युतो वा । इष्टाहतं दृष्टमनेन भक्तं राशिर्भवेत् प्रोक्तमितीष्टकर्म ॥

**अनुवादः — Translation**

Operate on a chosen trial quantity as instructed by the problem; multiply the observed result by the trial quantity and divide by the result produced by the trial.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

इष्ट = chosen quantity; दृष्ट = observed result. Applicable to homogeneous operations: if F(t)=ct then x=t·observed/F(t). A nonzero trial result is required. The condition is a derived restriction.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-03-lil-051"></a>
#### LIL-051 — इष्टकर्म · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 051. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Key words / पदार्थ:** उद्देशक — stated problem; इष्ट — chosen quantity; क्षुण्ण — multiplied; हृत — divided; दृष्ट — observed result. **Working translation:** perform on a chosen quantity the prescribed multiplication, division and changes by portions; multiply the given result by that chosen quantity and divide by the obtained trial result. **Procedure:** take t, perform the prescribed chain F(t), then obtain x=tV/F(t). **Scope:** F must be proportional to its input and the trial result must be nonzero. Adding an independent constant generally destroys proportionality; a root or square term likewise need not preserve it. The early commentary p.48 explicitly excludes using this rule indiscriminately when the quantity involves a square/root addition or similar term. The printed appendix has local verse 34, with incipit spelling differing slightly from the electronic text. Do not normalize that spelling silently. Implementation: existing `src/lilavati_procedures.py::ishta_scale`, not a new solver.

<a id="living-opening-lil-052"></a>
#### LIL-052 — Trial example · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 052. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 245–246; index Lil_52, lines 240–242.

**मूलपाठः — Working Sanskrit reading**

> पञ्चघ्नः स्वत्रिभागोनो दशभक्तः समन्वितः । राशित्र्यांशार्द्धपादैःस्यात् कोराशिर्द्यूनसप्ततिः ॥

**अनुवादः — Translation**

Multiply a quantity by five, remove a third of that, divide by ten, add thirds, halves and quarters of the original quantity; result 68.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

Trial 3 gives 15→10→1, then +1+3/2+3/4=17/4. Therefore 3×68/(17/4)=48. Index has variant in prose annotation of one third; retain separately.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-03-lil-052"></a>
#### LIL-052 — original trial example · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 052. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** पञ्चघ्न — fivefold; त्रिभाग — third; अर्ध — half; पाद — fourth. **Translation:** find the quantity which, multiplied by five, diminished by its third, divided by ten and increased by one-third, one-half and one-fourth of the original quantity, gives 68. Choose t=3: 15→10→1; add 1, 3/2 and 3/4, giving 17/4. Scale 3×68/(17/4)=48. The final multiplier is 17/12, so 48×17/12=68. Important distinction: the three final portions refer to the original quantity, not the intermediate 1. Commentary p.48 names the example; appendix local 35. Check in `tests/test_cycle03.py`.

<a id="living-opening-lil-053"></a>
#### LIL-053 — Lotus remainder · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 053. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 247–250; index Lil_53, lines 243–246.

**मूलपाठः — Working Sanskrit reading**

> अमल-कमल-राशेस्त्र्यंशपञ्चांशषष्ठैस्त्रिनयन-हरि-सूर्य्या येन तुर्य्येण चार्या । गुरूपदमथषड्भिः पूजितं शेषपद्मैः सकल-कमल-संख्यां क्षिप्रमाख्याहि तस्य ॥

**अनुवादः — Translation**

A collection of lotuses is apportioned by thirds, fifths, sixths and a quarter to named recipients; six remain for the teacher. Find the total.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

1−1/3−1/5−1/6−1/4=1/20. Total 120. The fractions are of the original total, unlike the successive-remainder problem at 54.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-03-lil-053"></a>
#### LIL-053 — lotus allocation · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 053. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** त्र्यंश/पञ्चांश/षष्ठ — third, fifth, sixth; तुर्य — quarter; शेषपद्म — remaining lotuses. **Translation:** a person worships the three-eyed one, Hari and the Sun with one-third, one-fifth and one-sixth of his lotuses, Āryā with one-quarter, and the teacher's feet with the remaining six; determine the total. Remaining share = 1−(1/3+1/5+1/6+1/4)=1/20. Total=120. Shares 40,24,20,30,6 sum to 120. Commentary p.48 cites the example; printed appendix local 36. This is दृष्यजाति with portions of the original, not successive remainder.

<a id="living-opening-lil-054"></a>
#### LIL-054 — Pilgrimage remainder · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 054. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 252–255; index Lil_54, lines 247–249.

**मूलपाठः — Working Sanskrit reading**

> स्वार्द्धं प्रादात् प्रयागे नवलवयुगलं योऽवशेषाच्च काश्यां । शेषङ्घ्रिं शुल्कहेतोः पथि दशमलवान् षट् च शेषाद्गयायाम् ॥ शिष्टा निष्कत्रिषष्टिर्निजगृहमनयत् तीर्थपान्थः प्रयातस्तस्य द्रव्यप्रमाणं वद यदि भवता शेषजातिः श्रुताऽस्ति ॥

**अनुवादः — Translation**

A pilgrim gave half at Prayāga, two ninths of the remainder at Kāśī, a quarter of the remainder as road expense and six tenths of what remained at Gayā. He returns with 63 niṣkas; find his initial wealth.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

Remaining fraction=(1/2)(7/9)(3/4)(4/10)=7/60, so initial=540 niṣkas. Index prose confirms 540. W3 line 256 contains an added English answer 3780, not a Sanskrit textual reading; it fails substitution. Do not adopt it.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-03-lil-054"></a>
#### LIL-054 — successive remainder · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 054. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** अवशेष — remaining quantity; शुल्क — toll; निष्क — monetary quantity. **Translation:** a pilgrim gives half at Prayāga, two ninths of the remainder at Kāśī, a fourth of what remains on the way, and six tenths of the remainder at Gayā; he returns with 63 निष्क. Find original wealth. Remaining fraction = (1/2)(7/9)(3/4)(4/10)=7/60, so 540. Intermediate 540→270→210→315/2→63. Earlier audit already detected erroneous inserted 3780. Commentary p.48 discusses successive portions, but the appendix on p.130 does not separately list this example; do not fabricate a D reading or infer manuscript absence. Existing `initial_from_remainder` and `ishta_scale` suffice.

<a id="living-03-lil-055"></a>
#### LIL-055 — difference of portions · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 055. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** अलिकुल — group of bees; विश्लेष — difference; त्रिगुण — threefold. **Translation:** one fifth of the bees goes to a kadamba tree, one third to a śilīndhra; three times the difference goes to a kuṭaja; a single bee flies about. Find their number. Share used = 1/5+1/3+3(1/3−1/5)=14/15; one remaining bee implies total 15. Allocations 3,5,6,1. Commentary p.48 names this example, but its local numbering and the appendix differ; match by incipit. No independent new handwritten reading. Arithmetic checked with rational portions.

<a id="living-03-lil-056"></a>
#### LIL-056 — संक्रमण · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 056. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** योग — sum; अन्तर — difference; अर्धित — halved; राशी — two quantities. **Translation:** halve the sum diminished and increased by the difference to obtain the two quantities. **Procedure:** smaller=(S−d)/2; larger=(S+d)/2. Require compatible sum and nonnegative difference for positive quantities; for integers S,d must have the same parity. Derived check: their sum is S and difference d. Commentary p.48 explains setting the sum twice, subtracting from one and adding to the other; appendix local 37. Existing algebra module or exact fractions implement the operation. The root text is a half-verse in the continuous numbering, not a complete standalone metre.

<a id="living-03-lil-057"></a>
#### LIL-057 — example of संक्रमण · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 057. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** सैकशतम् — one hundred plus one; पञ्चविंशति — twenty-five. **Translation:** find two quantities whose sum is 101 and difference is 25. 63 and 38; sum 101, difference 25. Printed appendix local 38. Exact check included in test file.

<a id="living-03-lil-058"></a>
#### LIL-058 — वर्गसंक्रमण · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 058. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** वर्गान्तर — difference of squares; राशिवियोग — difference of quantities. **Translation:** divide the difference of squares by the difference of the quantities to obtain their sum, and obtain the quantities as previously prescribed. **Reasoning:** (a²−b²)=(a−b)(a+b); d≠0 required; with d=0 the two given differences alone cannot determine a unique pair. Commentary p.49 connects the operation to the preceding संक्रमण; appendix local 39. Existing `square_difference_pair` is retained.

<a id="living-03-lil-059"></a>
#### LIL-059 — numerical example · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 059. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Translation:** find the two quantities whose difference is eight and difference of squares is four hundred. Sum=400/8=50; larger 29, smaller 21. Check 841−441=400. Already covered as a selected example; this is a source-crosswalk and fresh numerical check, not necessarily a new child record.

<a id="living-03-lil-060"></a>
#### LIL-060 — प्रथम वर्गकर्म construction · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 060. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** इष्टकृति — square of chosen value; अष्टगुणिता — multiplied by eight; व्येका — reduced by one; दलिता — halved. **Translation:** multiply the square of the chosen quantity by eight, subtract one, halve and divide by the chosen quantity to get one quantity; halve its square and add one to get the other. Set t positive with 8t²>1. a=(8t²−1)/(2t), b=1+a²/2. Both quantities positive and b>a. Then b²−a²−1=(a²/2)²; a²+b²−1=(a/2)²(a²+8). Since a=4t−1/(2t), a²+8=(4t+1/(2t))², so both expressions are squares of rational quantities. This proof is an editorial algebraic expansion of the native recipe, not a claim that the source contains the displayed symbolism. Commentary p.49 gives both construction procedures; appendix local 40 groups this with the next stanza. New `src/lilavati_square_constructions.py::square_pair_first`.

<a id="living-03-lil-061"></a>
#### LIL-061 — second construction · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 061. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** रूप — one; द्विगुण — twice; कृतियुतिवियुती — sum and difference of squares. **Translation:** divide one by twice the chosen quantity, add the chosen quantity, and take one itself as the other quantity; their square sum and difference, each less one, become squares. Let a=1, b=t+1/(2t), t>0. a²+b²−1=b²; b²−a²−1=(t−1/(2t))². Commentary p.49 explains the reciprocal addition and unit second quantity. This is a distinct construction, not a general search algorithm.

<a id="living-03-lil-062"></a>
#### LIL-062 — challenge and examples · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 062. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Translation:** state two quantities whose square sum and square difference diminished by one are root-giving; the poet emphasizes the difficulty even for those skilled in the sixfold algebraic treatment. Numeric prose gives first-method pairs (1,3/2), (7/2,57/8), (31/4,993/32), and second-method pairs (3/2,1), (9/4,1), (19/6,1), (11/6,1). All are reproduced exactly. For (1,3/2), sum-minus-one=9/4 and positive difference-minus-one=1/4, with roots 3/2 and 1/2. Commentary pp.49–50 explains the mathematical challenge; appendix local 41. The phrase about sixfold algebra is contextual; no exhaustive sixfold classification claimed here.

<a id="living-03-lil-063"></a>
#### LIL-063 — third construction · Cycle 03

**Evidence:** [Cycle 03 — original report](../shared/dossiers/lilavati-cycles/cycle-03/A-ondemand-03.md); continuous locus 063. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** वर्गवर्ग — fourth power; घन — cube; अष्टसंगुण — multiplied by eight; सैक — increased by one. **Translation:** multiply the chosen fourth power and cube by eight, add one to the first; the resulting quantities are obtained whether the chosen quantity is whole or fractional. Let b=8t⁴+1, a=8t³, t>0. b²±a²−1=(8t⁴±4t²)² (plus sign for sum, minus sign for difference). Positive b exceeds a because the difference of their squares is at least one. Original examples: t=1/2→(1,3/2), 1→(8,9), 2→(64,129), 3→(216,649). At t=1, 9²+8²−1=144 and 9²−8²−1=16. Commentary p.50 local 42 confirms this procedure; appendix local 42 instead starts the root-quantity rule corresponding to continuous LIL-065. Do not conflate the numbering. New `square_pair_third`.

<a id="living-04-lil-064"></a>
#### LIL-064 — पाटी and बीज · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 064. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** पाटी — arithmetic procedure; बीज — algebra; गूढ — hidden; विमला मतिः — clear understanding. **Meaning:** The author contrasts the apparent obscurity of algebra with the clarity available to the discerning student; arithmetic, proportion, algebra and clear understanding are complementary. The verse-group closes the square constructions. It is not itself a new numerical algorithm; no invented formula or computational example is assigned. Full grammatical analysis remains pending.

<a id="living-04-lil-065"></a>
#### LIL-065 — गुणघ्नमूल · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 065. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** मूल — root; गुणार्ध — half the coefficient; कृति — square; दृश्य — given result. **Procedure:** to the observed result add the square of half the root multiplier. Extract the root, then add half the multiplier for a root-deficient quantity or subtract it for a root-augmented quantity; square the resulting root. For a signed coefficient c, x+c√x=v; u=√x; (u+c/2)²=v+c²/4. Thus u=−c/2±√(v+c²/4). The displayed native branch is the positive square-root branch followed by the sign adjustment. The existing rational solver explicitly examines both admissible nonnegative branches as an editorial software policy. Negative radicands and irrational results are distinguished; no unrestricted radical solver claimed. Commentary printed p.55 explains the half-multiplier square reasoning, with apparatus variants footnotes 265–268. Existing `root_quantity_solutions` retained.

<a id="living-04-lil-066"></a>
#### LIL-066 — यदा लवैश्च · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 066. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** लव, भाग — fractional portion; एकेन भागोनयुतेन — one diminished or increased by the portion. **Meaning:** where the original quantity is also changed by a portion of itself, divide the given result and root coefficient by one diminished/increased by that portion; then apply the preceding rule. Write s*x+c√x=v, with s=1±f. Divide both terms by s (s≠0). Commentary p.56 explains why both visible result and root multiplier are adjusted; footnotes 272–278 report local variants. This is not the proportional trial rule of LIL-051. Implemented as `scaled_root_quantity` using the existing native root procedure. See [root completion diagram](../shared/dossiers/lilavati-cycles/cycle-04/assets/root-completion.svg).

<a id="living-04-lil-067"></a>
#### LIL-067 — मरालकुल · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 067. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** मराल — swan; मूलदल — half the root; युग्म — pair. Seven halves of the flock's square root are on the bank, two remain in water. Solve x−(7/2)√x=2. Half coefficient 7/4; 2+49/16=81/16; root 9/4; add 7/4 ->4; square ->16. Check 14+2=16. The commentary p.57 identifies the example by incipit; exact transcription of its complete passage pending.

<a id="living-04-lil-068"></a>
#### LIL-068 — स्वपदैर्नवभिः · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 068. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** the quantity augmented by nine of its square roots is 1240. Half coefficient 9/2; 1240+81/4=5041/4; root 71/2; subtract 9/2 ->31; square ->961. Check 961+279=1240. Previously selected example; this continuous crosswalk does not imply newly discovered text.

<a id="living-04-lil-069"></a>
#### LIL-069 — हंसकुल · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 069. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Ten times the root of the flock, one eighth of the flock and six remaining swans together account for the flock. Thus (7/8)x−10√x=6. The text's layout divides 6 and 10 by 7/8: 48/7 and 80/7. Applying the preceding rule yields x=144. Check 120+18+6=144. Exact root of normalized discriminant is 44/7; adding 40/7 yields 12. This is a direct worked example of LIL-066.

<a id="living-04-lil-070"></a>
#### LIL-070 — पार्थ example · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 070. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The literary problem from the epic uses half the total, four times its root, and fixed quantities 6+3+1. Thus x/2−4√x=10; normalize to x−8√x=20. Root step √36+4=10; x=100. Check 50+40+10=100. Literary framing is not evidence of a historical event or chronology. Here only the numerical construction is investigated.

<a id="living-04-lil-071"></a>
#### LIL-071 — अलिकुलदलमूल · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 071. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The bee problem involves the root of **half** the total, eight ninths of the total, and two bees. Do not replace √(x/2) with √x/2. Let h=x/2. Then x−8x/9−√(x/2)=2, or h/9−√h/2=1. Apply LIL-066 to h: h−(9/2)√h=9. Half coefficient 9/4; root of 9+81/16 =15/4; add 9/4 ->6; square ->36; double ->72. Check 64+6+2=72. Commentary p.57 explicitly treats the half-quantity first; useful early support for the distinction.

<a id="living-04-lil-072"></a>
#### LIL-072 — अष्टादशभिः स्वमूलैः · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 072. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

A quantity plus eighteen of its roots and one third of itself equals 1200. (4/3)x+18√x=1200; normalize to x+(27/2)√x=900. Add (27/4)² ->15129/16; root 123/4; subtract 27/4 ->24; square ->576. Check 576+432+192=1200.

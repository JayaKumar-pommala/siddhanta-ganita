# त्रैराशिकादि — Direct, inverse and compound proportions

Mathematics-first dossier. See the [research index](RESEARCH_INDEX.md).

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Direct/inverse and compound proportions are distinct from arbitrary nonlinear mappings. Historical denominations are kept in their native units. LIL-241 links proportional calculation to other mathematical procedures.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [algebra](../src/algebra.py) · [lilavati_procedures](../src/lilavati_procedures.py) · [lilavati_proportion_and_geometry](../src/lilavati_proportion_and_geometry.py) · [lilavati_root_and_remainder](../src/lilavati_root_and_remainder.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Consolidated formula rows

Copied from the [cycle formula register](../docs/LILAVATI_CYCLE_FORMULAS.md), retaining its source-specific conditions. The Cycle 09 table has a different third-column meaning (formula/condition rather than callable).

**04 · मूलगुणक, unit subdivisions and combined remainders**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 74–76 | Extract whole part q; multiply remainder by next native subdivision radix; repeat | `source_unit_parts`; exact unit layouts, no modern conversions |

**05 · Proportion, exchange and quadrilateral geometry**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 79–87 | `f×product(i/p)direct×product(p/i)inverse` | Existing `compound_proportion`; repeated त्रैराशिक |
| 88–89 | `q p b/(a r)` (quantity q, source price p per lot a, target price r per lot b) | `exchanged_quantity` |

### Linked constructions

![equal interest](../assets/images/equal-interest.svg)

### Sanskrit locus studies, examples and reasoning

<a id="living-04-lil-073"></a>
#### LIL-073 — प्रमाणम् इच्छा फलम् · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 073. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The known reference quantity प्रमाण and the requested quantity इच्छा are of the same kind; the known फल is a different kind. The direct calculation multiplies the known result by the requested quantity and divides by the reference. F=F₀I/P. Reverse the procedure for inverse proportion. Require consistent units and a nonzero reference; inverse case also requires a nonzero requested quantity. Commentary printed p.58 explains these roles and explicitly notes the reversal. This is the reason the ratios below must first be expressed in comparable native units.

<a id="living-04-lil-074"></a>
#### LIL-074 — कुङ्कुम example · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 074. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Two and one-half pala of saffron are obtained for three sevenths of a niṣka; determine quantity for nine niṣka. (5/2)×9/(3/7)=105/2 pala=52 pala, 2 karṣa (4 karṣa/pala). The commentary p.58 works through the identification of reference/result/request. This is an exact dimensional calculation, not a historical price estimate.

<a id="living-04-lil-075"></a>
#### LIL-075 — कर्पूर example · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 075. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

63 pala camphor cost 104 niṣka; cost of 49/4 pala is 182/9 niṣka. Use the textual unit chain LIL-002: 16 dramma/niṣka, 16 paṇa/dramma, 4 kākiṇī/paṇa, 20 varāṭaka/kākiṇī. Exact sequential extraction yields 20 niṣka, 3 dramma, 8 paṇa, 3 kākiṇī, 11 varāṭaka and 1/9 varāṭaka. New `source_unit_parts` preserves the exact final residual.

<a id="living-04-lil-076"></a>
#### LIL-076 — शालितण्डुल example · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 076. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Two dramma buy 9/8 khārī rice. Convert two dramma to 32 paṇa; for 70 paṇa the quantity is 315/128 khārī. Use 16 droṇa/khārī, 4 āḍhaka/droṇa, 4 prastha/āḍhaka. Exact result: 2 khārī, 7 droṇa, 1 āḍhaka and 2 prastha. Commentary p.59 confirms the monetary normalization; no conversion to modern currency/capacity asserted.

<a id="living-04-lil-077"></a>
#### LIL-077 — व्यस्तत्रैराशिक · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 077. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Where increased requested quantity entails reduced result and conversely, the text prescribes inverse proportion. For the stated inverse relationship F=F₀P/I. This is a specific constant-product model, not a claim that any decreasing function is inverse proportional. Existing `inverse_proportion` retained. Commentary p.59 restates the reversal.

<a id="living-04-lil-078"></a>
#### LIL-078 — व्यस्त applicability · Cycle 04

**Evidence:** [Cycle 04 — original report](../shared/dossiers/lilavati-cycles/cycle-04/A-ondemand-04.md); continuous locus 078. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Terms:** वयस् — age; मूल्य — value; तौल्यम् — weight comparison; वर्ण — grade; भागहार — division. The verse lists contexts where inverse proportion is employed in the given historical problems. It does not establish that actual ages, prices or material qualities are universally governed by a constant product. The associated examples are LIL-079–081 and are reserved for the next batch. Commentary p.59 identifies the same contexts. The geometric root figure and code are editorial mathematical illustrations only; no new independent handwritten witness is claimed.

<a id="living-05-lil-079"></a>
#### LIL-079 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 079. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** Two historical valuation examples under inverse proportion. The first gives 32 at age 16 and asks for age 20; the second gives 4 for a two-yoke ox and asks for six. **Terms:** वयस् age, मूल्य valuation, धूस् yoke. These historically situated examples are arithmetic, not a claim that people or animals should be valued this way or that the relationship is empirically valid. The stipulated constant product gives 16×32/20=128/5; 2×4/6=4/3. Both match the numerical layout. Use inverse_proportion in the existing module.

<a id="living-05-lil-080"></a>
#### LIL-080 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 080. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** If a unit weight of gold of grade ten is obtained for a fixed price, what weight of grade fifteen is obtained for the same price? वर्ण denotes grade, not an independently calibrated modern purity scale. In the prescribed model grade×weight is fixed; 10/15=2/3. Retain source weight unit गद्याणक.

<a id="living-05-lil-081"></a>
#### LIL-081 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 081. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** A heap measured in vessels of seven आढक gives 100 measures; how many with five-आढक vessels? मान measure, राशि heap. The conserved quantity is 700 आढक; 700/5=140 measures. Unlike the historical valuation problems, this is a direct conservation-of-quantity example. The source closes व्यस्तत्रैराशिक after this result.

<a id="living-05-lil-082"></a>
#### LIL-082 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 082. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**मूलपाठ (selected normalized root verse):** पञ्चसप्तनवराशिकादिके अन्योन्यपक्षनयनं फलच्छिदाम् । संविधाय बहुराशिजे वधे स्वल्पराशिवधभाजिते फलम् ॥

**पदार्थ:** पञ्च-सप्त-नव-राशिकादिके = in five-, seven-, nine-quantity etc. procedures; पक्ष = side of layout; छिद् = denominator; वध = product; फल = result. **Procedural meaning:** transpose the relevant fruit/denominator factors, multiply the quantities on each side and divide the larger-number-of-factors product by the smaller-number-of-factors product. This does not assert that the numerical value of the numerator is always larger. The number of factors differs by one in the standard arrangement. Match comparable quantities and units before multiplication. **उपपत्ति:** a sequence of त्रैराशिक operations multiplies the starting result by each desired/reference ratio; inverse roles reverse a ratio. Paramēśvara p.59–60 explicitly explains the successive steps. The existing `compound_proportion` API is sufficient; no duplicate algorithm introduced.

<a id="living-05-lil-083"></a>
#### LIL-083 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 083. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** Given five कलान्तर on 100 in one month, find the fruit on 16 in a year, and recover time or capital from the other inputs. **Terms:** मास, अब्द, मूलधन, काल, कलान्तर. 5×12×16/100=48/5. Inverse examples: (48/5)×100/(5×16)=12 months; (48/5)×100/(5×12)=16 capital. All three match the source layout. Simple proportional accrual, not a compound-interest model.

<a id="living-05-lil-084"></a>
#### LIL-084 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 084. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** Given 26/5 fruit on 100 for 4/3 months, find the fruit on 125/2 for 16/5 months. Exact operation (26/5)×(16/5)/(4/3)×(125/2)/100=39/5, i.e. 7 and 4/5. Explicit fractions avoid rounding.

<a id="living-05-lil-085"></a>
#### LIL-085 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 085. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** Price a single cloth of half-hasta width and 7/2-hasta length against eight cloths of width 3, length 8, costing 100. **Terms:** विस्तार width, दैर्घ्य length, पट्ट cloth. 100×(1/2)/3×(7/2)/8×1/8=175/192 निष्क. The source gives subdivisions 14 द्रम्म, 9 पण, 1 काकिणी, 6 and 2/3 वराटक. Reconstruct from the historical scale 1 निष्क=16 द्रम्म, 1 द्रम्म=16 पण, 1 पण=4 काकिणी, 1 काकिणी=20 वराटक; 175/192×16=175/12 द्रम्म. Paramēśvara p.61 explains successive changes of length, width, and number, leaving the others fixed. Assumes equal price per unit area for like cloth, not a general pricing model.

<a id="living-05-lil-086"></a>
#### LIL-086 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 086. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** Compare 30 items with thickness 12, width 16, length 14 at price 100, with 14 items of thickness 8, width 12, length 10. **Terms:** पिण्ड thickness, विस्तृति width. Product 100×8/12×12/16×10/14×14/30=50/3 निष्क. Use ratios within each matching unit; the length and transverse units need not be converted when they cancel within each ratio. The price is proportional to the supplied dimensional product by the problem's assumptions.

<a id="living-05-lil-087"></a>
#### LIL-087 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 087. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** Carry the first load at charge 8 द्रम्म for one गव्यूति and the second at six गव्यूति. **Terms:** शकटिन् carrier/cart owner, भाटक freight. From 086 the second/first load ratio is 1/6; the distance ratio is 6. Hence 8×1/6×6=8. This explains why the charge is unchanged. Not a universal transport-price model.

<a id="living-05-lil-088"></a>
#### LIL-088 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 088. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** For भाण्डप्रतिभाण्डक (exchange of one commodity for another), invert the price role as appropriate. Paramēśvara p.62 explicitly describes this as two successive त्रैराशिक operations. First equalize monetary value in a common unit; then recover the target commodity amount by its own price per lot. `exchanged_quantity` implements this exact composition. The code rejects zero or negative lot prices and lengths, an explicit software domain guard.

<a id="living-05-lil-089"></a>
#### LIL-089 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 089. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** For 1 द्रम्म, 300 mangoes; for 1 पण, 30 pomegranates; what can 10 mangoes be exchanged for? पण्य commodity, विनिमय exchange. Commentary p.62 clarifies the layout: 16 पण per द्रम्म. 10×16/300=8/15 पण; ×30=16 pomegranates. The root electronic spacing around त्रिंशत् and पण is ambiguous in isolation; the numerical layout and commentary explain the intended pairing. No silent emendation. Original result 16.

<a id="living-02-lil-241"></a>
#### LIL-241 — त्रैराशिक as a unifying procedure · Cycle 02

**Evidence:** [Cycle 02 — original report](../shared/dossiers/lilavati-cycles/cycle-02/B-ondemand-02.md); continuous locus 241. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The concluding passage connects procedures involving multiplication and division in पाटी and बीज with proportional calculation and explains the pedagogical purpose of the multiple accessible methods. परमेश्वर p.104 confirms this broad organizing principle in his explanation. It is not a claim that every modern mathematical operation is a proportional map. GRETIL reports different endings in the two editions; retain both until the scans are checked. No new implementation is called for solely by the conclusion.

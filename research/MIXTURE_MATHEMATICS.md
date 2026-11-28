# मिश्रव्यवहार — Allocation, exchanges, gems and gold

Mathematics-first dossier. See the [research index](RESEARCH_INDEX.md).

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Separate proportional accrual, equal-fruit allocation, trade distributions, reservoir filling, commodities, equal-value gem exchange, gold grade and unknown grade/mass. The gold weight–grade product is a textual model, not a metallurgy claim.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [lilavati_procedures](../src/lilavati_procedures.py) · [lilavati_proportion_and_geometry](../src/lilavati_proportion_and_geometry.py) · [lilavati_mixtures_and_constructions](../src/lilavati_mixtures_and_constructions.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Consolidated formula rows

Copied from the [cycle formula register](../docs/LILAVATI_CYCLE_FORMULAS.md), retaining its source-specific conditions. The Cycle 09 table has a different third-column meaning (formula/condition rather than callable).

**05 · Proportion, exchange and quadrilateral geometry**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 90–91 | `M PT/(PT+It), M It/(PT+It)` | `split_principal_interest`; proportional accrual, not compounding |
| 92–93 | `w_i=P_i T_i/(I_i t_i); common=M/Σw; portions_i=common w_i` | `equal_interest_allocation`; positive rates and times |

**06 · Mixtures, gems, gold, and special quadrilateral / सूची construction**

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

### Linked constructions

![equal interest](../assets/images/equal-interest.svg)

![gem exchange](../assets/images/gem-exchange.svg)

### Sanskrit locus studies, examples and reasoning

<a id="living-05-lil-090"></a>
#### LIL-090 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 090. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** Split a mixed total into मूलधन and कलान्तर. Key terms: प्रमाणकाल reference period; मिश्रकाल elapsed period of mixed amount; फल reference fruit. **Procedure:** multiply reference capital P by reference period T; multiply reference fruit I by elapsed period t. Divide both by their sum and multiply by the combined amount M. Thus weights A=P×T, B=I×t, portions MA/(A+B), MB/(A+B). Alternatively compute capital by इष्टकर्म and subtract from total. **Reasoning:** fruit/capital = I×t/(P×T) in the stipulated proportional model. The two portions have that ratio and sum to M. Exact operations, no compounded-interest assumption. `split_principal_interest` implements it.

<a id="living-05-lil-091"></a>
#### LIL-091 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 091. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** At five per hundred per month, separate the capital and fruit making 1000 after a year. 100×1=100; 5×12=60. Thus 1000×100/160=625 and 1000×60/160=375. The source's alternative trial of 1 yields fruit 3/5 and combined 8/5, hence 1000÷(8/5)=625. Both independent native routes agree. Printed commentary p.63 explains denominator equalization and the trial alternative.

<a id="living-05-lil-092"></a>
#### LIL-092 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 092. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** To divide a total into capital portions giving equal fruits after distinct periods at possibly different reference rates, first calculate each equal-fruit capital. **Terms:** प्रमाण reference capital; स्वकाल its reference period; व्यतीतकाल elapsed period; फल fruit; प्रयुक्तखण्ड allocated portion. Working formula weight w_i=P_i T_i/(I_i t_i). Allocate M w_i/Σw_i. **Reasoning:** each portion times I_i t_i/(P_i T_i) equals the same M/Σw_i. Positive rates and elapsed periods required; a zero rate is outside this calculation, not silently handled. Commentary pp.63–64 explicitly identifies समफल capital. `equal_interest_allocation` implements this operation.

<a id="living-05-lil-093"></a>
#### LIL-093 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 093. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** Split 94 निष्क among three loans at 5, 3, 4 per hundred, elapsed 7, 10, 5 months respectively, with equal fruit. Weights 100/35=20/7, 100/30=10/3, 100/20=5; sum 235/21. The share calculation gives 24,28,42; fruit 42/5 for each. The reported mixed total is capital, not the sum including interest. All four numerical answers reproduced.

![Exact inverse-weight allocation](../shared/dossiers/lilavati-cycles/cycle-05/assets/equal-interest.svg)

<a id="living-05-lil-094"></a>
#### LIL-094 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/A-ondemand-05.md); continuous locus 094. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**मूलपाठ (normalized):** प्रक्षेपका मिश्रहताः विभक्ताः प्रक्षेपयोगेन पृथक् फलानि ॥

**Meaning:** Multiply each contribution by the combined amount and divide by the sum of contributions to obtain each portion. प्रक्षेपक contribution; मिश्र combined amount; पृथक् separately. The proportional allocation rule preserves the total and relative weights. The attached example is 095 (outside this batch), audited here as a child check: contributions 51,68,85 and total 300 yield 75,100,125; gains 24,32,40. Existing allocate_proportion suffices; no new code for the same rule. Do not confuse with inverse-weight equal-fruit allocation in 092.

<a id="living-06-lil-095"></a>
#### LIL-095 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 095. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ / working translation:** आदि-धन initial capital; मिश्र-धन combined proceeds; वाणिज्य trade. Three merchants invest 51,68,85 and obtain 300 collectively; distribute their proceeds. From preceding 94, multiply each capital by combined money, divide by their sum 204. Shares 75,100,125. The profit is respectively 24,32,40. Two routes coincide because distributing total and subtracting each contribution gives exactly the same result as distributing profit 96 alone. This assumes return proportional to capital, not an independently specified risk allocation. Paramēśvara p.65 discusses both routes.

<a id="living-06-lil-096"></a>
#### LIL-096 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 096. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**परिपूर्ति:** reciprocate each filling duration, sum the resulting per-day fillings, divide one by the sum. The numbering attaches the half-verse before the 96p example header. Working procedural reading, not a newly normalized stanza. For positive times t_i expressed in a single unit, T=1/sum(1/t_i). The quantity filled per day by each stream follows by त्रैराशिक. Constant independent inflows and one common vessel capacity assumed. Commentary local 63, p.65.

<a id="living-06-lil-097"></a>
#### LIL-097 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 097. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The four streams fill separately in 1, 1/2, 1/3, 1/6 day. Their per-day capacities are 1,2,3,6 vessels. Their total is 12; simultaneous filling requires 1/12 day. This was previously implemented in `lilavati_procedures.py` (no duplicate implementation created). Check 1/12 × (1+2+3+6)=1.

<a id="living-06-lil-098"></a>
#### LIL-098 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 098. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पण्य / मूल्य / स्वभाग:** lot quantity, corresponding price, chosen proportion. Compute share cost c_i=price_i × share_i/lot_i; form total cost C. Divide budget M by C. Each desired quantity is share_i × M/C and its cost is c_i × M/C. Commentary pp.65–66 explains these as consecutive proportional questions. This is a fixed-ratio mixture, not an optimization over commodity combinations. Positive lots/prices/shares and common money unit required.

<a id="living-06-lil-099"></a>
#### LIL-099 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 099. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Rice lot 7/2 for 1 द्रम्म, mung lot 8 for 1 द्रम्म. Desired ratio 2:1; budget 13/64 द्रम्म (13 काकिणी). Trial costs 4/7 and 1/8, total 39/56. Scale 7/24. Quantities 7/12 and 7/24. Costs 1/6 and 7/192, sum 13/64. Both cost and quantity computed exactly. Segmented witness contains a conflicting `१_२` in the prose where the stated share is 2; maintain the reading separately, do not treat it as a new root rule.

<a id="living-06-lil-100"></a>
#### LIL-100 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 100. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Camphor, sandalwood and agaru in proportions 1:16:8. Numerical layout: prices 32, 1/8, 1/8 द्रम्म for lots 1,1,1/2 respectively; budget 16. Trial cost 32+2+2=36. Scale 4/9. Desired weights 4/9,64/9,32/9 पल. Their costs are **128/9,8/9,8/9**, totaling 16. The electronic prose displays camphor cost `२_९`, which does not multiply the given lot and cannot satisfy the budget. Provisional electronic-layout inconsistency, not established manuscript variant; retain both, require independent witness. The Sanskrit number-word sequence in this source also contains corrupted syllables; do not freeze an emended verse from this calculation alone.

<a id="living-06-lil-101"></a>
#### LIL-101 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 101. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**नर, दान, रत्न, शेष, इष्ट:** merchants, gift quantity, gem, residual, chosen value. For n merchants each giving g of their own type to each of the others, let N_i be original count, p_i its unit value. Final holding of merchant i is (N_i-(n-1)g)p_i + g Σ_{j≠i} p_j = (N_i-ng)p_i + g Σ_j p_j. For all to be equal, (N_i-ng)p_i must be equal. The rule therefore divides a chosen positive common remainder K by each residual R_i=N_i-ng. The other textual route chooses the product of all residuals for K; integral residuals then give integral unit values. This reasoning is a reconstruction of the text's arithmetic and the p.67 explanation. No unique scale unless the chosen value is supplied. Restricted to positive residuals; zero/negative residual cases are not silently admitted.

<a id="living-06-lil-102"></a>
#### LIL-102 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 102. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Four types: माणिक्य 8, इन्द्रनील 10, मुक्ताफल 100, वज्र 5; one gem given to each other merchant. Residuals 4,6,96,1. Chosen common value 96 yields unit values 24,16,1,96; equal final value 233. In the product method K=2304; values 576,384,24,2304; common final value 5592. Electronic prose has `५९६` for first value in the product route, although 2304/4=576 and the stated final value 5592 supports 576. Preserve this as a provisional numerical inconsistency, not a manuscript reading. Directly verify each merchant's final holding rather than rely solely on the formula. [Diagram](../shared/dossiers/lilavati-cycles/cycle-06/assets/gem-exchange.svg).

<a id="living-06-lil-103"></a>
#### LIL-103 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 103. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**सुवर्ण-वर्ण-आहति:** each weight times its grade. Sum these products P; sum weights M; grade = P/M. During idealized purification as prescribed, P is retained; to obtain new grade divide P by new mass, and to obtain new mass divide P by new grade. The native वर्ण scale is not mapped to modern units; this is mathematical modelling in the source, not an experimental metallurgy claim. Commentary pp.67–68 explicitly maintains the product quantity.

<a id="living-06-lil-104"></a>
#### LIL-104 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 104. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Four initial lots, weights 10,4,2,4 माष and grades 13,12,11,10. Products 130,48,22,40; total 240. Total mass 20, grade 12. The electronic root number-words are corrupted in places; numerical layout and the commentary example support the quantities. No attempt at silently reconstructing corrupted Sanskrit.

<a id="living-06-lil-105"></a>
#### LIL-105 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 105. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

After the prescribed purification, mass 16 gives grade 240/16=15; desired grade 16 gives mass 240/16=15. Distinguish these two inverse problems and their dimensions. No modern refining assumptions substituted. Commentary p.68 also gives an alternative procedure based on the difference of grades, separately recorded by Source Worker.

<a id="living-06-lil-106"></a>
#### LIL-106 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 106. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Recover unknown grade with known unknown mass u. Known mass M and product P; target grade T. Subtract P from (M+u)T, divide by u. This is the direct computation of the missing product, not a numerical approximation. Requires u>0; software rejects a negative inferred grade. Commentary local 69, p.69.

<a id="living-06-lil-107"></a>
#### LIL-107 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 107. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Known lots 8 at grade 10, 2 at grade 11; unknown grade for mass 6; desired grade 12. Known product 102, total desired product 192, missing product 90; grade 15. Exact check (80+22+90)/16=12.

<a id="living-06-lil-108"></a>
#### LIL-108 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 108. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Recover unknown mass x with given unknown grade G. Known mass M, known grade-product P, desired grade T. Rearranging the prescribed difference yields x=(MT-P)/(G-T). If G=T, either the problem is inconsistent or the mass is undetermined; the implementation rejects both from this particular function. Nonnegative inferred mass required. Commentary local 70, p.70, explains the cancellation of common products.

<a id="living-06-lil-109"></a>
#### LIL-109 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 109. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

3 at grade 10 and 1 at grade 14, together with unknown weight at grade 16, must give grade 12. Difference 48-44=4; grade difference 4; unknown weight 1. Final (30+14+16)/(3+1+1)=12.

<a id="living-06-lil-110"></a>
#### LIL-110 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/A-ondemand-06.md); continuous locus 110. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Two grades L<H, target T between them. Take chosen multiplier k: lower-grade weight k(H-T), higher-grade weight k(T-L). Then their grade products sum to T times their total mass. This directly reflects the prescribed difference procedure, not a modern replacement. The following example LIL-111 (context, not counted in target coverage) takes grades 10 and 16, target 12, giving weights 4 and 2 at k=1. Other scales 8 and 4 or 2 and 1 also work. Positive weights require strictly intermediate target; endpoints handled separately, not in this profile. Commentary local 71, p.70.

<a id="living-07-lil-111"></a>
#### LIL-111 — सुवर्ण example · Cycle 07

**Evidence:** [Cycle 07 — original report](../shared/dossiers/lilavati-cycles/cycle-07/A-ondemand-07.md); continuous locus 111. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**पदार्थ:** हाटक gold; वर्ण grade; युति combination. Two grades 16 and 10 are mixed to yield grade 12. Working translation: determine the weights of the two original lots. Apply preceding 110: high-grade weight proportional to target minus low grade (2); low-grade weight proportional to high minus target (4). Original examples 2:4, 4:8 and 1:2; all yield grade 12. The absolute total is unspecified, so these are scalable solutions, not a unique pair. P.70–71 of the early commentary supports choosing a multiplier. Existing cycle-06 mixture routine retained.

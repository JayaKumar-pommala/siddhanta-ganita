# लीलावती — Mathematical priority, Revision 10

Scope: only the mathematical verification of the 272-locus Līlāvatī register, including formula, conditions, proof, examples, native algorithms, implementation and independent validation. Original Sanskrit witness dossiers are the starting point; modern notation and independent enumeration are validation/derived reasoning only. Manuscript, commentary, variants and linguistic gates remain unchanged. This is not a complete historical edition or a claim that all mathematical gates are closed.

## New implementations

- LIL-019: `src/lilavati_arithmetic.py::square_by_places`, digit-by-digit square trace. समद्विघातः कृतिरुच्यतेऽथ … ; see `research/ARITHMETIC.md#living-opening-lil-019`.
- LIL-020: `square_by_parts`, the other two-part alternative alongside existing `square_shift`.
- LIL-024–025: `cube_by_places`, positional four-term expansion trace. See `research/ARITHMETIC.md#living-opening-lil-024` and `#living-opening-lil-025`.
- LIL-026: `cube_by_parts`, `cube_of_square_root` preserve the two alternatives.
- LIL-121: `src/lilavati_math.py::progression_layout` returns अन्त्यधन, मध्यधन, सर्वधन separately, including exact half-integer middle in an even count. See `research/SERIES.md#living-07-lil-121`.

All six are arithmetic reconstructions, not manuscript facsimiles. The root operations, accepted domains and separate source witness locators are preserved in the crosswalk. No existing API default or historical constant changed.

## Reproducible verification

Run `python tools/audit_lilavati_math_priority.py`, `python -m unittest discover -s tests`, and `python tools/check_documentation_examples.py` from the repository root. 80 rule groups across 98 numbered loci received explicit domain/derivation records, with 146,811 bounded exact checks, 198 passing regression test methods and 45 documentation checks. Checks are not independent mathematical discoveries. Independent validation includes enumeration, defining-equation substitutions, exact rational inequalities and derived identities. The full proof record is `data/lilavati_r10_math_proofs.csv`; exact witness-dossier anchors are in `data/lilavati_r10_source_crosswalk.csv`. Existing original Sanskrit readings are not replaced. No fresh manuscript images were acquired.

Example of rigorous source-specific separation: LIL-169's four-factor quantity is not an actual general quadrilateral area formula. LIL-171 explicitly distinguishes the nonuniqueness of diagonals: a square with side 5 has area 25, whereas a rhombus with the same four sides and diagonals 6,8 has area 24. LIL-217's rectangular taper is verified by quadratic cross-section arithmetic, not extended to arbitrary excavation. LIL-227–231 heap calculations are empirical source profiles, not universal physical identities. LIL-268–269's digit-sum bound is necessary for the unrestricted positive-parts count to apply to decimal digits. These profiles remain distinct from modern geometric and counting extensions.

## LIL-211 — rounding sensitivity

Transmitted row: 42,82,120,154,184,208,226,236,240. With the stated normalized circumference 18 and step 1, nearest integer gives 225 instead of 226 at index 7; with C=754 and step 42 it gives 83 instead of 82 at index 2. A derived sensitivity-only step ratio 1391/25000 (=0.05564) gives all nine values by the same nearest-integer rule. This is deliberately NOT an adopted historical reading or new production profile. It perturbs the source arc scale, and the ninth sample falls slightly beyond half a circumference (symmetry still gives the rounded diameter). The transmitted scale and actual historical intermediate precision remain unresolved; E-211-01 stays PARTIAL.

## Audit disposition

- Ten sequential local work packages; no independent external worker or new witness claimed.
- 82 derived proof/reasoning gates and 70 documented-implementation gates closed under the respective mathematical acceptance criteria. 490 evidence changes; 152 newly completed master-ledger tasks. Formula/conditions and native algorithms remain partial where the larger historical scope is unclosed. No formula variant gate is promoted from arithmetic alone.
- `data/lilavati_r10_mathematical_queue.csv`: all 272 loci and seven mathematical gates, including unreviewed loci, explicit remaining count per locus. `data/lilavati_r10_validation.json`: exact before/after statistics and worker records.
- Original example register stays 132/136; Z47-1 and Z47-2 remain bounded textual/symbolic holds; F-175-MS229-24 remains a direct manuscript-layout hold; E-211-01 as above.
- Initial exchange-check failure was in the independent test harness: it reversed the target lot/price ratio; corrected test now compares target value `quantity * target_price / target_lot` to source value. No production change was needed.

## Next priority

Complete the remaining 174 loci not reviewed in this pass, beginning with missing mathematical rules and conditions, and only then reconcile original example and boundary coverage per locus. Within reviewed loci, resolve limited profiles, verify all original examples and source operation order; mark diagram applicability rather than assuming all verses need diagrams. Preserve the unresolved four numerical/layout records as separate holds. Do not publish remotely or upload to Library.

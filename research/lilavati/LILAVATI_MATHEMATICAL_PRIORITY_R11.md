# लीलावती mathematical priority — Revision 11

Baseline: Revision 10 local archive. Eight sequential mathematical work packages and one consolidation package. No remote publication or new manuscript collation. The working Sanskrit source locators are retained in `data/lilavati_r11_crosswalk.csv`; the original reports and electronic witness readings remain unchanged. Modern enumeration and coordinate arithmetic are independent checks, not native production methods.

## Results

18 rule groups, 72 additional loci (170 cumulatively in the two dedicated mathematical passes), 26,204 successful assertions and 28 source-linked numerical output checks. 201 regression tests and 45 documentation checks passed. 24 proof and 24 documented-implementation gates completed; 387 distinct ledger records updated. The remaining registered four historical examples remain open. Source, formula scope, native ordering, diagrams and complete independent validation gates are not closed merely because a bounded check passes.

## New procedures

- `diagonal_from_altitude`: LIL-177–179, explicit signed foot branch, rational projection only; return exact diagonal square. Source example: base 75, side 68, altitude 308/5, projection 144/5, diagonal square 5929. The opposite foot branch is not silently excluded.
- `diameter_from_circumference`: LIL-199, retain both received ratios 3927/1250 and 22/7; exact inverse operation.
- `source_unit_value`: inverse of the explicitly supplied mixed-unit layout; editorial helper rather than a claim of an additional original verse. For 175/192 निष्क, the components are 0 निष्क, 14 द्रम्म, 9 पण, 1 काकिणी, 6 and 2/3 वराटक.

## Major verifications

Mixture: the two-grade formula is proved by cancellation of opposite deviations from the target grade. Gem exchange prices for 8,10,100,5 with common residual value 96 are 24,16,1,96; direct holdings total 233 each. The product route yields 576,384,24,2304 and common holdings 5592. Retain the electronic 596/576 discrepancy. Camphor cost 128/9 vs transmitted electronic 2/9 remains separate.

Extended field (191–198): lower base 300; top points (48,189), (168,224). Diagonal extensions give poles 225 and 400, intersection height 144 and base portions 108 and 192. Side extensions instead give apex height 6048/17, base portions 1536/17 and 3564/17, extended side lengths 6240/17 and 7020/17. Proportional triangles verify each quantity, and the squared lengths verify the right-triangle relations. Coordinates are editorial reconstruction, not manuscript facsimile.

Circle profiles: exact arithmetic consistency, not a proof of physical-circle or sphere constants. The nine-chord rounding issue remains unresolved. Kuttaka: bounded enumeration against the native mutual-division ladder confirms least nonnegative representatives, periods and inconsistent offsets; source-specific order still requires separate review.

## Reproduce

From repository root: `python tools/audit_lilavati_math_r11.py`; `python -m unittest discover -s tests`; `python tools/check_documentation_examples.py`. The reconciliation script expects revision 10, and should only be run on that baseline after producing R11 validation logs. See `data/lilavati_r11_validation.json` for actual status counts and `data/lilavati_r11_mathematical_queue.csv` for remaining work. No historical text gates changed.

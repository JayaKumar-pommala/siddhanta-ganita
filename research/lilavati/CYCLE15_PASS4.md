# Cycle 15 — Revision 9: small offsets, reference rising and retained zero

Baseline: Revision 8 local archive. Seven sequential local work packages (not independent external agents). Original Sanskrit rules and pre-1500 supplementary evidence remain distinct from mathematical derivation and engineering decisions. No new direct manuscript collation or remote publication.

## W01 — चक्रवाल and small क्षेप

Source: [बीजगणितम्, वर्गप्रकृति 71–75](https://sa.wikisource.org/wiki/बीजगणितम्) (same segmented electronic witness as the previous dossier). The source states भावना, scaling and the small-offset termination rule; the precise branch schedule below is derived, not a diplomatic transcription of an explicit historic shortcut algorithm.

बीज-७२क: इष्ट-वर्ग-हतस् क्षेपस् क्षेपस् स्यात् इष्ट-भाजिते ।

बीज-७२ग: मूले ते स्तस् अथ वा क्षेपस् क्षुण्णस् क्षुण्णे तदा पदे ॥

Given x²−Dy²=k, scaling both roots by a rational factor scales k by its square. For |k|=2 self-compose, then divide both roots by 2. For |k|=4, prefer exact halving (both roots even); otherwise try exact division of self-composition by 4; finally try third composition divided by 8. The square composition has roots (x²+Dy²,2xy), the cubic (x(x²+3Dy²),y(3x²+Dy²)). For odd x,y, k=±4 makes D≡5 mod 8 and both cubic roots divisible by 8: the two parenthetical factors are 4x²−3k and 4x²−k. If x is even and y odd, D is divisible by 4 and the square composition roots are divisible by 4. x odd and y even is impossible modulo 4. For the ±2 branch the square composition is even because x²+Dy²=2x²−k. All divisibility conditions are checked and the final identity is verified. When the reduced offset is −1 compose once more. Domain: positive integer nonsquare D≥2 and positive roots satisfying the state equation. No claim of universal termination or minimality; legacy path remains default. `small_kshepa=True` is explicit opt-in. The method marker distinguishes shortcut completion from the legacy trace.

Source problems D=61,67 return (1766319049,226153980) and (48842,5967); the first reaches k=−4 in one rather than six cyclic transitions. Direct bounded comparison 969 nonsquare D≤1000; all paired results match, total cyclic transitions 6691→4444 (not elapsed time and excludes composition cost). 527 independently generated valid ±2/±4 states with y≤25. No modern solver in the native implementation; integer square roots in the validation script only for candidate enumeration.

## W02 — गोलयन्त्र

SS 13.3–15, existing `research/ASTRONOMICAL_INSTRUMENTS.md` and Sanskrit anthology. Six stages checked against the thirteen numbered source loci. `globe_construction_plan` returns a chosen scale and component checklist only. The diameter is a caller-selected engineering representation, not a claimed historical prescribed length. Ring dimension semantics (especially 13.5–6), star coordinates, tolerances and physical testing remain unresolved. FR-089 remains partial construction evidence, not a fully executable instrument formula. No invented star identification or CAD coordinates.

## W03 — लङ्कोदयासवः

[SS 3.42–43](https://sa.wikisource.org/wiki/सूर्यसिद्धान्त_त्रिप्रश्नाधिकारः) electronic witness, 3.42b:

त्रिभद्युकर्णार्धगुणाः स्वाहोरात्रार्धभाजिताः ।

The existing anthology had 3.43 without 3.42b. Recover scaling: for λ=1800,3600,5400 कला, take J(λ) multiplied by H(5400)/H(λ), with H the native day-circle radius from SS 2.60 and declination SS 2.28. Inverse ज्या gives three cumulative arcs; successive differences give the three rising intervals (3.43). This is the working arithmetic realization of the source operands, using the repository's table interpolation; not a claim of historical rounding identity. Exact fractions and differences from received profile are in `data/cycle15_r9_checks.json`. Results 1669.605467,1796.180153,1934.214380 प्राण; sum 5400. Received 1670,1795,1935 remains default. No calibrated fit or modern trigonometric calculation. 3.44 numeral variant and historical rounding remain open. The new callable supplies reference durations, not independently dated उदय or a civil-time prediction.

## W04 — शून्यपरिकर्म

LIL 45–47 and परमेश्वर pp.46–47, existing `research/ZERO_OPERATIONS.md`. Preserve the initial quantity and separate coefficient through specified zero-multiplier sequence. Example: 14 retained, add own half, triple; restoration yields 63. `RetainedZeroTrace` and `solve_retained_example` are bounded engineering bookkeeping of the specified source sequence, not a general arithmetic zero divisor API. No ordinary zero can recover its history. Ordinary fraction division rejects zero as before. Z47-2 records tested reproduction but remains partial pending full symbolic scope. Z47-1 remains textual खहर only.

## W05 — numerical examples

`tools/check_cycle15_pass4.py` reproduced 60 outputs/checks in 19 formerly noncomplete groups. Detailed source locators and exact outputs in `data/cycle15_r9_examples.csv`. Some records compare paired outputs (e.g. uniform and pointed volumes). E-213-01 verifies rounded inverse indices with squared inequalities, not exact rational equality to rounded inputs. E-211-01 preserves all nine direct chord outputs under the two native circumference profiles; no single adopted nearest rounding matches all nine. No source correction. F-175-MS229-24 remains open for direct layout and constituent figure verification.

## W06 — formula conditions

Specific conditions and derivations for FR-113, FR-087, FR-151, FR-089 and FR-222 recorded here and in `data/cycle15_r9_condition_review.csv`. Full 233-entry historical audit has NOT been completed. Previous mapping and checks retained, no historical gate promotion. FR-151 adds bounded numerical coverage; FR-089 is a construction checklist, not an extra arithmetic formula. 226/233 entries now have some arithmetic coverage.

## W07 — परमेश्वर प.५०–५१

Reviewed preserved `research/collation/PCL_CYCLE_10.md`: printed p.78, apparatus 420 हत/युत, apparatus 421 A omission. The operation अभिहत्य is not silently replaced by division. No new direct folio acquisition or new source reading, no executable formula. FR-222 stays pending. Previously located acquisition routes preserved. No new online manuscript search for this hold in this pass.

## Validation

Run `python tools/check_cycle15_pass4.py`, `python -m unittest discover -s tests`, `python tools/check_documentation_examples.py`. Actual logs preserved. Historical source identity, philology and variants remain separate. No remote repository publication or Library upload.

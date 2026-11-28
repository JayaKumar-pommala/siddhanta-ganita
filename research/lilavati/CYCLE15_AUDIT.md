# Cycle 15 — first implementation and evidence audit (Revision 6)

Sixteen sequential local work packages, not independent human reviewers or asynchronous agents. All 1,732 tasks assigned and crosswalked; 233 formula entries indexed (70 have resolved callable candidates; remaining entries not assumed to lack implementations). W15 initially owns the cross-domain formula inventory; future domain-by-domain review is required. No modern method adopted as textual authority. Modern enumerations and exact integral comparisons are validation only.

## New native-layout software

LIL-012: कार्यः क्रमादुत्क्रमतोऽथवाङ्कयोगो यथास्थानकमन्तरं वा ॥

Working Sanskrit reading from `research/ARITHMETIC.md#living-opening-lil-012`, W3 line 129; index Lil_12 line 81. The two procedures `addition_layout` and `subtraction_layout` in `src/lilavati_arithmetic.py` align decimal columns and record carry/borrow. These are explicit software realizations, not manuscript facsimiles. Nonnegative integer domain; subtraction requires minuend >= subtrahend. LIL-013 original sum 360 and remainder 9640 verified. Previous signed arithmetic APIs unchanged.

## Evidence and execution

- `data/cycle15_task_crosswalk.csv`: all assigned records, original evidence and exact-case links (not 1,732 finished audits).
- `data/cycle15_formula_crosswalk.csv`: structural mapping only, no historical formula promotion.
- `data/cycle15_exact_examples.csv`: 47 source-linked results (43 ledger IDs and four root checks). Expected values drawn from existing working source dossiers; independent validation does not establish independent manuscripts.
- `data/cycle15_worker_register.csv` and `research/lilavati/cycle15-workers/`: per-package records.
- `data/cycle15_validation.json`: ledger changes and counts.
- Reproduce: `python tools/audit_cycle15.py` (crosswalk and bounded checks); `python -m unittest discover -s tests`; `python tools/check_documentation_examples.py`. `tools/reconcile_cycle15.py` is a guarded one-time Revision 5 to 6 migration; do not rerun on Revision 6. Crosswalk opening statuses were generated against Revision 5.

All 15 mathematical scopes remain PARTIAL. W16 crosswalk and consolidation completed for this pass only. Unverified Sanskrit variants, unresolved परमेश्वर passage, full original examples, formula derivation and conditions remain open. No GitHub publication or Library upload.

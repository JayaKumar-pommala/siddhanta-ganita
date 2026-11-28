# Consolidated snapshot — validation and evidence boundary

**v1 / 1.0.0 · 2026-11-27**

This release integrates the accessible `siddhanta-ganita-v1-lilavati-audit.zip` baseline plus the seven manual research cycles. The archived worker outputs are retained in `shared/dossiers/`; the original candidate statuses in their JSON files are not modified. The historical master ledger in `research/lilavati/ledger.json` is the available baseline, not the later COORD-012 ledger.

## Reproduce the checks

From the repository root, with Python 3.9+ (no third-party runtime dependencies):

```sh
python -m unittest discover -s tests -v
python -m validation.compare
python tools/check_documentation_examples.py
```

Local execution of the integrated source gave **115/115 test methods passing**, including 110 baseline + cycle 03–07 test methods and five new manual-shadow test methods. The latter check both original examples, 1,225 rational shadow-pair cases, 1,600 two-shadow lamp configurations and invalid inputs. Earlier per-batch parameter counts are retained in their respective coordinator reports; these grids overlap and are not summed as independent research completions. The 45 documentation arithmetic checks also passed. The independent modern comparison is for validation only and does not determine native constants or formulas.

[Implementation register](IMPLEMENTATION_REGISTER.md) · [Formula register](FORMULAS.md) · [Research cycle index](../research/lilavati/RESEARCH_CYCLE_INDEX.md) · [Historical source ledger](../research/lilavati/LILAVATI_LEDGER.md) · [Machine-readable validation record](../data/consolidated_validation.json).

## Evidence status

The accessible baseline ledger reports 48 completed gates, 55 completed example records, 90 partial loci and 182 pending loci out of 272. The last scheduled coordinator report COORD-012 separately reported 1,000 of 5,440 gates and 201 tests. The underlying COORD-012 ledger and release were not available for this build: those figures are historical reported metrics, not the results of this snapshot. The current cycle proposal records are indexed but not applied to the master ledger. Software integration does not close linguistic, independent commentary or handwritten manuscript verification gates.

No existing baseline source module has been changed. Cycle 03–07 modules are copied into root `src/` without algorithm changes. The cycle 02 lamp procedure is copied with a provenance note and cycle 01 shadow-pair arithmetic is adapted from its validation-only checker to call the existing native rational root function. The original check utility remains in the archive. Existing diagram files remain unchanged. Hosted GitHub Actions, manuscript completeness and actual live GitHub upload are not verified by this local run.


## Cycle 08 increment

The accessible consolidated baseline (115 tests) and 11 new test methods passed together: **126/126**. The independent documentation arithmetic checker passed 45/45; the comparison module executed successfully. New test loops: 3,000 exact positive-increment count recoveries, 250 geometric power/sum parameter pairs, 69,904 explicitly enumerated formal four-pāda quadruples across 1–4 positions, 625 right-side squared quantities, 500 pointed-volume consistency cases, 500 brick/course configurations, original examples and invalid-input checks. These are test configurations, not closed historical gates. Four SVGs generated and parsed/rendered. The original master ledger is unchanged; historical COORD-012 source file is still not accessible.

[Detailed research](../research/lilavati/LILAVATI_CYCLE_08.md) · [Coordinator report](../shared/dossiers/lilavati-cycles/cycle-08/COORD-ondemand-08.md).

## Cycle 09 increment

136/136 test methods passed, including 10 new tests. 961 rational square-pair comparisons, 1,000 root-bound cases, 2,964 triangle parameter/method cases, 1,225 broken-bamboo cases and 3,400 remainder-power comparisons. The full interval 2–1,000,000 yielded no exact classification mismatch after fallback; the base-2 screen alone missed 46 composites. See [experimental JSON](../data/cycle09_prime_experiment.json). This is validation, not historical attribution. The [new dossier](../research/lilavati/LILAVATI_CYCLE_09.md) and [coordinator record](../shared/dossiers/lilavati-cycles/cycle-09/COORD-ondemand-09.md) describe the limits.

## Retrospective dossier refresh (through Cycle 09)

Reran the integrated repository: **136/136 test methods passed**, 45/45 documentation arithmetic checks passed, and `python -m validation.compare` completed. No changes to production or validation source code. See [update audit](DOSSIER_UPDATE_AUDIT.md), [machine-readable audit](../data/living_dossier_validation.json), and [living dossier index](../research/LIVING_DOSSIER_INDEX.md). Historical manuscript and linguistic gates were not promoted.


## Cycle 13 — current accessible build

159 unit tests and 45 documentation checks passed; all 272 working-coverage anchors resolved. Previous figures in this document describe prior builds. See [current audit](CYCLE13_AUDIT.md). Historical gate promotion: none.

## Cycle 13 enhanced final build

176/176 unit-test methods, 45/45 documentation arithmetic checks, 40/40 explicit case records passed. See [current audit](CYCLE13_AUDIT.md) and [validation JSON](../data/cycle13_validation.json). The preceding Cycle 13 accessible-build figures are historical. No formal historical gate promotions.

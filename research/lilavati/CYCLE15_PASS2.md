# Cycle 15 second pass — Revision 7

Baseline: local Revision 6 archive. This pass was executed directly as local work, not delegated to independent agents. Prior 16 worker records remain unchanged. Mapping review, executable checks, source-linked numerical examples, and consolidation are recorded in separate artifacts.

## Formula register

All 233 entries were manually cross-referenced against repository modules (or explicitly classified as data, derived relation, reference, unresolved or textual-only). The audit script resolves the listed symbols and source locations. A callable candidate is not a certified equivalent implementation; some formulas are intermediate steps inside a larger function. In particular FR-065/066 use day_night; FR-076 uses manda_magnitude; FR-087 uses local_rising_periods; FR-111 refers to State. FR-045 checks cell arithmetic, not a separately exposed cell API. FR-005 is an equal-sector derivation, not a measured star extent. FR-151 retains the zero profile as textual only. FR-089 instrument construction and FR-222 परमेश्वर प.50–51 remain unresolved. No unknown reading was invented. Reference and derived formulas stay separate from historical native rules. The 84 entries with passing checks are partial, not complete, because the source, variants, domain, proof and original examples have not all been certified. Some cases check constants, boundaries, intermediate relations or numerical tolerance rather than exact output of a dedicated callable.

## Implementation

- `src/units.py`: कला ↔ विकला exact subdivision.
- `src/prana.py`: विनाडी to प्राण, नाडी ↔ प्राण. No civil time conversion unless a day model is supplied via existing APIs.
- `src/calendar_counts.py`: received SS 1.34–39 cycle counts, and SS 2.59 arithmetic kernel. The latter does not establish the input motion, direction, or rising period for any actual body.
- `src/plane_geometry.py`: AB 2.10 prescribed approximate circumference, separate provenance from other textual ratios. Diameter 20000 gives circumference 62832. No modern π imported.

Existing native ज्या tables unchanged; the unrounded recurrence remains research-only and does not substitute for the canonical integers.

## Examples

Four existing example groups split into 41 individual numerical results, with source links to the existing Sanskrit working dossiers. These are child evidence rows, not extra master tasks. No new witness acquisition or independent Sanskrit proofreading. LIL-013, 118, 120, 123 arithmetic group closure only. Earlier LIL-122 575/585 discrepancy remains unchanged.

## Reproduction

`python tools/audit_cycle15_pass2.py` (233 mappings), `python tools/check_cycle15_pass2.py` (430 checks across 84 entries; 41 subcases), `python -m unittest discover -s tests` (186 tests), `python tools/check_documentation_examples.py` (45 examples). `tools/reconcile_cycle15_pass2.py` is a guarded one-time R6→R7 migration, not a repeatable test. Original source/worker archives preserved. No remote publication or Library upload.

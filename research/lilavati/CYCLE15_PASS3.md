# Cycle 15 — Revision 8, third formula audit

Baseline: `siddhanta-ganita-cycle15-revision7-local.zip`. Local work packages C15-P3-W01 through W10 were executed sequentially, not independent external agents. No remote repository publication or Library upload. Existing working Sanskrit dossiers remain the source for this pass; no new manuscript or independent philological certification is asserted. Original Sanskrit, pre-1500 commentary eligibility, separate modern validation, and previous witness distinctions are preserved.

## New procedures

- `src/chakravala.py:bhavana_difference`: बीजगणित, वर्गप्रकृति 71, difference alternative preserved in `research/CHAKRAVALA.md#advanced-bij-vargaprakriti-71`. For valid states (x,y,k),(u,v,l), return (xu−Dyv, xv−yu, kl). The identity is preserved by direct expansion. Signed results are retained. Existing sum operation remains unchanged; ±2/±4 shortcut termination is still not implemented.
- `src/astronomy_math.py:ksitijya`: सूर्यसिद्धान्त 2.61, signed J(δ)B/12, with a 12-unit gnomon and equinoctial shadow B; requires declination in the quadrant.
- `src/astronomy_math.py:chara_from_ksitijya`: SS 2.61–62, inverse native ज्या of RX/H; positive day-circle radius H no larger than R, |X|≤H. Does not extrapolate to continuous day or night. At equality the boundary arc is returned.
- `src/astronomy_math.py:manda_periphery`: SS 2.38, e+(o−e)|J|/R; peripheries supplied by caller, both within 0–360 भाग. Existing magnitude method uses the new function. No sign, planetary epoch, or physical sky prediction added.

## Execution

`python tools/check_cycle15_pass3.py` — 2,671 passing formula-specific checks across 141 entries not checked in pass 2. Cumulative across passes 2–3: 3,101 checks across 225/233 entries. These include exact arithmetic, bounded comparisons, domain rejection, and working example replay. A single passing case is not full formula certification. FR-017 uses a separately labelled traditional ratio to illustrate the rounded radius, not a new source reading. FR-087 checks only the equatorial composition; an independent derivation of SS 3.42 is still open. Some identities use existing native interpolation and test consistency rather than observational accuracy. Modern `math` counting/gcd/root references occur in validation only.

`python tools/check_cycle15_pass3_examples.py` — 50 outputs in 18 original example groups reproduced from explicit working-source values. LIL-122: arithmetic 585, electronic associated prose 575 preserved as a discrepancy. Historical gates unchanged. Geometry outputs include squared heights/areas for exact root representation.

`python -m unittest discover -s tests` — 190 passed. `python tools/check_documentation_examples.py` — 45 passed. Four new test methods. Raw logs and check records are in `data/cycle15_r8_*`.

## Remaining formula entries

Five modern reference-only formulas FR-019/021/044/058/059 remain outside native arithmetic testing. FR-151 remains textual शून्यपरिकर्म only; no unrestricted zero-division API. FR-089 instrument ring construction SS 13.3–15 and FR-222 परमेश्वर प.50–51 remain unresolved. No artificial adoption of an unattested construction or disputed formula. See `data/cycle15_r8_remaining_formula_entries.csv`. All 233 full acceptance audits (source, conditions, variants, examples and derivation) are still open as applicable; arithmetic coverage is not historical completion.

## Ledger

18 example groups promoted to complete for working arithmetic reproduction. 141 formula records moved pending→partial; no historical gate promoted. Three workstream evidence updates. All 6,273 records retained. See `data/cycle15_r8_validation.json`, `data/cycle15_r8_worker_register.csv` and master ledger history. Remaining research: full formula-specific condition/variant audit, remaining compound examples, small-offset चक्रवाल termination study, instrument source audit, and independent Sanskrit witness work.

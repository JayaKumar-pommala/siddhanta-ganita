# सिद्धान्त गणित — Local Research Workbench

This application is a **local, read-only browser interface over Revision 12**. The complete preserved research repository is included. The interface is an editorial/software addition; it does not change the source readings, ledger statuses, or historical research claims.

## Start on Windows

1. Extract the ZIP to a normal folder. Do not run from inside the ZIP.
2. Install Python 3.9+ if needed (https://www.python.org/downloads/). During installation, enable the option to add Python to PATH.
3. Double-click `START_WINDOWS.bat` in the extracted repository, or open a terminal in the repository root and run `py -3 -m application.server`.
4. Open http://127.0.0.1:8765 if the browser does not open automatically. Leave the terminal open. Press Ctrl+C to stop.

## macOS / Linux

From the extracted repository root: `python3 -m application.server` (or `sh START_UNIX.sh`). No pip install, Node.js, cloud account, network access or database is required. Use `--no-browser` to suppress browser launch; use `--port 8766` to select a free port. The server listens only on 127.0.0.1.

## Application areas

| Area | Content |
|---|---|
| Overview | Current ledger status and research entry points |
| Sanskrit dossiers | 180 rendered Markdown documents; title/heading/path search and full-text search |
| Līlāvatī loci | All 272 numbered records; current master-ledger gates, source and review links |
| Formula register | 233 multi-treatise records; source, classification, mapping and arithmetic coverage |
| Worked examples | 136 historical example group records with current status and evidence; original example detail and output files are under data/ |
| Proofs & conditions | Preserved R10/R11 proof tables and conditions; later R12 locus-specific proofs are in its dossier |
| Calculators | 48 curated, bounded entry points into existing exact Python procedures |
| Engine API | Top-level public function index; original modules and docstrings |
| Master ledger | 6,273 tasks, status filters, acceptance and evidence |
| Repository files | Full preserved repository file browser; original files available for download |

## Calculator use

Choose a procedure, read its source reference, signature and docstring, and edit the example JSON arguments. Integers are entered as numbers; fractions or exact decimal quantities as quoted strings, e.g. `"3/7"` or `"2.5"`. Nested lists are used for ordered data and traces. The result preserves exact rational values as strings and exposes available intermediate steps. Large integer outputs are also serialized as strings to prevent JavaScript rounding. The UI deliberately exposes only a bounded subset of the available Python APIs; other public functions remain in the source and API catalogue. The prefilled arguments are demonstration inputs, not necessarily original textual examples.

## Verification and source boundaries

* Revision 12 contains all 272 working-level locus reviews, 132/136 historical example records complete, and 239/1,904 mathematical gates complete. This is not full historical or mathematical certification.
* Keep native operations, source-specific profiles, derived reconstructions, and modern validation separate. Do not infer the meaning of the original Sanskrit from modern terminology.
* No GitHub push, Library upload, or external publication is needed or performed by the app. External witness links may require internet access; manuscript images that were not acquired are not supplied.
* Original research Markdown remains the authority. Rendered HTML is a convenience, and legacy internal links may not resolve where the underlying archive itself lacks a target or uses a different anchor scheme.
* The original README describes earlier release milestones; current figures are taken from the Revision 12 ledger and validation report.

## Verification commands

From the repository root:

```sh
python -m unittest discover -s tests -v
python tools/check_documentation_examples.py
python -m application.smoke_test
python -m src --help
```

The pre-rendered dossier library is included, so the app requires no Markdown rendering dependency at runtime. To regenerate it after editing source Markdown, install `mistune` and `beautifulsoup4` separately, then run `python -m application.build_library`. This build step is optional. Do not regenerate or modify the historical records as part of running the app.

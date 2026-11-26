# Siddhanta Ganita — सिद्धान्त गणित

**v1 · 1.0.0** | Sanskrit-source-based native astronomical mathematics for ICRE.

This repository reconstructs the 3438-radius ज्या system, धनुः–ज्या–शर geometry, प्राण–कला rotation and classical interpolation from the सूर्यसिद्धान्तः and आर्यभटीयम्. It contains the relevant original Sanskrit verses, independent textual profiles, explicit derivations, runnable Python and separate numerical validation.

![Bow geometry](assets/images/dhanus-jya-shara.png)

## Documentation

| Document | Contents |
|---|---|
| [Complete Sanskrit research dossier](research/SANSKRIT_TRIGONOMETRY_ICRE.md) | All relevant verses, witness registry, decoding, mathematical derivations, all tables, ICRE architecture and research boundaries |
| [Formula register](docs/FORMULAS.md) | Consolidated equations for angle, time, geometry, recurrence, interpolation, inverse and declination |
| [Python API](docs/API.md) | Functions, contracts, units, inputs, outputs and integration examples |
| [Changelog](CHANGELOG.md) | Initial public release and pre-release corrections |

## Quick start

Python 3.9+; no third-party runtime dependencies. Run from the extracted repo root (installation optional).

```sh
python -m siddhanta_ganita jya 24 --degrees
python -m siddhanta_ganita inverse 1397
python -m siddhanta_ganita declination 90 --degrees
python -m siddhanta_ganita seconds 3438 --day-seconds 86400
python -m unittest discover -s tests -v
python -m validation.compare
```

Expected first four exact results: 1397 scaled ordinate, 1440 kala, 1440 kala, 13752 seconds. For optional installation use `python -m pip install .` (build tooling may need to be installed). Core computations use Fraction, with Decimal for separate square-root geometry. No modern sine or ephemeris in the production path.

## Core formulas

| Quantity | Formula |
|---|---|
| भगण | 21600 कला |
| नाक्षत्र अहोरात्र | 21600 प्राण |
| त्रिज्या | 3438 ≈ 21600/(2π) |
| Step | 225 कला; 24 steps per quadrant |
| Half-chord / sagitta | J²=V(2R−V); K²+J²=R² |
| Forward ज्या | J[n]+r(J[n+1]−J[n])/225 |
| Inverse | 225n+225(y−J[n])/(J[n+1]−J[n]) |
| Complementary / versed | K(A)=J(5400−A); V(A)=R−K(A) |
| Declination | inverse_jya(1397 J(λ)/3438) |
| Uniform sidereal rotation | 1 प्राण corresponds to 1 कला |
| Time degrees | P/60 |
| Seconds | P × day_seconds / 21600 |

The [full formula register](docs/FORMULAS.md) gives every formula and its textual or derived status. Modern radians and modern sine are used for explanation and comparison, not as claims of verbatim Sanskrit definitions.

![Radius 3438](assets/images/trijya-3438.png)

## Complete ज्या table and numerical ledger

![24 half-chords](assets/images/jya-24-table.png)

| n | कला | Angle | ज्या | AB word | Δ | Δ² loss | कोटिज्या | उत्क्रमज्या | Reference | Error |
|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0°00′ | 0 | — | — | — | 3438 | 0 | 0.000 | +0.000 |
| 1 | 225 | 3°45′ | 225 | मखि | 225 | — | 3431 | 7 | 224.856 | +0.144 |
| 2 | 450 | 7°30′ | 449 | भखि | 224 | 1 | 3409 | 29 | 448.749 | +0.251 |
| 3 | 675 | 11°15′ | 671 | फखि | 222 | 2 | 3372 | 66 | 670.721 | +0.279 |
| 4 | 900 | 15°00′ | 890 | धखि | 219 | 3 | 3321 | 117 | 889.820 | +0.180 |
| 5 | 1125 | 18°45′ | 1105 | णखि | 215 | 4 | 3256 | 182 | 1105.109 | -0.109 |
| 6 | 1350 | 22°30′ | 1315 | ञखि | 210 | 5 | 3177 | 261 | 1315.666 | -0.666 |
| 7 | 1575 | 26°15′ | 1520 | ङखि | 205 | 5 | 3084 | 354 | 1520.589 | -0.589 |
| 8 | 1800 | 30°00′ | 1719 | हस्झ | 199 | 6 | 2978 | 460 | 1719.000 | +0.000 |
| 9 | 2025 | 33°45′ | 1910 | स्ककि | 191 | 8 | 2859 | 579 | 1910.050 | -0.050 |
| 10 | 2250 | 37°30′ | 2093 | किष्ग | 183 | 8 | 2728 | 710 | 2092.922 | +0.078 |
| 11 | 2475 | 41°15′ | 2267 | श्घकि | 174 | 9 | 2585 | 853 | 2266.831 | +0.169 |
| 12 | 2700 | 45°00′ | 2431 | किघ्व | 164 | 10 | 2431 | 1007 | 2431.033 | -0.033 |
| 13 | 2925 | 48°45′ | 2585 | घ्लकि | 154 | 10 | 2267 | 1171 | 2584.825 | +0.175 |
| 14 | 3150 | 52°30′ | 2728 | किग्र | 143 | 11 | 2093 | 1345 | 2727.549 | +0.451 |
| 15 | 3375 | 56°15′ | 2859 | हक्य | 131 | 12 | 1910 | 1528 | 2858.593 | +0.407 |
| 16 | 3600 | 60°00′ | 2978 | धकि | 119 | 12 | 1719 | 1719 | 2977.395 | +0.605 |
| 17 | 3825 | 63°45′ | 3084 | किच | 106 | 13 | 1520 | 1918 | 3083.448 | +0.552 |
| 18 | 4050 | 67°30′ | 3177 | स्ग | 93 | 13 | 1315 | 2123 | 3176.298 | +0.702 |
| 19 | 4275 | 71°15′ | 3256 | झश | 79 | 14 | 1105 | 2333 | 3255.546 | +0.454 |
| 20 | 4500 | 75°00′ | 3321 | ङ्व | 65 | 14 | 890 | 2548 | 3320.853 | +0.147 |
| 21 | 4725 | 78°45′ | 3372 | क्ल | 51 | 14 | 671 | 2767 | 3371.940 | +0.060 |
| 22 | 4950 | 82°30′ | 3409 | प्त | 37 | 14 | 449 | 2989 | 3408.587 | +0.413 |
| 23 | 5175 | 86°15′ | 3431 | फ | 22 | 15 | 225 | 3213 | 3430.639 | +0.361 |
| 24 | 5400 | 90°00′ | 3438 | छ | 7 | 15 | 0 | 3438 | 3438.000 | +0.000 |

The same ledger is available as [CSV](data/jya_ledger.csv). See [all geometric and recurrence nodes](data/reconstruction.csv), [annotation discrepancies](data/numeric_discrepancies.csv), [witness registry](data/witness_registry.json), and [validation report](data/validation_report.json).

## Time and ICRE

![Prana and Kala](assets/images/prana-kala.png)

![ICRE architecture](assets/images/icre-architecture.png)

ICRE Core owns calendar, site/time, sunrise and Lagna policies; Astro owns positional mathematics; Jyotisha owns source-specific procedures. ICRE PT stays independent. Swiss, Dṛk and modern math are independent validation only. The library is not yet merged into ICRE.

## Validation

The local test suite checks both SS and AB profiles across all 5,401 integer positions per quadrant, including inverse, symmetry, versed sine, exact fractions, numerical decoding, input validation, declination and research geometry. Independent modern comparison reproduces maximum node error 0.702167, sampled interpolant error 1.689376 and recurrence endpoint 3375.407295. The recurrence does **not** replace the textual endpoint 3438.

## Repository layout

```text
siddhanta_ganita/  documented native Python modules and CLI
tests/             native unittest suite
validation/        independent modern numerical comparison
data/              CSV and JSON numerical/source ledgers
docs/              complete formula and API registers
research/          Sanskrit dossier
assets/images/     five technical diagrams
.github/workflows/ continuous integration configuration
```

## Evidence and publication status

Original Sanskrit root text and Sanskrit traditional commentary are the textual authorities. Modern mathematical expressions, code and comparisons are explicitly labelled as derived, engineering or validation evidence. Alternative witnesses are not silently reconciled. Diagrams are mathematical illustrations, not manuscript facsimiles. Manuscript-level collation, actual ICRE integration, live GitHub rendering and CI execution on GitHub remain unverified. A repository license has not been selected; no new license grant is implied by this package. Respect the terms of third-party electronic texts.

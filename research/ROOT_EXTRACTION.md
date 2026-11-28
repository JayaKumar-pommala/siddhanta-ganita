# वर्गमूल एवं घनमूल — Root extraction

[General Sanskrit source corpus](GENERAL_MATHEMATICS.md) · [Research roadmap](MATHEMATICS_ROADMAP.md)

Selected source-based rules; not the complete historical domain.

## वर्गमूल — square root

[Original Sanskrit, translation and lexical notes — AB 2.4](GENERAL_MATHEMATICS.md#general-ab-2-4)

The division and subtraction clauses describe a place-wise extraction, not a numerical approximation chosen by a modern library. If the accumulated root is extended by a digit, the next square consists of the previous scaled square, a doubled cross-product and the square of the digit. The trial digit must fit the available remainder.

**Formula:** For base b=10r and new digit d, subtract 2bd+d² from the brought-down remainder.

**Worked example:** 15625 → groups 1|56|25; digits 1,2,5. Remainders 0,12,0. Final 125.

**Implementation:** `src/roots.py: square_root`.

## घनमूल — cube root

[Original Sanskrit, translation and lexical notes — AB 2.5](GENERAL_MATHEMATICS.md#general-ab-2-5)

The three subtractions correspond to extending a cube by one decimal digit. Grouping places in threes implements the place structure. The source describes the terms; maximal digit search and the explicit leftover are the software realization.

**Formula:** With b=10r, subtract 3b²d+3bd²+d³.

**Worked example:** 1953125 → 1|953|125; digits 1,2,5; remainders 0,225,0; cube 125³=1953125.

**Implementation:** `src/roots.py: cube_root`.

![Technical construction](../assets/images/root-extraction.svg)

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Place-wise roots and scaled आसन्नमूल are separate operations. In LIL-140 the source example rounds 3676.95… to 3677; retain floor and nearest profiles. Commentary supplementary प.50–51 remains a research target.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [roots](../src/roots.py) · [lilavati_arithmetic](../src/lilavati_arithmetic.py) · [lilavati_triangle_constructions](../src/lilavati_triangle_constructions.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Consolidated formula rows

Copied from the [cycle formula register](../docs/LILAVATI_CYCLE_FORMULAS.md), retaining its source-specific conditions. The Cycle 09 table has a different third-column meaning (formula/condition rather than callable).

**Cycle 09 — जात्य and आसन्नमूल**

| Locus | Procedure | Formula and condition |
|---|---|---|
| 140 | आसन्नमूल | r/(qk), r approximate integer root of pqk²; p/q ≥ 0, k positive integer; nearest versus floor explicitly chosen |

### Linked constructions

![root extraction](../assets/images/root-extraction.svg)

### Sanskrit locus studies, examples and reasoning

<a id="living-opening-lil-022"></a>
#### LIL-022 — Square root · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 022. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 156–159; index Lil_22, lines 114–115.

**मूलपाठः — Working Sanskrit reading**

> त्यक्त्वान्त्याद्विषमात् कृतिं द्विगुणयेन्मूलं समे तद्धृते त्यक्त्वा लब्धकृतिं तदाद्यविषमाल्लब्धं द्विनिघ्नं न्यसेत् । पङ्क्त्यां पंक्तिहृते समेऽन्यविषमात्त्यक्त्वाप्तवर्गं फलं पङ्क्त्यां तदद्विगुणं न्यसेदिति मुहुःपङ्क्तेर्दलं स्यात् पदम् ॥

**अनुवादः — Translation**

From the leading odd place remove a square, double the root, use that in the even place, remove the next obtained square, and append twice the next result; half the accumulated row gives the root.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

विषम, सम = alternating places; पङ्क्ति = row. Arithmetic reconstruction uses increments 2bd+d² with b=10 times prior root, choosing next digit d; invariant root²+remainder = input. Compare independently with AB 2.4.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-023"></a>
#### LIL-023 — Original root exercise · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 023. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 161–162; index Lil_23, lines 119–121.

**मूलपाठः — Working Sanskrit reading**

> मूलं चतुर्णाञ्च तथा नवानां पूर्वे कृतानाञ्च सखे कृतीनाम् । पृथक् पृथग् वर्गपदानि विद्धि बुद्धेर्विवृद्धिर्यदि तेऽत्र जाता ॥

**अनुवादः — Translation**

Extract the roots of 4, 9 and the squares calculated previously.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

Roots 2,3,9,14,297,10005. Verify each with exact root extraction and no remainder.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-028"></a>
#### LIL-028 — Cube root first half · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 028. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 175–176; index Lil_28, lines 136–137.

**मूलपाठः — Working Sanskrit reading**

> आद्यं घनस्थानमथाघने द्वे पुनस्तथान्त्याद्घनतो विशोध्य । घनं पृथक्स्थं पदमस्य कृत्या त्रिघ्न्या तदाद्यं विभजेत् फलन्तु ॥

**अनुवादः — Translation**

Mark the first cube place and two noncube places repeatedly; remove the leading cube, use its root and divide the next leading part by three times the root's square.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

घनस्थान, अघन; combined rule continues in 29. The derived digit-group implementation uses groups of three.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-029"></a>
#### LIL-029 — Cube root continuation · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 029. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 177–178; index Lil_29, lines 139–141.

**मूलपाठः — Working Sanskrit reading**

> पङ्क्त्यां न्यसेत् तत्कृतिमन्त्यनिघ्नीं त्रिघ्नीं त्यजेत् तत्प्रथमात् फलस्य । घनं तदाद्यात् घनमूलमेवं पंक्तिर्भवेदेवमतः पुनश्च ॥

**अनुवादः — Translation**

Set the quotient in the row; subtract three times its square times the preceding root and its cube; repeat to obtain the cube root.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

Arithmetic increment 3b²d+3bd²+d³, with b=10 times accumulated root. Grouped source prose repeats original cube-root results; root gate partial until complete prose audit.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-09-lil-140"></a>
#### LIL-140 — आसन्नमूल: scaled approximate root · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 140. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> वर्गेण महतेष्टेन हताच्छेदांशयोर्वधात् ।
> पदं गुणपदक्षुण्णच्छिद्भक्तं निकटं भवेत् ॥

Multiply numerator and denominator and multiply by a large chosen square. Extract a root and divide by the denominator multiplied by the root of the chosen square. The result is near the desired root. छेद = denominator; अंश = numerator; निकट = approximate. PCL pp.77–78 explains scaling and an approximate root. For x=p/q and chosen square k², compute an integer root approximation r to pqk², then r/(qk). Original p=169,q=8,k=100 gives pqk²=13,520,000. The transmitted r=3677 gives 3677/800 = 4.59625; floor root is 3676 and produces 3676/800. The root rule does not expressly state a universal rounding convention; the example supports nearest-integer rounding in this case. Implemented as explicit profiles, no silent rounding. Algebraic reasoning: (sqrt(pqk²)/(qk))²=p/q; floor and nearest errors are respectively less than 1/(qk) and at most 1/(2qk). These bounds are derived, not attributed to the verse. The commentary adds two alternative formulas (प.50–51), not implemented here pending separate proof and reading verification.

## Cycle 10 — परमेश्वर आसन्नमूल supplementary source acquisition

The target प.५०–५१ is supplementary numbering, not page numbers: see [PCL separate review](collation/PCL_CYCLE_10.md), printed page 78, PDF index 87. Both verses and the variant apparatus are readable. हत versus युत in प.50, A omission of प.51, and the exact role of मूलशेष/अभिहत्य remain unsettled. No approximation function adopted. Existing LIL-140 scaling and rounding profiles remain unchanged. PCL प.53 half-scale leg extraction is implemented separately under plane geometry, not a new general root algorithm.

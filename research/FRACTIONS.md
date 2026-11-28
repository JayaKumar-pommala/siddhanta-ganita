# भिन्नगणित — Fractions

[General Sanskrit source corpus](GENERAL_MATHEMATICS.md) · [Research roadmap](MATHEMATICS_ROADMAP.md)

Selected source-based rules; not the complete historical domain.

## सवर्णत्व — common denominator

[Original Sanskrit, translation and lexical notes — AB 2.27](GENERAL_MATHEMATICS.md#general-ab-2-27)

This is a related source for common-denominator treatment. The separate BSS 12.2–4 rules state the arithmetic operations more explicitly, so the AB locus is retained without silently substituting the other text.

**Formula:** For a/b and c/d, equivalent representations ad/bd and bc/bd.

**Worked example:** 2/3=10/15 and 4/5=12/15.

**Implementation:** `src/arithmetic.py: fraction_add (BSS profile); AB comparison`.

## सङ्कलित एवं व्यवकलित

[Original Sanskrit, translation and lexical notes — BSS 12.2](GENERAL_MATHEMATICS.md#general-bss-12-2)

The method constructs the product denominator rather than demanding the least common denominator. Retaining that denominator preserves the textual operation; simplifying the result is optional.

**Formula:** (a/b)±(c/d)=(ad±bc)/(bd).

**Worked example:** 1/3+1/4=7/12; 1/3−1/4=1/12.

**Implementation:** `src/arithmetic.py: fraction_add`.

## प्रत्युत्पन्न — fraction multiplication

[Original Sanskrit, translation and lexical notes — BSS 12.3](GENERAL_MATHEMATICS.md#general-bss-12-3)

The first clause handles mixed quantities before multiplication. The code accepts already converted numerator-denominator pairs; conversion uses wb+a for w+a/b. The second clause is applicable to multiple factors by repetition.

**Formula:** (w+a/b)=(wb+a)/b; (a/b)(c/d)=ac/bd.

**Worked example:** 1+1/2 becomes 3/2; times 2/5 gives 6/10.

**Implementation:** `src/arithmetic.py: fraction_multiply`.

## भागहार — fraction division

[Original Sanskrit, translation and lexical notes — BSS 12.4](GENERAL_MATHEMATICS.md#general-bss-12-4)

The exchange applies to the divisor, not the dividend. A nonzero divisor is an explicit software domain restriction. The raw result preserves the product denominator.

**Formula:** (a/b)/(c/d)=ad/bc (c≠0).

**Worked example:** 2/3 ÷ 4/5 = 10/12.

**Implementation:** `src/arithmetic.py: fraction_divide`.

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Common denominators, successive portions, self-share additions/removals and division by inversion are supported by the archived calculations. A common denominator need not be the least one. Preserve intermediate representations and distinct textual variants.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [arithmetic](../src/arithmetic.py) · [lilavati_arithmetic](../src/lilavati_arithmetic.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Consolidated formula rows

Copied from the [cycle formula register](../docs/LILAVATI_CYCLE_FORMULAS.md), retaining its source-specific conditions. The Cycle 09 table has a different third-column meaning (formula/condition rather than callable).

**01–02 · छायाव्यवहार and fractional arithmetic**

| Locus / rule | Native arithmetic realization | Callable / scope |
|---|---|---|
| 37–42 भिन्नपरिकर्म | Common denominator, addition/subtraction, product and divisor exchange | Existing fraction routines; see [general API](../docs/GENERAL_MATH_API.md) |

### Sanskrit locus studies, examples and reasoning

<a id="living-opening-lil-030"></a>
#### LIL-030 — Common denominator · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 030. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 179–180; index Lil_30, lines 146–147.

**मूलपाठः — Working Sanskrit reading**

> अन्योन्यहाराभिहतौ हरांशौ राश्योः समच्छेदविधानमेवम् । मिथो हराभ्यामपवर्तिताभ्यां यद्वा हरांशौ सुधियात्र गुण्यौ ॥

**अनुवादः — Translation**

Multiply numerator and denominator of each quantity by the other's denominator; alternatively first remove a common factor from the multipliers.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

हर denominator, अंश numerator, समच्छेद common denominator. For 1/63 and 1/14, cancel common factor 7: 2/126 and 9/126. No compulsory reduction rule.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-031"></a>
#### LIL-031 — Original common-denominator examples · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 031. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 182–183; index Lil_31, lines 151–153.

**मूलपाठः — Working Sanskrit reading**

> रूपत्रयं पञ्चलवस्त्रिभागो योगार्थमेतान् वद तुल्यहारान् । त्रिषष्टिभागश्च चतुर्दशांशः समच्छिदौ मित्र वियोजनार्थम् ॥

**अनुवादः — Translation**

Prepare three units, one fifth and one third for addition; one sixty-third and one fourteenth for subtraction.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

45/15+3/15+5/15=53/15; difference 7/126=1/18, larger minus smaller as in prose. Signed order is separately a software choice.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-032"></a>
#### LIL-032 — Nested fractions · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 032. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 185; index Lil_32, lines 155.

**मूलपाठः — Working Sanskrit reading**

> लवा लवघ्नाश्च हरा हरघ्ना भागप्रभागेषु सवर्णनं स्यात् ।

**अनुवादः — Translation**

For fractions of fractions, multiply numerators by numerators and denominators by denominators.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

भाग, प्रभाग = portion and portion of portion. Exact product of fractions; no mixed-unit rounding. Split half-stanza continues in 34.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-033"></a>
#### LIL-033 — Original nested fraction gift · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 033. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 187–190; index Lil_33, lines 158–161.

**मूलपाठः — Working Sanskrit reading**

> द्रम्मार्धत्रिलवद्वयस्य सुमते पादत्रयं यद्भवेत् तत्पञ्चांशकषोडशांशचरणः संप्रार्थितेनार्थिने । दत्तो येन वराटकाः कति कदर्य्येणार्पितास्तेन मे ब्रूहि त्वं यदि वेत्सि वत्स गणिते जातिं प्रभागाभिधाम् ॥

**अनुवादः — Translation**

How many varāṭakas did a miser give, taking a quarter of a sixteenth of a fifth of three quarters of two thirds of half a dramma?

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

Product 1/2×2/3×3/4×1/5×1/16×1/4=1/1280 dramma = one varāṭaka by locus 2. Index prose confirms.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-034"></a>
#### LIL-034 — Mixed fractions and self-shares · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 034. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 193–195; index Lil_34, lines 162–164.

**मूलपाठः — Working Sanskrit reading**

> छेदघ्नरूपेषु लवा धनर्णमेकस्य भागा अधिकोनकाश्चेत् । स्वांशाधिकोनः खलु यत्र तत्र भागानुबन्धे च लवापवाहे । तलस्थहारेण हरं निहन्यात् स्वांशाधिकोनेन तु तेन भागान् ॥

**अनुवादः — Translation**

For units with added or subtracted portions, multiply units by the denominator and add or subtract the numerators; for a quantity increased or diminished by its own share, multiply its denominator by the share denominator and its numerator by that denominator plus or minus the share numerator.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

Distinguish additive mixed unit m±a/b from multiplicative self-share x(1±a/b). Both are native operations, not interchangeable. Split rule follows 32.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-035"></a>
#### LIL-035 — Mixed-fraction examples · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 035. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 197–198; index Lil_35, lines 168–171.

**मूलपाठः — Working Sanskrit reading**

> साङ्घ्रि द्वयं त्रयं व्यङ्घ्रि कीदृग् ब्रूहि सवर्णितम् । जानास्यंशानुबन्धं चेत् तथा भगापवाहनम् ॥

**अनुवादः — Translation**

Express two with an added quarter and three diminished by a quarter as fractions.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

2+1/4=9/4; 3−1/4=11/4. W3 भगापवाहनम् spelling recorded; no change to numerical rule.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-036"></a>
#### LIL-036 — Successive self-shares · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 036. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 200–203; index Lil_36, lines 172–174.

**मूलपाठः — Working Sanskrit reading**

> अङ्घ्रिः स्वत्त्रंशयुक्तः स निजदलयुतः कीदृशः कीदृशौ द्वौ त्र्यंशौ स्वाष्टांशहीनौ तदनु च रहितौ तौ त्रिभिः सप्तभागैः । अर्द्धं स्वाष्टांशहीनं नवभिरथ युतं सप्तमांशैः स्वकीयैः कीदृक् स्याद् ब्रूहि वेत्सि त्वमिह यदि सखेंऽशानुबन्धापवाहौ ॥

**अनुवादः — Translation**

Find a quarter increased by its third then its half; two thirds decreased by its eighth then three sevenths; and a half decreased by its eighth then increased by nine sevenths.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

Results 1/2, 1/3, 1. Each new share is of the current remainder. The index explicitly supplies a three-column layout, not yet independently verified against a scan.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-037"></a>
#### LIL-037 — Fraction addition · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 037. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 205; index Lil_37, lines 176.

**मूलपाठः — Working Sanskrit reading**

> योगोऽन्तरं तुल्यहरांशकानां कल्प्यो हरो रूपमहारराशेः ॥

**अनुवादः — Translation**

Add or subtract the numerators with equal denominators; consider an integer as having denominator one.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

तुल्यहर = same denominator; रूप = unit. W3 महारराशेः suspect; index ahāra-rāśes supports अहारराशेः. Compare BSS 12.2 without merging the readings.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-01-lil-037"></a>
#### LIL-037 · Cycle 01

**Evidence:** [Cycle 01 — original report](../shared/dossiers/lilavati-cycles/cycle-01-manual/A-manual-20261127.md); continuous locus 037. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Key phrase: योगोऽन्तरं तुल्यहरांशकानाम् ।

Word separation: योगः, अन्तरम्, तुल्य-हर-अंशकानाम्. योग = sum; अन्तर = difference; हर = denominator; अंशक = numerator; तुल्य = equal. Procedural reading: make denominators equal; add or subtract numerators; an integer is represented with denominator one. A shared positive denominator D is sufficient, not necessarily least. If D=bd, (a/b)±(c/d)=(ad±bc)/D. This follows by scaling each fraction by a unit ratio. Preserve unsimplified denominator when the source calls for it; reduction is independent. See LIL-038.

<a id="living-opening-lil-038"></a>
#### LIL-038 — Original sum and remainder · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 038. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 207–208; index Lil_38, lines 179–182.

**मूलपाठः — Working Sanskrit reading**

> पञ्चांशपादत्रिलवार्धषष्ठानेकीकृतान् ब्रूहि सखे ममैतान् । एभिश्च भागैरथ वर्ज्जितानां किं स्यात् त्रयाणां कथयाशु शेषम् ॥

**अनुवादः — Translation**

Combine a fifth, a quarter, a third, a half and a sixth; find the remainder when these are removed from three.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

Sum 29/20; remainder 31/20. Denominator 60 yields 87/60 and 93/60 before reduction.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-01-lil-038"></a>
#### LIL-038 · Cycle 01

**Evidence:** [Cycle 01 — original report](../shared/dossiers/lilavati-cycles/cycle-01-manual/A-manual-20261127.md); continuous locus 038. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The problem lists five fractions (fifth, quarter, third, half, sixth) and asks for their sum and the remainder from three. Common denominator 60 produces numerators 12,15,20,30,10. Sum 87/60=29/20; three less that sum gives 93/60=31/20. Both match the edition-based arithmetic prose (Lil_38p). The fraction list has a visibly corrupt first-token spelling in the transliterated witness; the Devanagari reading and the numerical layout support a fifth. Do not silently normalize the witness.

<a id="living-opening-lil-039"></a>
#### LIL-039 — Fraction multiplication · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 039. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 210; index Lil_39, lines 184.

**मूलपाठः — Working Sanskrit reading**

> अंशाहतिश्छेदवधेन भक्ता लब्धं विभिन्ने गुणने फलं स्यात् ॥

**अनुवादः — Translation**

The product of the numerators divided by the product of the denominators is the result of fraction multiplication.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

अंशाहति, छेदवध. For positive denominator a/b×c/d = ac/bd. The ordinary rational domain excludes zero denominators.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-01-lil-039"></a>
#### LIL-039 · Cycle 01

**Evidence:** [Cycle 01 — original report](../shared/dossiers/lilavati-cycles/cycle-01-manual/A-manual-20261127.md); continuous locus 039. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Key terms अंशाहतिः (numerator product), छेदवधः (denominator product). Procedural reading: multiply numerators, multiply denominators, divide the former by the latter. For nonzero denominators, (a/b)(c/d)=ac/bd; reducing before or after the product preserves the quantity. LIL-037 and 039 are separated halves of a rule stanza, interrupted by an example in the continuous numbering.

<a id="living-opening-lil-040"></a>
#### LIL-040 — Original multiplication problems · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 040. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 212–213; index Lil_40, lines 187–190.

**मूलपाठः — Working Sanskrit reading**

> सत्रंशरूपद्वितयेन निघ्नं ससप्तमांशद्वितयं भवेत् किम् । अर्द्धं त्रिभागेन हतं च विद्धि दक्षोऽसि भिन्ने गुणनाविधौ चेत् ॥

**अनुवादः — Translation**

Multiply two and one seventh by two and one third; multiply a half by a third.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

(7/3)(15/7)=5; (1/2)(1/3)=1/6. The fractions are additive mixed units, not self-share multipliers.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-01-lil-040"></a>
#### LIL-040 · Cycle 01

**Evidence:** [Cycle 01 — original report](../shared/dossiers/lilavati-cycles/cycle-01-manual/A-manual-20261127.md); continuous locus 040. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The two examples are (2+1/3)(2+1/7) and (1/2)(1/3). Conversion gives (7/3)(15/7)=105/21=5; 1/6. Both match Lil_40p. The operation is not a mixed-number component-wise multiplication.

<a id="living-opening-lil-041"></a>
#### LIL-041 — Fraction division · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 041. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines not located in W3 extract; index Lil_41, lines 192.

**मूलपाठः — Working Sanskrit reading**

> छेदं लवं च परिवर्त्य हरस्य शेषः कार्योऽथ भागहरणे गुणनाविधिश्च ।

**अनुवादः — Translation**

Interchange numerator and denominator of the divisor, then perform multiplication.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

This Devanagari is a working reconstruction from the roman index, not a W3 transcription. For divisor c/d with c nonzero, multiply by d/c. Root transcription remains PARTIAL.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-01-lil-041"></a>
#### LIL-041 · Cycle 01

**Evidence:** [Cycle 01 — original report](../shared/dossiers/lilavati-cycles/cycle-01-manual/A-manual-20261127.md); continuous locus 041. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The GRETIL edition-based locator preserves an instruction to exchange the divisor's numerator and denominator, then apply multiplication. The corresponding Wikisource portion jumps from the multiplication example to the division example without that rule. This is an electronic coverage difference, not evidence of a manuscript omission. हरस्य (of the divisor), परिवर्त्य (having exchanged), छेद (denominator), लव (numerator). The divisor must be nonzero in this executable rational profile; do not use this restriction to reinterpret the separate शून्यपरिकर्म rules. Proof: multiplication by the exchanged divisor produces unity. For a/b divided by c/d, c≠0 and b,d≠0, the result is ad/bc.

<a id="living-opening-lil-042"></a>
#### LIL-042 — Original division problems · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 042. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 215–216; index Lil_42, lines 195–198.

**मूलपाठः — Working Sanskrit reading**

> सत्र्यंशरूपद्वितयेन पञ्च त्र्यंशेन षष्ठं वद मे विभज्य । दर्भीयगर्भाग्रसुतीक्ष्णबुद्धिश्चेदस्ति ते भिन्नहृतौ समर्था ॥

**अनुवादः — Translation**

Divide five by two and one third; divide one sixth by one third.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

5÷(7/3)=15/7; (1/6)÷(1/3)=1/2. Index confirms; local W3 does not display preceding rule in this extract.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-01-lil-042"></a>
#### LIL-042 — linked example · Cycle 01

**Evidence:** [Cycle 01 — original report](../shared/dossiers/lilavati-cycles/cycle-01-manual/A-manual-20261127.md); continuous locus 042. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

5/(2+1/3)=15/7; (1/6)/(1/3)=1/2. Both agree with Lil_42p. Six original result values rechecked in total for 038, 040 and 042. This is numerical confirmation, not a newly completed inventory count.

<a id="living-opening-lil-043"></a>
#### LIL-043 — Fraction powers and roots · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 043. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 218–219; index Lil_43, lines 200.

**मूलपाठः — Working Sanskrit reading**

> वर्गे कृती घनविधौ तु घनौ विधेयौ हारांशयोरथ पदे च पदप्रसिद्ध्यै ॥

**अनुवादः — Translation**

Square numerator and denominator for a square; cube both for a cube; take their roots for root extraction.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

हारांशयोः = denominator and numerator. For rational roots require exact roots of numerator and denominator in the implemented nonnegative magnitude domain; other करणी representation separate.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-044"></a>
#### LIL-044 — Original fractional power exercise · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 044. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 221–222; index Lil_44, lines 203–205.

**मूलपाठः — Working Sanskrit reading**

> सार्द्धत्रयाणां कथयाशु वर्गं वर्गात्ततो वर्गपदं च मित्र । घनं च मूलं च घनात्ततोऽपि जानासि चेद्वर्गघनौ विभिन्नौ ॥

**अनुवादः — Translation**

Find the square and cube of three and a half, and then their corresponding roots.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

(7/2)²=49/4, (7/2)³=343/8, both roots 7/2. Includes solution prose in index locus; preserve distinction between rule and example.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

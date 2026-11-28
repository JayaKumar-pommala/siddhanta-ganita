# अङ्कगणित — Arithmetic and number places

[General Sanskrit source corpus](GENERAL_MATHEMATICS.md) · [Research roadmap](MATHEMATICS_ROADMAP.md)

Selected source-based rules; not the complete historical domain.

## दशगुणस्थान — decimal places

[Original Sanskrit, translation and lexical notes — AB 2.2](GENERAL_MATHEMATICS.md#general-ab-2-2)

The governing instruction is multiplication by ten at each successive place. The named sequence is not a claim about the origin of the written zero glyph. A positional number can be accumulated from its digits using the same rule.

**Formula:** p[k+1] = 10 p[k]; accumulated value v ← 10v + digit.

**Worked example:** 307 = (3×10+0)×10+7. The empty position contributes no units but retains the place.

**Implementation:** `src/arithmetic.py: place_value`.

## वर्ग एवं घन

[Original Sanskrit, translation and lexical notes — AB 2.3](GENERAL_MATHEMATICS.md#general-ab-2-3)

The numerical operation and its geometric realization are distinguished in one verse. Products of equal lengths yield the area or volume in corresponding units. The twelve edges characterize a cube, not twelve faces.

**Formula:** वर्ग = a×a; घन = a×a×a.

**Worked example:** Side 5 gives area 25 and volume 125.

**Implementation:** `src/arithmetic.py: square, cube`.

## धन, ऋण, ख — addition

[Original Sanskrit, translation and lexical notes — BSS 18.30](GENERAL_MATHEMATICS.md#general-bss-18-30)

The outcome for opposite signs is determined by the larger magnitude. The verse lists the zero case explicitly, so zero is not a missing value.

**Formula:** 7+(−7)=0; (−7)+(−3)=−10.

**Worked example:** −5+2=−3; 0+2=2.

**Implementation:** `src/arithmetic.py: signed_operation`.

## विशोधन — subtraction

[Original Sanskrit, translation and lexical notes — BSS 18.31](GENERAL_MATHEMATICS.md#general-bss-18-31)

Like-signed subtraction is not merely absolute difference. Reversal is necessary when the subtrahend has the greater magnitude. The next verse supplies the unlike-sign and zero rules.

**Formula:** For positive magnitudes x<y, x−y=−(y−x); −x−(−y)=y−x.

**Worked example:** 3−7=−4; −3−(−7)=4.

**Implementation:** `src/arithmetic.py: signed_operation`.

## शून्य एवं विपरीतचिह्न — subtraction

[Original Sanskrit, translation and lexical notes — BSS 18.32](GENERAL_MATHEMATICS.md#general-bss-18-32)

Subtracting unlike signs adds their magnitudes, preserving the sign of the minuend. This clarifies the executable signed subtraction profile without treating the whole series as a modern axiomatic system.

**Formula:** −a−b=−(a+b); a−(−b)=a+b for a,b≥0.

**Worked example:** −5−3=−8; 5−(−3)=8; 5−0=5.

**Implementation:** `src/arithmetic.py: signed_operation`.

## घात — signed multiplication

[Original Sanskrit, translation and lexical notes — BSS 18.33](GENERAL_MATHEMATICS.md#general-bss-18-33)

The sign is independent of the magnitude multiplication. Multiplication by zero is an explicit case.

**Formula:** (−a)(−b)=ab; (−a)b=−ab; 0×a=0.

**Worked example:** −4×−3=12; −4×3=−12; −4×0=0.

**Implementation:** `src/arithmetic.py: signed_operation`.

## भक्त — signed division and textual zero case

[Original Sanskrit, translation and lexical notes — BSS 18.34](GENERAL_MATHEMATICS.md#general-bss-18-34)

The zero-over-zero clause must be preserved as part of the historical text. It is not used as a rule in the executable rational-number profile: that profile has a separately declared nonzero divisor domain. No interpretation by modern conventions is imposed on the original clause.

**Formula:** For nonzero divisors, like signs yield positive and unlike signs negative. Textual 0/0 clause recorded separately.

**Worked example:** −12/−3=4; 12/−3=−4. Zero-divisor requests raise a domain exception.

**Implementation:** `src/arithmetic.py: signed_operation (nonzero domain)`.

## खच्छेद — zero denominator and square

[Original Sanskrit, translation and lexical notes — BSS 18.35](GENERAL_MATHEMATICS.md#general-bss-18-35)

The zero-denominator expression is retained as a historical textual object, not converted to an infinity, a regular fraction, or another later convention. The nonzero division and square clauses are separable. The compressed ending remains a working translation pending commentary.

**Formula:** a/0 is recorded as a zero-denominator expression; 0/a=0 for a≠0; (−a)²=a².

**Worked example:** 0/5=0; (−6)²=36. No arithmetic on a/0 in this profile.

**Implementation:** `src/arithmetic.py: square and signed_operation (partial)`.

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Preserve the positional number names of each source independently. Alternative multiplication, square and cube calculations reproduce the same quantities with different layouts.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [arithmetic](../src/arithmetic.py) · [lilavati_arithmetic](../src/lilavati_arithmetic.py) · [lilavati_procedures](../src/lilavati_procedures.py) · [lilavati_triangle_constructions](../src/lilavati_triangle_constructions.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Sanskrit locus studies, examples and reasoning

<a id="living-opening-lil-009"></a>
#### LIL-009 — Invocation · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 009. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 123–124; index Lil_9, lines 71–72.

**मूलपाठः — Working Sanskrit reading**

> लीलागललुलल्लोलकालव्यालविलासिने । गणेशाय नमो नीलकमलामलकान्तये ॥

**अनुवादः — Translation**

Salutation to Gaṇeśa, playing with the dark moving serpent at his neck and possessing the pure lustre of a blue lotus.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

No mathematical formula. W3 restarts local numbering at 1; continuous locus 9.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-010"></a>
#### LIL-010 — Number names · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 010. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 125–126; index Lil_10, lines 74–75.

**मूलपाठः — Working Sanskrit reading**

> एकदशशतसहस्रायुतलक्षप्रयुतकोटयः क्रमशः । अर्बुदमब्जं खर्वनिखर्वमहापद्मशङ्कवस्तस्मात् ॥

**अनुवादः — Translation**

The successive names are eka, daśa, śata, sahasra, ayuta, lakṣa, prayuta, koṭi, arbuda, abja, kharva, nikharva, mahāpadma and śaṅku.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

The place sequence starts at 1 and proceeds by factors of ten, explicitly stated in locus 11. Do not conflate this sequence with other texts' distinct number names.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-011"></a>
#### LIL-011 — Place values · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 011. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 127–128; index Lil_11, lines 77–79.

**मूलपाठः — Working Sanskrit reading**

> जलधिश्चान्त्यं मध्यं परार्द्धमिति दशगुणोत्तराः संज्ञाः । संख्यायाः स्थानानां व्यवहारार्थं कृताः पूवैः ॥

**अनुवादः — Translation**

Jaladhi, antya, madhya and parārdha follow; the successive place names were made by earlier teachers, each tenfold, for numerical practice.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

दशगुणोत्तर = each next place ten times previous. W3 पूवैः is suspect; index pūrvais supports पूर्वैः. Last named place = 10^17, not a limit on arithmetic.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-012"></a>
#### LIL-012 — Addition and subtraction · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 012. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 129; index Lil_12, lines 81.

**मूलपाठः — Working Sanskrit reading**

> कार्यः क्रमादुत्क्रमतोऽथवाङ्कयोगो यथास्थानकमन्तरं वा ॥

**अनुवादः — Translation**

Add or take the difference of digits according to their place, proceeding in order or in reverse order.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

यथास्थानकम् = according to corresponding place. Carry/borrow are a derived implementation convention; split half-stanza pairs with 14.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-09-lil-012"></a>
#### LIL-012 — सङ्कलित and व्यवकलित · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/A-ondemand-09.md); continuous locus 012. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> कार्यः क्रमादुत्क्रमतोऽथवाङ्कयोगो यथास्थानकमन्तरं वा ।

Add or subtract figures by corresponding place, in forward or reverse order. यथास्थानकम् = according to position; क्रम/उत्क्रम = ordinary/reversed order. PCL p.31 explains alignment of equal places; it also describes the dot in an empty place in the following example. The commentary apparatus fn.37 reports that A omits the portion including this description. This is not evidence for every manuscript's numeral shapes.

<a id="living-opening-lil-013"></a>
#### LIL-013 — Original exercise · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 013. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 131–134; index Lil_13, lines 85–87.

**मूलपाठः — Working Sanskrit reading**

> अये बाले लीलावति मतिमति ब्रूहि सहितान् द्विपञ्चद्वात्रिंशत्त्रिनवतिशताऽष्टादश दश । शतोपेतानेतानयुतवियुतांश्चापि वद मे यदि व्यक्ते युक्तिव्यवकलनमार्गेऽसि कुशला ॥

**अनुवादः — Translation**

Add 2, 5, 32, 193, 18, 10 and 100, and subtract the sum from ten thousand.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

Sum 360; remainder 9640. The index prose supplies the same results. Read त्रिनवतिशत as 193, not 93 or 9300.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-09-lil-013"></a>
#### LIL-013 — Original arithmetic example · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/A-ondemand-09.md); continuous locus 013. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The source gives 2, 5, 32, 193, 18, 10, 100, requests their sum and their removal from 10,000. The original outcomes are 360 and 9,640. Verify `2+5+32+193+18+10+100=360` and `10000−360=9640`. The original root quotation and fuller translation remain in [opening audit](lilavati/OPENING_LOCUS_AUDIT.md#lil-013); no new claim of diplomatic collation. PCL p.31 describes arranging the numerals for both operations. The original count and place alignment are preserved.

<a id="living-opening-lil-014"></a>
#### LIL-014 — Multiplication by parts · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 014. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 135–136; index Lil_14, lines 89–90.

**मूलपाठः — Working Sanskrit reading**

> गुण्यान्त्यमङ्कं गुणकेन हन्यादुत्सारितेनैवमुपान्तिमादीन् । गुण्यस्त्वधोऽधोगुणखण्डतुल्यस्तैः खण्डकैः संगुणितो युतो वा ।

**अनुवादः — Translation**

Multiply successive digits of the multiplicand by the multiplier, shifting places; alternatively multiply by parts of the multiplier and add the results.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

गुण्य = multiplicand; गुणक = multiplier; खण्ड = part. For 135×12, 135×4+135×8 = 1620. Joins the split text from 12; prose layout not facsimile.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-015"></a>
#### LIL-015 — Multiplication variants · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 015. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 137–138; index Lil_15, lines 91–92.

**मूलपाठः — Working Sanskrit reading**

> भक्तो गुणः शुध्यति येन तेन लब्ध्वा च गुण्यो गुणितः फलं वा । द्विधा भवेद्रूपविभाग एवं स्थानैः पृथग्वा गुणितः समेतः ।

**अनुवादः — Translation**

Use an exact divisor of the multiplier and its quotient as successive multipliers; alternatively split into parts or place values, multiply and combine.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

135×12 = 135×4×3; 135×10+135×2 = 1620. Distinguish factor split from additive split. The W3 reading लब्ध्वा is retained, not silently normalized.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-016"></a>
#### LIL-016 — Chosen offset · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 016. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 139; index Lil_16, lines 94.

**मूलपाठः — Working Sanskrit reading**

> इष्टोनयुक्तेन गुणेन निघ्नोऽभीष्टघ्नगुण्यान्वितवर्जितो वा ॥

**अनुवादः — Translation**

Multiply by a conveniently decreased or increased multiplier, then respectively add or subtract the multiplicand multiplied by the chosen amount.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

135×(20−8) = 2700−1080 =1620; 135×(10+2)=1350+270. Derived sign pairing follows conservation of product.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-017"></a>
#### LIL-017 — Original multiplication exercise · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 017. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 141–144; index Lil_17, lines 97–99.

**मूलपाठः — Working Sanskrit reading**

> बाले बालेकुलरङ्गलोलनयने लीलावति प्रोच्यतां पञ्चत्र्येकमिता दिवाकरगुणा अङ्काः कति स्युर्यदि । रूपस्थानविभागखण्डगुणने कल्यासि कल्याणिनि छिन्नास्तेन गुणेन ते च गुणिता जाताः कति स्युर्वद ॥

**अनुवादः — Translation**

Find the product of 135 and twelve, and recover the multiplicand by division.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

W3 has corrupt address बालेकुलरङ्ग; index bāla-kuraṅga. Six arithmetic realizations and three division layouts in the associated index prose. Result 1620; quotient 135.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-018"></a>
#### LIL-018 — Division · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 018. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 145–146; index Lil_18, lines 100–103.

**मूलपाठः — Working Sanskrit reading**

> भाज्याद्धरः शुध्यति यद्गुणः स्यादन्त्यात् फलं तत् खलु भागहरे । समेन केनाप्यपवर्त्य हारभज्यौ भजेद्वा सति सम्भवे तु ॥

**अनुवादः — Translation**

Find the multiple of the divisor that can be subtracted from the leading part of the dividend. Alternatively cancel a common factor in dividend and divisor before dividing.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

भाज्य, हार, फल, अपवर्त्य. 1620÷12 = 540÷4 = 405÷3 =135. Common cancellation preserves quotient. W3 हारभज्यौ spelling is provisional.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-019"></a>
#### LIL-019 — Square by place · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 019. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 148–149; index Lil_19, lines 104–105.

**मूलपाठः — Working Sanskrit reading**

> समद्विघातः कृतिरुच्यतेऽथ स्थाप्योऽन्त्यवर्गो द्विगुणान्त्यनिघ्नाः । स्वस्वोपरिष्टाच्च तथाऽपरेऽङ्कास्त्यक्त्वान्त्यमुत्सार्य्य पुनश्च राशिम् ॥

**अनुवादः — Translation**

A square is the product of two equal quantities. Set down the square of the leading digit and twice its products with the remaining digits, repeating the process.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

कृति = square; द्विगुण = twice. For two parts u,v, expansion gives u²+2uv+v²; for more places repeat. No claim of original written alignment.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-020"></a>
#### LIL-020 — Square alternatives · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 020. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 150–151; index Lil_20, lines 107–108.

**मूलपाठः — Working Sanskrit reading**

> खण्डद्वयस्याभिहतिर्द्विनिघ्नी तत्खण्डवर्गैक्ययुता कृतिर्वा । इष्टोनयुग्राशिवधः कृतिः स्यादिष्टस्य वर्गेण समन्वितो वा ॥

**अनुवादः — Translation**

The square is twice the product of two parts plus their squares, or the product of the quantity diminished and increased by a chosen amount plus that amount's square.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

(u+v)²=u²+2uv+v²; N²=(N−e)(N+e)+e². 297²=294×300+9=88209. Existing square_shift implementation.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-021"></a>
#### LIL-021 — Original square examples · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 021. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 153–154; index Lil_21, lines 111–113.

**मूलपाठः — Working Sanskrit reading**

> सखे नवानाञ्च चतुर्दशानां ब्रूहि त्रिहीनस्य शतत्रयस्य । पञ्चोत्तरस्याप्ययुतस्य वर्गं जानसि चेद्वर्गविधानमार्गम् ॥

**अनुवादः — Translation**

Find the squares of 9, 14, 297 and 10005.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

Results 81,196,88209,100100025; source also splits 9 into 4+5 and 14 into 6+8 or 4+10. Tests verify these outputs, not all historical layouts.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-024"></a>
#### LIL-024 — Cube · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 024. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 165–166; index Lil_24, lines 123–124.

**मूलपाठः — Working Sanskrit reading**

> समत्रिघातश्च घनः प्रदिष्टः स्थाप्यो घनोऽन्त्यस्य ततोऽन्त्यवर्गः । आदित्रिनिघ्नस्तत आदिवर्गस्त्र्यन्त्याहतोऽथादिघनश्च सर्वे ।

**अनुवादः — Translation**

The cube is a product of three equal quantities; set down the first cube, three times its square times the other part, three times the other's square times the first, and the other cube.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

समत्रिघात; expansion a³+3a²b+3ab²+b³. The layout continues into 25.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-025"></a>
#### LIL-025 — Cube by places · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 025. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 167–168; index Lil_25, lines 125–126.

**मूलपाठः — Working Sanskrit reading**

> स्थानान्तरत्वेन युता घनः स्यात् प्रकल्प्य तत्खण्डयुगं ततोऽन्त्यम् । एवं मुहुर्वर्गघनप्रसिद्धा वाद्याङ्कतो वा विधिरेष कार्य्यः ॥

**अनुवादः — Translation**

Combine the terms according to their places for the cube; repeat the procedure with two parts, proceeding through the digits.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

स्थानान्तर = place shift; खण्डयुग = two parts. Generalized recurrence is an arithmetic reconstruction. W3 split प्रसिध्दा वाद्याङ्कतो suspect; index gives varga-ghana-prasiddhau ādya-aṅkatas.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-026"></a>
#### LIL-026 — Cube alternatives · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 026. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 169–170; index Lil_26, lines 128–129.

**मूलपाठः — Working Sanskrit reading**

> खण्डाभ्यां वा हतो राशिस्त्रिघ्नः खण्डघनैक्ययुक् । वर्गमूलघनः स्वघ्नो वर्गराशेर्घनो भवेत् ॥

**अनुवादः — Translation**

Multiply the quantity by its two parts and by three, add the cubes of those parts; alternatively the cube of a square quantity is the square of the cube of its root.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

N³=3abN+a³+b³ for N=a+b; if N=r² then N³=(r³)². Example 9=4+5, 3×4×5×9+64+125=729.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

<a id="living-opening-lil-027"></a>
#### LIL-027 — Original cube exercise · Opening audit

**Evidence:** [Opening audit — original report](lilavati/OPENING_LOCUS_AUDIT.md); continuous locus 027. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Witness locators:** W3 lines 172–173; index Lil_27, lines 133–135.

**मूलपाठः — Working Sanskrit reading**

> नवघनं त्रिघनस्य घनं तथा कथय पञ्चघनस्य घनञ्च मे । घनपदञ्च ततोऽपि घनात् सखे यदि घनेऽस्ति घना भवतो मतिः ॥

**अनुवादः — Translation**

Find the cube of 9, the cube of the cube of 3, and the cube of the cube of 5; extract the roots of the results.

**भावार्थः / प्रक्रियार्थः — Meaning, terms and native mathematical reading**

729,19683,1953125; roots 9,27,125. The associated text demonstrates splits of 9 and 27 separately.

**Evidence status:** Electronic source comparison only. Independent manuscript/early commentary/linguistic verification not complete.

## Cross-domain consolidation through Cycle 09

LIL-45–47 zero-related textual profile, not executable zero division. See [ZERO_OPERATIONS](ZERO_OPERATIONS.md#living-02-lil-045).

Native unit chains must not be silently translated to physical modern standards. See [MEASUREMENT_SYSTEMS](MEASUREMENT_SYSTEMS.md#living-09-lil-002).

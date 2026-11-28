# क्षेत्रगणित — Plane geometry

[General Sanskrit source corpus](GENERAL_MATHEMATICS.md) · [Research roadmap](MATHEMATICS_ROADMAP.md)

Selected source-based rules; not the complete historical domain.

## स्थूलफल एवं सूक्ष्मफल

[Original Sanskrit, translation and lexical notes — BSS 12.21](GENERAL_MATHEMATICS.md#general-bss-12-21)

The four-factor construction gives a triangle when the fourth side is zero in the algebraic specialization. For quadrilaterals the implementation requires a cyclic configuration, since side lengths alone are insufficient in general. This is a stated domain restriction of the reconstruction, not an inserted Sanskrit reading. The coarse first clause is retained for research but not implemented here.

**Formula:** s=(a+b+c+d)/2; area²=(s−a)(s−b)(s−c)(s−d). Triangle: d=0.

**Worked example:** 3,4,5 triangle gives s=6 and area²=36. Cyclic rectangle 3,4,3,4 gives area²=144.

**Implementation:** `src/plane_geometry.py: triangle_area_squared, cyclic_quadrilateral_area_squared`.

## समचतुरश्रस्याक्ष्णया — doubling a square

[Original Sanskrit, translation and lexical notes — BaudhSS 0.9](GENERAL_MATHEMATICS.md#general-baudhss-0-9)

Take the cord from one corner to the opposite corner and use it as the side of the new square. The statement describes an area-doubling construction rather than a demand to express the cord as a rational number.

**Formula:** new side²=2a².

**Worked example:** For side 6, doubled area is 72 square units.

**Implementation:** `src/plane_geometry.py: diagonal_squared(a,a)`.

## दीर्घचतुरश्रस्याक्ष्णया — rectangle diagonal

[Original Sanskrit, translation and lexical notes — BaudhSS 0.12](GENERAL_MATHEMATICS.md#general-baudhss-0-12)

The areas of squares constructed on the two side cords sum to the area of the square constructed on the diagonal. The squared length is exact without requiring a root approximation.

**Formula:** d²=a²+b².

**Worked example:** Side cords 3 and 4 give squared diagonal 25; diagonal 5.

**Implementation:** `src/plane_geometry.py: diagonal_squared`.

## नानाचतुरश्रसमास — joining squares

[Original Sanskrit, translation and lexical notes — BaudhSS 1.1](GENERAL_MATHEMATICS.md#general-baudhss-1-1)

The construction uses the two original sides as perpendicular measures. The diagonal generates a square whose area is the sum. The working translation interprets the marking of the strip in context.

**Formula:** c²=a²+b².

**Worked example:** Squares of side 5 and 12 combine to a square of side 13.

**Implementation:** `src/plane_geometry.py: joined_square_side_squared`.

## द्विकरणी — fractional cord approximation

[Original Sanskrit, translation and lexical notes — BaudhSS 1.12](GENERAL_MATHEMATICS.md#general-baudhss-1-12)

The fourth refers to the third part and its own thirty-fourth is removed. This is a finite construction rule for the doubled-square diagonal. Its excess can be established solely by squaring the resulting fraction.

**Formula:** a(1+1/3+1/12−1/408)=577a/408. Since 577²−2×408²=1, its squared excess is a²/408².

**Worked example:** For a=408, the cord is 577; the target doubled area is 332928, constructed square 332929.

**Implementation:** `src/plane_geometry.py: double_square_side`.

## द्विकरणी — independent cord witness

[Original Sanskrit, translation and lexical notes — ApastSS 1.6](GENERAL_MATHEMATICS.md#general-apastss-1-6)

This witness gives the same arithmetic instruction as the separately recorded Baudhayana passage. It is not merged into that passage or treated as proof of independent historical origin. The same mathematical implementation serves two source references.

**Formula:** a×577/408.

**Worked example:** a=12 → 577/34; squared excess 1/1156 square units.

**Implementation:** `src/plane_geometry.py: double_square_side`.

![Technical construction](../assets/images/rope-geometry.svg)



## Cycle 08 research

[भुजा, कोटि and कर्ण](lilavati/LILAVATI_CYCLE_08.md).

## Living dossier update — through Cycle 09

Documentation-only consolidation of the accessible opening audit and manual cycles 01–09. **Evidence status remains working review:** Sanskrit quotations, translations, numerical layouts and procedural explanations are carried over from the cited reports. Where a report contains only a key phrase or procedural reading, it is not expanded into an invented complete verse. Earlier source profiles are retained above; repeated reviews below remain independent. No new textual authority, manuscript reading, or completion promotion is asserted.

Perpendicular geometry, fixed-side constructions, diagonal-based areas, selected quadrilateral profiles and सूची require their recorded geometric conditions. No general area from four sides alone. Interpolation reports do not authorize removing verses.

[Source and variant dossier](collation/LILAVATI_CYCLE_SOURCE_AUDIT.md) · [Formula register](../docs/FORMULAS.md) · [Implementation register](../docs/IMPLEMENTATION_REGISTER.md) · [Validation](../docs/VALIDATION.md).

**Relevant executable modules:** [plane_geometry](../src/plane_geometry.py) · [lilavati_procedures](../src/lilavati_procedures.py) · [lilavati_triangle_constructions](../src/lilavati_triangle_constructions.py) · [lilavati_proportion_and_geometry](../src/lilavati_proportion_and_geometry.py) · [lilavati_mixtures_and_constructions](../src/lilavati_mixtures_and_constructions.py) · [lilavati_progression_and_solids](../src/lilavati_progression_and_solids.py). The module may include other procedures; follow the individual locus conditions and implementation register.

### Consolidated formula rows

Copied from the [cycle formula register](../docs/LILAVATI_CYCLE_FORMULAS.md), retaining its source-specific conditions. The Cycle 09 table has a different third-column meaning (formula/condition rather than callable).

**05 · Proportion, exchange and quadrilateral geometry**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 178–180 | `p=(b²+l²−r²)/(2b); h²=l²−p²` | `triangle_components`; valid triangle; signed projection |
| 180–183 | `D₂²=(p−q)²+(h+k)²; A=b(h+k)/2` | `quadrilateral_diagonal_exact`; opposite-side triangles, rational heights; no generic side-only formula |
| 184–185 | `p,h²` from triangle on base b−t; diagonals² `(p+t)²+h²,(b−p)²+h²`; area² `((b+t)/2)²h²` | `parallel_side_geometry`; b>t>0 |

**06 · Mixtures, gems, gold, and special quadrilateral / सूची construction**

| Locus | Arithmetic | Callable / scope |
|---|---|---|
| 188 | `A=ab+cd; B=ad+bc; C=ac+bd; diagonal²=(BC/A,AC/B)` | `prescribed_diagonal_squares`; specially constructed configuration |
| 189–190 | Right triples `(p,q,h),(r,s,k)` → sides `(rh,pk,sh,qk)`, diagonals `(ps+qr,pr+qs)`, alternate hk | `constructed_quad_from_right_triangles` |
| Commentary p.56 (pp.93–94) | `R²=ABC/[(T−2a)(T−2b)(T−2c)(T−2d)]` | `commentary_circumradius_squared`; eligible commentary-only profile, not arbitrary quadrilateral |
| 193–194 | `P_i=b−o_i; lower_height_i=o_i h_(1−i)/P_(1−i); lower_diagonal_i=o_i D_(1−i)/P_(1−i)` | `sandhi_segments`; interior feet, verified right-triangle lengths |
| 195 | `p=bh/(b−u), q=bk/(b−v); z=pq/(p+q); base parts=(bz/q,bz/p)` | `diagonal_crossing` |
| 196–198 | `w=uk/h; den=w+v; z=bk/den; base parts=(bw/den,bv/den); lengths=(az/h,cz/k)` | `suchi_extension`; extension-apex geometry |

**08 · Inverse accumulation, four-pāda counts, perpendicular geometry and solid measures**

| Locus | Native operations and domain | Callable |
|---|---|---|
| 135–136 | `K²=B²+C²`, `C²=K²−B²`, `B²=K²−C²`; positive perpendicular sides | `right_side_root` (exact Karani) |

**Cycle 09 — जात्य and आसन्नमूल**

| Locus | Procedure | Formula and condition |
|---|---|---|
| 138 | वर्गयोग, वर्गान्तर | (a−b)²+2ab; (a+b)(a−b) |
| 141 | Fixed leg a | k=2at/(t²−1), c=tk−a; t>1 |
| 142 | Fixed leg a | u=a²/t; k=(u−t)/2,c=(u+t)/2; 0<t<a |
| 144 | Fixed hypotenuse c | k=2ct/(t²+1), a=tk−c; t>1 |
| 146 | Alternate fixed hypotenuse | q=2c/(t²+1), k=c−q,a=tq; t>1 |
| 149 | Broken pole | d=b²/S, h=(S−d)/2, c=(S+d)/2; 0<b<S and level ground |

### Linked constructions

![lilavati triangle](../assets/images/lilavati-triangle.svg)

![diagonal 77 85](../assets/images/diagonal-77-85.svg)

![suchi construction](../assets/images/suchi-construction.svg)

![cycle09 triangle fixed leg](../assets/images/cycle09-triangle-fixed-leg.svg)

![cycle09 bamboo](../assets/images/cycle09-bamboo.svg)

![lilavati leaf24 trapezium](../assets/images/lilavati-leaf24-trapezium.svg)

### Sanskrit locus studies, examples and reasoning

<a id="living-08-lil-135"></a>
#### LIL-135 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/A-ondemand-08.md); continuous locus 135. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> इष्टो बाहुर्यः स्यात्तत्स्पर्धिन्यां दिशीतरो बाहुः ।
> त्र्यस्रे चतुरस्रे वा सा कोटिः कीर्तिता तज्ज्ञैः ॥

**पदार्थ:** बाहु — chosen side; तत्स्पर्धिनी दिश् — transverse direction; त्र्यस्र — triangle; चतुरस्र — quadrilateral; कोटि — other perpendicular side. **अनुवाद:** The chosen side is the base; the other side in the transverse direction in a triangle or quadrilateral is termed the perpendicular by those versed in it.

**भावार्थ:** Defines the geometric roles before the numerical rule. परमेश्वर pp.76–77 illustrates the perpendicular directions as east–west and north–south and explicitly distinguishes the case where they are not perpendicular. These designations are relative to the chosen construction, not a requirement that every triangle be oriented geographically.

<a id="living-08-lil-136"></a>
#### LIL-136 · Cycle 08

**Evidence:** [Cycle 08 — original report](../shared/dossiers/lilavati-cycles/cycle-08/A-ondemand-08.md); continuous locus 136. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> तत्कृत्योर्योगपदं कर्णो दोःकर्णवर्गयोर्विवरात् ।
> मूलं कोटिः कोटिश्रुतिकृत्योरन्तरात्पदं बाहुः ॥

**पदार्थ:** कृति — square; योगपद — root of sum; कर्ण/श्रुति — hypotenuse; विवर/अन्तर — difference; दोः/बाहु — base; कोटि — perpendicular. **अनुवाद:** The root of the sum of the two squares is the hypotenuse. The root of the difference between the squares of the hypotenuse and base is the perpendicular; the root of the difference between the squares of the hypotenuse and perpendicular is the base.

**गणित:** `K²=B²+C²`, `C²=K²−B²`, `B²=K²−C²`. Positive perpendicular legs are assumed; a supplied hypotenuse must exceed the known leg. Return exact करणी for irrational roots. The adjacent original LIL-137 example (contextual only) uses 3,4,5 and all three directions. The `right_side_root` callable is a common interface for this verse. Earlier शुल्बसूत्र diagonal-area and आर्यभटीयम् 2.17 results remain separate source evidence; see [existing foundational proof dossier](MATHEMATICAL_PROOFS.md). No historical priority inference from the common mathematical identity.

**Evidence boundaries:** Working root readings, translations and computational reasoning are present for the ten numbered loci. Independent Sanskrit proofreading, full padaccheda/anvaya in critical form, manuscript image collation and complete early-commentary comparison are not closed. Existing code for progressions and currency is reused. See [tests](../shared/dossiers/lilavati-cycles/cycle-08/tests/test_cycle08.py).

<a id="living-09-lil-137"></a>
#### LIL-137 — Given two perpendicular sides · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 137. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> कोटिश्चतुष्टयं यत्र दोस्त्रयं तत्र का श्रुतिः ।
> कोटिं दोःकर्णतः कोटिश्रुतिभ्यां च भुजं वद ॥

Where the perpendicular is four and the other side three, what is the hypotenuse? Recover the perpendicular from the other side and hypotenuse, and the other side from the perpendicular and hypotenuse. श्रुति = कर्ण; दोः = भुजा. Verify 3²+4²=25, 25−9=16, 25−16=9. The existing `right_side_root` from cycle 08 covers all three directions.

<a id="living-09-lil-138"></a>
#### LIL-138 — Alternative वर्गयोग and वर्गान्तर · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 138. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> राश्योरन्तरवर्गेण द्विघ्ने घाते युते तयोः ।
> वर्गयोगो भवेदेवं तयोर्योगान्तराहतिः ।
> वर्गान्तरं भवेदेवं ज्ञेयं सर्वत्र धीमता ॥

To twice the product of the two quantities add the square of their difference to get the sum of their squares. Their sum multiplied by their difference gives the difference of squares. पदच्छेद: राश्योः अन्तरवर्गेण द्विघ्ने घाते युते तयोः; योग-अन्तर-आहतिः. Proof (editorial): (a−b)²+2ab=a²+b²; (a+b)(a−b)=a²−b². Original 3,4 gives 24+1=25; 5,3 gives 8×2=16. PCL p.77 explicitly restates both rules (local 85), and explains their use in following bamboo and related problems. New `square_sum_difference` preserves signed difference; the native positive quantities are a subset of its rational software domain.

<a id="living-09-lil-139"></a>
#### LIL-139 — Equal fractional legs · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 139. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> साङ्घ्रित्रयमितो बाहुर्यत्र कोटिश्च तावती ।
> तत्र कर्णप्रमाणं किं गणक ब्रूहि मे द्रुतम् ॥

Where each perpendicular side is three and a fourth, determine the hypotenuse. साङ्घ्रि = together with a quarter. The squared hypotenuse is 2(13/4)²=169/8. Retain the exact करणी when approximation is not requested. W3 has बाहुर्यत्र with a different surrounding spelling; working normalization follows the indexed incipit.

<a id="living-09-lil-141"></a>
#### LIL-141 — Fixed भुजा, first method · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 141. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> इष्टो भुजोऽस्माद्द्विगुणेष्टनिघ्नादिष्टस्य कृत्यैकवियुक्तयाप्तम् ।
> कोटिः पृथक् सा इष्टगुणा भुजोना कर्णो भवेत् त्र्यस्रमिदं तु जात्यम् ॥

Choose the leg a and another quantity t. Multiply a by twice t and divide by t²−1 to get कोटि k; multiply k by t and remove a to obtain कर्ण c. इष्ट = chosen; एकवियुक्त = diminished by one; जात्य = the prescribed perpendicular triangle. Require a>0,t>1 for positive lengths. Formula k=2at/(t²−1), c=tk−a. Proof: c²−k²=(t²−1)k²−2atk+a²=a². PCL p.78 explains the successive operations. W3 reads स्वेष्टगुणा and हि जात्यम्; wording kept as a working normalization against the locator; no emendation adopted as definitive.

<a id="living-09-lil-142"></a>
#### LIL-142 — Fixed भुजा, difference method · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 142. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> इष्टो भुजस्तत्कृतिरिष्टभक्ता द्विस्थापितेष्टोनयुतार्धिता वा ।
> तौ कोटिकर्णाविति कोटितो वा बाहुश्रुती चाकरणीगते स्तः ॥

Divide the square of the chosen leg by another chosen quantity; place twice, decrease and increase by that chosen quantity, halve. Obtain the other leg and hypotenuse. अकरणीगत = not requiring an unresolved root quantity in this construction. Set u=a²/t. Then k=(u−t)/2, c=(u+t)/2. Require 0<t<a for both lengths positive. Since (c+k)(c−k)=ut=a², the relation follows directly from 138. This is a different parameterization from 141, not identical outputs for identical t. PCL p.78 explains the duplicated quotient and the two half-results.

<a id="living-09-lil-143"></a>
#### LIL-143 — Given side 12 · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 143. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> भुजे द्वादशके यौ यौ कोटिकर्णावनेकधा ।
> प्रकाराभ्यां वद क्षिप्रं तौ तावकरणीगतौ ॥

Find several pairs without unresolved roots for leg 12 by both methods. Original numerical layout, locator line 624:

| Method | Chosen | Other leg | Hypotenuse |
|---|---:|---:|---:|
| 141 | 2 | 16 | 20 |
| 141 | 3 | 9 | 15 |
| 141 | 5 | 5 | 13 |
| 142 | 2 | 35 | 37 |
| 142 | 4 | 16 | 20 |
| 142 | 6 | 9 | 15 |

All six reproduced; positive rational results are allowed by software and are not falsely advertised as integer-only. ![Fixed leg constructions](../assets/images/cycle09-triangle-fixed-leg.svg)

<a id="living-09-lil-144"></a>
#### LIL-144 — Fixed कर्ण, first method · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 144. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> इष्टेन निघ्नाद्द्विगुणाच्च कर्णादिष्टस्य कृत्यैकयुजा यदाप्तम् ।
> कोटिर्भवेत्सा पृथगिष्टनिघ्नी तत्कर्णयोरन्तरमत्र बाहुः ॥

Double the given hypotenuse c and multiply by t; divide by t²+1 for k, multiply k by t and take its difference from c for a. With t>1, a=tk−c>0. The source condition is a valid construction; the software restricts parameters to positive rational lengths. Proof: k²+(tk−c)²=(t²+1)k²−2ctk+c²=c². PCL p.79 confirms the steps.

<a id="living-09-lil-145"></a>
#### LIL-145 — Given hypotenuse 85 · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 145. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> पञ्चाशीतिमिते कर्णे यौ यावकरणीगतौ ।
> स्यातां कोटिभुजौ तौ तौ वद कोविद सत्वरम् ॥

With hypotenuse 85, state suitable perpendicular legs. Original chosen 2 produces k=68,a=51; chosen 4 gives k=40,a=75. Both are verified exactly.

<a id="living-09-lil-146"></a>
#### LIL-146 — Fixed hypotenuse, second method · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 146. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> इष्टवर्गेण सैकेन द्विघ्नः कर्णोऽथवा हृतः ।
> फलोनः श्रवणः कोटिः फलमिष्टगुणं भुजः ॥

Divide twice the hypotenuse by t²+1. Remove the quotient from the hypotenuse for one leg, and multiply the quotient by t for the other. q=2c/(t²+1); k=c−q, a=tq. The labels are swapped relative to 144 for the same choice. PCL p.79 explicitly distinguishes label difference from actual form. At 85 and t=2, legs are 68 and 51; at t=4, legs are 40 and 75.

<a id="living-09-lil-147"></a>
#### LIL-147 — Two chosen quantities · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 147. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> इष्टयोराहतिर्द्विघ्नी कोटिर्वर्गान्तरं भुजः ।
> कृतियोगस्तयोरेव कर्णश्चाकरणीगतः ॥

Twice the product gives कोटि, the difference of squares gives भुजा, and the sum of squares gives कर्ण. For p>q>0: (p²−q²,2pq,p²+q²). Proof by expansion. PCL p.79 explains the three operations. This was already implemented in `right_triangle`; do not duplicate. W3 has द्विघ्नो and एवं; variants left separate.

<a id="living-09-lil-148"></a>
#### LIL-148 — Original triangle enumeration · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 148. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> यैर्यैस्त्र्यस्रं भवेज्जात्यं कोटिदोःश्रवणैः सखे ।
> त्रीनप्यविदितानेतांस्तांस्तान् ब्रूहि क्षिप्रं विचक्षण ॥

Find various triples of mutually unknown sides giving a जात्य triangle. Indexed examples use choices (2,1), (2,3), (2,4): unordered legs and hypotenuse are (3,4,5), (5,12,13), (12,16,20). Sorting the choices is a software domain convenience; the absolute side length is required if their order changes. No claim of an exhaustive parameterization from the example alone.

<a id="living-09-lil-149"></a>
#### LIL-149 — वंशखण्ड: broken bamboo · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 149. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> वंशाग्रमूलान्तरभूमिवर्गो वंशोद्धृतस्तेन पृथग्युतोनः ।
> वंशस्तदर्धे भवतः क्रमेण वंशस्य खण्डे श्रुतिकोटिरूपे ॥

Square the ground distance between tip and base and divide by the original pole length. Increase and diminish the length by that result; halve, giving the fallen and upright portions respectively. भूमि = ground distance; खण्ड = segment. Let length S, distance b. d=b²/S, upright h=(S−d)/2 and fallen c=(S+d)/2. Assume level ground, straight segments and 0<b<S. PCL pp.79–80 explicitly derives the quotient from the difference of squares and sum/difference operations; proof: (c−h)(c+h)=dS=b². The source reports an alternative वंशोद्धृत form, retained without deciding it.

<a id="living-09-lil-150"></a>
#### LIL-150 — Original broken bamboo example · Cycle 09

**Evidence:** [Cycle 09 — original report](../shared/dossiers/lilavati-cycles/cycle-09/B-ondemand-09.md); continuous locus 150. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

> यदि समभुवि वेणुर्द्वित्रिपाणिप्रमाणो गणक पवनवेगादेकदेशे स भग्नः ।
> भुवि नृपमितहस्तेष्वङ्ग लग्नं तदग्रं कथय कतिषु मूलादेष भग्नः करेषु ॥

A bamboo 32 hands long on level ground breaks; its tip touches the ground 16 hands from its base. At what height above the base did it break? PCL pp.79–80 explains the two segments. d=256/32=8; fallen=(32+8)/2=20; upright=(32−8)/2=12. Verify 12²+16²=20² and 12+20=32. ![Broken bamboo](../assets/images/cycle09-bamboo.svg)

<a id="living-05-lil-176"></a>
#### LIL-176 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/B-ondemand-05.md); continuous locus 176. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** Find area, diagonals and perpendiculars for a quadrilateral of वदन 51, भूमि 75 and lateral sides 68 and 40. This example introduces an underdetermined problem unless a further constraint is supplied. These four lengths alone do not specify the shape. The following loci provide distinct additional conditions. Do not assume parallel opposite sides.

<a id="living-05-lil-177"></a>
#### LIL-177 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/B-ondemand-05.md); continuous locus 177. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** ज्ञाते अवलम्बे — with the perpendicular known, determine the diagonal; with the diagonal known, determine the perpendicular and thus the specified construction. In the intended triangle configurations the additional datum fixes the relevant lengths; branch orientation must be supplied if an altitude alone leaves a choice. Paramēśvara p.87 distinguishes the exterior perpendicular case, where the base may need to be increased rather than diminished by the projection. No unconditional uniqueness claim for arbitrary quadrilaterals.

<a id="living-05-lil-178"></a>
#### LIL-178 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/B-ondemand-05.md); continuous locus 178. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** Treat an internal triangle as having two sides consisting of the chosen diagonal and the lateral side, and the quadrilateral base as its base. Apply the previous triangle method. In the source example base 75, sides 68 and chosen diagonal 77 give projection (75²+68²−77²)/(2×75)=144/5; squared perpendicular = 68²−(144/5)² = (308/5)². The perpendicular is 308/5. The signed projection convention is an editorial computational extension.

<a id="living-05-lil-179"></a>
#### LIL-179 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/B-ondemand-05.md); continuous locus 179. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** From the lateral side squared subtract the given perpendicular squared, take the root as आबाधा. Subtract the resulting segment from the base, square, add perpendicular squared, take the root for the diagonal. The internal configuration from 178 gives (75−144/5)²+(308/5)²=5929; diagonal 77. For an exterior perpendicular the sign/branch must be fixed; this is not an unconditional inverse map. Commentary p.87 explicitly recognizes the exterior case.

<a id="living-05-lil-180"></a>
#### LIL-180 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/B-ondemand-05.md); continuous locus 180. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** Choose a first diagonal, construct the two triangles on its two sides, regard that diagonal as their common base, and obtain each altitude and projection using the earlier procedure. **Terms:** इष्ट chosen; कर्ण diagonal; त्र्यस्र triangle; क्ष्मा base; अवबाधा base segment. For the source chosen 77, one triangle with sides 68,75 gives projection 32, altitude 60; another with sides 51,40 gives projection 45, altitude 24. Projection origins are the same diagonal endpoint. The code preserves exact squared heights.

<a id="living-05-lil-181"></a>
#### LIL-181 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/B-ondemand-05.md); continuous locus 181. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**मूलपाठ (normalized working reading):** आबाधयोरेकककुभ्स्थयोर्यत् स्यादन्तरं तत्कृतिसंयुतस्य । लम्बैक्यवर्गस्य पदं द्वितीयः कर्णो भवेत्सर्वचतुर्भुजेषु ॥

**Meaning:** Take the difference of the two base segments measured from the same direction, square it, add the square of the sum of the perpendiculars, and take the root for the other diagonal. **पदार्थ:** एकककुभ्स्थ = situated in the same direction; अन्तर = difference; लम्बैक्य = sum of perpendiculars; पद = root. **उपपत्ति:** opposite-side altitudes can be transferred to the same rectangular construction; its diagonal spans their sum in one direction and the projection difference in the other. Paramēśvara p.88 explicitly gives the rectangular construction. For 180's data, 13²+84²=7225, root 85. No circularity assumption. Code restricts the returned numerical heights to rational roots; irrational height radicands remain exact in the separate triangle operation. The opposite-side configuration is a condition, not a modern theorem imposed on the text.

![Two triangles on the chosen diagonal](../shared/dossiers/lilavati-cycles/cycle-05/assets/diagonal-77-85.svg)

<a id="living-05-lil-182"></a>
#### LIL-182 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/B-ondemand-05.md); continuous locus 182. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** The chosen diagonal must fit geometric bounds; the text proposes constructing limiting triangles by joining smaller side pairs and comparing their altitudes. Full characterization of the stated bound needs further analysis. Basic independent implementation rejects degenerate triangles using strict triangle inequalities, not claimed to reproduce every constraint in this locus. **Important commentary status:** after the passage with incipit कर्णाश्रितस्वल्पभुजैक्यम्, printed p.88 contains एतत् प्रक्षिप्तमिति केचित्, reporting that some regard it as interpolated. Keep this as a historical report, not proof of interpolation or a reason to delete the verse. Exact witness comparison pending.

<a id="living-05-lil-183"></a>
#### LIL-183 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/B-ondemand-05.md); continuous locus 183. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** The actual area is the sum of the two triangles sharing the chosen diagonal. 77×60/2=2310; 77×24/2=924; total 3234. This matches the numerical layout and commentary p.89. It is not determined by four side lengths alone.

<a id="living-05-lil-184"></a>
#### LIL-184 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/B-ondemand-05.md); continuous locus 184. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** In a quadrilateral with equal perpendiculars and parallel top and bottom, treat the difference of the bases as a triangle base and the two lateral sides as triangle sides. Compute projections and the common perpendicular by the earlier triangle rule. Later example 186–187 supplies bases 60 and 25 and sides 52 and 39. Using exact arithmetic: difference 35; first projection 172/5, second 3/5; squared perpendicular 38016/25. Unlike the prior example this geometry fixes the two heights to be equal. Not valid for arbitrary shapes; equal top and bottom is a separate degenerate difference-base case for this procedure.

<a id="living-05-lil-185"></a>
#### LIL-185 · Cycle 05

**Evidence:** [Cycle 05 — original report](../shared/dossiers/lilavati-cycles/cycle-05/B-ondemand-05.md); continuous locus 185. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**Meaning:** Subtract the corresponding base segment from the original base and add its square to the squared perpendicular; the root is a diagonal. The additional Sanskrit inequality describes the prescribed equal-perpendicular configuration. From 184's child example: (60−3/5)²+38016/25=5049 and (60−172/5)²+38016/25=2176. Retain both squared lengths exactly; the root text reports approximations for the roots. The software also exposes exact squared area as a derived representation. Full interpretation of the inequality and original approximating root procedure remain open. No new reading is adopted.

<a id="living-06-lil-186"></a>
#### LIL-186 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 186. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**भुजा, मुख, मही:** two lateral sides 52 and 39, upper side 25, lower side 60. The question continues into 187. The side sequence used in the code is (25,39,60,52) in order around the perimeter. Four side lengths alone do not determine an arbitrary quadrilateral. Use an explicitly chosen configuration.

<a id="living-06-lil-187"></a>
#### LIL-187 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 187. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The problem contrasts diagonals 56 and 63 of the prescribed special configuration with other choices of diagonal. In the numerical layout, choosing 63 gives the other diagonal 56; choosing 32 produces a sum of two root quantities √621+√2700 (approximate source roots 24 23/25 and 51 24/25). The समानलम्ब example uses difference of parallel sides 35, projection 3/5 and 172/5, squared height 38016/25; the two squared diagonals 5049 and 2176. These are separate constructions, not inconsistent values for the same fixed shape. Previous cycle's triangle APIs supply the component calculations; exact radicands and source approximations must stay distinct.

<a id="living-06-lil-188"></a>
#### LIL-188 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 188. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**कर्णाश्रितभुजघातैक्य:** add pairs of products of sides incident to diagonal endpoints. For ordered sides a,b,c,d form A=ab+cd, B=ad+bc, C=ac+bd. The stated reciprocal product operation gives prescribed diagonal squares BC/A and AC/B. Original values A=4095, B=3640, C=3528; resulting squares 3136 and 3969, roots 56 and 63. This calculation is for the specially constructed configuration; no general side-only diagonal solver. The result product of diagonal lengths is C; independent check follows by multiplying their squares. See commentary pp.89–90. The commentary separately reports disputed interpolation after its explanation; retain its report and root locus without deciding authenticity.

<a id="living-06-lil-189"></a>
#### LIL-189 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 189. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**जात्य:** right triangle. Choose two right triangles with legs (p,q), (r,s) and hypotenuses h,k. Multiply legs of each by the other's hypotenuse. Four generated sides can be ordered (rh,pk,sh,qk). This implements the textual construction, with explicit ordering. It does not solve arbitrary quadrilateral geometry. Commentary local 118, pp.90–91.

<a id="living-06-lil-190"></a>
#### LIL-190 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 190. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The root rule gives the two diagonals by the sums of products of the original legs: ps+qr and pr+qs. For right triangles (3,4,5), (5,12,13), sides 25,39,60,52; diagonals 36+20=56 and 15+48=63. The prose notes a different side arrangement whose diagonal is the product of hypotenuses 65. The implementation returns this product separately. Algebraic reasoning: (ps+qr)(pr+qs)=pq(r²+s²)+rs(p²+q²)=pq k²+rs h²=C for the ordered scaled sides. Substitution into the preceding diagonal-square operations proves agreement of the two algorithms. No modern trigonometric operation is required. [Construction diagram](../shared/dossiers/lilavati-cycles/cycle-06/assets/suchi-construction.svg) relates to later geometry, not these right triangles.

<a id="living-06-lil-191"></a>
#### LIL-191 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 191. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The extended-field example supplies lower base 300, upper side 125, outer sides 260 and 195, diagonals 280 and 315, perpendiculars 189 and 224. Associate each lower endpoint with its upper point: left 195/189, right 260/224. Each diagonal joins a top point to the opposite base endpoint. This gives top points (48,189), (168,224) relative to base endpoints (0,0), (300,0). Top side square is 120²+35²=125². Coordinates are an explanatory reconstruction of the source's arithmetic, not a claim about its original diagram layout.

<a id="living-06-lil-192"></a>
#### LIL-192 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 192. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

The problem asks for lower portions of perpendiculars and diagonals, the crossing height of diagonals and the apex quantities when lateral sides are extended. Treat it jointly with 191 and the rules 193–198. Do not assign all these results to a single verse.

<a id="living-06-lil-193"></a>
#### LIL-193 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 193. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**संधि, पीठ:** foot offset from corresponding outer base endpoint; remaining base length. Left offset √(195²−189²)=48; right √(260²−224²)=132. पीठ lengths 300−48=252 and 300−132=168. These are exact. Positive interior feet assumed in implemented profile. Independent geometry check uses the two given diagonal right triangles.

<a id="living-06-lil-194"></a>
#### LIL-194 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 194. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

For each offset, multiply by the other perpendicular or its diagonal; divide by the other पीठ. Lower perpendicular segments: 48×224/168=64; 132×189/252=99. Lower diagonal segments: 48×280/168=80; 132×315/252=165. These results follow by proportional triangles. Commentary local 120, p.92. They are segments at the perpendiculars, not the two crossing heights.

<a id="living-06-lil-195"></a>
#### LIL-195 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 195. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Extend the diagonals to vertical lines at the outer base endpoints. The two वंश heights are 300×189/252=225 and 300×224/168=400. The previous crossed-pole calculation then yields the height 225×400/(225+400)=144. The base segments are 108 and 192. Verification: 400×108/300 = 225×192/300 =144. Both diagrams and software preserve the distinction between diagonal extensions and side extensions. Commentary local 121, p.92.

<a id="living-06-lil-196"></a>
#### LIL-196 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 196. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

**सम, परसंधि, हार:** choose one perpendicular as reference and equalize its corresponding foot offset to the other height. Using first offset 48 with first height 189 and second height 224 gives equalized offset 512/9. Add second offset 132 to get divisor 1700/9. Equivalent opposite normalization is also possible and shown in source prose; both must produce the same apex. This is repeated त्रैराशिक, not a trigonometric calculation.

<a id="living-06-lil-197"></a>
#### LIL-197 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 197. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Multiply both equalized offsets by the base and divide by their sum to obtain base portions 1536/17 and 3564/17. Divide other height multiplied by base by same divisor to obtain the extended side apex height 6048/17. Their sum is 300. This apex is different from the diagonal intersection height 144.

<a id="living-06-lil-198"></a>
#### LIL-198 · Cycle 06

**Evidence:** [Cycle 06 — original report](../shared/dossiers/lilavati-cycles/cycle-06/B-ondemand-06.md); continuous locus 198. Read the report introduction for source URLs, edition concordance, composition dates and witness status.

Multiply original sides by the full apex height and divide each by its original perpendicular. Extended side lengths 6240/17 and 7020/17. The arithmetic is a native proportion reconstruction. Verify the two squared side lengths by the right-triangle relation with apex height and base portions. Commentary pp.92–93 explicitly explains all these steps as proportional calculations. [Illustration](../shared/dossiers/lilavati-cycles/cycle-06/assets/suchi-construction.svg).

### Remaining accessible-dossier gaps

No full individual-locus study from the accessible opening audit or nine A/B reports was found for: LIL-151, LIL-152, LIL-153, LIL-154, LIL-155, LIL-156, LIL-157, LIL-158, LIL-159, LIL-160, LIL-161, LIL-162, LIL-163, LIL-164, LIL-165, LIL-166, LIL-167, LIL-168, LIL-169, LIL-170, LIL-171, LIL-172, LIL-173, LIL-174, LIL-175. Existing selected earlier passages, figure evidence, and any inaccessible scheduled findings are not erased; consult the historical ledger and crosswalk. Do not mark these complete.

## Cross-domain consolidation through Cycle 09

LIL-140 scaled fractional-root approximation; floor and nearest profiles remain distinct. See [ROOT_EXTRACTION](ROOT_EXTRACTION.md#living-09-lil-140).

Circumference and inverse diameter retain separate सूक्ष्म/स्थूल multipliers. See [CIRCULAR_GEOMETRY](CIRCULAR_GEOMETRY.md#living-06-lil-199).

## Cycle 10 — जात्य, लम्ब and अक्षेत्र (LIL-151–163)

[Cycle dossier](lilavati/LILAVATI_CYCLE_10.md) · [Separate commentary evidence](collation/PCL_CYCLE_10.md)

<a id="living-10-lil-151"></a>
## LIL-151 — स्तम्भस्य वर्गः

**मूलपाठ — normalized working reading:**

स्तम्भस्य वर्गोऽहिबिलान्तरेण भक्तः फलं व्यालबिलान्तरालात् ।
शोध्यं तदर्धप्रमितैः करैः स्याद्बिलाग्रतो व्यालकलापियोगः ॥

**पदच्छेद / पदार्थ (selected):** स्तम्भस्य वर्गः — square of height; अहि-बिल-अन्तरेण भक्तः — divided by the snake–hole distance; शोध्यम् — subtract; तदर्ध — halve the remainder.

**Locator:** indexed witness lines 676–677; UOH 141–142; PCL 80, §92.

**Selected Sanskrit terms:** स्तम्भ, अहि-बिल-अन्तर, शोध्य. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Divide the square of the pole height by the original horizontal distance to the hole; subtract the quotient from that distance and halve. The result locates the meeting point from the hole.

**भावार्थ and mathematical realization:** For height h and initial distance D, the horizontal meeting distance x obeys D−x = diagonal. Squaring gives h²+x²=(D−x)²; cancelling x² gives x=(D−h²/D)/2. Require D>h>0.

**Implementation:** `equal_path_meeting` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="living-10-lil-152"></a>
## LIL-152 — अस्ति स्तम्भतले बिलम्

**मूलपाठ — normalized working reading:**

अस्ति स्तम्भतले बिलं तदुपरि क्रीडाशिखण्डी स्थितः ।
स्तम्भे हस्तनवोच्छ्रिते त्रिगुणिते स्तम्भप्रमाणान्तरे ।
दृष्ट्वाहिं बिलमाव्रजन्तमपतत्तिर्यक्स तस्योपरि ।
क्षिप्रं ब्रूहि तयोर्बिलात्कतिकरैः साम्येन गत्योर्युतिः ॥

**पदच्छेद / पदार्थ (selected):** क्रीडाशिखण्डी — tame/play peacock; हस्त-नव-उच्छ्रिते — nine hasta high; त्रिगुणिते — threefold; तिर्यक् — diagonally; साम्येन गत्योः — equality of speeds.

**Locator:** indexed witness lines 681–685; UOH 142 (root printed/typed 142, explanatory label 152); PCL 80, §93.

**Selected Sanskrit terms:** स्तम्भ, शिखण्डी, अहि, साम्येन गत्योः. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** A peacock descends diagonally from a nine-hasta pole while a snake approaches the foot from 27 hasta away at equal speed. Find their meeting distance from the hole.

**भावार्थ and mathematical realization:** x=(27−81/27)/2=12; diagonal=15. Both travel 15; 9²+12²=15².

**Implementation:** `equal_path_meeting` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="living-10-lil-153"></a>
## LIL-153 — भुजाद् वर्गितात्

**मूलपाठ — normalized working reading:**

भुजाद्वर्गितात्कोटिकर्णान्तराप्तं द्विधा कोटिकर्णान्तरेणोनयुक्तम् ।
तदर्धे क्रमात्कोटिकर्णौ भवेतामिदं धीमतावेद्य सर्वत्र योज्यम् ॥

**पदच्छेद / पदार्थ (selected):** भुजात् वर्गितात् — from squared भुजा; कोटि-कर्ण-अन्तर-आप्तम् — quotient by the difference; द्विधा — twice set down; ऊन-युक्तम् — diminished and augmented; अर्धे — halves.

**Locator:** indexed witness lines 687–688; UOH 143; PCL 80, §94.

**Selected Sanskrit terms:** भुजा, कोटि-कर्ण-अन्तर, अर्ध. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Divide the square of the supplied leg by the difference of the hypotenuse and other leg; add/subtract that difference and halve.

**भावार्थ and mathematical realization:** With known b and difference d, (c−k)(c+k)=b², so c+k=b²/d and k=(b²/d−d)/2, c=(b²/d+d)/2. Positive nondegenerate lengths require 0<d<b.

**Implementation:** `leg_and_hypotenuse_difference` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="living-10-lil-154"></a>
## LIL-154 — पद्मतन्मज्जनस्थानमध्यम्

**मूलपाठ — normalized working reading:**

सखे पद्मतन्मज्जनस्थानमध्यं भुजः कोटिकर्णान्तरं पद्मदृश्यम् ।
नलः कोटिरेतन्मितं स्याद्यदम्भो वदैवं समानीय पानीयमानम् ॥

**पदच्छेद / पदार्थ (selected):** पद्म-तत्-मज्जन-स्थान-मध्यम् — distance from lotus to immersion point; पद्म-दृश्यम् — exposed part; नलः — stem; पानीय-मानम् — water depth.

**Locator:** indexed witness lines 690–691; UOH 144; PCL 81, §95.

**Selected Sanskrit terms:** पद्म, मज्जनस्थान, नल, अम्भस्. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** In the lotus problem, the displacement of the tip is the horizontal leg, the visible portion is the difference of stem length and water depth, and the submerged vertical stem is the depth.

**भावार्थ and mathematical realization:** A straight inextensible stem in level water has c=k+d; apply 153. This is a geometric idealization, not a botanical bending model.

**Implementation:** `leg_and_hypotenuse_difference` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="living-10-lil-155"></a>
## LIL-155 — कमलकलिकाग्रम्

**मूलपाठ — normalized working reading:**

चक्रक्रौञ्चाकुलितसलिले क्वापि दृष्टं तडागे
तोयादूर्ध्वं कमलकलिकाग्रं वितस्तिप्रमाणम् ।
मन्दं मन्दं चलितमनिलेनाहतं हस्तयुग्मे
तस्मिन्मग्नं गणक कथय क्षिप्रमम्भःप्रमाणम् ॥

**पदच्छेद / पदार्थ (selected):** वितस्ति-प्रमाणम् — a span; हस्त-युग्मे — two hasta; अनिलेन — by wind; मग्नम् — immersed.

**Locator:** indexed witness lines 694–697; UOH 144–145; PCL 81, §95 explanatory prose.

**Selected Sanskrit terms:** वितस्ति, हस्तयुग्म, जलगाम्भीर्य. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** The lotus projects one vitasti above the water and is submerged at a displacement of two hasta; find water depth.

**भावार्थ and mathematical realization:** Using 1 vitasti = 1/2 hasta, k=(4/(1/2)−1/2)/2=15/4 hasta; c=17/4.

**Implementation:** `leg_and_hypotenuse_difference` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="living-10-lil-156"></a>
## LIL-156 — तालोच्छ्रिति

**मूलपाठ — normalized working reading:**

द्विनिघ्नतालोच्छ्रितिसंयुतं यत्सरोन्तरं तेन विभाजितायाः ।
तालोच्छ्रितेस्तालसरोन्तरघ्न्या उड्डीनमानं खलु लभ्यते तत् ॥

**पदच्छेद / पदार्थ (selected):** द्वि-निघ्न-ताल-उच्छ्रिति — twice tree height; सरः-अन्तरम् — distance to pool; घ्न्या — multiplied; उड्डीन-मानम् — upward displacement.

**Locator:** indexed witness lines 698–699; UOH 146; PCL 81–82, §96 and supplementary प.52.

**Selected Sanskrit terms:** ताल, सरस्-अन्तर, उड्डीन. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Multiply tree height by the horizontal separation; divide by the separation increased by twice the height. This gives the upward rise before the diagonal journey.

**भावार्थ and mathematical realization:** Equal lengths h+b=r+sqrt((h+r)²+b²). Cancelling terms after squaring yields r=hb/(b+2h). Require positive dimensions.

**Implementation:** `equal_journey_rise` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="living-10-lil-157"></a>
## LIL-157 — वृक्षाद्धस्तशतोच्छ्रयात्

**मूलपाठ — normalized working reading:**

वृक्षाद्धस्तशतोच्छ्रयाच्छतयुगे वापीं कपिः कोऽप्यगादुत्तीर्याथ परो द्रुतं श्रुतिपथेनोड्डीय किंचिद्द्रुमात् ।
जातैवं समता तयोर्यदि गतावुड्डीनमानं कियद्विद्वंश्चेत्सुपरिश्रमोऽस्ति गणिते क्षिप्रं तदाचक्ष्व मे ॥

**पदच्छेद / पदार्थ (selected):** हस्त-शत-उच्छ्रयात् — from 100-hasta height; शत-युगे — two hundreds; श्रुति-पथेन — along diagonal; समता — equality.

**Locator:** indexed witness lines 703–705; UOH 147; PCL 81–82, §97.

**Selected Sanskrit terms:** वृक्ष, वापी, कपि, उड्डीनमान. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Two monkeys traverse equal total lengths to a pond: one descends and traverses the ground, the other first rises then takes a diagonal. Height 100, horizontal separation 200.

**भावार्थ and mathematical realization:** r=100×200/(200+200)=50; diagonal 250; vertical leg 150; both total journeys 300.

**Implementation:** `equal_journey_rise` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="living-10-lil-158"></a>
## LIL-158 — कर्णस्य वर्गात् द्विगुणात्

**मूलपाठ — normalized working reading:**

कर्णस्य वर्गाद्द्विगुणाद्विशोध्यो दोःकोटियोगः स्वगुणोऽस्य मूलम् ।
योगो द्विधा मूलविहीनयुक्तः स्यातां तदर्धे भुजकोटिमाने ॥

**पदच्छेद / पदार्थ (selected):** कर्णस्य वर्गात् द्विगुणात् — from double the hypotenuse square; दोः-कोटि-योगः स्वगुणः — sum squared; मूल — root; विहीन-युक्त — subtract/add.

**Locator:** indexed witness lines 707–708; UOH 148; PCL 82, §98 and supplementary प.53.

**Selected Sanskrit terms:** कर्ण, दोः-कोटि-योग, मूल. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** From twice the squared hypotenuse subtract the squared sum of the legs; take the root and use sum and difference halving to recover the legs.

**भावार्थ and mathematical realization:** (a−b)²=2c²−(a+b)². For difference input, exchange the sum and difference in the identity. Rational-output profile rejects irrational auxiliary root; exact karani extension remains open.

**Implementation:** `legs_from_hypotenuse` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="living-10-lil-159"></a>
## LIL-159 — दश सप्ताधिकः कर्णः

**मूलपाठ — normalized working reading:**

दश सप्ताधिकः कर्णस्त्र्यधिका विंशतिः सखे ।
भुजकोटियुतिर्यत्र तत्र ते मे पृथग्वद ॥

**पदच्छेद / पदार्थ (selected):** दश सप्त-अधिकः — 17; त्रि-अधिका विंशतिः — 23; पृथक् — separately.

**Locator:** indexed witness lines 712–714; UOH 148 (example label 149, explanatory label 159); PCL §98 rule, p82, not separate example.

**Selected Sanskrit terms:** कर्ण, युति, पृथक्. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Given hypotenuse 17 and sum 23, find both legs.

**भावार्थ and mathematical realization:** 2×289−529=49; root 7; legs (23−7)/2=8 and (23+7)/2=15.

**Implementation:** `legs_from_hypotenuse` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="living-10-lil-160"></a>
## LIL-160 — दोःकोट्योरन्तरम्

**मूलपाठ — normalized working reading:**

दोःकोट्योरन्तरं शैलाः कर्णो यत्र त्रयोदश ।
भुजकोटी पृथक् तत्र वदाशु गणकोत्तम ॥

**पदच्छेद / पदार्थ (selected):** शैलाः — seven; त्रयोदश — thirteen; अन्तरम् — difference.

**Locator:** indexed witness lines 716–719; UOH 149; PCL §98 rule only; no independent example identified.

**Selected Sanskrit terms:** अन्तर, कर्ण, भुजकोटी. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Given difference 7 and hypotenuse 13, recover both legs.

**भावार्थ and mathematical realization:** 2×169−49=289; root 17; legs (17−7)/2=5 and (17+7)/2=12. The difference-input arrangement is a working reconstruction supported by the original example.

**Implementation:** `legs_from_hypotenuse` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="living-10-lil-161"></a>
## LIL-161 — अन्योन्यमूलाग्रगसूत्र

**मूलपाठ — normalized working reading:**

अन्योन्यमूलाग्रगसूत्रयोगाद्वेण्वोर्वधे योगहृतेऽवलम्बः ।
वंशौ स्वयोगेन हृतावभीष्टभूघ्नौ च लम्बोभयतः कुखण्डे ॥

**पदच्छेद / पदार्थ (selected):** अन्योन्य-मूल-अग्र-ग-सूत्र — cords from each base to opposite top; वध — product; योग-हृत — divided by sum; अभीष्ट-भू-घ्नौ — multiplied by chosen ground distance; कु-खण्डे — two ground segments.

**Locator:** indexed witness lines 721–722; UOH 149–150; PCL 83, §99 and supplementary प.54.

**Selected Sanskrit terms:** वेणु, सूत्र, अवलम्ब, कुखण्ड. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** For cords drawn between the foot of each upright pole and the top of the other, divide the product of pole heights by their sum to get the crossing height. Multiply each height by ground separation and divide by the sum for the ground segments.

**भावार्थ and mathematical realization:** For a at left and b at right, the crossing height is h=ab/(a+b); base segments from the left and right feet are aL/(a+b) and bL/(a+b). Derived by equating the two proportional heights, b*x/L and a*(L−x)/L. Requires vertical poles, straight cords, level base.

**Implementation:** `crossed_cords` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="living-10-lil-162"></a>
## LIL-162 — पञ्चदशदशकरोच्छ्रयवेण्वोः

**मूलपाठ — normalized working reading:**

पञ्चदशदशकरोच्छ्रयवेण्वोरज्ञातमध्यभूमिकयोः ।
इतरेतरमूलाग्रगसूत्रयुतेर्लम्बमानमाचक्ष्व ॥

**पदच्छेद / पदार्थ (selected):** अज्ञात-मध्य-भूमिकयोः — unknown distance between bases; सूत्र-युतेः — from cord intersection; लम्ब-मानम् — height of perpendicular.

**Locator:** indexed witness lines 725–728; UOH 150–151; PCL §99 rule, no separate numerical example identified.

**Selected Sanskrit terms:** वेणु, अज्ञात-मध्य-भूमि, लम्ब. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Two poles of 15 and 10 hasta have unknown separation; find the perpendicular height of the crossing cords.

**भावार्थ and mathematical realization:** 15×10/25=6. The accompanying layout gives separations 5, 10, 15, 20 and segments (3,2),(6,4),(9,6),(12,8); height always 6.

**Implementation:** `crossed_cords` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.

<a id="living-10-lil-163"></a>
## LIL-163 — अक्षेत्रम्

**मूलपाठ — normalized working reading:**

धृष्टोद्दिष्टमृजुभुजक्षेत्रं यत्रैकबाहुतः स्वल्पा ।
तदितरभुजयुतिरथवा तुल्या ज्ञेयं तदक्षेत्रम् ॥

**पदच्छेद / पदार्थ (selected):** ऋजु-भुज-क्षेत्रम् — straight-sided field; एक-बाहुतः — than one side; तद्-इतर-भुज-युतिः — sum of other sides; स्वल्पा अथवा तुल्या — smaller or equal; अक्षेत्रम् — non-field.

**Locator:** indexed witness lines 729–730; UOH 151–152; PCL 83, §100 (incipit स्वल्पेत्यादिना).

**Selected Sanskrit terms:** ऋजु-भुज, इतर-भुज-युति, तुल्या. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** If the sum of all the other straight sides is less than or equal to one side, the proposed field is not a nondegenerate field.

**भावार्थ and mathematical realization:** A longest side L requires sum(other sides)>L. Equality is a collapsed configuration. 3,6,9 fails; 3,4,5 passes. Example 164 belongs to Cycle 11; the criterion alone does not determine area or shape.

**Implementation:** `admissible_straight_sides` (see module `lilavati_advanced_triangles.py` and `tests/test_cycle10.py`).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Normalized root passage present; independent proofreading, full grammatical analysis and direct manuscript gates not certified. See commentary audit for eligible supplementary evidence.


![Crossed cords](../assets/images/cycle10-crossed-cords.svg)


---

Source: [Cycle 11 working review](lilavati/LILAVATI_CYCLE_11.md#lil-164).

<a id="living-11-lil-164"></a>
## LIL-164 — अक्षेत्र

**Indexed मूलपाठ carrier (lines 734–735; segmented, encoding defects retained):**

> चतुर्-अस्रे त्रि-षष्-द्वि-आर्रय्र्कास् भुजास् त्रि-अस्रे त्रि-षष्-नवास्।
> उद्दिष्टास् यत्र धृष्टेन तत् अक्षेत्रम् विनिर्दिशेत्॥

**Selected Sanskrit:** अक्षेत्रम्.

**Working translation / procedural reading:** The example asks whether sides 3, 6, 2, 12 or triangle sides 3, 6, 9 can form a straight-sided field.

**भावार्थ and mathematical reasoning:** The first longest side exceeds the sum of the other three; the second equals the sum of the others. Neither is a nondegenerate field. The prose proposes laying straight rods of the prescribed lengths to demonstrate the impossibility.

**Implementation:** `admissible_straight_sides`; see [field areas](../src/lilavati_field_areas.py), [tests](../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.


---

Source: [Cycle 11 working review](lilavati/LILAVATI_CYCLE_11.md#lil-165).

<a id="living-11-lil-165"></a>
## LIL-165 — आबाधा

**Indexed मूलपाठ carrier (lines 738–739; segmented, encoding defects retained):**

> त्रि-भुजे भुजयोस् योगस् तद्-अन्तर-गुणस् भुवा हृतस् लब्ध्या।
> द्विस्-स्था भूस् ऊन-युता दलिता आबाधे तयोस् स्याताम्॥

**Selected Sanskrit:** भुजयोः योगः तदन्तरगुणः.

**Working translation / procedural reading:** Multiply the sum of the two sides by their difference and divide by the base. Add and subtract that quotient from the base, then halve.

**भावार्थ and mathematical reasoning:** Let b be base and l,r the distances from left and right endpoints. Signed segments p=(b²+l²−r²)/(2b), q=b−p. The derivation subtracts l²=p²+h² and r²=q²+h², giving (p−q)b=l²−r².

**Implementation:** `field_triangle`; see [field areas](../src/lilavati_field_areas.py), [tests](../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.


---

Source: [Cycle 11 working review](lilavati/LILAVATI_CYCLE_11.md#lil-166).

<a id="living-11-lil-166"></a>
## LIL-166 — लम्ब, फल

**Indexed मूलपाठ carrier (lines 741–742; segmented, encoding defects retained):**

> स्व-आबाधा-भुज-कृत्योस् अन्तर-मूलम् प्रजायते लम्बस्।
> लम्ब-गुणम् भूमि-अर्धम् स्पष्टम् त्रि-भुजे फलम् भवति॥

**Selected Sanskrit:** लम्बगुणं भूम्यर्धम्.

**Working translation / procedural reading:** The square root of the difference between the square of a side and of its corresponding base segment gives the perpendicular; half the base multiplied by the perpendicular gives the exact triangle area.

**भावार्थ and mathematical reasoning:** h²=l²−p², A=bh/2. Exact irrational values are represented as करणी.

**Implementation:** `field_triangle`; see [field areas](../src/lilavati_field_areas.py), [tests](../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.


---

Source: [Cycle 11 working review](lilavati/LILAVATI_CYCLE_11.md#lil-167).

<a id="living-11-lil-167"></a>
## LIL-167 — आबाधा उदाहरण

**Indexed मूलपाठ carrier (lines 745–746; segmented, encoding defects retained):**

> क्षेत्रे मही मनु-मिता त्रि-भुजे भुजौ तु यत्र त्रयोदश-आर्रयिथि-प्रमितौ च यस्य।
> तत्र अवलम्बकम् अथो कथय अवबाधे क्षिप्रम् तथा च सम-कोष्ठ-मितिम् फल-आख्यम्॥

**Selected Sanskrit:** क्षेत्रे मही मनुमिता.

**Working translation / procedural reading:** For base fourteen and sides thirteen and fifteen, determine both base segments, perpendicular and area.

**भावार्थ and mathematical reasoning:** p=5, q=9, h=12, A=84. Check 5²+12²=13² and 9²+12²=15².

**Implementation:** `field_triangle`; see [field areas](../src/lilavati_field_areas.py), [tests](../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.


---

Source: [Cycle 11 working review](lilavati/LILAVATI_CYCLE_11.md#lil-168).

<a id="living-11-lil-168"></a>
## LIL-168 — ऋणाबाधा

**Indexed मूलपाठ carrier (lines 750–751; segmented, encoding defects retained):**

> दश-सप्तदश-प्रमौ ह्बुजौ त्रि-भुजे यत्र नव-प्रमा मही।
> अबधे वद लम्बकम् तथा गणितम् गाणितिक आशु तत्र मे॥

**Selected Sanskrit:** दशसप्तदशप्रमौ भुजौ.

**Working translation / procedural reading:** For sides ten and seventeen with base nine, find the segments, perpendicular and area.

**भावार्थ and mathematical reasoning:** p=−6, q=15, h=8, A=36. The negative segment indicates an exterior perpendicular, not a negative length. Both 10²−6² and 17²−15² equal 64.

**Implementation:** `field_triangle`; see [field areas](../src/lilavati_field_areas.py), [tests](../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.


---

Source: [Cycle 11 working review](lilavati/LILAVATI_CYCLE_11.md#lil-169).

<a id="living-11-lil-169"></a>
## LIL-169 — अस्फुटफल / स्पष्टफल

**Indexed मूलपाठ carrier (lines 754–755; segmented, encoding defects retained):**

> सर्व-दोस्-युति-आर्रयलम् चतुर्-स्थितम् बाहुभिस् विरहितम् च तद्-वधात्।
> मूलम् अस्फुट-फलम् चतुर्-भुजे स्पष्टम् एवम् उदितम् त्रि-बाहुके॥

**Selected Sanskrit:** सर्वदोःयुतिदलम्.

**Working translation / procedural reading:** Take half the sum of the sides four times; subtract the respective sides and take the root of the product. This is called अस्फुट for a four-sided field and स्पष्ट for a three-sided field.

**भावार्थ and mathematical reasoning:** For a triangle use factors s,s−a,s−b,s−c; for a quadrilateral use s−a,s−b,s−c,s−d. The latter is the textual approximate quantity, not a general area theorem.

**Implementation:** `side_product_area`; see [field areas](../src/lilavati_field_areas.py), [tests](../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.


---

Source: [Cycle 11 working review](lilavati/LILAVATI_CYCLE_11.md#lil-170).

<a id="living-11-lil-170"></a>
## LIL-170 — स्थूलफल उदाहरण

**Indexed मूलपाठ carrier (lines 758–759; segmented, encoding defects retained):**

> भूमिस् चतुर्दश-मिता मुखम् आर्रय्ङ्क-संख्यम् बाहू त्रयोदश-आर्रयिवाकर-संमितौ च।
> लम्बस् अपि यत्र आर्रयवि-संख्यकस् एव तत्र क्षेत्रे फलम् कथय तत् कथितम् यत् आद्यैस्॥

**Selected Sanskrit:** भूमिश्चतुर्दशमिता.

**Working translation / procedural reading:** For a field of base fourteen, upper side nine, lateral sides thirteen and twelve, and perpendicular twelve, compare the prior calculation with the actual area.

**भावार्थ and mathematical reasoning:** Four-factor product 19800; the root is just below 141. Actual area (14+9)×12/2=138. Earlier triangle 14,13,15 gives √7056=84. The typed UOH prose has a conflicting 74 in one occurrence; another occurrence gives 84; do not silently equate them.

**Implementation:** `side_product_area; equal_height_area`; see [field areas](../src/lilavati_field_areas.py), [tests](../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.


---

Source: [Cycle 11 working review](lilavati/LILAVATI_CYCLE_11.md#lil-171).

<a id="living-11-lil-171"></a>
## LIL-171 — अनियत कर्ण

**Indexed मूलपाठ carrier (lines 761–763; segmented, encoding defects retained):**

> चतुर्-भुजस्य अनियतौ हि कर्णौ कथम् ततस् अस्मिन् नियतम् फलम् स्यात्।
> प्रसाधितौ तद्-श्रवणौ यत् आद्यैस् स्व-कल्पितौ तौ इतरत्र न स्तस्।
> तेषु एव बाहुषु अपरौ च कर्णौ अनेकधा क्षेत्र-फलम् ततस् च॥

**Selected Sanskrit:** चतुर्भुजस्यानियतौ हि कर्णौ.

**Working translation / procedural reading:** How can a quadrilateral have a fixed area when its diagonals are not fixed? Earlier computed diagonals belong to specific constructions, not every field with those sides.

**भावार्थ and mathematical reasoning:** The prose describes shortening one diagonal by moving opposite corners inward while lengthening the other. The two following unnumbered stanzas criticize asking for fixed diagonals or area without supplying a determining measurement. These are additional prose/verse inventory candidates, not extra numbered loci.

**Implementation:** `equal_side_diagonals`; see [field areas](../src/lilavati_field_areas.py), [tests](../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.


---

Source: [Cycle 11 working review](lilavati/LILAVATI_CYCLE_11.md#lil-172).

<a id="living-11-lil-172"></a>
## LIL-172 — तुल्यचतुर्भुज

**Indexed मूलपाठ carrier (lines 770–771; segmented, encoding defects retained):**

> इष्टा श्रुतिस् तुल्य-चतुर्-भुजस्य कल्प्या अथ तद्-वर्ग-विवर्जिता या।
> चतुर्-गुणा बाहु-कृतिस् तदीयम् मूलम् द्वितीय-श्रवण-प्रमाणम्॥

**Selected Sanskrit:** इष्टा श्रुतिः.

**Working translation / procedural reading:** Choose one diagonal of the equal-sided quadrilateral. Subtract its square from four times the square of a side and extract the square root for the second diagonal.

**भावार्थ and mathematical reasoning:** For side a and first diagonal d, other diagonal e=√(4a²−d²). The perpendicular half-diagonals yield the same equation. Strictly 0<d<2a.

**Implementation:** `equal_side_diagonals`; see [field areas](../src/lilavati_field_areas.py), [tests](../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.


---

Source: [Cycle 11 working review](lilavati/LILAVATI_CYCLE_11.md#lil-173).

<a id="living-11-lil-173"></a>
## LIL-173 — समलम्ब फल

**Indexed मूलपाठ carrier (lines 773–775; segmented, encoding defects retained):**

> अतुल्य-कर्ण-अभिहतिस् द्वि-भक्ता फलम् स्फुटम् तुल्य-चतुर्-भुजे स्यात्।
> सम-श्रुतौ तुल्य-चतुर्-भुजे च तथा आयते तद्-भुज-कोटि-घातस्।
> चतुर्-भुजे अन्यत्र समान-लम्बे लम्बेन निघ्नम् कु-मुख-ऐक्य-आर्रय्हण्डम्॥

**Selected Sanskrit:** अतुल्यकर्णाभिहतिः.

**Working translation / procedural reading:** For the equal-sided quadrilateral with unequal diagonals take half their product. For a square or rectangle multiply perpendicular sides. For an equal-perpendicular quadrilateral multiply the common height by half the sum of upper and lower sides.

**भावार्थ and mathematical reasoning:** Areas respectively de/2, width×length, and h(b+t)/2. These are shape-dependent rules.

**Implementation:** `equal_side_diagonals; equal_height_area`; see [field areas](../src/lilavati_field_areas.py), [tests](../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.


---

Source: [Cycle 11 working review](lilavati/LILAVATI_CYCLE_11.md#lil-174).

<a id="living-11-lil-174"></a>
## LIL-174 — तुल्यचतुर्भुज उदाहरण

**Indexed मूलपाठ carrier (lines 778–779; segmented, encoding defects retained):**

> क्षेत्रस्य पञ्च-कृति-तुल्य-चतुर्-भुजस्य कर्णौ ततस् च गणितम् गणक प्रचक्ष्व।
> तुल्य-श्रुतेस् च खलु तस्य तथा आयतस्य यद्-विस्तृतिस् आर्रयस-मिता अष्ट-मितम् च दैर्घ्यम्॥

**Selected Sanskrit:** क्षेत्रस्य पञ्चकृतितुल्यचतुर्भुजस्य.

**Working translation / procedural reading:** Find diagonals and area of an equal-sided field of side twenty-five, the equal-diagonal case and a rectangle of width six and length eight.

**भावार्थ and mathematical reasoning:** Choosing d=30 gives e=40, area 600; choosing 14 gives 48, area 336. Equal diagonals each have radicand 1250, square area 625. Rectangle area 48.

**Implementation:** `equal_side_diagonals; side_product_area; equal_height_area`; see [field areas](../src/lilavati_field_areas.py), [tests](../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.


---

Source: [Cycle 11 working review](lilavati/LILAVATI_CYCLE_11.md#lil-175).

<a id="living-11-lil-175"></a>
## LIL-175 — समलम्ब उदाहरण

**Indexed मूलपाठ carrier (lines 781–782; segmented, encoding defects retained):**

> क्षेत्रस्य यस्य वदनम् आर्रयदनारि-तुल्यम् विश्वंभरा द्वि-गुणितेन मुखेन तुल्या।
> बाहू त्रयोदश-आर्रयख-प्रमितौ च लम्बस् आर्रयूर्य-उन्मितस् च गणितम् वद तत्र किम् स्यात्॥

**Selected Sanskrit:** क्षेत्रस्य यस्य वदनम्.

**Working translation / procedural reading:** For upper side eleven, base twenty-two, sides thirteen and twenty, perpendicular twelve, find the area.

**भावार्थ and mathematical reasoning:** The root text prose reports rough 250, actual 198. The four-factor radicand is 22×11×20×13=62920; √62920 lies between 250 and 251, so 250 is a floor approximation, not an exact root. Exact area is 198. Decomposition uses two triangles (5,12,13) and (16,12,20) and rectangle 6×12: 30+96+72=198. This is an overhanging construction, not two inward triangles. Prior figure evidence was not re-inspected in this run.

**Implementation:** `side_product_area; equal_height_area`; see [field areas](../src/lilavati_field_areas.py), [tests](../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

## Cycle 11 recovered API, distinct from reconstruction

`abadha_measure` returns signed आबाधे, exact Karani height and area; `four_factor_phala` returns a स्पष्ट or अस्फुट profile together with the Karani. `equal_side_diagonal` is restricted to positive nondegenerate equal-sided fields; `equal_diagonal_rectangle` requires perpendicular sides; `equal_height_phala` requires an explicit parallel-base assertion. [Worker source](../src/lilavati_quadrilateral_measure.py), [worker tests](../tests/test_cycle11.py), [independent reconstructed API](../src/lilavati_field_areas.py). The retained duplicate numerical profiles are checked against each other rather than treated as two independent historical formulas.


### Cycle 11 supplementary commentary rework

Printed pp.84–87 support base-segment and altitude recovery, the distinction between actual and approximate area, diagonal non-uniqueness, rhombus construction and common-altitude fields. The detailed [source reconstruction](lilavati/worker-reconstruction/CYCLE11_SOURCE_RECONSTRUCTION.md) records page-specific evidence and variants.

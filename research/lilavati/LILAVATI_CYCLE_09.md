# लीलावती — Cycle 09: परिभाषा, जात्य and fractional roots

Working Sanskrit readings (Devanagari; selected normalization), translations and mathematical reconstruction. Continuous LIL numbers follow the previously frozen Āpaṭe/Śarma-indexed [electronic locator](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_bhAskara-lIlAvatI.htm), lines 48–87, 563–565, 598–654. Compare [Devanagari witness W3](https://sa.wikisource.org/wiki/लीलावती_३), lines 102–134 and 559–606. These are electronic presentations, not independent handwritten manuscript readings. GRETIL electronic edition metadata: T. Hayashi input, 2020 version, CC BY-NC-SA 4.0; the ancient Sanskrit quotations here are compared with W3, not a wholesale reproduction of that digital edition. [परमेश्वर critical edition (Anil Narayanan N., University of Calicut, 2017)](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content) pp.30–31, 77–80 (PDF indices 39–40, 86–89) inspected visually. Early commentary is supplementary; the later publication date is not the composition date. No modern text establishes a native rule. All Sanskrit readings and lexical notes require independent proofreading; no new direct folio transcription claimed. [Opening audit](OPENING_LOCUS_AUDIT.md) and [source code](../../src/lilavati_triangle_constructions.py) retain independent layers.

## A — Definitions and arithmetic recheck

<a id="lil-002"></a>
### LIL-002 — मुद्रापरिभाषा
> वराटकानां दशकद्वयं यत्सा काकिणी ताश्च पणश्चतस्त्रः ।
> ते षोडश द्रम्म इहावगम्यो द्रम्मैस्तथा षोडशभिश्च निष्कः ॥

Twenty varāṭakas constitute a kākiṇī, four kākiṇīs a paṇa, sixteen paṇas a dramma, and sixteen drammas a niṣka. दशकद्वयम् = two tens; चतस्रः = four (feminine); षोडश = sixteen. Procedure: multiply successive ratios or divide to recover smaller denominations. 1 निष्क = 20,480 वराटक. PCL p.30 confirms the first two ratios and refers to analogous continuation. No exchange rate or modern currency equivalence claimed.

<a id="lil-003"></a>
### LIL-003 — तुलामान
> तुल्या यवाभ्यां कथितात्र गुञ्जा वल्लस्त्रिगुञ्जो धरणञ्च तेऽष्टौ ।
> गद्याणकस्तद्द्वयमिन्द्रतुल्यैर्वल्लैस्तथैको घटकः प्रदिष्टः ॥

Two यव equal a गुञ्जा; three गुञ्जा a वल्ल; eight वल्ल a धरण; twice that a गद्याणक; fourteen वल्ल a घटक. इन्द्रतुल्य = 14 in the indexed reading. Thus धरण = 24 गुञ्जा, गद्याणक = 48 गुञ्जा and घटक = 42 गुञ्जा. PCL p.30 identifies this as weighing by balance. Do not identify these with modern mass standards.

<a id="lil-004"></a>
### LIL-004 — माष, कर्ष, पल
> दशार्धगुञ्जं प्रवदन्ति माषं माषाह्वयैः षोडशभिश्च कर्षम् ।
> कर्षैश्चतुर्भिश्च पलं तुलाज्ञाः कर्षं सुवर्णस्य सुवर्णसंज्ञम् ॥

Half of ten guñjās is a māṣa, sixteen māṣas a karṣa, four karṣas a pala, and a karṣa of gold is designated suvarṇa. दशार्ध = half ten; तुलाज्ञ = skilled in weighing. Root calculation gives 80 गुंजा per कर्ष, 320 per पल. PCL p.30 has a difficult expanded numerical clause after दशार्धम्; do not silently reconcile it with the root arithmetic, and do not use it to change the profile without rereading. The commentary also specifies a separate तुला of 100 पल. Keep the supplement distinct.

<a id="lil-005"></a>
### LIL-005 — अङ्गुल, हस्त, दण्ड, क्रोश
> यवोदरैरङ्गुलमष्टसंख्यैर्हस्तोऽङ्गुलैः षड्गुणितैश्चतुर्भिः ।
> हस्तैश्चतुर्भिर्भवतीह दण्डः क्रोशः सहस्रद्वितयेन तेषाम् ॥

Eight barley widths form one aṅgula; four multiplied by six aṅgulas form a hasta; four hastas a daṇḍa and two thousand daṇḍas a krośa. W3 has a visibly malformed first compound; this working reading is normalized against the locator, which also records Āpaṭe aguṅlam. PCL p.30 identifies the chain. 1 क्रोश = 192,000 अङ्गुल. No physical conversion is imposed.

<a id="lil-006"></a>
### LIL-006 — योजन and land measurement
> स्याद्योजनं क्रोशचतुष्टयेन तथा कराणां दशकेन वंशः ।
> निवर्तनं विंशतिवंशसंख्यैः क्षेत्रं चतुर्भिश्च भुजैर्निबद्धम् ॥

Four krośas make a yojana; ten hands make a vaṃśa. A tract bounded by four sides of twenty vaṃśas is the stated nivartana. For the square construction only, it has 400 square vaṃśas = 40,000 square hastas. Four equal sides without a right-angle condition do not uniquely fix area. 1 योजन = 768,000 अङ्गुल within this source chain. PCL p.30 discusses four-sided fields; manuscript D's additional incipit is reported in fn.15.

<a id="lil-007"></a>
### LIL-007 — घनहस्त and मागधखारिका
> हस्तोन्मितैर्विस्तृतिदैर्घ्यपिण्डैर्यद्द्वादशास्रं घनहस्तसंज्ञम् ।
> धान्यादिके यद्घनहस्तमानं शास्त्रोदिता मागधखारिका सा ॥

A solid with breadth, length and thickness each one hasta and twelve edges is called ghana-hasta; in the stated grain capacity measure that volume is a Māgadha khārikā. PCL p.30 explicitly counts four edges at the base, four at the top, and four vertical edges. W3 द्वादशास्त्रं differs from normalized द्वादशास्रं; the commentary's edge count supports the latter meaning, not a claim of a newly verified folio. Volume = 24³ = 13,824 cubic aṅgulas. Mass is not implied.

<a id="lil-008"></a>
### LIL-008 — Capacity and grouped prose
> द्रोणस्तु खार्याः खलु षोडशांशः स्यादाढको द्रोणचतुर्थभागः ।
> प्रस्थश्चतुर्थांश इहाढकस्य प्रस्थाङ्घ्रिराद्यैः कुडवः प्रदिष्टः ॥

A droṇa is one-sixteenth khāri, an āḍhaka one-fourth droṇa, a prastha one-fourth āḍhaka, and a kuḍava one-fourth prastha. अङ्घ्रि expresses one fourth in context. Thus 1 खारी = 1,024 कुडव. PCL p.30 confirms the last fraction and records manuscript D's additional verse in the apparatus. The indexed locus also groups a separate seer/maṇa stanza and time-definitions prose; W3 adds a further Alamgir-named unit stanza. These are registered separately, not assumed to be the same authorial layer. See opening audit. No gate for exhaustive prose inventory is closed.

<a id="lil-012"></a>
### LIL-012 — सङ्कलित and व्यवकलित
> कार्यः क्रमादुत्क्रमतोऽथवाङ्कयोगो यथास्थानकमन्तरं वा ।

Add or subtract figures by corresponding place, in forward or reverse order. यथास्थानकम् = according to position; क्रम/उत्क्रम = ordinary/reversed order. PCL p.31 explains alignment of equal places; it also describes the dot in an empty place in the following example. The commentary apparatus fn.37 reports that A omits the portion including this description. This is not evidence for every manuscript's numeral shapes.

<a id="lil-013"></a>
### LIL-013 — Original arithmetic example
The source gives 2, 5, 32, 193, 18, 10, 100, requests their sum and their removal from 10,000. The original outcomes are 360 and 9,640. Verify `2+5+32+193+18+10+100=360` and `10000−360=9640`. The original root quotation and fuller translation remain in [opening audit](OPENING_LOCUS_AUDIT.md#lil-013); no new claim of diplomatic collation. PCL p.31 describes arranging the numerals for both operations. The original count and place alignment are preserved.

## B — जात्य geometry and exact arithmetic

<a id="lil-137"></a>
### LIL-137 — Given two perpendicular sides
> कोटिश्चतुष्टयं यत्र दोस्त्रयं तत्र का श्रुतिः ।
> कोटिं दोःकर्णतः कोटिश्रुतिभ्यां च भुजं वद ॥

Where the perpendicular is four and the other side three, what is the hypotenuse? Recover the perpendicular from the other side and hypotenuse, and the other side from the perpendicular and hypotenuse. श्रुति = कर्ण; दोः = भुजा. Verify 3²+4²=25, 25−9=16, 25−16=9. The existing `right_side_root` from cycle 08 covers all three directions.

<a id="lil-138"></a>
### LIL-138 — Alternative वर्गयोग and वर्गान्तर
> राश्योरन्तरवर्गेण द्विघ्ने घाते युते तयोः ।
> वर्गयोगो भवेदेवं तयोर्योगान्तराहतिः ।
> वर्गान्तरं भवेदेवं ज्ञेयं सर्वत्र धीमता ॥

To twice the product of the two quantities add the square of their difference to get the sum of their squares. Their sum multiplied by their difference gives the difference of squares. पदच्छेद: राश्योः अन्तरवर्गेण द्विघ्ने घाते युते तयोः; योग-अन्तर-आहतिः. Proof (editorial): (a−b)²+2ab=a²+b²; (a+b)(a−b)=a²−b². Original 3,4 gives 24+1=25; 5,3 gives 8×2=16. PCL p.77 explicitly restates both rules (local 85), and explains their use in following bamboo and related problems. New `square_sum_difference` preserves signed difference; the native positive quantities are a subset of its rational software domain.

<a id="lil-139"></a>
### LIL-139 — Equal fractional legs
> साङ्घ्रित्रयमितो बाहुर्यत्र कोटिश्च तावती ।
> तत्र कर्णप्रमाणं किं गणक ब्रूहि मे द्रुतम् ॥

Where each perpendicular side is three and a fourth, determine the hypotenuse. साङ्घ्रि = together with a quarter. The squared hypotenuse is 2(13/4)²=169/8. Retain the exact करणी when approximation is not requested. W3 has बाहुर्यत्र with a different surrounding spelling; working normalization follows the indexed incipit.

<a id="lil-140"></a>
### LIL-140 — आसन्नमूल: scaled approximate root
> वर्गेण महतेष्टेन हताच्छेदांशयोर्वधात् ।
> पदं गुणपदक्षुण्णच्छिद्भक्तं निकटं भवेत् ॥

Multiply numerator and denominator and multiply by a large chosen square. Extract a root and divide by the denominator multiplied by the root of the chosen square. The result is near the desired root. छेद = denominator; अंश = numerator; निकट = approximate. PCL pp.77–78 explains scaling and an approximate root. For x=p/q and chosen square k², compute an integer root approximation r to pqk², then r/(qk). Original p=169,q=8,k=100 gives pqk²=13,520,000. The transmitted r=3677 gives 3677/800 = 4.59625; floor root is 3676 and produces 3676/800. The root rule does not expressly state a universal rounding convention; the example supports nearest-integer rounding in this case. Implemented as explicit profiles, no silent rounding. Algebraic reasoning: (sqrt(pqk²)/(qk))²=p/q; floor and nearest errors are respectively less than 1/(qk) and at most 1/(2qk). These bounds are derived, not attributed to the verse. The commentary adds two alternative formulas (प.50–51), not implemented here pending separate proof and reading verification.

<a id="lil-141"></a>
### LIL-141 — Fixed भुजा, first method
> इष्टो भुजोऽस्माद्द्विगुणेष्टनिघ्नादिष्टस्य कृत्यैकवियुक्तयाप्तम् ।
> कोटिः पृथक् सा इष्टगुणा भुजोना कर्णो भवेत् त्र्यस्रमिदं तु जात्यम् ॥

Choose the leg a and another quantity t. Multiply a by twice t and divide by t²−1 to get कोटि k; multiply k by t and remove a to obtain कर्ण c. इष्ट = chosen; एकवियुक्त = diminished by one; जात्य = the prescribed perpendicular triangle. Require a>0,t>1 for positive lengths. Formula k=2at/(t²−1), c=tk−a. Proof: c²−k²=(t²−1)k²−2atk+a²=a². PCL p.78 explains the successive operations. W3 reads स्वेष्टगुणा and हि जात्यम्; wording kept as a working normalization against the locator; no emendation adopted as definitive.

<a id="lil-142"></a>
### LIL-142 — Fixed भुजा, difference method
> इष्टो भुजस्तत्कृतिरिष्टभक्ता द्विस्थापितेष्टोनयुतार्धिता वा ।
> तौ कोटिकर्णाविति कोटितो वा बाहुश्रुती चाकरणीगते स्तः ॥

Divide the square of the chosen leg by another chosen quantity; place twice, decrease and increase by that chosen quantity, halve. Obtain the other leg and hypotenuse. अकरणीगत = not requiring an unresolved root quantity in this construction. Set u=a²/t. Then k=(u−t)/2, c=(u+t)/2. Require 0<t<a for both lengths positive. Since (c+k)(c−k)=ut=a², the relation follows directly from 138. This is a different parameterization from 141, not identical outputs for identical t. PCL p.78 explains the duplicated quotient and the two half-results.

<a id="lil-143"></a>
### LIL-143 — Given side 12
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

All six reproduced; positive rational results are allowed by software and are not falsely advertised as integer-only. ![Fixed leg constructions](../../assets/images/cycle09-triangle-fixed-leg.svg)

<a id="lil-144"></a>
### LIL-144 — Fixed कर्ण, first method
> इष्टेन निघ्नाद्द्विगुणाच्च कर्णादिष्टस्य कृत्यैकयुजा यदाप्तम् ।
> कोटिर्भवेत्सा पृथगिष्टनिघ्नी तत्कर्णयोरन्तरमत्र बाहुः ॥

Double the given hypotenuse c and multiply by t; divide by t²+1 for k, multiply k by t and take its difference from c for a. With t>1, a=tk−c>0. The source condition is a valid construction; the software restricts parameters to positive rational lengths. Proof: k²+(tk−c)²=(t²+1)k²−2ctk+c²=c². PCL p.79 confirms the steps.

<a id="lil-145"></a>
### LIL-145 — Given hypotenuse 85
> पञ्चाशीतिमिते कर्णे यौ यावकरणीगतौ ।
> स्यातां कोटिभुजौ तौ तौ वद कोविद सत्वरम् ॥

With hypotenuse 85, state suitable perpendicular legs. Original chosen 2 produces k=68,a=51; chosen 4 gives k=40,a=75. Both are verified exactly.

<a id="lil-146"></a>
### LIL-146 — Fixed hypotenuse, second method
> इष्टवर्गेण सैकेन द्विघ्नः कर्णोऽथवा हृतः ।
> फलोनः श्रवणः कोटिः फलमिष्टगुणं भुजः ॥

Divide twice the hypotenuse by t²+1. Remove the quotient from the hypotenuse for one leg, and multiply the quotient by t for the other. q=2c/(t²+1); k=c−q, a=tq. The labels are swapped relative to 144 for the same choice. PCL p.79 explicitly distinguishes label difference from actual form. At 85 and t=2, legs are 68 and 51; at t=4, legs are 40 and 75.

<a id="lil-147"></a>
### LIL-147 — Two chosen quantities
> इष्टयोराहतिर्द्विघ्नी कोटिर्वर्गान्तरं भुजः ।
> कृतियोगस्तयोरेव कर्णश्चाकरणीगतः ॥

Twice the product gives कोटि, the difference of squares gives भुजा, and the sum of squares gives कर्ण. For p>q>0: (p²−q²,2pq,p²+q²). Proof by expansion. PCL p.79 explains the three operations. This was already implemented in `right_triangle`; do not duplicate. W3 has द्विघ्नो and एवं; variants left separate.

<a id="lil-148"></a>
### LIL-148 — Original triangle enumeration
> यैर्यैस्त्र्यस्रं भवेज्जात्यं कोटिदोःश्रवणैः सखे ।
> त्रीनप्यविदितानेतांस्तांस्तान् ब्रूहि क्षिप्रं विचक्षण ॥

Find various triples of mutually unknown sides giving a जात्य triangle. Indexed examples use choices (2,1), (2,3), (2,4): unordered legs and hypotenuse are (3,4,5), (5,12,13), (12,16,20). Sorting the choices is a software domain convenience; the absolute side length is required if their order changes. No claim of an exhaustive parameterization from the example alone.

<a id="lil-149"></a>
### LIL-149 — वंशखण्ड: broken bamboo
> वंशाग्रमूलान्तरभूमिवर्गो वंशोद्धृतस्तेन पृथग्युतोनः ।
> वंशस्तदर्धे भवतः क्रमेण वंशस्य खण्डे श्रुतिकोटिरूपे ॥

Square the ground distance between tip and base and divide by the original pole length. Increase and diminish the length by that result; halve, giving the fallen and upright portions respectively. भूमि = ground distance; खण्ड = segment. Let length S, distance b. d=b²/S, upright h=(S−d)/2 and fallen c=(S+d)/2. Assume level ground, straight segments and 0<b<S. PCL pp.79–80 explicitly derives the quotient from the difference of squares and sum/difference operations; proof: (c−h)(c+h)=dS=b². The source reports an alternative वंशोद्धृत form, retained without deciding it.

<a id="lil-150"></a>
### LIL-150 — Original broken bamboo example
> यदि समभुवि वेणुर्द्वित्रिपाणिप्रमाणो गणक पवनवेगादेकदेशे स भग्नः ।
> भुवि नृपमितहस्तेष्वङ्ग लग्नं तदग्रं कथय कतिषु मूलादेष भग्नः करेषु ॥

A bamboo 32 hands long on level ground breaks; its tip touches the ground 16 hands from its base. At what height above the base did it break? PCL pp.79–80 explains the two segments. d=256/32=8; fallen=(32+8)/2=20; upright=(32−8)/2=12. Verify 12²+16²=20² and 12+20=32. ![Broken bamboo](../../assets/images/cycle09-bamboo.svg)

## Derived number theory (separate from historical rules)

[Number-theory experiment](../NUMBER_THEORY_CYCLE_09.md) uses earlier गुण–वर्ग, remainder and cancellation procedures plus LIL-138 as ingredients. It is not a Sanskrit primality rule. No additional original prime rule is attributed to the texts.

## Evidence standing

23 distinct numbered loci (2–8,12–13,137–150) reviewed; 130 re-used in the separate number experiment, not counted as newly reviewed. Early commentary pages 30–31 and 77–80 inspected, not handwritten folios. All new code is exact rational arithmetic. No promotions to the inaccessible COORD-012 ledger. [Test file](../../tests/test_cycle09.py) and [validation record](../../data/cycle09_prime_experiment.json).

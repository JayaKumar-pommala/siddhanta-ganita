# लीलावती — Cycle 09: परिभाषा, जात्य and fractional roots

Working Sanskrit readings (Devanagari; selected normalization), translations and mathematical reconstruction. Continuous LIL numbers follow the previously frozen Āpaṭe/Śarma-indexed [electronic locator](https://tylergneill.github.io/gretil-mirror/gretil/corpustei/transformations/html/sa_bhAskara-lIlAvatI.htm), lines 48–87, 563–565, 598–654. Compare [Devanagari witness W3](https://sa.wikisource.org/wiki/लीलावती_३), lines 102–134 and 559–606. These are electronic presentations, not independent handwritten manuscript readings. GRETIL electronic edition metadata: T. Hayashi input, 2020 version, CC BY-NC-SA 4.0; the ancient Sanskrit quotations here are compared with W3, not a wholesale reproduction of that digital edition. [परमेश्वर critical edition (Anil Narayanan N., University of Calicut, 2017)](https://scholar.uoc.ac.in/server/api/core/bitstreams/071119d2-4ef4-4fcd-a245-860b8d9572a7/content) pp.30–31, 77–80 (PDF indices 39–40, 86–89) inspected visually. Early commentary is supplementary; the later publication date is not the composition date. No modern text establishes a native rule. All Sanskrit readings and lexical notes require independent proofreading; no new direct folio transcription claimed. [Opening audit](../../../../research/lilavati/OPENING_LOCUS_AUDIT.md) and [source code](../../../../src/lilavati_triangle_constructions.py) retain independent layers.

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
The source gives 2, 5, 32, 193, 18, 10, 100, requests their sum and their removal from 10,000. The original outcomes are 360 and 9,640. Verify `2+5+32+193+18+10+100=360` and `10000−360=9640`. The original root quotation and fuller translation remain in [opening audit](../../../../research/lilavati/OPENING_LOCUS_AUDIT.md#lil-013); no new claim of diplomatic collation. PCL p.31 describes arranging the numerals for both operations. The original count and place alignment are preserved.


# लीलावती — Cycle 11: independently reconstructed mathematical review

**Status:** working review, not a diplomatic transcription or critical edition. The scheduled Cycle 11 report was received but its actual ZIP was unavailable in this Library view. The root-text review was reconstructed independently; the actual worker source module and test file were subsequently recovered and integrated. The full worker archive and its commentary checks remain unavailable. Selected Sanskrit phrases in the independent review are supplemented by the full segmented electronic reading attached to each numbered block; the carrier contains evident encoding errors. No later commentary is used as authority.

Sources: [Indexed Sanskrit root text, loci 164–175 and adjoining prose, lines 734–783](https://sa.wikisource.org/wiki/लीलावती_2); [University of Hyderabad typed Sanskrit edition, printed pages 159–164](https://sanskrit.uohyd.ac.in/Corpus/Typed-Texts/typed-books/lilavti2-5-09/lilavati.html). The second witness has visible transcription errors; its commentaries are not admitted here. The two electronic sources do not establish manuscript independence.

![Equal-sided fields, same sides but different diagonals and areas](../../assets/images/cycle11-rhombi.svg)

<a id="lil-164"></a>
## LIL-164 — अक्षेत्र

**Indexed मूलपाठ carrier — segmented, not diplomatic** (lines 734–735; editorial notes and numbering excluded):

> चतुर्-अस्रे त्रि-षष्-द्वि-आर्रय्र्कास् भुजास् त्रि-अस्रे त्रि-षष्-नवास्।
> उद्दिष्टास् यत्र धृष्टेन तत् अक्षेत्रम् विनिर्दिशेत्॥

**Selected Sanskrit:** अक्षेत्रम्.

**Working translation / procedural reading:** The example asks whether sides 3, 6, 2, 12 or triangle sides 3, 6, 9 can form a straight-sided field.

**भावार्थ and mathematical reasoning:** The first longest side exceeds the sum of the other three; the second equals the sum of the others. Neither is a nondegenerate field. The prose proposes laying straight rods of the prescribed lengths to demonstrate the impossibility.

**Implementation:** `admissible_straight_sides`; see [field areas](../../src/lilavati_field_areas.py), [tests](../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-165"></a>
## LIL-165 — आबाधा

**Indexed मूलपाठ carrier — segmented, not diplomatic** (lines 738–739; editorial notes and numbering excluded):

> त्रि-भुजे भुजयोस् योगस् तद्-अन्तर-गुणस् भुवा हृतस् लब्ध्या।
> द्विस्-स्था भूस् ऊन-युता दलिता आबाधे तयोस् स्याताम्॥

**Selected Sanskrit:** भुजयोः योगः तदन्तरगुणः.

**Working translation / procedural reading:** Multiply the sum of the two sides by their difference and divide by the base. Add and subtract that quotient from the base, then halve.

**भावार्थ and mathematical reasoning:** Let b be base and l,r the distances from left and right endpoints. Signed segments p=(b²+l²−r²)/(2b), q=b−p. The derivation subtracts l²=p²+h² and r²=q²+h², giving (p−q)b=l²−r².

**Implementation:** `field_triangle`; see [field areas](../../src/lilavati_field_areas.py), [tests](../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-166"></a>
## LIL-166 — लम्ब, फल

**Indexed मूलपाठ carrier — segmented, not diplomatic** (lines 741–742; editorial notes and numbering excluded):

> स्व-आबाधा-भुज-कृत्योस् अन्तर-मूलम् प्रजायते लम्बस्।
> लम्ब-गुणम् भूमि-अर्धम् स्पष्टम् त्रि-भुजे फलम् भवति॥

**Selected Sanskrit:** लम्बगुणं भूम्यर्धम्.

**Working translation / procedural reading:** The square root of the difference between the square of a side and of its corresponding base segment gives the perpendicular; half the base multiplied by the perpendicular gives the exact triangle area.

**भावार्थ and mathematical reasoning:** h²=l²−p², A=bh/2. Exact irrational values are represented as करणी.

**Implementation:** `field_triangle`; see [field areas](../../src/lilavati_field_areas.py), [tests](../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-167"></a>
## LIL-167 — आबाधा उदाहरण

**Indexed मूलपाठ carrier — segmented, not diplomatic** (lines 745–746; editorial notes and numbering excluded):

> क्षेत्रे मही मनु-मिता त्रि-भुजे भुजौ तु यत्र त्रयोदश-आर्रयिथि-प्रमितौ च यस्य।
> तत्र अवलम्बकम् अथो कथय अवबाधे क्षिप्रम् तथा च सम-कोष्ठ-मितिम् फल-आख्यम्॥

**Selected Sanskrit:** क्षेत्रे मही मनुमिता.

**Working translation / procedural reading:** For base fourteen and sides thirteen and fifteen, determine both base segments, perpendicular and area.

**भावार्थ and mathematical reasoning:** p=5, q=9, h=12, A=84. Check 5²+12²=13² and 9²+12²=15².

**Implementation:** `field_triangle`; see [field areas](../../src/lilavati_field_areas.py), [tests](../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-168"></a>
## LIL-168 — ऋणाबाधा

**Indexed मूलपाठ carrier — segmented, not diplomatic** (lines 750–751; editorial notes and numbering excluded):

> दश-सप्तदश-प्रमौ ह्बुजौ त्रि-भुजे यत्र नव-प्रमा मही।
> अबधे वद लम्बकम् तथा गणितम् गाणितिक आशु तत्र मे॥

**Selected Sanskrit:** दशसप्तदशप्रमौ भुजौ.

**Working translation / procedural reading:** For sides ten and seventeen with base nine, find the segments, perpendicular and area.

**भावार्थ and mathematical reasoning:** p=−6, q=15, h=8, A=36. The negative segment indicates an exterior perpendicular, not a negative length. Both 10²−6² and 17²−15² equal 64.

**Implementation:** `field_triangle`; see [field areas](../../src/lilavati_field_areas.py), [tests](../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-169"></a>
## LIL-169 — अस्फुटफल / स्पष्टफल

**Indexed मूलपाठ carrier — segmented, not diplomatic** (lines 754–755; editorial notes and numbering excluded):

> सर्व-दोस्-युति-आर्रयलम् चतुर्-स्थितम् बाहुभिस् विरहितम् च तद्-वधात्।
> मूलम् अस्फुट-फलम् चतुर्-भुजे स्पष्टम् एवम् उदितम् त्रि-बाहुके॥

**Selected Sanskrit:** सर्वदोःयुतिदलम्.

**Working translation / procedural reading:** Take half the sum of the sides four times; subtract the respective sides and take the root of the product. This is called अस्फुट for a four-sided field and स्पष्ट for a three-sided field.

**भावार्थ and mathematical reasoning:** For a triangle use factors s,s−a,s−b,s−c; for a quadrilateral use s−a,s−b,s−c,s−d. The latter is the textual approximate quantity, not a general area theorem.

**Implementation:** `side_product_area`; see [field areas](../../src/lilavati_field_areas.py), [tests](../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-170"></a>
## LIL-170 — स्थूलफल उदाहरण

**Indexed मूलपाठ carrier — segmented, not diplomatic** (lines 758–759; editorial notes and numbering excluded):

> भूमिस् चतुर्दश-मिता मुखम् आर्रय्ङ्क-संख्यम् बाहू त्रयोदश-आर्रयिवाकर-संमितौ च।
> लम्बस् अपि यत्र आर्रयवि-संख्यकस् एव तत्र क्षेत्रे फलम् कथय तत् कथितम् यत् आद्यैस्॥

**Selected Sanskrit:** भूमिश्चतुर्दशमिता.

**Working translation / procedural reading:** For a field of base fourteen, upper side nine, lateral sides thirteen and twelve, and perpendicular twelve, compare the prior calculation with the actual area.

**भावार्थ and mathematical reasoning:** Four-factor product 19800; the root is just below 141. Actual area (14+9)×12/2=138. Earlier triangle 14,13,15 gives √7056=84. The typed UOH prose has a conflicting 74 in one occurrence; another occurrence gives 84; do not silently equate them.

**Implementation:** `side_product_area; equal_height_area`; see [field areas](../../src/lilavati_field_areas.py), [tests](../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-171"></a>
## LIL-171 — अनियत कर्ण

**Indexed मूलपाठ carrier — segmented, not diplomatic** (lines 761–763; editorial notes and numbering excluded):

> चतुर्-भुजस्य अनियतौ हि कर्णौ कथम् ततस् अस्मिन् नियतम् फलम् स्यात्।
> प्रसाधितौ तद्-श्रवणौ यत् आद्यैस् स्व-कल्पितौ तौ इतरत्र न स्तस्।
> तेषु एव बाहुषु अपरौ च कर्णौ अनेकधा क्षेत्र-फलम् ततस् च॥

**Selected Sanskrit:** चतुर्भुजस्यानियतौ हि कर्णौ.

**Working translation / procedural reading:** How can a quadrilateral have a fixed area when its diagonals are not fixed? Earlier computed diagonals belong to specific constructions, not every field with those sides.

**भावार्थ and mathematical reasoning:** The prose describes shortening one diagonal by moving opposite corners inward while lengthening the other. The two following unnumbered stanzas criticize asking for fixed diagonals or area without supplying a determining measurement. These are additional prose/verse inventory candidates, not extra numbered loci.

**Implementation:** `equal_side_diagonals`; see [field areas](../../src/lilavati_field_areas.py), [tests](../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-172"></a>
## LIL-172 — तुल्यचतुर्भुज

**Indexed मूलपाठ carrier — segmented, not diplomatic** (lines 770–771; editorial notes and numbering excluded):

> इष्टा श्रुतिस् तुल्य-चतुर्-भुजस्य कल्प्या अथ तद्-वर्ग-विवर्जिता या।
> चतुर्-गुणा बाहु-कृतिस् तदीयम् मूलम् द्वितीय-श्रवण-प्रमाणम्॥

**Selected Sanskrit:** इष्टा श्रुतिः.

**Working translation / procedural reading:** Choose one diagonal of the equal-sided quadrilateral. Subtract its square from four times the square of a side and extract the square root for the second diagonal.

**भावार्थ and mathematical reasoning:** For side a and first diagonal d, other diagonal e=√(4a²−d²). The perpendicular half-diagonals yield the same equation. Strictly 0<d<2a.

**Implementation:** `equal_side_diagonals`; see [field areas](../../src/lilavati_field_areas.py), [tests](../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-173"></a>
## LIL-173 — समलम्ब फल

**Indexed मूलपाठ carrier — segmented, not diplomatic** (lines 773–775; editorial notes and numbering excluded):

> अतुल्य-कर्ण-अभिहतिस् द्वि-भक्ता फलम् स्फुटम् तुल्य-चतुर्-भुजे स्यात्।
> सम-श्रुतौ तुल्य-चतुर्-भुजे च तथा आयते तद्-भुज-कोटि-घातस्।
> चतुर्-भुजे अन्यत्र समान-लम्बे लम्बेन निघ्नम् कु-मुख-ऐक्य-आर्रय्हण्डम्॥

**Selected Sanskrit:** अतुल्यकर्णाभिहतिः.

**Working translation / procedural reading:** For the equal-sided quadrilateral with unequal diagonals take half their product. For a square or rectangle multiply perpendicular sides. For an equal-perpendicular quadrilateral multiply the common height by half the sum of upper and lower sides.

**भावार्थ and mathematical reasoning:** Areas respectively de/2, width×length, and h(b+t)/2. These are shape-dependent rules.

**Implementation:** `equal_side_diagonals; equal_height_area`; see [field areas](../../src/lilavati_field_areas.py), [tests](../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-174"></a>
## LIL-174 — तुल्यचतुर्भुज उदाहरण

**Indexed मूलपाठ carrier — segmented, not diplomatic** (lines 778–779; editorial notes and numbering excluded):

> क्षेत्रस्य पञ्च-कृति-तुल्य-चतुर्-भुजस्य कर्णौ ततस् च गणितम् गणक प्रचक्ष्व।
> तुल्य-श्रुतेस् च खलु तस्य तथा आयतस्य यद्-विस्तृतिस् आर्रयस-मिता अष्ट-मितम् च दैर्घ्यम्॥

**Selected Sanskrit:** क्षेत्रस्य पञ्चकृतितुल्यचतुर्भुजस्य.

**Working translation / procedural reading:** Find diagonals and area of an equal-sided field of side twenty-five, the equal-diagonal case and a rectangle of width six and length eight.

**भावार्थ and mathematical reasoning:** Choosing d=30 gives e=40, area 600; choosing 14 gives 48, area 336. Equal diagonals each have radicand 1250, square area 625. Rectangle area 48.

**Implementation:** `equal_side_diagonals; side_product_area; equal_height_area`; see [field areas](../../src/lilavati_field_areas.py), [tests](../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-175"></a>
## LIL-175 — समलम्ब उदाहरण

**Indexed मूलपाठ carrier — segmented, not diplomatic** (lines 781–782; editorial notes and numbering excluded):

> क्षेत्रस्य यस्य वदनम् आर्रयदनारि-तुल्यम् विश्वंभरा द्वि-गुणितेन मुखेन तुल्या।
> बाहू त्रयोदश-आर्रयख-प्रमितौ च लम्बस् आर्रयूर्य-उन्मितस् च गणितम् वद तत्र किम् स्यात्॥

**Selected Sanskrit:** क्षेत्रस्य यस्य वदनम्.

**Working translation / procedural reading:** For upper side eleven, base twenty-two, sides thirteen and twenty, perpendicular twelve, find the area.

**भावार्थ and mathematical reasoning:** The root text prose reports rough 250, actual 198. The four-factor radicand is 22×11×20×13=62920; √62920 lies between 250 and 251, so 250 is a floor approximation, not an exact root. Exact area is 198. Decomposition uses two triangles (5,12,13) and (16,12,20) and rectangle 6×12: 30+96+72=198. This is an overhanging construction, not two inward triangles. Prior figure evidence was not re-inspected in this run.

**Implementation:** `side_product_area; equal_height_area`; see [field areas](../../src/lilavati_field_areas.py), [tests](../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

## Recovered worker implementation

The actual [worker source](../../src/lilavati_quadrilateral_measure.py) and [ten test methods](../../tests/test_cycle11.py) were recovered from the mounted workspace. Retain the independent reconstruction above for comparison. The recovered worker uses an explicit स्पष्ट/अस्फुट profile, requires an explicit parallel-base assertion for समानलम्ब, and supplies a rectangle-specific rule. The original worker report archive is still absent; neither code nor report constitutes complete Sanskrit transcription or historical collation. See [reconciliation tests](../../tests/test_cycle13_reconciliation.py).


## Cycle 13 electronic-witness comparison

The full indexed passages above retain the visibly corrupted carrier tokens (e.g. आर्रय्र्कास्, आर्रयलम्, आर्रय्हण्डम्); no conjectural emendation is adopted. [UOH typed witness](https://sanskrit.uohyd.ac.in/Corpus/Typed-Texts/typed-books/lilavti2-5-09/lilavati.html) has other transcription errors (e.g. १६९ बाहुश्रिर्विरहितं, १७० prose gives ७४ where the indexed solution and exact arithmetic give ८४). Distinguish these electronic errors from attested manuscript variants. In LIL-164 the typed verse has त्रिषड्दव्यर्का and त्रिपण्णचाः, but the numeric layout specifies 2,6,3,12 and 3,6,9; the indexed carrier specifies the same side set in a different order. LIL-175 typed line 811 appears to omit यस्य while the indexed carrier retains it. Both give the numerical layout 11,22,13,20,12 and the rough 250/actual 198 distinction. Neither carrier is promoted to a critical reading.

### Unnumbered material associated with 171

The indexed text lines 765–768 contain two additional unnumbered stanzas warning that asking for determinate area/diagonal/altitude without sufficient determining conditions is ill-posed. UOH lines 734–737 include them. Inventory separately, not counted as two new numbered root loci. The prose preceding them (line 764) describes contraction of one diagonal and extension of the other. See the accompanying [prose inventory](../../data/cycle13_prose_inventory.csv).


## Replacement source-worker record

[Fresh printed commentary review](worker-reconstruction/CYCLE11_SOURCE_RECONSTRUCTION.md) covers all 12 loci (9 direct, 3 contextual). The original worker archive is not recovered.

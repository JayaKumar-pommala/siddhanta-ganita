# लीलावती — Cycle 11: independently reconstructed mathematical review

**Status:** working review, not a diplomatic transcription or critical edition. The scheduled Cycle 11 report was received but its actual ZIP was unavailable in this Library view. This replacement was reconstructed directly from the root text and does not claim the worker's code or commentary checks. Selected Sanskrit phrases below are lexical signposts, not complete verses. No later commentary is used as authority.

Sources: [Indexed Sanskrit root text, loci 164–175 and adjoining prose, lines 734–783](https://sa.wikisource.org/wiki/लीलावती_2); [University of Hyderabad typed Sanskrit edition, printed pages 159–164](https://sanskrit.uohyd.ac.in/Corpus/Typed-Texts/typed-books/lilavti2-5-09/lilavati.html). The second witness has visible transcription errors; its commentaries are not admitted here. The two electronic sources do not establish manuscript independence.

![Equal-sided fields, same sides but different diagonals and areas](../../../../assets/images/cycle11-rhombi.svg)

<a id="lil-164"></a>
## LIL-164 — अक्षेत्र

**Selected Sanskrit:** अक्षेत्रम्.

**Working translation / procedural reading:** The example asks whether sides 3, 6, 2, 12 or triangle sides 3, 6, 9 can form a straight-sided field.

**भावार्थ and mathematical reasoning:** The first longest side exceeds the sum of the other three; the second equals the sum of the others. Neither is a nondegenerate field. The prose proposes laying straight rods of the prescribed lengths to demonstrate the impossibility.

**Implementation:** `admissible_straight_sides`; see [field areas](../../../../src/lilavati_field_areas.py), [tests](../../../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-165"></a>
## LIL-165 — आबाधा

**Selected Sanskrit:** भुजयोः योगः तदन्तरगुणः.

**Working translation / procedural reading:** Multiply the sum of the two sides by their difference and divide by the base. Add and subtract that quotient from the base, then halve.

**भावार्थ and mathematical reasoning:** Let b be base and l,r the distances from left and right endpoints. Signed segments p=(b²+l²−r²)/(2b), q=b−p. The derivation subtracts l²=p²+h² and r²=q²+h², giving (p−q)b=l²−r².

**Implementation:** `field_triangle`; see [field areas](../../../../src/lilavati_field_areas.py), [tests](../../../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-166"></a>
## LIL-166 — लम्ब, फल

**Selected Sanskrit:** लम्बगुणं भूम्यर्धम्.

**Working translation / procedural reading:** The square root of the difference between the square of a side and of its corresponding base segment gives the perpendicular; half the base multiplied by the perpendicular gives the exact triangle area.

**भावार्थ and mathematical reasoning:** h²=l²−p², A=bh/2. Exact irrational values are represented as करणी.

**Implementation:** `field_triangle`; see [field areas](../../../../src/lilavati_field_areas.py), [tests](../../../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-167"></a>
## LIL-167 — आबाधा उदाहरण

**Selected Sanskrit:** क्षेत्रे मही मनुमिता.

**Working translation / procedural reading:** For base fourteen and sides thirteen and fifteen, determine both base segments, perpendicular and area.

**भावार्थ and mathematical reasoning:** p=5, q=9, h=12, A=84. Check 5²+12²=13² and 9²+12²=15².

**Implementation:** `field_triangle`; see [field areas](../../../../src/lilavati_field_areas.py), [tests](../../../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-168"></a>
## LIL-168 — ऋणाबाधा

**Selected Sanskrit:** दशसप्तदशप्रमौ भुजौ.

**Working translation / procedural reading:** For sides ten and seventeen with base nine, find the segments, perpendicular and area.

**भावार्थ and mathematical reasoning:** p=−6, q=15, h=8, A=36. The negative segment indicates an exterior perpendicular, not a negative length. Both 10²−6² and 17²−15² equal 64.

**Implementation:** `field_triangle`; see [field areas](../../../../src/lilavati_field_areas.py), [tests](../../../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-169"></a>
## LIL-169 — अस्फुटफल / स्पष्टफल

**Selected Sanskrit:** सर्वदोःयुतिदलम्.

**Working translation / procedural reading:** Take half the sum of the sides four times; subtract the respective sides and take the root of the product. This is called अस्फुट for a four-sided field and स्पष्ट for a three-sided field.

**भावार्थ and mathematical reasoning:** For a triangle use factors s,s−a,s−b,s−c; for a quadrilateral use s−a,s−b,s−c,s−d. The latter is the textual approximate quantity, not a general area theorem.

**Implementation:** `side_product_area`; see [field areas](../../../../src/lilavati_field_areas.py), [tests](../../../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-170"></a>
## LIL-170 — स्थूलफल उदाहरण

**Selected Sanskrit:** भूमिश्चतुर्दशमिता.

**Working translation / procedural reading:** For a field of base fourteen, upper side nine, lateral sides thirteen and twelve, and perpendicular twelve, compare the prior calculation with the actual area.

**भावार्थ and mathematical reasoning:** Four-factor product 19800; the root is just below 141. Actual area (14+9)×12/2=138. Earlier triangle 14,13,15 gives √7056=84. The typed UOH prose has a conflicting 74 in one occurrence; another occurrence gives 84; do not silently equate them.

**Implementation:** `side_product_area; equal_height_area`; see [field areas](../../../../src/lilavati_field_areas.py), [tests](../../../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-171"></a>
## LIL-171 — अनियत कर्ण

**Selected Sanskrit:** चतुर्भुजस्यानियतौ हि कर्णौ.

**Working translation / procedural reading:** How can a quadrilateral have a fixed area when its diagonals are not fixed? Earlier computed diagonals belong to specific constructions, not every field with those sides.

**भावार्थ and mathematical reasoning:** The prose describes shortening one diagonal by moving opposite corners inward while lengthening the other. The two following unnumbered stanzas criticize asking for fixed diagonals or area without supplying a determining measurement. These are additional prose/verse inventory candidates, not extra numbered loci.

**Implementation:** `equal_side_diagonals`; see [field areas](../../../../src/lilavati_field_areas.py), [tests](../../../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-172"></a>
## LIL-172 — तुल्यचतुर्भुज

**Selected Sanskrit:** इष्टा श्रुतिः.

**Working translation / procedural reading:** Choose one diagonal of the equal-sided quadrilateral. Subtract its square from four times the square of a side and extract the square root for the second diagonal.

**भावार्थ and mathematical reasoning:** For side a and first diagonal d, other diagonal e=√(4a²−d²). The perpendicular half-diagonals yield the same equation. Strictly 0<d<2a.

**Implementation:** `equal_side_diagonals`; see [field areas](../../../../src/lilavati_field_areas.py), [tests](../../../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-173"></a>
## LIL-173 — समलम्ब फल

**Selected Sanskrit:** अतुल्यकर्णाभिहतिः.

**Working translation / procedural reading:** For the equal-sided quadrilateral with unequal diagonals take half their product. For a square or rectangle multiply perpendicular sides. For an equal-perpendicular quadrilateral multiply the common height by half the sum of upper and lower sides.

**भावार्थ and mathematical reasoning:** Areas respectively de/2, width×length, and h(b+t)/2. These are shape-dependent rules.

**Implementation:** `equal_side_diagonals; equal_height_area`; see [field areas](../../../../src/lilavati_field_areas.py), [tests](../../../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-174"></a>
## LIL-174 — तुल्यचतुर्भुज उदाहरण

**Selected Sanskrit:** क्षेत्रस्य पञ्चकृतितुल्यचतुर्भुजस्य.

**Working translation / procedural reading:** Find diagonals and area of an equal-sided field of side twenty-five, the equal-diagonal case and a rectangle of width six and length eight.

**भावार्थ and mathematical reasoning:** Choosing d=30 gives e=40, area 600; choosing 14 gives 48, area 336. Equal diagonals each have radicand 1250, square area 625. Rectangle area 48.

**Implementation:** `equal_side_diagonals; side_product_area; equal_height_area`; see [field areas](../../../../src/lilavati_field_areas.py), [tests](../../../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

<a id="lil-175"></a>
## LIL-175 — समलम्ब उदाहरण

**Selected Sanskrit:** क्षेत्रस्य यस्य वदनम्.

**Working translation / procedural reading:** For upper side eleven, base twenty-two, sides thirteen and twenty, perpendicular twelve, find the area.

**भावार्थ and mathematical reasoning:** The root text prose reports rough 250, actual 198. The four-factor radicand is 22×11×20×13=62920; √62920 lies between 250 and 251, so 250 is a floor approximation, not an exact root. Exact area is 198. Decomposition uses two triangles (5,12,13) and (16,12,20) and rectangle 6×12: 30+96+72=198. This is an overhanging construction, not two inward triangles. Prior figure evidence was not re-inspected in this run.

**Implementation:** `side_product_area; equal_height_area`; see [field areas](../../../../src/lilavati_field_areas.py), [tests](../../../../tests/test_cycle11_reconstructed.py).

**Evidence:** electronic root-text review; historical and independent Sanskrit verification remain open.

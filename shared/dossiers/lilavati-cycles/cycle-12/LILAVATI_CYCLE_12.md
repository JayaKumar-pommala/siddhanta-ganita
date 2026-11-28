# लीलावती — Cycle 12: working mathematical review

**Evidence:** root text as represented in the two Sanskrit electronic witnesses below. Selected Sanskrit incipits/terms are editorial working readings, not a full diplomatic transcription or final पदच्छेद/अन्वय. The continuous numbering is the existing repository convention; the UOH typed witness has corrupt characters and occasional mismatched numbers. No modern translation or later commentary is treated as authority. Independent linguistic verification, direct manuscript verification and eligible commentary collation remain open. Original Sanskrit primary; pre-1500 commentary supplementary; 1500–1600 hold; post-1600 reference only. Mathematical reasoning below is an independently derived explanation of the textual rule, not a quotation from a commentator.

- [Indexed Sanskrit text](https://sa.wikisource.org/wiki/लीलावती_2) — indexed lines 960–998, 1016–1022; UOH root loci 223–231, 237–238, printed pagination approximately 230–236, 245–246.
- [University of Hyderabad Sanskrit typed edition](https://sanskrit.uohyd.ac.in/Corpus/Typed-Texts/typed-books/lilavti2-5-09/lilavati.html) — compare root verses and numerical layouts; commentary date/identity not adjudicated here.
- Baseline: `siddhanta-ganita-v1-dossiers-through-cycle09.zip`, exact Library artifact; all 136 existing tests passed before changes.

![Technical reconstruction](../../../../assets/images/cycle12-saw-and-heaps.svg)

<a id="lil-223"></a>
## LIL-223 — पिण्डयोगदलम्

**Selected Sanskrit terms:** पिण्ड, अग्र-मूल, दैर्घ्य, दारुदारणपथ, षट्स्वरेषु. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Take mean thickness at the ends, multiply by length and the number of sawing paths; divide by 576 to express the cut measurement in square hasta.

**भावार्थ and mathematical realization:** A=(t0+t1)Ln/(2×576); 24 angula per hasta implies 576 square angula per square hasta. Equal paths and linear thickness assumption. This is cut-face area, not timber volume.

**Implementation:** `longitudinal_saw_area` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-224"></a>
## LIL-224 — दारुदारणपथेषु चतुर्षु

**Selected Sanskrit terms:** मूल, अग्र, पिण्ड, चतुर्षु. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** The thicknesses at the root and tip are 20 and 16 angula, length 100, four cutting paths. Find the sawing measurement.

**भावार्थ and mathematical realization:** 18×100×4/576=25/2 square hasta.

**Implementation:** `longitudinal_saw_area` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-225"></a>
## LIL-225 — कर्मकारजनसंप्रतिपत्त्या

**Selected Sanskrit terms:** तिर्यक्, पिण्ड-विस्तृति-हति, मूल्यम्, मृदुत्व-कठिनत्व. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** For transverse cuts use the product of thickness and width with the stated measurement operation. Work prices are determined by agreement with workers and material softness/hardness.

**भावार्थ and mathematical realization:** Area per transverse cut w*t; total nwt/576. No fixed price or volume is inferred. The later commentary is not used as authority.

**Implementation:** `transverse_saw_area` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-226"></a>
## LIL-226 — छेदेषु तिर्यङ् नवसु

**Selected Sanskrit terms:** विस्तृति, पिण्ड, छेद. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Nine transverse cuts through timber of breadth 32 and thickness 16 angula. Find the measurement in hasta.

**भावार्थ and mathematical realization:** 32×16×9/576=8 square hasta.

**Implementation:** `transverse_saw_area` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-227"></a>
## LIL-227 — अनणुषु दशमांशः

**Selected Sanskrit terms:** अनणु, अणु, शूकिधान्य, परिधि, वेध, षष्ठ. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** The source uses height equal to a tenth, eleventh, or ninth of the circumference for coarse, fine, or awned grain respectively. Square the sixth part of circumference and multiply by height.

**भावार्थ and mathematical realization:** With circumference C, height C/k, estimated quantity (C/6)²(C/k), k=10,11,9. The text gives cubic hasta and the stated Magadha khari equivalence in this model. No modern conversion or universal density assertion.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-228"></a>
## LIL-228 — समभुवि किल राशिः

**Selected Sanskrit terms:** राशि, स्थूलधान्य, हस्तषष्टि, खारी. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** For a heap on level ground with circumference 60 hasta, find the three grain quantities.

**भावार्थ and mathematical realization:** Heights 6,60/11,20/3; quantities 600,6000/11=545 5/11,2000/3=666 2/3.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-229"></a>
## LIL-229 — भित्त्यन्तर्बाह्यकोण

**Selected Sanskrit terms:** भित्ति, अन्तःकोण, बाह्यकोण, स्वगुण. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** For heaps against a wall, in an inner corner, or against an outer corner, multiply the measured circumference by the prescribed factors, use the full heap rule, then divide by the respective factor.

**भावार्थ and mathematical realization:** Factors m=2,4,4/3. For measured C use full C*m; quantity V(C*m)/m. This is the textual fixed sector arrangement, not arbitrary corner angles.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-230"></a>
## LIL-230 — भित्तिलग्नस्य राशेः

**Selected Sanskrit terms:** भित्ति, त्रिंशत्, अन्तःकोण. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** The wall heap circumference is 30 hasta, and the inner-corner circumference is 15.

**भावार्थ and mathematical realization:** Both correspond to the source model full circumference 60. Coarse: 300 and 150; fine: 3000/11 and 1500/11; awned: 1000/3 and 500/3.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-231"></a>
## LIL-231 — बहिर्कोणस्थितस्य

**Selected Sanskrit terms:** बाह्यकोण, पञ्चघ्ननव, घनहस्त. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Outer-corner circumference 45 hasta; calculate the separate cubic quantities of all three grain types.

**भावार्थ and mathematical realization:** Full circumference 45×4/3=60. Coarse 450; fine 4500/11=409 1/11; awned 500. The indexed fine inner-corner prose has a suspicious denominator; exact rule yields 136 4/11, not 136 4/1. Retain as provisional transcription inconsistency.

**Implementation:** `grain_heap_estimate` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-237"></a>
## LIL-237 — प्रदीपशङ्क्वन्तरभूः

**Selected Sanskrit terms:** प्रदीप, शङ्कु, छाया, दीपोच्छ्रिति. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Given ground separation three hasta and shadow sixteen angula, determine lamp height; then recover the ground separation. The supplied gnomon is twelve angula.

**भावार्थ and mathematical realization:** Using g=12, d=72, s=16 in angula, H=g+gd/s=66 angula=11/4 hasta. Existing lamp_height implements 236; 238 reverses it.

**Implementation:** `lamp_height / lamp_ground_distance` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

<a id="lil-238"></a>
## LIL-238 — विशङ्कुदीपोच्छ्रयसंगुणा भा

**Selected Sanskrit terms:** विशङ्कु, दीपोच्छ्रय, भा, दीपनरान्तर. These are lexical signposts, not a complete word-by-word gloss.

**Independent working translation / procedural reading:** Multiply the shadow by the lamp height diminished by gnomon height, and divide by the gnomon height to recover separation.

**भावार्थ and mathematical realization:** d=s(H−g)/g=16(66−12)/12=72 angula=3 hasta. Straight-ray model, same units, lamp higher than gnomon.

**Implementation:** `lamp_ground_distance` (see module `lilavati_timber_heaps.py` and `tests/test_cycle12.py`; `lamp_height` is an existing function).

**Evidence status:** working root-text review, numerical reasoning and test coverage where applicable. Full transcription, independent proofreading, manuscript and eligible commentary gates not certified.

## Remaining research

The fine-grain inner-corner numeral discrepancy remains an electronic witness question; no manuscript variant is asserted. The historical master ledger has not been updated.

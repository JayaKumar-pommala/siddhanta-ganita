# संख्या–गुणकार अनुसन्धानम् — Number theory and factorization

## Scope and evidence

This living dossier collects native mathematical ingredients and separately labelled derived experiments. No primality algorithm is attributed to an ancient author without explicit source evidence.

| Native rule | Source and current dossier |
|---|---|
| वर्गमूल | [Root extraction](ROOT_EXTRACTION.md) (AB 2.4 and LIL 22–23) |
| संवर्ग–अन्तर | [Algebra](ALGEBRA.md) (AB 2.24) |
| वर्गकर्म | [Three square constructions](ALGEBRA.md#living-03-lil-060) |
| वर्गान्तर | [LIL-138](PLANE_GEOMETRY.md#living-09-lil-138) |
| गुण–वर्ग | [LIL-130](SERIES.md#living-08-lil-130) |
| अपवर्तन, कुट्टक | [Integer equations](KUTTAKA.md) |
| चक्रवाल | [Cyclic equation procedures](CHAKRAVALA.md) |

## Derived experiment — Cycle 09

**Research extension only.** This is not a primality algorithm quoted from लीलावती. Original rules are authoritative in their own scope; the modern prime remainder theorem and sieve are separate comparison/validation tools. The experiment resembles the modern strong probable-prime screen; it is not presented as an independently discovered or historically attested prime algorithm.

## Native mathematical ingredients

| Source | Procedure |
|---|---|
| [LIL-018](lilavati/OPENING_LOCUS_AUDIT.md#lil-018) | भागहार and अपवर्तन |
| [LIL-130](lilavati/LILAVATI_CYCLE_08.md#lil-130) | Odd decrement, even halving and reverse गुण–वर्ग operation schedule |
| [LIL-138](lilavati/LILAVATI_CYCLE_09.md#lil-138) | योगान्तराहतिः, difference of squares |
| [कुट्टक dossier](KUTTAKA.md) | Mutual division to find common divisor |

LIL-138 explicitly supplies (a+b)(a−b)=a²−b². For an odd candidate n, if a remainder x has x²−1 divisible by n but x is neither 1 nor n−1, then n divides (x−1)(x+1). Since neither factor is divisible by n, n cannot be prime. The common divisor of x−1 and n provides a proper factor (for an odd n). This proof is a mathematical reconstruction, not a claim that LIL-138 addresses primes. The screening experiment also uses the standard prime remainder theorem as a modern reference condition; it is not promoted into the native source profile.

## Worked case: 341

n−1=4×85. The remainder of 2^85 on division by 341 is 32. Its square gives remainder 1. 32²−1=31×33=3×341; mutual division yields 31 and the other factor 11. Ordinary base-2 power gives 2^340 remainder 1, despite compositeness. By contrast, 2047=23×89 survives the strong screen; exact fallback is essential.

## Full interval independent validation

Executed [validation/prime_cycle09.py](../validation/prime_cycle09.py), full interval 2–1,000,000. A sieve independently supplies expected labels. Every survivor is checked with exhaustive odd divisors up to its square root; even numbers have a trivial factor. Rejecting a candidate with the remainder theorem does not necessarily reveal its factors. Timing is one local measurement, not a benchmark comparison with another algorithm.

| Metric | Result |
|---|---:|
| Integers | 999,999 |
| Primes | 78,498 |
| Composites | 921,501 |
| Odd composites passing ordinary base-2 test | 245 |
| Odd composites passing strong base-2 screen | 46 |
| Odd composites with a factor recovered from nontrivial square root of unity | 199 |
| Screen false composite classifications | 0 |
| Exact screen + trial fallback mismatches | 0 |
| Invalid factors emitted | 0 |
| Odd composites rejected without a recovered factor | 421,257 |

The screen cannot certify every prime without the exact fallback. It is not a new exact primality formula, and no speed superiority is claimed. A separate benchmark against the existing prime research algorithms remains needed. Full output: [JSON](../data/cycle09_prime_experiment.json). Reproduce with `python -m validation.prime_cycle09`.

## Open research

No performance superiority established. Exact factor search remains necessary for the reported screen. Future experiments must retain independent baselines and distinguish source-derived ingredients from modern reference conditions.

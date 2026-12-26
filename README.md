# Erdős Problem #1099 — divisor-ratio sums h_2, h_3 for factorials, lcm(1..n), primorials

**Claim class: finite partial result / exact finite data. Not a complete
solution, not prize-eligible, no human peer review.** Produced with Muse
Spark 1.3 assistance for David Balsa <davidbp87@gmail.com>, who did not
personally check the mathematics (see SUBMISSION.md).

## Problem and status

For divisors 1=d_1<…<d_τ=n and α>1, h_α(n)=Σ(d_{i+1}/d_i−1)^α. Erdős
asked whether liminf h_α(n)≪_α1. Vose (1984) answered yes by a
construction; Tenenbaum (1987) proved boundedness also along factorials,
lcm(1,…,n) and primorials. Erdős Problem a Day marks it "Proved (Lean)"
(checked 2026-12-25); note erdosproblems.com still says explicit sequences
are open, which appears outdated relative to Tenenbaum — novelty here is
not based on that sentence. Dated searches on 2026-12-25 located no Erdős
Problem a Day submission and no December 2026 Zenodo deposit specific to
#1099, and no OEIS sequence for h_α along these families (A140110 concerns
a different divisor-ratio criterion); search results are not a proof of
priority.

## Result

`results.csv`: 78 rows — factorials n=2..32 (τ up to 5,529,600),
lcm(1..n) at each change up to n=64 (τ up to 4,128,768), primorials
(product of first k primes) k=2..21 (τ up to 2,097,152) — with τ, h_2,
h_3, Σd_{i+1}/d_i−τ−log n, and max gap ratio−1 (always 1, from 2/1).
Divisors are enumerated exactly as integers from the prime factorisation;
sums use math.fsum.

Headlines (corrected 2026-12-26, see FOLLOWUP.md): h_2(32!)≈3.363414,
trending down from a peak of ≈3.803694 at n=9 but not monotone
(rises at n=12, 16, 18, 24, 27, 32 after the peak, including
h_2(32!)>h_2(31!)); h_2(lcm(1..64))≈3.328729, trending down from a
peak at n=7 with one further rise at n=11; primorial h_2 peaks at
k=6 (≈5.015316) then decreases at every tabulated step to
≈4.383854 at k=21. h_3 similarly settles near 2.406 (factorials), 2.405
(lcm), 3.067 (primorials). The excess Σratios−τ−log n stays positive and
shrinks (≈0.191, 0.174, 0.552 at the largest rows). Finite data only; no
new boundedness proof is claimed.

## Verification (adversarial)

`verify.py`: brute-force trial-division divisors and exact `Fraction` h_2
for all small rows (factorial n≤12, lcm n≤20, primorial k≤8);
`Decimal(60)` recomputation of large rows 25!, lcm(1..49), primorial
k=17; τ and endpoint checks; negative control — dropping divisor 1
changes h_2. Clean-copy reproduction: `sh run.sh` (nice; a few minutes
under load). `check_trend.py`: complete rise lists for h_2/h_3 in
all three families, asserted against results.csv (see FOLLOWUP.md).

## Files

`main.py`, `verify.py`, `check_trend.py`, `run.sh`, `results.csv`,
`log.txt`, `README.md`, `SUBMISSION.md`, `FOLLOWUP.md`, `SHA256SUMS`.

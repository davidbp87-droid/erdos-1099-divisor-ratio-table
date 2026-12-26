# Follow-up correction — Erdős #1099 (2026-12-26)

**Claim class unchanged: finite partial result / exact finite data.
Not a complete solution, not prize-eligible, no human peer review.**
Prepared for David Balsa <davidbp87@gmail.com> with Muse Spark 1.3
(Meta) assistance; David Balsa did not personally check the
mathematics; consent to submit: yes.

## Correction: "decreasing" was wrong; the sequences trend down

The original README headline said h_2(32!) ≈ 3.363414 "and
decreasing in n" and h_2(lcm(1..64)) ≈ 3.328729 "and decreasing".
The first statement is false, and the second is at best ambiguous:
neither sequence is monotone decreasing over the tabulated range.
In particular h_2(32!) = 3.363413977813 > h_2(31!) = 3.363393538575
in `results.csv`. The correct description is **trending down**:
each sequence rises to a peak and then trends down with occasional
small rises. The table itself (`results.csv`, 78 rows) is unchanged;
only the trend wording was wrong.

Complete list of rises (tabulated row strictly greater than the
previous tabulated row), recomputed from `results.csv` by the
independent script `check_trend.py` (assertions, including the
negative control that factorial h_2 is not monotone):

| family | h_2 rises at n = | h_3 rises at n = |
|---|---|---|
| factorial (n=2..32) | 3, 4, 5, 6, 8, 9, 12, 16, 18, 24, 27, 32 | 3, 4, 5, 6, 8, 16, 32 |
| lcm(1..n) (tabulated n≤64) | 3, 4, 5, 7, 11 | 3, 4, 5 |
| primorial (k=2..21) | 3, 4, 5, 6 | 3, 4, 5 |

So after the factorial h_2 peak at n=9 (3.803693703513) there are
still rises at n=12, 16, 18, 24, 27 and 32, all small (largest
+0.024342697226 at n=12; +0.000020439238 at n=32), and the value at
n=32 is 0.440279725700 below the peak. lcm h_2 peaks at n=7
(3.720606575964), rises once more at n=11, then falls at every
tabulated step to 3.328728656284 at n=64 (0.391877919680 below the
peak). Primorial h_2 peaks at k=6 (5.015316467304) and falls at
every tabulated step thereafter to 4.383853980016 at k=21
(0.631462487288 below the peak); that one statement in the original
headline ("peaks at k=6 then decreases") was correct for the
tabulated range.

Corrected headline (to replace the README paragraph): "Headlines:
h_2(32!)≈3.363414, trending down from a peak of ≈3.803694 at n=9
but not monotone (rises at n=12, 16, 18, 24, 27, 32 after the peak,
including h_2(32!)>h_2(31!)); h_2(lcm(1..64))≈3.328729, trending
down from a peak at n=7 with one further rise at n=11; primorial
h_2 peaks at k=6 (≈5.015316) then decreases at every tabulated step
to ≈4.383854 at k=21."

## Verification

`python3 check_trend.py` (new, independent of `main.py`/`verify.py`):
reads only `results.csv`, asserts the complete rise lists above,
peak/last/drop figures, and the h_2(32!)>h_2(31!) counterexample.
The original verification (`verify.py`: exact `Fraction` small rows,
`Decimal(60)` large rows, negative control) is unchanged.

## Status of this correction

Applied 2026-12-26 with David Balsa's express approval naming this
repository (erdos-1099-divisor-ratio-table) including the git
hooks/execution risk: corrected headline in README.md, correction
note in SUBMISSION.md, `check_trend.py` added to run.sh, SHA256SUMS
regenerated, committed and pushed. No novelty is claimed for the
trend description; the finite table remains a partial result only.

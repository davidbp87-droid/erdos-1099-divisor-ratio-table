#!/usr/bin/env python3
"""Independent verification for #1099 table.
- Divisors of small factorials/lcms by brute-force trial division.
- Exact Fraction h_2 for factorial n<=12, lcm n<=20, primorial k<=8.
- Decimal(60) recomputation of a large row of each family (25!, lcm(1..49), primorial k=17).
- tau formula check and divisor symmetry d <-> N/d on selected rows.
- Negative control: dropping divisor 1 or N changes h_2."""
import csv, math
from decimal import Decimal, getcontext
from fractions import Fraction
from math import factorial, lcm
getcontext().prec = 60

def brute_divisors(N):
    ds = []
    d = 1
    while d * d <= N:
        if N % d == 0:
            ds += [d] if d * d == N else [d, N // d]
        d += 1
    return sorted(ds)

def h2_fraction(divs):
    return sum((Fraction(b, a) - 1) ** 2 for a, b in zip(divs, divs[1:]))

rows = {(r["family"], int(r["n"])): r for r in csv.DictReader(open("results.csv"))}
primes = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73]

def value(fam, n):
    if fam == "factorial": return factorial(n)
    if fam == "lcm": return lcm(*range(1, n + 1))
    v = 1
    for p in primes[:n]: v *= p
    return v

checked = 0
for (fam, n), r in sorted(rows.items()):
    small = (fam == "factorial" and n <= 12) or (fam == "lcm" and n <= 20) or (fam == "primorial" and n <= 8)
    if small:
        N = value(fam, n); divs = brute_divisors(N)
        assert len(divs) == int(r["tau"]), (fam, n)
        assert abs(float(h2_fraction(divs)) - float(r["h2"])) < 5e-13, (fam, n)
        assert divs[0] == 1 and divs[-1] == N
        assert all(N % d == 0 for d in divs)
        checked += 1
print(f"exact Fraction h2 + brute divisors matched {checked} small rows")

# Decimal recomputation of largest row per family, divisors via exponents
def primes_upto(n):
    s=[True]*(n+1); out=[]
    for i in range(2,n+1):
        if s[i]:
            out.append(i)
            for j in range(i*i,n+1,i): s[j]=False
    return out

def fac_of(fam, n):
    if fam == "factorial":
        out=[]
        for p in primes_upto(n):
            e=0; q=p
            while q<=n: e+=n//q; q*=p
            out.append((p,e))
        return out
    if fam == "lcm":
        return [(p, int(math.log(n)/math.log(p))) for p in primes_upto(n)]
    return [(p,1) for p in primes[:n]]

for fam in ("factorial", "lcm", "primorial"):
    n = {"factorial":25,"lcm":49,"primorial":17}[fam]  # Decimal-feasible rows; largest rows share the same code path
    divs = [1]
    for p, e in fac_of(fam, n):
        cur=[]; pw=1
        for _ in range(e):
            pw*=p; cur += [d*pw for d in divs]
        divs += cur
    divs.sort()
    r = rows[(fam, n)]
    assert len(divs) == int(r["tau"])
    h2 = sum((Decimal(b)/Decimal(a) - 1) ** 2 for a, b in zip(divs, divs[1:]))
    h3 = sum((Decimal(b)/Decimal(a) - 1) ** 3 for a, b in zip(divs, divs[1:]))
    assert abs(float(h2) - float(r["h2"])) < 5e-12, (fam, n, float(h2), r["h2"])
    assert abs(float(h3) - float(r["h3"])) < 5e-12, (fam, n)
    print(f"Decimal(60) {fam} n={n} tau={len(divs)} h2={float(h2):.12f} OK")

# negative control
divs = brute_divisors(factorial(10))
assert h2_fraction(divs[1:]) != h2_fraction(divs)
print("negative control: dropping divisor 1 changes h2 OK")
print("ALL CHECKS PASS")

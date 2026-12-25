#!/usr/bin/env python3
"""h_alpha for factorials, lcm(1..n), primorials (Erdos #1099 finite table).

Divisors are enumerated exactly as Python integers from the prime
factorisation; ratios use float(next)/float(curr) (values << 1e308).
verify.py recomputes selected rows with Decimal(60) integer ratios and
exact Fraction h_2 for small cases.
"""
import csv, math, sys
from math import factorial

def primes_upto(n):
    sieve=[True]*(n+1); out=[]
    for i in range(2,n+1):
        if sieve[i]:
            out.append(i)
            for j in range(i*i,n+1,i): sieve[j]=False
    return out

def divisors_from_exponents(fac):
    divs=[1]
    for p,e in fac:
        cur=[]; pw=1
        for _ in range(e):
            pw*=p
            cur += [d*pw for d in divs]
        divs += cur
    divs.sort()
    return divs

def stats(divs, n_value_log):
    ds=[float(b)/float(a)-1.0 for a,b in zip(divs, divs[1:])]
    h2=math.fsum(d*d for d in ds); h3=math.fsum(d*d*d for d in ds)
    ratio_sum=math.fsum(1.0+d for d in ds); max_gap=max(ds)
    tau=len(divs)
    return tau,h2,h3,ratio_sum-tau-n_value_log,max_gap

rows=[]
# factorials n=2..32
for n in range(2,33):
    fac=[]
    for p in primes_upto(n):
        e=0; q=p
        while q<=n: e+=n//q; q*=p
        fac.append((p,e))
    divs=divisors_from_exponents(fac)
    tau,h2,h3,excess,mg=stats(divs, math.lgamma(n+1))
    rows.append(("factorial",n,tau,h2,h3,excess,mg)); print(rows[-1],flush=True)
# lcm(1..n), n=2..64 (only when it changes: prime powers, plus endpoints)
prev=None
for n in range(2,65):
    fac=[(p,int(math.log(n)/math.log(p))) for p in primes_upto(n)]
    key=tuple(fac)
    if key==prev and n not in (64,): continue
    prev=key
    divs=divisors_from_exponents(fac)
    logn=sum(e*math.log(p) for p,e in fac)
    tau,h2,h3,excess,mg=stats(divs, logn)
    rows.append(("lcm",n,tau,h2,h3,excess,mg)); print(rows[-1],flush=True)
# primorials: product of first k primes, k=2..21
pr=primes_upto(100)
for k in range(2,22):
    fac=[(p,1) for p in pr[:k]]
    divs=divisors_from_exponents(fac)
    logn=sum(math.log(p) for p in pr[:k])
    tau,h2,h3,excess,mg=stats(divs, logn)
    rows.append(("primorial",k,tau,h2,h3,excess,mg)); print(rows[-1],flush=True)

with open("results.csv","w",newline="") as f:
    w=csv.writer(f)
    w.writerow(["family","n","tau","h2","h3","sum_ratios_minus_tau_minus_log_n","max_gap_ratio_minus_1"])
    for fam,n,tau,h2,h3,excess,mg in rows:
        w.writerow([fam,n,tau,f"{h2:.12f}",f"{h3:.12f}",f"{excess:.12f}",f"{mg:.12f}"])
print("wrote results.csv",len(rows),"rows")

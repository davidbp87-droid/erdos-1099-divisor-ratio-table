#!/usr/bin/env python3
"""Independent trend check for results.csv (correction, 2026-12-26).

The original README headline said h_2(n!) is "decreasing in n".
That is false: e.g. h_2(32!) > h_2(31!) in results.csv.  This
script recomputes, directly from results.csv, the complete list of
indices at which h_2 (and h_3) rises from one tabulated row to the
next, for each family, and asserts the lists quoted in FOLLOWUP.md.
It also quantifies "trending down": peak row, last row, and the
drop from peak to last row.  Negative control: it asserts the
factorial h_2 sequence is NOT monotone decreasing.
"""
import csv

EXPECTED_RISES = {
    ("factorial", "h2"): [3, 4, 5, 6, 8, 9, 12, 16, 18, 24, 27, 32],
    ("factorial", "h3"): [3, 4, 5, 6, 8, 16, 32],
    ("lcm", "h2"): [3, 4, 5, 7, 11],
    ("lcm", "h3"): [3, 4, 5],
    ("primorial", "h2"): [3, 4, 5, 6],
    ("primorial", "h3"): [3, 4, 5],
}


def main():
    rows = list(csv.DictReader(open("results.csv")))
    assert len(rows) == 78, len(rows)
    for fam in ("factorial", "lcm", "primorial"):
        r = [x for x in rows if x["family"] == fam]
        ns = [int(x["n"]) for x in r]
        assert ns == sorted(ns) and len(set(ns)) == len(ns)
        for col in ("h2", "h3"):
            rises = [int(r[i]["n"]) for i in range(1, len(r))
                     if float(r[i][col]) > float(r[i - 1][col])]
            print(f"{fam} {col}: rises at n = {rises}")
            assert rises == EXPECTED_RISES[(fam, col)], (fam, col, rises)
        peak = max(r, key=lambda x: float(x["h2"]))
        last = r[-1]
        print(f"{fam} h2: peak {float(peak['h2']):.12f} at n={peak['n']}, "
              f"last {float(last['h2']):.12f} at n={last['n']}, "
              f"peak-to-last drop "
              f"{float(peak['h2']) - float(last['h2']):.12f}")
    # The specific counterexample to the original headline.
    fac = {int(x["n"]): x for x in rows if x["family"] == "factorial"}
    assert float(fac[32]["h2"]) > float(fac[31]["h2"])
    print(f"h2(31!)={fac[31]['h2']} < h2(32!)={fac[32]['h2']}: "
          "not monotone decreasing (negative control OK)")
    # After their peaks: lcm h2 rises once more (n=11) then falls at
    # every tabulated step; primorial h2 falls at every step after k=6.
    print("all trend assertions passed")


if __name__ == "__main__":
    main()

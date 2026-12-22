"""Look for a full cutoff system needing more than a single-row or edge test."""

from math import isqrt

from rows import build, feasible, power


def first_cutoff(m, M):
    """Raise V just past direct contradictions, then test joint feasibility."""
    end = {m, M}
    V = isqrt(M)
    while True:
        rows = build(m, M, V)
        absent = {}
        threshold = V
        for p, row in rows.items():
            q = power(p, V) * p
            fixed = row.weights.keys() & end
            if not row.allows(fixed):
                threshold = max(threshold, q)
                continue
            for n in row.weights:
                if not row.allows(fixed | {n}):
                    absent[n] = q
        for n, q in absent.items():
            if n + 1 in absent:
                threshold = max(threshold, min(q, absent[n + 1]))
        # A rejecting row is unchanged until V reaches q. A rejecting
        # edge persists until at least one of its two rows changes.
        if V == threshold:
            return V, feasible(rows, end)
        V = threshold


if __name__ == "__main__":
    count = 0
    for top in range(3, 3000):
        for start in sorted({2, top // 3 + 1, 10 * top // 27 + 1}):
            cutoff, ok = first_cutoff(start, top)
            if not ok:
                raise RuntimeError(f"Joint conflict at {(start, top, cutoff)}")
            count += 1
    print(count, "endpoint pairs passed at their first cutoff without direct conflicts")

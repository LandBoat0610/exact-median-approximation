"""Reproduce selected results in the paper. Use Python 3.9+ without -O."""
from fractions import Fraction as F
from math import isclose, sqrt


def solve(rows):
    """M x = 1 for square M given by row masks. Reject singular/nonpositive."""
    n = len(rows)
    a = [[F((mask >> j) & 1) for j in range(n)] + [F(1)] for mask in rows]
    for j in range(n):
        i = next((i for i in range(j, n) if a[i][j]), None)
        if i is None:
            return None
        a[j], a[i] = a[i], a[j]
        a[j] = [v / a[j][j] for v in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                a[i] = [x - a[i][j]*y for x, y in zip(a[i], a[j])]
    x = [r[-1] for r in a]
    return x if min(x) > 0 else None


def antichains(pool, k):
    if not k:
        yield ()
        return
    for i in range(len(pool)-k+1):
        x = pool[i]
        # Larger masks cannot be proper subsets of x. Exclude supersets.
        rest = [y for y in pool[i+1:] if x & y != x]
        for tail in antichains(rest, k-1):
            yield (x,) + tail


def spectrum(d):
    seen = set()
    for n in range(2, d+1):
        for rows in antichains(list(range(1, 2**n-1)), n):
            x = solve(rows)
            if not x:
                continue
            cols = [sum(((m >> j) & 1) << i for i, m in enumerate(rows))
                    for j in range(n)]
            y = solve(cols)
            if y:
                assert sum(x) == sum(y)
                seen.add(1/sum(x))
        yield n, sorted(t for t in seen if t <= F(1, 2))


def euclidean(t):
    return sqrt(1 + (1-2*t+sqrt(t))**2/(1-t))


def check_values():
    targets = ['1/2', '1/3 1/2', '1/4 1/3 2/5 1/2',
               '1/5 1/4 2/7 1/3 3/8 2/5 3/7 4/9 1/2']
    for d, values in spectrum(5):
        assert values == list(map(F, targets[d-2].split()))
        assert max(values, key=euclidean) == F(1, d)
        print('spectrum', d, ' '.join(map(str, values)))
    t = F(1, 2)
    for d, target in ((2, F(1, 2)), (10, F(3, 22)), (18, F(41, 306))):
        assert t == target
        # Independently compose the two complements and two adjoining maps.
        u = 1-t
        u = 1-u/(1+2*u)
        assert (2-t)/(15-8*t) == u/(1+6*u)
        t = (2-t)/(15-8*t)
    for d, t in ((2,F(1,2)), (3,F(1,3)), (4,F(1,4)), (7,F(1,7)),
                 (10,F(3,22)), (18,F(41,306))):
        print('table', d, t, '%.6f' % euclidean(t))
    assert isclose(euclidean(F(3,22)), 1.546696764932143)
    assert isclose(euclidean(F(1,3)), sqrt((5+sqrt(3))/3))
    assert isclose(euclidean(F(1,4)), sqrt(7/3))


def check_witness():
    a = 1+sqrt(2)
    agents = [(a,0,0), (0,a,0), (0,0,a), (0,0,-a)]
    f = (1/sqrt(2), 1/sqrt(2), 0)
    augmented = agents + [f, f]
    med = tuple(sorted(row[j] for row in augmented)[2] for j in range(3))
    assert med == (0, 0, 0)
    def dist(x, y):
        return sqrt(sum((u-v)**2 for u, v in zip(x, y)))
    def cost(y):
        return sum(dist(x, y) for x in agents)
    grad = [sum((f[j]-x[j])/dist(f,x) for x in agents) for j in range(3)]
    assert max(map(abs, grad)) < 1e-12
    ratio = cost(med)/cost(f)
    assert isclose(ratio, sqrt(4-2*sqrt(2)), rel_tol=1e-12)
    print('four-agent consistency', ratio)


def closed(d, mu):
    base = mu/(1-mu)
    if d*mu < 1:
        return max(base, (d-1)*mu, 2*d*mu-1)
    return max(base, F(d-1,d)/(1-mu))


def extreme_layers(d, mu):
    best = F(-1)
    for k in range(1, d+1):
        mean = k*mu
        for i in range(k):
            for j in range(i+1, k+1):
                if i <= mean <= j:
                    pi = (j-mean)/(j-i)
                    empty = pi if i == 0 else F(0)
                    full = 1-pi if j == k else F(0)
                    best = max(best, (1-(1+int(k == d))*empty)/(1-full))
    return best


def main():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled: run python3 checks.py')
    check_values()
    check_witness()
    count = 0
    for d in range(2, 11):
        for j in range(1, 100):
            p = F(j,100)
            assert closed(d,p) == extreme_layers(d,p), (d, p)
            count += 1
    print('exact maximum-norm comparisons:', count)
    assert count == 891
    print('Checks passed. Numerical checks are not proofs.')


if __name__ == '__main__':
    main()

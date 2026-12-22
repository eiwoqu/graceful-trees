"""Finite checks for Sections 1 and 5, using Python 3.9+ and no dependencies."""
from itertools import permutations, product


def walecki(n):
    return [i // 2 if i % 2 == 0 else n - 1 - i // 2 for i in range(n)]


def prefix(b, seq):
    return [a + (len(seq) if a >= b else 0) for a in even(b, seq[0])] + [
        b + a for a in seq
    ]


def even(s, c):
    if c == 0:
        return walecki(2 * s)
    if 2 * c > s - 1:
        return [(s if x < s else 3 * s) - 1 - x for x in even(s, s - 1 - c)]
    if s == 2 * c + 1:
        w = walecki(s)
        return [x + s * (i % 2) for i, x in enumerate(w[::-1] + w)]
    return prefix(c + 1, even(s - c - 1, c))


def odd(s, c):
    if c > s - c:
        return odd(s, s - c)[::-1]
    return prefix(s - c, walecki(2 * c + 1)[::-1])


def paths():
    count = 0
    for s in range(1, 65):
        for extra in (0, 1):
            for c in range(s + extra):
                if extra and 2 * c == s:
                    continue
                a = odd(s, c) if extra else even(s, c)
                n = 2 * s + extra
                assert sorted(a) == list(range(n))
                assert a[0] == c and a[-1] == (s - c if extra else s + c)
                assert all((x < s + extra) == (i % 2 == 0) for i, x in enumerate(a))
                assert sorted(abs(x-y) for x, y in zip(a, a[1:])) == list(range(1, n))
                for skew in (-17, 0, 13):
                    start = (30 + skew, 30)
                    x = 2 * (start[0] + c) + 1
                    y = 2 * (start[1-extra] + s - 1 + extra - c) + 1
                    assert x+y == 2*sum(start)+n+(skew+extra)**2-skew**2
                count += 1
    return count


def attach(colors, m=19):
    """Check blocks by their contiguous internal sum intervals, plus actual bridges.

    A is an even path with a one-vertex handle. Each child is a star
    with J ordinary leaves and one handle, lengthened to an even handle.
    Column indices in this function include A.
    """
    k = len(colors)
    j = k % m
    J = [(7*i + k) % m for i in range(k)]
    depth = [1 + (i*5 + 3*k) % (m-1) for i in range(k)]
    depth = [0 if col == 1 and d == j else d for col, d in zip(colors, depth)]
    delta = [0]
    for i, s in enumerate(colors):
        delta.append(delta[-1] + (1-2*s)*(J[i]-1))
    T = 2**18*k**5*m
    R = (3*k+2)*T//2
    S = 2*R + 3*T//2 - depth[0]
    D = [i*T - (S + i*T + colors[i]*delta[i] - depth[i]) % 2 for i in range(k)] + [R]
    H = [(S+D[i]+colors[i]*delta[i]-depth[i])//2 for i in range(k)] + [S]
    c = [j] + [0]*k
    used = [m, m]
    spans = [(0, 2*m-2)]

    def block(first, last, a, b):
        assert a >= 0 and b >= 0
        assert first != last or a != b
        result = ((first, used[first]+a), (last, used[last]+b))
        before = sum(used)
        for side in range(2):
            used[side] += a+b+1-int(first == last and first != side)
        spans.append((before, sum(used)-2))
        return result

    def bridge(v, w):
        assert v[0] != w[0]
        spans.append((v[1]+w[1],)*2)

    P = [block(0, 1, c[i], H[i]-(H[i-1] if i else 0)-1-c[i]) for i in range(k+1)]
    bridge((1, m-1-j), P[0][0])
    W = []
    for i, s in enumerate(colors):
        r = D[i+1]-D[i]
        assert r > 6*m
        bridge((s, m-1-depth[i]), (1-s, used[1-s]))
        start = (s, used[s])
        before = sum(used)
        used[0] += r+delta[i+1]-delta[i]
        used[1] += r
        W.append((start, (1-s, used[1-s]-1-J[i])))
        spans.append((before+1, sum(used)-2))
    base = used.copy()
    sums = [0]
    for i in range(k):
        v = S+2*D[i]+delta[i]-H[i]-R
        Q = block(0, 1, v+c[i]-delta[-1]+base[0]-used[0], v-c[i+1]+base[1]-used[1])
        bridge(P[i][1], Q[0])
        bridge(Q[1], P[i+1][0])
        sums.append(sum(used)-sum(base))
    for i, s in enumerate(colors):
        t = colors[i-1] if i else 0
        eps = J[i-1] if i else c[-1]
        a = sums[2*i]+R-D[i]+eps+t*(delta[-1]-delta[i])+base[t]-used[t]
        b = sums[2*i+1]+R-D[i]-1+(1-s)*(delta[-1]-delta[i])+base[1-s]-used[1-s]
        E = block(t, 1-s, a, b)
        bridge(W[i-1][1] if i else P[k][1], E[0])
        bridge(E[1], W[i][0])
        sums.append(sum(used)-sum(base))
    cursor = 0
    for lo, hi in sorted(spans):
        assert lo == cursor <= hi
        cursor = hi + 1
    assert cursor == sum(used)-1 and max(used) <= 2**30*k**8*m


def obstruction():
    # Three arms of length two. One class consists of the center and all tips.
    tested = 0
    for a in permutations(range(4)):
        for b in permutations(range(3)):
            assert len({a[j]+b[i] for i in range(3) for j in (0, i+1)}) < 6
            tested += 1
    return tested


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("Alternating paths checked:", paths())
    tests = 0
    for size in range(1, 10):
        for word in product(range(2), repeat=size):
            attach(word)
            tests += 1
    for size in (31, 64, 129, 513):
        attach(tuple(i % 2 for i in range(size)))
        tests += 1
    print("Simultaneous attachments checked:", tests)
    print("Excluded alpha orders on the three-arm example:", obstruction())


"""Exact bivariate certificate by interpolation of trace determinants."""
from collections import Counter
from itertools import product
from fractions import Fraction

# Rows give [x^i]D(x,y) with ascending powers of y.
D = [[1],[-1,-4,-4],[0,0,-2,0,4],[0]*3+[-8,0,28,2],
     [0]*5+[16,-2,-32,-5],[0]*6+[-16,-32,-80,0,2],
     [0]*9+[-56,50,8],[0]*10+[80,96,8],[0]*12+[64],[],[],[]]


def valid(a,b,c):
    # In each block the two left labels precede the two right labels.
    mask = a | (b << 4) | (c << 8)
    neighborhoods = []
    for i in range(2,10):
        base, pos = divmod(i,4)
        other = (12 if pos<2 else 3) << (4*base)
        mate = i-2 if pos<2 else i+2
        neighborhoods.append((1 << i) | other | (1 << mate))
    seen = {mask & N for N in neighborhoods}
    return all(1 << i in seen for i in range(4,8) if mask >> i & 1)


def quotient():
    # An edge records its target and its monomial's degree separately.
    T = [Counter((16*b+c,bin(c).count('1')) for c in range(16) if valid(a,b,c))
         for a,b in product(range(16),repeat=2)]
    assert sum(map(len,T)) == 1613
    for expected in (33,16,11):
        labels = {}
        ids = [labels.setdefault(tuple(sorted(row.items())),len(labels)) for row in T]
        assert len(labels)==expected
        T = []
        for key in labels:
            r = Counter()
            for (i,d),x in key:
                r[ids[i],d] += x
            T.append(r)
    return T


def determinant(T,y):
    size = len(T)
    rows = [[(j,x*y**d) for (j,d),x in row.items()] for row in T]
    A = [[int(i==j) for i in range(size)] for j in range(size)]
    q, tr = [1],[0]
    for k in range(1,size+1):
        A = [[sum(x*A[i][j] for i,x in row) for j in range(size)] for row in rows]
        tr.append(sum(A[i][i] for i in range(size)))
        r = -sum(tr[j]*q[k-j] for j in range(1,k+1))
        assert r % k == 0
        q.append(r//k)
    return q,tr


def brute(n):
    # Construct the two 2n-cycles and their crossed matching directly.
    size = 2*n
    hood = []
    for i in range(2*size):
        b,j = divmod(i,size)
        neighbors = {i,b*size+(j-1)%size,b*size+(j+1)%size,
                     (1-b)*size+(j^1)}
        hood.append(sum(1 << t for t in neighbors))
    ans = [0]*(2*size+1)
    for mask in range(1 << (2*size)):
        essential = 0
        for N in hood:
            c = N & mask
            if c and not c & (c-1):
                essential |= c
        if essential == mask:
            ans[bin(mask).count('1')] += 1
    return ans


def value(p,y):
    return sum(c*y**i for i,c in enumerate(p))


def squarefree(p):
    a,b = list(map(Fraction,p)),[Fraction(i*t) for i,t in enumerate(p) if i]
    while b:
        while len(a) >= len(b):
            q = a[-1]/b[-1]
            for i,t in enumerate(reversed(b)):
                a[-1-i] -= q*t
            while a and a[-1]==0:
                a.pop()
        a,b = b,a
    return len(a) == 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    T = quotient()
    counts = {n:brute(n) for n in range(2,5)}
    for y in range(45):
        q,tr = determinant(T,y)
        assert [value(p,y) for p in D] == q
        for n,v in counts.items():
            assert tr[n] == value(v,y)
        if y == 1:
            assert q[:9] == [1,-9,2,22,-23,-126,2,184,64]
            assert squarefree(q[:9])
            assert tr[1:9] == [9,77,609,5221,44914,383279,3267224,27844845]
    print("A290708 verified: 11-state quotient, bivariate determinant, order 8")

"""Small integer inequalities for TREE.md. No graph search or external input."""

def attainable(N, e, F):
    # A connected subtree on e+1 rings with F >= 1 remaining far turns.
    assert F >= 1 and N >= 2*e+F
    return (1 << (3*N+F-1).bit_length()) <= 6*N-6*e-F


def exceptions():
    for m in range(3, 34):
        for f in range(3, m+1):
            Q = 1 << ((3*m+f-1).bit_length()-1)
            twice_h = 2*Q-6*m+f
            if twice_h <= 0:
                continue
            H = twice_h+3*m-2*f
            assert twice_h <= 13 or 9*twice_h + 9*23 <= 46*m
            t = f-1-(twice_h-1)//13
            twice_w = max(13, 2*H-9)
            if not any(k*twice_w >= 3*f+9*k-2 and 3*m >= 2*f+9*k-1
                       for k in range(1, t//2+1)):
                yield m, f


def unresolved(m, f):
    assert m <= 12
    q = (f+1)//3
    required = f-2*q
    # Of the f-1 chosen children, at least 'required' have two far turns.
    for a in range(f):
        for b in range(f-a):
            if a+b >= required and not any(
                attainable(m+5*(i+j), i+j, f+j)
                for i in range(a+1) for j in range(b+1)
            ):
                yield m, f, a, b


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    leftover = list(exceptions())
    print('After the large-child inequality:', leftover)
    last = [item for m, f in leftover for item in unresolved(m, f)]
    print('After selecting two-far children:', last)
    assert last == [(m, 5, a, 1-a) for m in (5, 6) for a in (0, 1)]
    for m in (5, 6):
        assert attainable(m+3, 1, 4)
    print('Remaining cases have at least two near children of order >= 4.')

#!/usr/bin/env python3
"""Finite cross-check of the power-of-two pentagon-lifting arithmetic.
The written argument in PENTAGON_REDUCTION.md covers all exponents.
"""
def lift(r, a, b):
    assert r >= 4 and r & (r-1) == 0 and a + b == r
    if b == 0: return 2*r, 0, 0
    delta = 2*a+b
    for x in range(a+1):
        y = delta-3*x
        if 0 <= y <= b:
            assert 2*r+b+3*x+y == 4*r
            return 4*r, x, y
    raise AssertionError((r,a,b))

if __name__ == "__main__":
    count=0
    for k in range(2,11):
        r=2**k
        for b in range(r+1):
            goal,x,y=lift(r,r-b,b)
            assert goal in (2*r,4*r)
            count += 1
    assert count == 2053
    print(f"PASS: {count} dyadic lifting cases through base length 1024")

import os
from math import gcd, isqrt


def prime(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in range(2, 38):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def factor(n, f):
    if n == 1:
        return
    r = isqrt(n)
    if r * r == n:
        factor(r, f)
        factor(r, f)
    elif prime(n):
        f[n] = f.get(n, 0) + 1
    else:
        d = rho(n)
        factor(d, f)
        factor(n // d, f)


def sigma(n):
    f = {}
    for p in range(2, 1000):
        if p * p > n:
            break
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
    if n > 1:
        factor(n, f)
    r = 1
    for p, e in f.items():
        r *= (p ** (e + 1) - 1) // (p - 1)
    return r


inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp)[0]
data = list(map(int, open(os.path.join(inp, name)).read().split()))
cache = {}
lines = []
for x in data[1:]:
    if x not in cache:
        cache[x] = sigma(x)
    lines.append(str(cache[x]))
open(os.path.join(out, name[:-3] + ".out"), "w").write("\n".join(lines) + "\n")

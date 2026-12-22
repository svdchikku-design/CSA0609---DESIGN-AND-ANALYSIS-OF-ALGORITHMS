"""Shared code: the algorithms for g^n, each returns (value, number_of_multiplications)."""
import os, sys, json, math, time, random
from decimal import Decimal, getcontext
import numpy as np
getcontext().prec = 120
G = 1.005                      # example growth factor from the assignment

def brute(g, n):
    """A. Brute force: multiply g by itself n-1 times (decrease by one, iterative)."""
    r, m = g, 0
    for _ in range(n - 1): r *= g; m += 1
    return r, m

def rec_minus_one(g, n):
    """B. Decrease-by-one recursion: g^n = g^(n-1) * g. Recursion depth is n."""
    if n == 1: return g, 0
    v, m = rec_minus_one(g, n - 1); return v * g, m + 1

def rec_two_calls(g, n):
    """C. Divide and conquer that calls itself twice: g^n = g^floor(n/2) * g^ceil(n/2)."""
    if n == 1: return g, 0
    a, ma = rec_two_calls(g, n // 2); b, mb = rec_two_calls(g, n - n // 2)
    return a * b, ma + mb + 1

def rec_one_call(g, n):
    """D. Divide and conquer, one call: g^n = (g^(n//2))^2, times g when n is odd."""
    if n == 1: return g, 0
    h, m = rec_one_call(g, n // 2); r = h * h; m += 1
    if n & 1: r *= g; m += 1
    return r, m

def binary_iter(g, n):
    """E. Binary (square-and-multiply) exponentiation, scanning bits left to right."""
    r, m = g, 0
    for bit in bin(n)[3:]:
        r *= r; m += 1
        if bit == '1': r *= g; m += 1
    return r, m

def build_table(g, nmax=600, exact=True):
    """F. Precompute g^1..g^nmax once. exact=True builds with 120-digit arithmetic then rounds to float."""
    if exact:
        d = Decimal(g); t = [0.0]; p = Decimal(1)
        for _ in range(nmax): p *= d; t.append(float(p))
        return t
    t = [1.0]
    for _ in range(nmax): t.append(t[-1] * g)
    return t

def exact_pow(g, n): return Decimal(g) ** n            # exact value for the stored float g
def rel_err(val, g, n):
    ex = exact_pow(g, n)
    if math.isinf(val): return float('inf')
    return float(abs(Decimal(val) - ex) / ex)

def prelude(here):
    sys.path.insert(0, os.path.join(here, '..', 'common')); os.chdir(here); os.makedirs('outputs', exist_ok=True)
def save_json(R): json.dump(R, open('outputs/results.json', 'w'), indent=1, default=str); print(json.dumps(R, indent=1, default=str)[:2500])

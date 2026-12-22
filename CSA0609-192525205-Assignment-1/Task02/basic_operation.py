"""Task 2: Counting the basic operation and checking its share of the running time."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'common'))
from common import *
prelude(here)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Basic operation = one multiplication of two numbers. Check how counted multiplications relate to time.
rows={}
for name,f in [('A brute force loop',brute),('B recursion, n-1',rec_minus_one),('C halving, two calls',rec_two_calls),('D halving, one call',rec_one_call),('E binary iterative',binary_iter)]:
    for n in (100,900):
        best=1e9
        for _ in range(7):
            t=time.perf_counter(); _,m=f(G,n); best=min(best,time.perf_counter()-t)
        rows[f'{name} n={n}']={'multiplications':m,'seconds':best,'ns_per_multiplication':round(best/m*1e9,1)}
# is the cost of a multiplication constant? float x float versus big-number multiplication
big={}
for digits in (20,200,2000,20000):
    a=Decimal(1)/Decimal(7); getcontext().prec=digits; a=Decimal(1)/Decimal(7); b=a+Decimal(1)
    t=time.perf_counter()
    for _ in range(200): a*b
    big[digits]=round((time.perf_counter()-t)/200*1e9)
getcontext().prec=120
save_json({'timing':rows,'ns_per_multiplication_by_digits':big})

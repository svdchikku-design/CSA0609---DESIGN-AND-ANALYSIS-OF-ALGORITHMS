"""Task 1: Proposed algorithms and a correctness check."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'common'))
from common import *
prelude(here)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

algos={'A brute force loop':brute,'B recursion, n-1':rec_minus_one,'C halving, two calls':rec_two_calls,'D halving, one call':rec_one_call,'E binary iterative':binary_iter}
# correctness: every algorithm must equal exact g^n up to rounding, for every n in 1..400
worst={}
for name,f in algos.items():
    w=0.0
    for n in range(1,401):
        v,_=f(G,n); w=max(w,rel_err(v,G,n))
    worst[name]=w
# exact integer check with g = 3 (no rounding at all) for n up to 200
exact_ok={name:all(f(3,n)[0]==3**n for n in range(1,201)) for name,f in algos.items()}
# loop invariant of E: after processing the leading k bits of n, r = g^(value of those bits)
inv=True
for n in range(1,300):
    r,pref=3,1
    for bit in bin(n)[3:]:
        r*=r; pref*=2
        if bit=='1': r*=3; pref+=1
        inv&=(r==3**pref)
    inv&=(pref==n)
# the table (F)
T=build_table(G); T0=build_table(G,exact=False)
R={'worst_relative_error_n_le_400':worst,'exact_integer_check_g_equals_3':exact_ok,'binary_loop_invariant_holds':inv,
   'table_exact_max_rel_err':max(rel_err(T[n],G,n) for n in range(1,601)),'table_repeated_mult_max_rel_err':max(rel_err(T0[n],G,n) for n in range(1,601))}
save_json(R)

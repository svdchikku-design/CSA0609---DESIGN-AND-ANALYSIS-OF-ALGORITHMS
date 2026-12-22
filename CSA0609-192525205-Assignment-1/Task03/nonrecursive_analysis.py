"""Task 3: Mathematical analysis of the iterative algorithms."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'common'))
from common import *
prelude(here)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Closed forms to be checked against the counters, for every n from 1 to 100000
ok_brute=all(brute(G,n)[1]==n-1 for n in range(1,3000))   # brute force is O(n): 3000 values is enough
def formula_binary(n): return (n.bit_length()-1)+(bin(n).count('1')-1)
ok_bin=all(binary_iter(G,n)[1]==formula_binary(n) for n in range(1,100001))
worst=lambda n: 2*(n.bit_length()-1)
best=lambda n: (n.bit_length()-1)
ok_bounds=all(best(n)<=binary_iter(G,n)[1]<=worst(n) for n in range(1,100001))
ok_worst_attained=all(binary_iter(G,2**k-1)[1]==2*(k-1) for k in range(1,21))
ok_best_attained=all(binary_iter(G,2**k)[1]==k for k in range(0,21))
N=[10,1000,100000,1000000]
table={n:{'brute':n-1,'binary_exact':formula_binary(n),'binary_worst_case':worst(n),'binary_best_case':best(n)} for n in N}
# average over all n of k bits
avg={k:float(np.mean([formula_binary(n) for n in range(2**(k-1),2**k)])) for k in (4,8,12,16)}
ns=[int(x) for x in np.unique(np.logspace(0,6,60).astype(int))]; fig,ax=plt.subplots(figsize=(6,3.6))
ax.loglog(ns,[n-1+1e-9 for n in ns],label='brute force: n-1'); ax.loglog(ns,[formula_binary(n)+1e-9 for n in ns],'.',label='binary exponentiation (exact)')
ax.loglog(ns,[worst(n)+1e-9 for n in ns],'--',label='worst case 2 floor(log2 n)'); ax.set_xlabel('n'); ax.set_ylabel('multiplications'); ax.legend(); ax.grid(alpha=.3)
plt.tight_layout(); plt.savefig('outputs/multiplications_vs_n.png',dpi=150)
save_json({'checks':{'brute=n-1':ok_brute,'binary=floor(log2 n)+popcount-1 (n<=100000)':ok_bin,'best<=count<=worst':ok_bounds,'worst attained at 2^k-1':ok_worst_attained,'best attained at 2^k':ok_best_attained},
 'counts':table,'average_multiplications_for_k_bit_numbers':avg})

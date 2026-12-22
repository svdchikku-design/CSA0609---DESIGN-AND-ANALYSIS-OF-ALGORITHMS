"""Task 5: Running the algorithms for n = 10, 1,000, 100,000 and 1,000,000."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'common'))
from common import *
prelude(here)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

sys.setrecursionlimit(1500)
algos=[('A brute force loop',brute),('B recursion, n-1',rec_minus_one),('C halving, two calls',rec_two_calls),('D halving, one call',rec_one_call),('E binary iterative',binary_iter)]
N=[10,1000,100000,1000000]; R={'runs':{},'value_g_pow_n':{}}
for name,f in algos:
    for n in N:
        try:
            best=1e9
            for _ in range(3 if n<=100000 else 1):
                t=time.perf_counter(); v,m=f(G,n); best=min(best,time.perf_counter()-t)
            R['runs'][f'{name} | n={n}']={'multiplications':m,'seconds':round(best,6),'result':'inf (float overflow)' if math.isinf(v) else f'{v:.6e}'}
        except RecursionError:
            R['runs'][f'{name} | n={n}']={'multiplications':None,'seconds':None,'result':'RecursionError (depth n)'}
for n in N:
    ex=exact_pow(G,n); R['value_g_pow_n'][n]={'exact':f'{ex:.6e}','float_binary':'inf' if math.isinf(binary_iter(G,n)[0]) else f'{binary_iter(G,n)[0]:.6e}','log10_exact':round(float(ex.log10()),3)}
# accuracy: relative error against 120-digit arithmetic, for n up to 100000
err={}
for n in (10,100,1000,10000,100000):
    err[n]={'brute':rel_err(brute(G,n)[0],G,n),'binary':rel_err(binary_iter(G,n)[0],G,n),'python_pow':rel_err(G**n,G,n)}
R['relative_error']=err
# fixed amount: how far apart are the answers for a deposit of 100000.00 (when finite)
R['deposit_100000_n_1000']={'brute':100000*brute(G,1000)[0],'binary':100000*binary_iter(G,1000)[0]}
fig,ax=plt.subplots(1,2,figsize=(9,3.4))
for name,f in algos:
    xs=[n for n in (10,100,1000,10000,100000) if not (f is rec_minus_one and n>=1000)]
    ys=[]
    for n in xs:
        t=time.perf_counter(); f(G,n); ys.append(time.perf_counter()-t)
    ax[0].loglog(xs,ys,'o-',label=name)
ax[0].set_xlabel('n'); ax[0].set_ylabel('seconds'); ax[0].legend(fontsize=6); ax[0].grid(alpha=.3); ax[0].set_title('Running time (B stops at n < 1000: recursion limit)',fontsize=8)
ns=list(err); ax[1].loglog(ns,[err[n]['brute'] for n in ns],'o-',label='brute force'); ax[1].loglog(ns,[err[n]['binary'] for n in ns],'s-',label='binary exponentiation')
ax[1].set_xlabel('n'); ax[1].set_ylabel('relative error'); ax[1].legend(); ax[1].grid(alpha=.3); ax[1].set_title('Accuracy against exact value',fontsize=8)
plt.tight_layout(); plt.savefig('outputs/time_and_error.png',dpi=150)
save_json(R)

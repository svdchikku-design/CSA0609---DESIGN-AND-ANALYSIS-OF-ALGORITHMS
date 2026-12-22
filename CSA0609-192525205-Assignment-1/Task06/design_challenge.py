"""Task 6: 200,000 requests per hour, n between 1 and 600, one g per month."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'common'))
from common import *
prelude(here)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

rng=np.random.default_rng(6); reqs=rng.integers(1,601,200000)        # assumption: durations uniform on 1..600
RES={}
# cost by multiplications (exact counts per n)
mb=np.array([0]+[brute(G,n)[1] for n in range(1,601)]); me=np.array([0]+[binary_iter(G,n)[1] for n in range(1,601)])
RES['multiplications_per_request']={'brute_average':float(mb[reqs].mean()),'binary_average':float(me[reqs].mean()),'binary_worst_n_le_600':int(me.max()),'table':0}
RES['multiplications_per_hour']={'brute':int(mb[reqs].sum()),'binary':int(me[reqs].sum()),'table_build_once':599,'table_requests':0}
T=build_table(G)
# measured time in this program for one hour of requests
def run_brute():
    s=0.0
    for n in reqs: s+=brute(G,int(n))[0]
    return s
def run_bin():
    s=0.0
    for n in reqs: s+=binary_iter(G,int(n))[0]
    return s
def run_table():
    t=build_table(G); s=0.0
    for n in reqs: s+=t[n]
    return s
times={}
for nm,f in [('brute force',run_brute),('binary exponentiation',run_bin),('table (build + lookups)',run_table)]:
    t=time.perf_counter(); f(); times[nm]=time.perf_counter()-t
RES['measured_seconds_for_one_hour_of_requests']=times
RES['requests_per_second_needed']=200000/3600
RES['break_even_requests']=599/RES['multiplications_per_request']['binary_average']
RES['requests_per_month_30_days']=200000*24*30
tb=time.perf_counter(); build_table(G); RES['table_build_seconds']=time.perf_counter()-tb
RES['table_bytes']=601*8
# accuracy of the table by method
RES['table_max_rel_err']={'exact_then_rounded':max(rel_err(T[n],G,n) for n in range(1,601)),'repeated_float_multiplication':max(rel_err(build_table(G,exact=False)[n],G,n) for n in range(1,601)),
  'binary_exponentiation_per_n':max(rel_err(binary_iter(G,n)[0],G,n) for n in range(1,601))}
# skewed demand: most customers choose short durations (assumption: 80% of requests have n <= 60)
sk=np.where(rng.random(200000)<.8,rng.integers(1,61,200000),rng.integers(1,601,200000))
RES['skewed_demand_average_multiplications']={'brute':float(mb[sk].mean()),'binary':float(me[sk].mean())}
fig,ax=plt.subplots(1,2,figsize=(9,3.4))
ax[0].bar(['brute force','binary','table'],[RES['multiplications_per_hour']['brute'],RES['multiplications_per_hour']['binary'],599],color=['#c0504d','#4f81bd','#9bbb59']); ax[0].set_yscale('log'); ax[0].set_title('Multiplications per hour (log scale)',fontsize=9)
ax[1].plot(range(1,601),mb[1:],label='brute force'); ax[1].plot(range(1,601),me[1:],label='binary'); ax[1].set_xlabel('n'); ax[1].set_ylabel('multiplications for one request'); ax[1].legend(); ax[1].grid(alpha=.3)
plt.tight_layout(); plt.savefig('outputs/design_challenge.png',dpi=150)
save_json(RES)

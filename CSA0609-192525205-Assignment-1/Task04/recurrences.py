"""Task 4: Recurrences, the Master Theorem and the substitution method."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'common'))
from common import *
prelude(here)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

import itertools
# exact recurrences solved by the counters
def T_minus_one(n): return 0 if n==1 else T_minus_one(n-1)+1
def T_two(n,memo={}):
    if n==1: return 0
    if n not in memo: memo[n]=T_two(n//2)+T_two(n-n//2)+1
    return memo[n]
def T_one(n,memo={}):
    if n==1: return 0
    if n not in memo: memo[n]=T_one(n//2)+1+(n&1)
    return memo[n]
ok={'T(n)=T(n-1)+1 equals counter':all(T_minus_one(n)==rec_minus_one(G,n)[1] for n in range(1,500)),
 'T(n)=T(floor n/2)+T(ceil n/2)+1 equals counter':all(T_two(n)==rec_two_calls(G,n)[1] for n in range(1,3000)),
 'T(n)=T(floor n/2)+1+(n odd) equals counter':all(T_one(n)==rec_one_call(G,n)[1] for n in range(1,100001)),
 'T_two(n)=n-1':all(T_two(n)==n-1 for n in range(1,3000)),
 'T_one(n)<=2 floor(log2 n) (substitution claim)':all(T_one(n)<=2*(n.bit_length()-1) for n in range(1,100001))}
def master(a,b,d):
    """T(n)=a T(n/b)+Theta(n^d). Returns (case, bound)."""
    c=math.log(a,b)
    if abs(d-c)<1e-12: return 2,f'Theta(n^{d:g} log n)'
    return (1,f'Theta(n^{c:g})') if d<c else (3,f'Theta(n^{d:g})')
rows=[['T(n)=2T(n/2)+1','a=2,b=2,d=0']+list(master(2,2,0)),['T(n)=T(n/2)+1','a=1,b=2,d=0']+list(master(1,2,0)),['T(n)=2T(n/2)+n (for contrast: merge sort)','a=2,b=2,d=1']+list(master(2,2,1)),['T(n)=T(n/2)+n (for contrast)','a=1,b=2,d=1']+list(master(1,2,1))]
# naive recursion tree picture
fig,ax=plt.subplots(1,2,figsize=(9,3.4))
def tree(a,n,x,y,w,depth,two):
    a.text(x,y,str(n),ha='center',va='center',fontsize=8,bbox=dict(boxstyle='round',fc='#e8f0fa',ec='#1f3864'))
    if depth==3 or n==1: return
    kids=[n//2,n-n//2] if two else [n//2]; xs=[x-w/2,x+w/2] if two else [x]
    for k,kx in zip(kids,xs):
        a.plot([x,kx],[y-.25,y-.75],'k-',lw=.6); tree(a,k,kx,y-1,w/2,depth+1,two)
for a,t,two in [(ax[0],'C: two calls, 1+2+4+... = n-1 multiplications',True),(ax[1],'D: one call, one chain of length log2 n',False)]:
    a.axis('off'); a.set_xlim(-4.5,4.5); a.set_ylim(-3.4,.5); a.set_title(t,fontsize=9); tree(a,32,0,0,4,0,two)
plt.tight_layout(); plt.savefig('outputs/recursion_trees.png',dpi=150)
save_json({'checks':ok,'master_theorem':rows,'recursion_depth':{'B n=1e6':10**6,'C n=1e6':math.ceil(math.log2(10**6)),'D n=1e6':math.ceil(math.log2(10**6))}})

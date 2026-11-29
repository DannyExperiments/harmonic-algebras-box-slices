from collections import defaultdict
from itertools import product
from math import comb, prod

D=0
N=0
for r,m in product(range(1,6),repeat=2):
    by_degree=defaultdict(dict)
    for k in product(range(r+1),repeat=m):
        by_degree[sum(k)][k]=prod(comb(r,i) for i in k)
    for a,q in by_degree.items():
        assert sum(q.values())==comb(r*m,a)
        D+=1
        if not a: continue
        diff=defaultdict(int)
        for k,c in q.items():
            for i,j in enumerate(k):
                if j:
                    out=k[:i]+(j-1,)+k[i+1:]
                    diff[out]+=c*j
        expect=by_degree[a-1]
        assert set(diff)==set(expect)
        for k,c in diff.items():
            assert c*comb(r*m,a-1)==a*expect[k]*comb(r*m,a)
            N+=1
print(f'{D:,} diagonal identities and {N:,} differentiated coefficients passed')

# Independent small dimensions using point evaluation vs the derivative's
# integer matrix. Exact rank arithmetic modulo 1009; not a lower-bound proof
# in characteristic zero.
p=1009
def rank(cols):
    piv={}
    for col in cols:
        v=[x%p for x in col]
        for i,x in enumerate(v):
            if not x: continue
            if i in piv:
                b=piv[i]
                for j in range(i,len(v)): v[j]=(v[j]-x*b[j])%p
            else:
                z=pow(x,-1,p)
                piv[i]=[(y*z)%p for y in v]
                break
    return len(piv)

def test(caps,s):
    points=[x for x in product(*(range(m+1) for m in caps)) if sum(x)==s]
    levels=defaultdict(list)
    for e in product(*(range(m+1) for m in caps)):
        levels[sum(e)].append(e)
    all_eval=[]
    last=0
    for d in range(sum(caps)+1):
        es=levels[d]
        for e in es:
            all_eval.append([prod(pow(x,a,p) for x,a in zip(t,e))%p for t in points])
        R=rank(all_eval)
        previous=levels[d-1]
        cols=[]
        for e in es:
            targets={e[:i]+(a-1,)+e[i+1:]:a for i,a in enumerate(e) if a}
            cols.append([targets.get(f,0) for f in previous])
        want=len(es)-rank(cols) if d<=min(s,sum(caps)-s) else 0
        assert R-last==want, (caps,s,d,R-last,want)
        last=R
    assert last==len(points)
    return sum(caps)+1

count=0
cases=0
for m in ((1,1),(2,1),(3,1),(2,2),(1,2,1),(2,2,1),(1,3,2),(2,3,1)):
    for r in (1,2):
        caps=tuple(x*r for x in m)
        for s in range(sum(caps)+1):
            count+=test(caps,s)
            cases+=1
print(f'{count:,} direct graded-dimension comparisons on {cases} dilated box slices passed')

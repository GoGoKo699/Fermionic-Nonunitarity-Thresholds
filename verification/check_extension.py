"""Check the phase grouping and the uniform Bernoulli tilt."""
import itertools
import numpy as np

r = 4
n = 2**r
x = np.array(list(itertools.product([0,1], repeat=r)))
q = .52
mu = np.prod(np.where(x,q,1-q),axis=1)
p = np.linspace(.58,.7,r)
v = np.sqrt(np.prod(np.where(x,p,1-p),axis=1))
v[x.sum(1)<3] = 0
v /= np.linalg.norm(v)
rng = np.random.default_rng(729)
a = rng.normal(size=(n+3,n))+1j*rng.normal(size=(n+3,n))
a /= 1.2*np.linalg.norm(a,2)
test,success = [],[]
for z in itertools.product(range(3),repeat=r):
    phase = np.exp(2j*np.pi*(x @ z)/3)
    out = a @ (phase*np.sqrt(mu))
    test.append(abs(np.vdot(phase*v,out[:n]))**2)
    success.append(np.vdot(out,out).real)
sectors = {}
for i,y in enumerate(x):
    for j,b in enumerate(x):
        t = tuple(y-b)
        sectors[t] = sectors.get(t,0)+v[i]*a[i,j]*mu[j]**.5
assert abs(np.mean(test)-sum(abs(z)**2 for z in sectors.values())) < 1e-12
assert abs(np.mean(success)-mu@np.sum(abs(a)**2,axis=0)) < 1e-12
print("test, success", np.mean(test),np.mean(success))
for n in (32,200,3000):
    for s in np.linspace(0,.9,21):
        d = .035
        k = np.arange(n+1)
        exact = k*d-n*(np.logaddexp(0,s+d)-np.logaddexp(0,s))
        lower = d*(k-n/(1+np.exp(-s)))-n*d*d/8
        assert (exact>=lower-1e-10).all()
print("tilt lower bounds verified")

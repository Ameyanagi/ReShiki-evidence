import sys
d=sys.argv[1]
def read(p):
    L=open(p).read().split('\n')
    n=abs(int(L[2].split()[0]))
    dims=[int(L[3+i].split()[0]) for i in range(3)]
    dv=1.0
    for i in range(3): dv*=float(L[3+i].split()[1+i])
    vals=[float(x) for l in L[6+n+1:] for x in l.split()]
    assert len(vals)==dims[0]*dims[1]*dims[2], (len(vals),dims)
    return vals, dv
c={k:read(f'{d}/{k}.cube') for k in ['homo-1','homo','lumo']}
for k,(v,dv) in c.items(): print(f'{k:7s} integral psi^2 dV = {sum(x*x for x in v)*dv:.4f}')
for a,b in [('homo','lumo'),('homo-1','homo')]:
    print(f'<{a}|{b}> = {sum(x*y for x,y in zip(c[a][0],c[b][0]))*c[a][1]:+.4f}')

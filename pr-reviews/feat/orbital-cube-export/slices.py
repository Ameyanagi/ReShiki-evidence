import sys, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
d=sys.argv[1]
def read(p):
    L=open(p).read().split('\n')
    n=abs(int(L[2].split()[0])); o=np.array(L[2].split()[1:4],float)
    dims=[int(L[3+i].split()[0]) for i in range(3)]; h=float(L[3].split()[1])
    atoms=np.array([l.split()[2:5] for l in L[6:6+n]],float)
    v=np.array([float(x) for l in L[6+n+1:] for x in l.split()]).reshape(dims)
    return L[0].strip(), o, h, atoms, v
names=[('homo-1','HOMO−1'),('homo','HOMO'),('lumo','LUMO')]
fig,axs=plt.subplots(1,3,figsize=(12,4.2),dpi=150)
for ax,(f,label) in zip(axs,names):
    t,o,h,atoms,v=read(f'{d}/{f}.cube')
    ix=int(round((atoms[0,0]-o[0])/h)); iy=int(round((atoms[0,1]-o[1])/h))
    yz=v[ix,:,:]; xz=v[:,iy,:]
    if (yz**2).sum()>=(xz**2).sum(): s,a,b,plane=yz,1,2,'yz (molecular plane)'
    else: s,a,b,plane=xz,0,2,'xz (perpendicular)'
    ext=[o[b],o[b]+h*(s.shape[1]-1),o[a],o[a]+h*(s.shape[0]-1)]
    m=np.abs(s).max(); lv=[x*m for x in (-.8,-.4,-.2,-.1,-.05)]
    ax.contour(s,levels=lv,colors='#1f5fbf',extent=ext,origin='lower',linestyles='solid',linewidths=1)
    ax.contour(s,levels=[-x for x in lv[::-1]],colors='#c0392b',extent=ext,origin='lower',linewidths=1)
    ax.scatter(atoms[:,2],atoms[:,a],c='k',s=[40,15,15][:len(atoms)],zorder=3)
    ax.set_aspect('equal'); ax.set_title(f'{label}  ·  {plane}',fontsize=10)
    ax.set_xlabel('z / bohr'); ax.set_ylabel(('x','y')[a]+' / bohr')
fig.suptitle('reshiki --cli calc --task orbitals --cube (water, GFN2-xTB): slices read back from the written .cube files',fontsize=10)
fig.tight_layout(); fig.savefig(f'{d}/../water-cube-slices.png')

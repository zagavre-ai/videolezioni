import sys,numpy as np
sys.path.insert(0,'build')
from window import *
mode=sys.argv[1]
SRC='P1.mp4'
if mode=='B':
    t0=2927.7; n=round((2961.033333-2927.7)*30)
    patch=np.array(Image.open('build/riso_patch.png').convert('RGBA')).astype(np.float32)
    al=patch[...,3:4]/255.0; rgb=patch[...,:3]
    fa=round((2934.28-t0)*30); fb=round((2957.2-t0)*30)   # first/last+1 frame index
    print('B frames',n,fa,fb)
    def fn(i,a):
        if fa<=i<fb:
            return (a*(1-al)+rgb*al+0.5).astype(np.uint8)
    run(SRC,t0,n,'build/segB.h264',fn)
else:
    t0=1929.733333; n=2204
    S={k:np.array(Image.open(f'build/st/{k}.png').convert('RGB')) for k in ['A0','A0h','A1h','A1b','A2h','A2b','B0','B3h','B3b','B4h','B4b','Bend']}
    EV=[(0.0,'A0',0.3),(1.3,'A0h',0.3),(6.1,'A1h',0.3),(9.0,'A1b',0.3),(21.5,'A2h',0.3),(23.2,'A2b',0.3),(33.9,'B0',0.5),(34.6,'B3h',0.3),(39.5,'B3b',0.3),(47.4,'B4h',0.3),(49.6,'B4b',0.3),(69.6,'Bend',0.3)]
    def state(t):
        k=max(i for i,e in enumerate(EV) if e[0]<=t)
        te,name,fd=EV[k]
        cur=S[name]
        al=(t-te)/fd
        if k>0 and al<1:
            prev=S[EV[k-1][1]]
            return (prev.astype(np.float32)*(1-al)+cur.astype(np.float32)*al+0.5).astype(np.uint8)
        return cur
    START=15
    def fn(i,a):
        if i>=START: return state(i/30)
    run(SRC,t0,n,'build/segA.h264',fn)

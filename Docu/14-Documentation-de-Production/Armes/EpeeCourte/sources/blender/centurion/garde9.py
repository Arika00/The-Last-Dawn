# poignet des gardes tenues : on garde la main et la lame presque où elles sont, on règle coude, roulis, prise et de petits écarts
from cc import *
import random, sys, json
def ev(v,r):
    p=fkea(pose(v)); w=ang(p['RH'],p['RLA']); s=max(0,w-14)*.06; sh=p['UT']@Vector((.8125,.5625,0)); el=p['RLA']@Vector((0,.5,0))
    s+=4*max(0,el.y-.5*(sh.y+p['RH'].translation.y)+(-.05 if G['HAUT'] is r else .12))
    pts=[p['epee']@Vector((0,y,0)) for y in(.45,.8,1.2,1.6,2.0,2.5)]; q=[p['RLA']@Vector((x*.17,y*.5,z*.2)) for x in(-1,1) for y in(-1,-.3,.3,1) for z in(-1,1)]
    for k in('Head','UT','LT','LUA','LLA','LH'): s+=10*max(0,max(dedans(p[k],BOX[k],x) for x in pts)+.05)
    for k in('Head','UT','LT'): s+=10*max(0,max(dedans(p[k],BOX[k],x) for x in q))
    s+=sum(abs(v[k]-r[k])*c for k,c in dict(px=1.4,py=1.4,pz=1.4,th=.05,psi=.03).items())+.02*(abs(v['cr'])+abs(v['ce']))+.004*v['pr']; X=p['UT'].inverted()@el; s+=(0 if r is G['GAUCHE'] else 2.5*max(0,X.x-1.10)+1.2*max(0,.10-X.z)+(1.5*max(0,X.y-.05) if r is G['DROITE'] else 0)); return s,w
def perp(v):   # stabilité du coude : la direction du coude ne doit pas se confondre avec la direction épaule -> main
    c=v['cr']; ch=rot(v['ca'],v['cb'],v['cc']); h=(ch.to_3x3()@Vector((.74+.5*c-.5*v['ce'],-1+.9*c+.4*v['ce'],.45-.2*c-1.4*v['ce']))).normalized(); p=fkea(pose(v)); u=(p['RLA']@Vector((0,-.45,0))-p['UT']@Vector((.8125,.5625,0))).normalized(); return (h-u*h.dot(u)).length
_ev=ev
def ev(v,r): s,w=_ev(v,r); return s+9*max(0,.72-perp(v)),w
R={}
for n in('GAUCHE','DROITE','HAUT'):
    best=None
    for sd in range(6):
        rn=random.Random(sd); r=G[n]; v=dict(r); c,w=ev(v,r)
        if sd: v['ro']+=rn.uniform(-90,90); v['pr']=0; c,w=ev(v,r)
        for i in range(9000):
            f=1-i/9000; u=dict(v)
            for k in rn.sample(['px','py','pz','th','psi','ro','pr','cr','ce'],rn.choice((1,2,3))): u[k]+=rn.gauss(0,dict(px=.08,py=.08,pz=.08,th=5,psi=5,ro=18,pr=10,cr=.4,ce=.4)[k]*(.1+f))
            u['pr']=max(0,min(52,u['pr'])); u['cr']=max(-2.2,min(2.2,u['cr'])); u['ce']=max(-2.2,min(2.2,u['ce'])); d,x=ev(u,r)
            if d<c: c,w,v=d,x,u
        if best is None or c<best[0]: best=(c,w,v)
    c,w,v=best; print(n,'perp %.2f'%perp(v),'avant %.0f°'%ev(G[n],G[n])[1],'après %.0f° (%.2f)'%(w,c),{k:(round(G[n][k],2),round(v[k],2)) for k in('px','py','pz','th','psi','ro','pr','cr','ce')}); R[n]={k:round(v[k],3) for k in('px','py','pz','th','psi','ro','pr','cr','ce')}
json.dump(R,open('gardes9.json','w'))
P=[]; N=[]
for n in R: P+=[fkea(pose(G[n])),fkea(pose({**G[n],**R[n]}))]; N+=[n+' avant',n+' après']
planche(P,'/tmp/g8.png',N,px=300)
import cv2; cv2.imwrite('/tmp/g8.jpg',cv2.imread('/tmp/g8.png'),[1,88])

from ajuste import *
H=4; NP=32; ph=np.arange(NP)/NP
def base(p): return np.stack([np.ones_like(p)]+[f(2*np.pi*h*p) for h in range(1,H+1) for f in(np.sin,np.cos)],1)
B0,B5=base(ph),base((ph+.5)%1); NB=2*H+1; MIR=np.array([-1,1,1.])
def unit(v): return v/np.linalg.norm(v,axis=1,keepdims=True)
def monde(a,b,T):
    """directions MediaPipe (repère caméra), repliées"""
    t=np.arange(a,b); M=base((t/T)%1); out={}
    for n,q in BONES.items():
        Y=np.array([(WL[ix(k)][q[1]]-WL[ix(k)][q[0]])*np.array([1,-1,-1]) for k in t]); out[n]=np.linalg.lstsq(M,Y,rcond=None)[0]
    Y=np.array([((WL[ix(k)][11]+WL[ix(k)][12]-WL[ix(k)][23]-WL[ix(k)][24])/2)*np.array([1,-1,-1]) for k in t]); out["TO"]=np.linalg.lstsq(M,Y,rcond=None)[0]; return out
def fit(nom,a,b,d,T,aprio):
    S=plie(a,b,T); MO=monde(a,b,T); q=lambda n:S[n]((ph+d)%1); qm=lambda n:unit(base((ph+d)%1)@MO[n])
    SIDE=["UA","LA","TH","SH"]; CEN=["TO","EP","HA"]; names=SIDE+CEN
    init=[]
    for n in names: 
        Y=np.array([aprio(f)[("L"+n) if n in SIDE else n] for f in ph]); init.append(np.linalg.lstsq(B0,Y,rcond=None)[0].ravel())
    Pr={n:np.array([aprio(f)[("L"+n) if n in SIDE else n] for f in ph]) for n in names}
    L0=[np.percentile(np.linalg.norm(np.vstack([q("L"+n),q("R"+n)]) if n in SIDE else q(n),axis=1),96) for n in names]
    x0=np.concatenate(init+[[21.,16.],np.ones(len(names))]); nc=len(names)*NB*3
    def dec(x): return {n:x[i*NB*3:(i+1)*NB*3].reshape(NB,3) for i,n in enumerate(names)},x[nc],x[nc+1],x[nc+2:]
    def obs(x):
        C,pi,ya,l=dec(x); cam=rx(pi)@ry(ya); r=[]
        for i,n in enumerate(names):
            v=B0@C[n]; r.append((np.linalg.norm(v,axis=1)-1)*2); u=unit(v); r.append((u-Pr[n]).ravel()*(.10 if n in SIDE else .06)); LL=L0[i]*l[i]
            if n in SIDE:
                w=unit(B5@C[n])*MIR
                for s,uu in(("L",u),("R",w)):
                    c=uu@cam.T; r.append(((c[:,:2]*LL-q(s+n))/L0[i]).ravel()); r.append((c-qm(s+n)).ravel()*.22)
            else:
                c=u@cam.T; r.append(((c[:,:2]*LL-q(n))/L0[i]).ravel()); r.append((c-qm(n)).ravel()*.12)
                w=unit(B5@C[n])*(MIR if n=="TO" else -MIR); r.append((u-w).ravel()*.8)
            r.append(C[n][5:].ravel()*.15)
        r.append([(pi-21)*.02,(ya-10)*.01]); r.append((l-1.03)*3); return np.concatenate(r)
    s=least_squares(obs,x0,method="trf",max_nfev=60); C,pi,ya,l=dec(s.x); cam=rx(pi)@ry(ya)
    print(nom,"caméra : plongée %.1f lacet %.1f"%(pi,ya),"longueurs",np.round(l,2))
    for i,n in enumerate(names):
        u=unit(B0@C[n])@cam.T; k=("L"+n) if n in SIDE else n; e=(u[:,:2]*L0[i]*l[i]-q(k))/L0[i]; print("  %s écart %.2f"%(k,np.sqrt((e**2).sum(1).mean())),end="")
        if n in SIDE: u=(unit(B5@C[n])*MIR)@cam.T; e=(u[:,:2]*L0[i]*l[i]-q("R"+n))/L0[i]; print(" / droite %.2f"%np.sqrt((e**2).sum(1).mean()),end="")
    print(); return C,(pi,ya)
def principal():
    R_={}
    for nom,(a,b,d) in {"course":(92,146,.125),"sprint":(176,238,.117)}.items():
        T=periode(a,b); C,cam=fit(nom,a,b,d,T,lambda f:dirs(SP2[nom],f)); R_[nom]=(C,T)
        ev=lambda n,f:unit(base(np.atleast_1d(f))@C[n])[0]
        print("  phase | cuisse G | tibia G | genou | tangage buste, roulis, lacet épaules, lacet hanches | bras G | avant-bras G")
        for f in np.arange(0,1,1/16):
            th,sh=ev("TH",f),ev("SH",f); g=lambda v:deg(np.arctan2(-v[2],-v[1])); to,ep,ha=ev("TO",f),ev("EP",f),ev("HA",f)
            print("  %.3f | %4.0f lat %3.0f | %4.0f lat %3.0f | %3.0f | %4.0f %4.0f %4.0f %4.0f | %s | %s"%(f,g(th),deg(np.arcsin(-th[0])),g(sh),deg(np.arcsin(-sh[0])),deg(np.arccos(np.clip(th@sh,-1,1))),deg(np.arctan2(to[2],to[1])),deg(np.arctan2(-to[0],to[1])),deg(np.arctan2(-ep[2],ep[0])),deg(np.arctan2(-ha[2],ha[0])),np.round(ev("UA",f),2),np.round(ev("LA",f),2)))
    import pickle; pickle.dump(R_,open("resolu.pkl","wb"))
if __name__=="__main__": principal()

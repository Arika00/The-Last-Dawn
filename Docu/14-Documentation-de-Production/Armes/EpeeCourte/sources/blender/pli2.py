from pli import *
def st_ret(A,p,vers='REPOS'):
    r=RET[A.nom]; q=p-(A.dur-r); h=passage(etat(A,A.dur-r),REPOS0,r,BOSSE.get((A.nom,'REPOS'),{})); v0,v1=h(max(q-.002,0)),h(min(q+.002,r)); return h(q),{k:(v1[k]-v0[k])/.004 for k in v0}
if __name__=='__main__':
    print(L['DROITE'].dur,CH)
    for a in('DROITE','GAUCHE','HAUT'):
        for b in('DROITE','GAUCHE','HAUT','ESTOC'):
            o=[]
            for p in(.6,.66,.72,.78,.84,.90,.95):
                q=p-(L[a].dur-RET[a])
                for bas in(0,1):
                    if bas and q<=.02: continue
                    st=st_ret(L[a],p) if bas else etat(L[a],p); T=max(CH-p,0)+IN[b]; f=passage(st,etat(L[b],IN[b]),T,bos(a,b,p)); n=int(T*60); w=pli([f(j*T/n) for j in range(n+1)]); o.append('%.2f%s:%d'%(p,'b' if bas else '',max(w)))
            print(a,b,*o)

from bcl import *
import course_cc, json
M=dict(rx=.32,lx=-.32)
MAR=garde(**M,px=1.20,py=-.56,pz=-.26,th=-8,psi=-6,cr=-.5); PRE=garde(**M,px=1.16,py=.06,pz=-.80,th=30,psi=-2,cr=-.4)
# main (repère bassin), lacet de la face (+ gauche), hauteur
C={'DROITE':(-.35,1.00,-1.15,6,4),'HAUT':(-.38,1.0,-1.12,6,4),'GAUCHE':(-1.05,.45,-.95,34,2),'REPOS':(-1.05,.10,-.62,52,-4),'marche':(-1.05,.12,-.62,56,-4),'prete':(-.80,.55,-.95,28,0)}
if __name__=='__main__':
    R={}
    for k,c in C.items():
        v=G[k] if k in G else dict(marche=MAR,prete=PRE)[k]; S=scene([v]); q,b=statique(S,cible([c]),R.get('DROITE') if k=='HAUT' else R.get('REPOS') if k=='marche' else None)
        d=cout(S,q[None],cible([c]),True); R[k]=[round(float(x),2 if i<3 else 1) for i,x in enumerate(q)]
        print(k,'%.2f'%b,R[k],'main',np.round(d[2]['main'][0]-S['bas'][0],2),'face',np.round(d[3][0],2),{a:round(float(x[0]),2) for a,x in d[1].items() if x[0]>0},flush=True)
    json.dump(R,open('bcl_gardes.json','w'))

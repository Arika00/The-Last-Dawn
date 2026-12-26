import bcl
from bcl_coups import *
A=json.load(open('bcl_coups.json')); vues=('dos','profil','trois')
def q_de(nom,ts): T,K=A[nom]; return rapide(np.array(T),np.array(K),np.minimum(ts,T[-1]))
if __name__=='__main__':
    TT=dict(DROITE=[0,.18,.30,.40,.46,.52,.60,.70,.80],GAUCHE=[0,.16,.30,.40,.46,.52,.60,.70,.80],HAUT=[0,.18,.30,.40,.46,.52,.60,.76],ESTOC=[0,.18,.32,.42,.48,.58,.76],IMPARABLE=[0,.3,.62,.76,.84,.90,1.02,1.24],SAUT=[0,.15,.30,.42,.54,.60,.70,.86],DOS=[0,.2,.36,.46,.56,.62,.74,.94],BASH_GAUCHE=[0,.12,.23,.31,.38,.5,.65],BASH_DROITE=[0,.12,.23,.31,.38,.5,.65])
    for n in sys.argv[1:]:
        c=C[n][0](); t=np.array(TT[n]); V=[c.v(x) for x in t]; planche(pieces(V,q_de(n,t)),'b_%s.png'%n,['%s %.2f'%(n[:6],x) for x in t],px=150,vues=vues)

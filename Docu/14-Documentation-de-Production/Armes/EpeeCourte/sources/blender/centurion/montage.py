import cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
W,H=1280,1048
def carte(ims,t,s):
    q=np.full((H,W,3),(32,28,26),np.uint8)
    for (x,y),m in zip(((0,72),(640,72),(0,560),(640,560)),ims): q[y:y+480,x:x+640]=m[:H-y]
    p=Image.fromarray(q[:,:,::-1]); d=ImageDraw.Draw(p); d.text((16,8),t,font=F(24),fill=(245,235,220)); d.text((16,42),s,font=F(18,False),fill=(230,180,120))
    for x,n,c in((14,'AVANT (en jeu)',(255,150,120)),(654,'MAINTENANT',(150,255,150))): d.text((x,80),n,font=F(20),fill=c)
    return np.asarray(p)
R=lambda d,n:cv2.imread('/tmp/f9/%s/%s.jpg'%(d,n))
v=subprocess.Popen(('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s %dx%d -r 60 -i - -c:v libx264 -crf 21 -pix_fmt yuv420p /tmp/f9/avant_maintenant.mp4'%(W,H)).split(),stdin=subprocess.PIPE); w=lambda q,n=1:[v.stdin.write(q.tobytes()) for _ in range(n)]
N=152; ch=[[R(d,'ch_%s_%03d'%(vu,i)) for vu in('joueur','profil') for d in('av','ap')] for i in range(N)]
T='Droite, gauche, haut enchaînés'
a=[carte(m,T,'vitesse du jeu') for m in ch]; b=[carte(m,T,'ralenti x 0,33') for m in ch]
for _ in range(3): w(a[0],15); [w(q) for q in a]; w(a[-1],20)
[w(q,3) for q in b]
co=[[R(d,'co_%s_%02d'%(vu,i)) for vu in('derriere','profilc') for d in('av','ap')] for i in range(40)]
for x,s,D in((1,'vitesse du jeu, 18 studs/s',5),(.35,'ralenti x 0,35',5)):
    c=[carte(m,'La course',s) for m in co]
    for k in range(int(D*60)): w(c[int(k/60*x*18/12*40)%40])
v.stdin.close(); v.wait()
g=np.vstack([np.hstack([R(d,'g_'+n) for n in('DROITE','GAUCHE','HAUT')]) for d in('av','ap')]); p=Image.fromarray(g[:,:,::-1]); d=ImageDraw.Draw(p)
for i,n in enumerate(('droite','gauche','haut')): d.text((i*640+14,10),'AVANT, garde '+n,font=F(24),fill=(120,30,10)); d.text((i*640+14,490),'MAINTENANT, garde '+n,font=F(24),fill=(10,90,20))
p.resize((1440,720)).save('/tmp/f9/gardes_avant_maintenant.jpg',quality=90)
rows=[]
for dd in('av','ap'):
    for k in range(2): rows.append(np.hstack([cv2.resize(ch[i][0 if dd=='av' else 1][:,0:480],(210,210),interpolation=cv2.INTER_AREA) for i in np.linspace(0,150,20).astype(int)[k*10:k*10+10]]))
cv2.imwrite('/tmp/f9/planche.jpg',np.vstack(rows),[1,88])

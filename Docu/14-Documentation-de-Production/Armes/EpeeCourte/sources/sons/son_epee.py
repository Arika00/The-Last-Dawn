# sifflements de l'épée d'armes, synthétisés : air fendu (bruit dont la hauteur suit la vitesse de la lame) + léger chant de l'acier + souffle grave pour le lourd
import numpy as np, sys
from scipy.signal import stft, istft, butter, sosfilt
import soundfile as sf
SR=44100
def souffle(rng,dur,tp,mont,desc,f0,f1,larg,n=1024,h=128):
    N=int(dur*SR)+n; F,T,Z=stft(rng.normal(size=N),SR,nperseg=n,noverlap=n-h); e=np.where(T<tp,np.exp(-((T-tp)/mont)**2),np.exp(-np.abs((T-tp)/desc)**1.35))
    fc=f0*(f1/f0)**e; lf=np.log2(np.maximum(F,20))[:,None]; G=np.exp(-.5*((lf-np.log2(fc)[None])/larg)**2)*e[None]**1.25/np.sqrt(fc)[None]
    _,x=istft(Z*G,SR,nperseg=n,noverlap=n-h); return x[:int(dur*SR)]
def acier(rng,dur,tp,f,amp,dec):
    t=np.arange(int(dur*SR))/SR; x=np.zeros_like(t); u=np.maximum(t-tp+.02,0)
    for r,a,d in((1,1,1),(2.756,.55,.7),(5.404,.28,.45),(8.933,.10,.3)):
        k=f*r*(1+.012*np.exp(-u/.05))*(1+rng.uniform(-.004,.004)); x+=a*np.sin(2*np.pi*np.cumsum(k)/SR+rng.uniform(0,6.28))*np.exp(-u/(dec*d))*(1-np.exp(-u/.012))
    return amp*x
def fin(x,crete):
    x=sosfilt(butter(2,60,'hp',fs=SR,output='sos'),x); N=len(x); a,b=int(.004*SR),int(.06*SR); x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b)**2; x=np.tanh(1.6*x/np.abs(x).max())/np.tanh(1.6); return x*crete
nb=lambda x:x/np.sqrt(np.mean(x**2)+1e-12)
def taille(g,ton=1.):
    r=np.random.default_rng(g); a=nb(souffle(r,.46,.15,.055,.095,520*ton,2300*ton,.62)); b=nb(souffle(r,.46,.155,.045,.06,1800*ton,5200*ton,.5)); c=nb(souffle(r,.46,.16,.08,.12,190,420,.55))
    return fin(a+.42*b+.45*c+acier(r,.46,.15,1180*ton,.16,.13),.80)
def lourd(g):
    r=np.random.default_rng(g); a=nb(souffle(r,.80,.26,.12,.17,300,1500,.66)); b=nb(souffle(r,.80,.27,.07,.10,1300,4200,.5)); c=nb(souffle(r,.80,.29,.13,.20,95,260,.55))
    return fin(a+.34*b+1.05*c+acier(r,.80,.26,820,.17,.24),.95)
def estoc(g):
    r=np.random.default_rng(g); a=nb(souffle(r,.36,.10,.040,.055,900,3400,.45)); b=nb(souffle(r,.36,.10,.03,.045,3000,7000,.4)); return fin(a+.45*b+acier(r,.36,.10,1650,.20,.10),.72)
for n,x in(('ec_taille_1',taille(3)),('ec_taille_2',taille(8,.90)),('ec_taille_3',taille(14,1.08)),('ec_lourd',lourd(5)),('ec_estoc',estoc(6))):
    sf.write(n+'.wav',x,SR); 
    e=np.abs(np.fft.rfft(x))**2; f=np.fft.rfftfreq(len(x),1/SR); print(n,'%.2fs'%(len(x)/SR),'centre %.0f Hz'%((e*f).sum()/e.sum()),'rms %.3f'%np.sqrt(np.mean(x**2)),'grave<300: %.0f%%'%(100*e[f<300].sum()/e.sum()))

# 필살기 기 모으기·파열음 생성기: python3 tools/gen_sfx_special.py audio/sfx
import numpy as np, wave, sys, os
SR=44100; out=sys.argv[1]; rng=np.random.default_rng(5)
def T(d): return np.arange(int(SR*d))/SR
def lp(x,fc):
    fc=np.broadcast_to(np.asarray(fc,float),x.shape); y=np.zeros_like(x); s=0.; a=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): s+=a[i]*(x[i]-s); y[i]=s
    return y
def bp(x,fc,q=1.5): return lp(lp(x,fc*q),fc*q)-lp(lp(x,fc/q),fc/q)
def sinsw(f0,f1,d,c=1): t=T(d); f=f0+(f1-f0)*(t/d)**c; return np.sin(2*np.pi*np.cumsum(f)/SR)
def noise(d): return rng.uniform(-1,1,int(SR*d))
def save(name,x,peak=.9):
    x=x/np.max(np.abs(x))*peak; n=int(SR*.01); x[-n:]*=np.linspace(1,0,n)
    with wave.open(os.path.join(out,name+'.wav'),'wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())
# 기 모으기 (0.22초, 필살기 모으는 시간과 같음): 올라가는 웅웅 소리 + 빨려 드는 바람
d=.22; t=T(d); e=(t/d)**1.6
tone=(sinsw(180,520,d,1.3)+.5*sinsw(362,1045,d,1.3))*(1+.35*np.sin(2*np.pi*(18+40*t/d)*t))
air=bp(noise(d),400+3000*(t/d)**2,1.4)
x=np.tanh((tone*.6+air*.9)*e*2)
save('sp_charge',x,.75)
# 파열음: 날카로운 '팡' + 낮은 '쿵' + 퍼지는 바람 꼬리
d=.7; t=T(d)
crack=lp(noise(d),9000)*np.exp(-t/.012)
boom=sinsw(110,38,d,.35)*np.exp(-t/.16)
body=lp(noise(d),np.maximum(250,5000*np.exp(-t/.05)))*np.exp(-t/.12)
tail=bp(noise(d),1500*np.exp(-t/.4)+300,1.6)*np.exp(-t/.25)*.5
x=np.tanh((crack*1.2+boom*1.3+body*1.1+tail)*1.6)
save('sp_burst',x,.95)
# 참격파 날아가는 소리 (참격파 지속 0.95초): 발사 순간 '펑' 터지는 소리 + 멀어지며 낮아지는 회전 바람 (종소리 같던 금속음은 사용자 요청으로 뺌)
d=.95; t=T(d)
pop=lp(noise(d),np.maximum(200,7000*np.exp(-t/.04)))*np.exp(-t/.09)
thump=sinsw(150,45,d,.3)*np.exp(-t/.11)
fc=2600*np.exp(-t/.35)+600
wind=bp(noise(d),fc,1.35)*(0.75+0.25*np.sin(2*np.pi*(22-10*t/d)*t))
we=np.minimum(1,t/.04)*np.exp(-t/.4)
x=np.tanh((pop*1.3+thump*1.1)*1.8)*np.minimum(1,t/.002)+wind*we*.8
save('sp_wave',x,.9)

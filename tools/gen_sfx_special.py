# 필살기 소리 생성기 (3차, 사용자 요청: 기 모으기 '쉬잇!' 높게, 발사 = 불꽃 터짐, 날아가는 소리 = 불꽃이 날아감)
# python3 tools/gen_sfx_special.py audio/sfx  → sp_charge.wav, sp_burst.wav, sp_wave.wav
import numpy as np, wave, sys, os
SR=44100; out=sys.argv[1]; rng=np.random.default_rng(5)
def T(d): return np.arange(int(SR*d))/SR
def lp(x,fc):
    fc=np.broadcast_to(np.asarray(fc,float),x.shape); y=np.zeros_like(x); s=0.; a=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): s+=a[i]*(x[i]-s); y[i]=s
    return y
def hp(x,fc): return x-lp(x,fc)
def bp(x,fc,q=1.5): return lp(lp(x,fc*q),fc*q)-lp(lp(x,fc/q),fc/q)
def sinsw(f0,f1,d,c=1): t=T(d); f=f0+(f1-f0)*(t/d)**c; return np.sin(2*np.pi*np.cumsum(f)/SR)
def noise(d): return rng.uniform(-1,1,int(SR*d))
def crackle(d,rate,decay=.004,fc=3500,env=None):
    n=int(SR*d); x=np.zeros(n); k=rng.random(n)<rate/SR*(env if env is not None else 1)
    x[k]=rng.uniform(-1,1,k.sum()); ker=np.exp(-np.arange(int(SR*decay*5))/(SR*decay))
    return hp(np.convolve(x,ker)[:n],fc*.5)
def flicker(d,speed=25,depth=.5):  # 불꽃 일렁임: 느리게 변하는 랜덤 음량
    n=int(SR*d); m=int(d*speed)+3; v=rng.random(m); return 1-depth+depth*np.interp(np.linspace(0,m-1,n),np.arange(m),v)
def save(name,x,peak=.9):
    x=x/np.max(np.abs(x))*peak; n=int(SR*.01); x[-n:]*=np.linspace(1,0,n)
    with wave.open(os.path.join(out,name+'.wav'),'wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())
# 기 모으기 '쉬잇!' (0.22초): 높은 치찰음이 점점 커지고 높아지다 끝에서 딱 끊김
d=.22; t=T(d); e=(t/d)**1.8
x=bp(noise(d),3500+5000*(t/d)**1.5,1.5)*e
x+=.15*sinsw(1800,3600,d,1.4)*e  # 살짝 올라가는 음색
save('sp_charge',x,.7)
# 발사: 굵고 낮게 '콰우' 터지는 불꽃 (4차, 사용자 요청: 더 굵직하고 낮게) - 낮은 폭발 바람 + 깊은 쿵 + 작은 불티
d=.7; t=T(d)
blast=lp(noise(d),np.maximum(180,2200*np.exp(-t/.09)))*np.minimum(1,t/.006)*np.exp(-t/.18)
whump=sinsw(90,32,d,.35)*np.exp(-t/.16)
sub=sinsw(55,28,d,.5)*np.exp(-t/.25)*np.minimum(1,t/.01)
cr=lp(crackle(d,500,.004,2500,np.exp(-t/.12)),3000)
x=np.tanh((blast*1.6+whump*1.4+sub*.9)*1.7)+cr*.25
save('sp_burst',x,.95)
# 날아가는 소리: 불꽃이 활활 타며 멀어짐 (낮은 불꽃 소리 일렁임 + 불티, 점점 어두워지고 작아짐)
d=.95; t=T(d)
roar=lp(noise(d),1400*np.exp(-t/.6)+350)*flicker(d,28,.55)
hiss=bp(noise(d),2600*np.exp(-t/.5)+900,1.6)*flicker(d,40,.6)*.35
cr=crackle(d,260,.003,3500,np.exp(-t/.45))
e=np.minimum(1,t/.05)*np.exp(-t/.42)
x=(roar+hiss)*e+cr*.6
save('sp_wave',x,.85)

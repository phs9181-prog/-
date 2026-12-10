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
# 발사: 묵직하게 '쿠웅' 터지는 불꽃 (5차, 사용자 요청: 굵고 낮게 → 더 묵직하게)
# 폰 스피커에서도 무게가 느껴지게 낮은 쿵을 일그러뜨려 배음(100~300Hz)을 만들고, 꼬리를 길게 끌어 울림을 남김
d=.95; t=T(d)
hit=lp(noise(d),4000)*np.exp(-t/.006)                      # 맞는 순간 '탁'
whump=np.tanh(sinsw(85,34,d,.3)*3.5)*np.exp(-t/.22)        # 일그러진 깊은 쿵 (배음 풍부)
sub=sinsw(50,26,d,.5)*np.exp(-t/.35)*np.minimum(1,t/.01)   # 아주 낮은 울림
blast=lp(noise(d),np.maximum(150,1800*np.exp(-t/.1)))*np.minimum(1,t/.006)*np.exp(-t/.22)
rumble=lp(noise(d),220)*np.minimum(1,t/.05)*np.exp(-t/.4)*1.5  # 길게 남는 우르릉
x=np.tanh((hit*.6+whump*1.3+sub*1.0+blast*1.3+rumble)*1.6)
save('sp_burst',x,.97)
# 날아가는 소리: 불꽃이 활활 타며 멀어짐 (낮은 불꽃 소리 일렁임 + 불티, 점점 어두워지고 작아짐)
d=.95; t=T(d)
roar=lp(noise(d),1400*np.exp(-t/.6)+350)*flicker(d,28,.55)
hiss=bp(noise(d),2600*np.exp(-t/.5)+900,1.6)*flicker(d,40,.6)*.35
cr=crackle(d,260,.003,3500,np.exp(-t/.45))
e=np.minimum(1,t/.05)*np.exp(-t/.42)
x=(roar+hiss)*e+cr*.6
save('sp_wave',x,.85)

# 합성 효과음 생성기: python3 tools/gen_sfx.py audio/sfx  (numpy 필요). 소리를 고치려면 여기 수치를 바꾸고 다시 실행 → mp3로 변환해 게임 SFX_SRC에 넣음
import numpy as np, wave, sys, os
SR=44100; out=sys.argv[1]; rng=np.random.default_rng(7)
def T(d): return np.arange(int(SR*d))/SR
def sweep(f0,f1,d,shape='sq',curve=1.0):
    t=T(d); f=f0+(f1-f0)*(t/d)**curve; ph=2*np.pi*np.cumsum(f)/SR
    if shape=='sq': return np.sign(np.sin(ph))*.6
    if shape=='tri': return 2/np.pi*np.arcsin(np.sin(ph))
    if shape=='saw': return ((ph/(2*np.pi))%1)*2-1
    return np.sin(ph)
def env(n,a=.005,dec=None,d=None):
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4))
    if dec: e*=np.exp(-t/dec)
    return e
def lp(x,fc):
    fc=np.broadcast_to(fc,x.shape); y=np.zeros_like(x); s=0.
    for i in range(len(x)):
        a=1-np.exp(-2*np.pi*fc[i]/SR); s+=a*(x[i]-s); y[i]=s
    return y
def hp(x,fc): return x-lp(x,fc)
def noise(d): return rng.uniform(-1,1,int(SR*d))
def fade(x,ms=8):
    n=int(SR*ms/1000); x[-n:]*=np.linspace(1,0,n); return x
def save(name,x,peak=.9):
    x=fade(x/np.max(np.abs(x))*peak)
    with wave.open(os.path.join(out,name+'.wav'),'wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())
# 점프: 위로 휙 올라가는 짧은 음
x=sweep(260,720,.13,'sq',.6); x=lp(x,3500)*env(len(x),.003,.07)
save('jump',x,.7)
# 착지: 낮은 쿵 + 흙 소리
d=.16; s=sweep(140,45,d,'sin',.5)*env(int(SR*d),.002,.05); n=lp(noise(d),900)*env(int(SR*d),.001,.03)*1.2
save('land',s+n,.85)
# 회피: 바람 가르는 휙
d=.26; t=T(d); n=noise(d); fc=300+2600*np.sin(np.pi*t/d)**2; x=hp(lp(n,fc),200); e=np.sin(np.pi*np.minimum(1,t/d))**1.5
save('dodge',x*e,.7)
# 동전: 짧은 두 음 차임 (C6 → G6)
a=sweep(1047,1047,.06,'sq')*env(int(SR*.06),.002,.05); b=sweep(1568,1568,.24,'sq')*env(int(SR*.24),.002,.08)
x=lp(np.concatenate([a,b]),6000); save('coin',x,.55)
# 피격: 지직거리며 내려가는 음
d=.28; s=sweep(520,140,d,'sq',.7); n=noise(d)*.5; x=lp(s+n,2500)*env(int(SR*d),.002,.09); x=np.tanh(x*2.5)
save('hurt',x,.8)
# 몬스터 처치: 펑 터지는 소리 + 반짝
d=.34; n=lp(noise(d),np.linspace(4000,300,int(SR*d)))*env(int(SR*d),.001,.08); p=sweep(380,90,d,'tri',.5)*env(int(SR*d),.001,.06)
sp=np.zeros(int(SR*d)); k=sweep(2093,2637,.12,'tri')*env(int(SR*.12),.002,.04)*.35; st=int(SR*.06); sp[st:st+len(k)]+=k
save('kill',n+p*.8+sp,.85)
# 보스 경고: 낮은 경보 두 번
def beep(d):
    t=T(d); x=sweep(196,196,d,'saw')+sweep(198.5,198.5,d,'saw'); x=lp(x,1400)*(0.65+0.35*np.sin(2*np.pi*14*t)); return x*env(len(x),.01)*np.minimum(1,(d-t)/.03)
g=np.zeros(int(SR*.07)); x=np.concatenate([beep(.2),g,beep(.28)])
save('warn',np.tanh(x*1.5),.75)
# 메뉴 클릭: 짧은 딸깍
d=.045; x=sweep(1500,1100,d,'sq')*env(int(SR*d),.001,.012); x=lp(x,5000)
save('ui',x,.5)

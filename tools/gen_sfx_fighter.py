# 격투가 휘두름·적중음 + 점프 생성기 (2026-12-10 2차): python3 tools/gen_sfx_fighter.py audio/sfx  (fighter_punch_hit.wav 필요)
import numpy as np, wave, sys, os
SR=44100; out=sys.argv[1]; rng=np.random.default_rng(11)
def T(d): return np.arange(int(SR*d))/SR
def lp(x,fc):
    fc=np.broadcast_to(np.asarray(fc,float),x.shape); y=np.zeros_like(x); s=0.
    a=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(x)): s+=a[i]*(x[i]-s); y[i]=s
    return y
def bp(x,fc,q=1.6):  # 2단 저역+고역으로 대역 통과
    return lp(lp(x,fc*q),fc*q)-lp(lp(x,fc/q),fc/q)
def sinsw(f0,f1,d,c=1): t=T(d); f=f0+(f1-f0)*(t/d)**c; return np.sin(2*np.pi*np.cumsum(f)/SR)
def noise(d): return rng.uniform(-1,1,int(SR*d))
def load(p):
    w=wave.open(p); x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768; return x
def save(name,x,peak=.9):
    x=x/np.max(np.abs(x))*peak; n=int(SR*.006); x[-n:]*=np.linspace(1,0,n)
    with wave.open(os.path.join(out,name+'.wav'),'wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())
def whoosh(d,f0,f1,peak_at=.6,q=1.5):
    t=T(d); fc=f0+(f1-f0)*np.sin(np.pi/2*np.minimum(1,t/(d*peak_at))); x=bp(noise(d),fc,q)
    e=np.where(t<d*peak_at,(t/(d*peak_at))**2,np.exp(-(t-d*peak_at)/(d*.18))); return x*e
# 주먹 휘두름: 짧고 날카로운 '슉'
save('punch_swing',whoosh(.13,700,2200,.55,1.4),.8)
# 발차기 휘두름: 더 길고 묵직한 '휘익'
x=whoosh(.22,350,1300,.6,1.35); x+=0.25*sinsw(160,90,.22)*np.exp(-T(.22)/.08)*0  # 몸통음 없음
save('kick_swing',x,.85)
# 주먹 적중: 사용자 녹음 + 낮은 '퍽' 몸통음
rec=load(os.path.join(out,'fighter_punch_hit.wav')); rec=lp(rec,6000)
d=len(rec)/SR; th=sinsw(130,55,d,.4)*np.exp(-T(d)/.045); clk=lp(noise(d),3000)*np.exp(-T(d)/.006)
save('punch_hit2',rec*.8+th*.9+clk*.3,.95)
# 발차기 적중: 녹음을 낮게(0.75배속) + 더 깊은 몸통음
idx=np.arange(0,len(rec)-1,.75); slow=np.interp(idx,np.arange(len(rec)),rec); d=len(slow)/SR
th=sinsw(100,42,d,.4)*np.exp(-T(d)/.07); clk=lp(noise(d),2200)*np.exp(-T(d)/.01)
save('kick_hit',slow*.8+th*1.1+clk*.35,.95)
# 점프: 부드러운 '훕' (짧은 바람 + 발 구르는 작은 톡)
d=.12; x=whoosh(d,600,1800,.35,1.5)*.8; tap=sinsw(170,90,d,.5)*np.exp(-T(d)/.025)*.6
save('jump',x+tap,.6)

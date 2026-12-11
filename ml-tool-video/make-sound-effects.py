import numpy as np, json, wave
SR=44100; DUR=85.0; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(3)
def add(sig,t,vol=1.0,pan=0.0):
    i=int(t*SR); j=min(N,i+len(sig)); s=sig[:j-i]*vol
    L[i:j]+=s*(1-max(0,pan)); R[i:j]+=s*(1+min(0,pan))
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/max(a,1e-4))*np.exp(-t/d)
def lp(x,k):  # one-pole lowpass
    y=np.empty_like(x); acc=0.0
    for i,v in enumerate(x): acc+=k*(v-acc); y[i]=acc
    return y
# click
n=int(.06*SR); t=np.arange(n)/SR
click=(np.sin(2*np.pi*2400*t)*env(n,.0005,.012)*0.6+rng.standard_normal(n)*env(n,.0002,.004)*0.5)
# pop (label)
n=int(.12*SR); t=np.arange(n)/SR; f=500+600*(t/t[-1])
pop=np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,.04)
# whoosh
n=int(.7*SR); t=np.arange(n)/SR; noise=rng.standard_normal(n)
sh=np.sin(np.pi*t/t[-1])**2
wh=lp(noise,0.05)*1.0+ (noise-lp(noise,0.3))*0.25
whoosh=wh*sh; whoosh/=np.abs(whoosh).max()
# boom
n=int(1.4*SR); t=np.arange(n)/SR
boom=np.sin(2*np.pi*(45+60*np.exp(-t*8))*t)*np.exp(-t/0.45)+lp(rng.standard_normal(n),0.02)*np.exp(-t/0.2)*2
boom/=np.abs(boom).max()
# chime
n=int(2.0*SR); t=np.arange(n)/SR
chime=sum(np.sin(2*np.pi*fq*t)*np.exp(-t/dc)*a for fq,dc,a in [(880,0.9,1),(1320,0.6,.5),(1760,0.4,.3),(2640,0.25,.15)])*env(n,.002,10)
chime/=np.abs(chime).max()

# --- music: 100 bpm lofi loop ---
bpm=100; beat=60/bpm
def kick():
    n=int(.35*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(50+80*np.exp(-t*25))*t)*np.exp(-t/0.12)
def snare():
    n=int(.25*SR); t=np.arange(n)/SR; x=rng.standard_normal(n); return ((x-lp(x,.2))*0.7+np.sin(2*np.pi*190*t)*0.4)*np.exp(-t/0.07)
def hat():
    n=int(.06*SR); t=np.arange(n)/SR; x=rng.standard_normal(n); return (x-lp(x,.5))*np.exp(-t/0.015)
def note(fq,dur,vol=1):
    n=int(dur*SR); t=np.arange(n)/SR
    s=(np.sin(2*np.pi*fq*t)+0.3*np.sin(2*np.pi*2*fq*t)+0.12*np.sin(2*np.pi*3*fq*t))
    return s*np.minimum(1,t/0.03)*np.exp(-t/(dur*0.8))*vol
K,Sn,Hh=kick(),snare(),hat()
chords=[[220,261.6,329.6],[174.6,220,261.6],[261.6,329.6,392],[196,246.9,293.7]]  # Am F C G
bass=[110,87.3,130.8,98]
mus_L=np.zeros(N); mus_R=np.zeros(N)
def madd(sig,tt,vol,pan=0):
    i=int(tt*SR); j=min(N,i+len(sig));
    if i>=N: return
    mus_L[i:j]+=sig[:j-i]*vol*(1-max(0,pan)); mus_R[i:j]+=sig[:j-i]*vol*(1+min(0,pan))
start=3.0; bar=4*beat; b=0
while start+b*bar<DUR-2:
    t0=start+b*bar; ch=chords[b%4]
    for k in range(4):
        tb=t0+k*beat
        madd(K,tb,0.9) if k in (0,2) else madd(Sn,tb,0.35)
        madd(Hh,tb+beat/2,0.18,0.3); madd(Hh,tb,0.12,-0.3)
    for i,fq in enumerate(ch): madd(note(fq,bar*0.95,0.22),t0+i*0.02,1,(i-1)*0.3)
    for k,fq in enumerate([ch[0]*2,ch[1]*2,ch[2]*2,ch[1]*2]): madd(note(fq,beat*0.9,0.10),t0+k*beat+beat/2,1,0.4)
    madd(note(bass[b%4],bar*0.9,0.5),t0,1)
    b+=1
mus=np.stack([mus_L,mus_R]); mus/=np.abs(mus).max()
fade=np.ones(N); fo=int(2.5*SR); fade[-fo:]=np.linspace(1,0,fo); fi=int(.5*SR); i3=int(3*SR); fade[:i3]=0; fade[i3:i3+fi]=np.linspace(0,1,fi)
L+=mus[0]*fade*0.22; R+=mus[1]*fade*0.22

# --- sfx timeline ---
add(boom,0.02,0.9); add(pop,0.35,0.35); add(pop,0.9,0.3)
segs=[('dts',0),('proto',0),('elec',2),('ard',5),('rover',5),('algo',0)]
D='/tmp/claude-0/s/402485810102/scratchpad/clips'
for i,(k,ss) in enumerate(segs):
    s0=3+13*i
    add(whoosh,max(0,s0-0.35),0.55)
    add(pop,s0+0.15,0.4)
    for c in json.load(open(f'{D}/{k}/clicks.json')):
        tt=c-ss
        if 0<=tt<12.9: add(click,s0+tt+0.03,0.55)
add(whoosh,81-0.35,0.55); add(chime,81.1,0.5)
for j in range(6): add(pop,81.4+j*0.12,0.18)
mix=np.stack([L,R],1); mix/=max(1,np.abs(mix).max()/0.9)
pcm=(mix*32767).astype('<i2')
w=wave.open('/tmp/claude-0/s/402485810102/scratchpad/build/sfx.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
print('ok')

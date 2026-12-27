import os
import numpy as np,soundfile as sf,subprocess,glob
from scipy.signal import butter,sosfilt,fftconvolve
from cfg import *
R=48000;N=int(END*R);rng=np.random.default_rng(4)
def rd(p,ch=1):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac',str(ch),'-ar',str(R),'-'],capture_output=True).stdout,np.float32).reshape(-1,ch)
def flt(x,k,f,ax=0):return sosfilt(butter(2,f,k,fs=R,output='sos'),x,axis=ax)
def rms(x):return np.sqrt(np.mean(x**2))+1e-9
v=rd(os.path.join(U,'..','anlatim.wav'))[:,0];V=np.zeros(N,np.float32)
for i,s in enumerate(S):
    x=v[int(s[3]*R):int(s[4]*R)].copy();k=int(.02*R);x[:k]*=np.linspace(0,1,k);x[-k:]*=np.linspace(1,0,k)
    p=int((T[i]+s[2]+s[3]-ON[i])*R);p0=max(p,0);x=x[p0-p:];V[p0:p0+len(x)]+=x
V=flt(V,'high',75);V*=.13/rms(V[np.abs(V)>.01])
M=np.zeros((N,2),np.float32)
def add(x,t,g=1,pan=0):
    p=int(t*R);
    if p<0:x=x[-p:];p=0
    x=x[:N-p]
    if x.ndim==1:x=np.stack([x*(1-max(pan,0)),x*(1+min(pan,0))],1)
    M[p:p+len(x)]+=(g*x).astype(np.float32)
hz=lambda m:440*2**((m-69)/12)
def pad(ns,d,br):
    t=np.arange(int(d*R))/R;o=np.zeros((len(t),2))
    for m in ns:
        for c in(0,1):
            for de in(-.12,.1):
                f=hz(m)*2**((de*(1 if c else -1))/12*.5);ph=rng.random()*6.28
                for h in range(1,7):o[:,c]+=np.sin(2*np.pi*f*h*t+ph*h)*br**(h-1)/h
    e=np.minimum(1,np.minimum(t/1.4,(d-t)/1.6)).clip(0)**1.3;return o*e[:,None]*(1+.18*np.sin(2*np.pi*.23*t))[:,None]/len(ns)/3
def boom(d=2.2,f=44):
    t=np.arange(int(d*R))/R;return np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*9))/9*2))*np.exp(-t*2.3)*np.minimum(1,t/.005)
def noise(d,lo,hi):return flt(flt(rng.standard_normal(int(d*R)),'high',lo),'low',hi)
def whoosh(d=1.3,pk=.55):
    n=int(d*R);t=np.linspace(0,1,n);e=np.where(t<pk,(t/pk)**2.5,((1-t)/(1-pk))**2);return (noise(d,200,900)*(1-e)+noise(d,700,4500)*e*.8)*e
def bell(m,d=2.5):
    t=np.arange(int(d*R))/R;return sum(np.sin(2*np.pi*hz(m)*h*t)*np.exp(-t*(1.6+h))*a for h,a in((1,1),(2.01,.4),(3.9,.15)))*np.minimum(1,t/.008)
# harmony per scene
CH=[([38,45,50],.35),([38,45,53,57],.42),([36,43,51,55],.45),([34,41,50,53],.42),([38,45,53,60],.45),([41,48,57,64],.55),([38,44,50],.4),([43,50,59,62],.5),([38,45,51],.4)]
for i,(c,b) in enumerate(CH):add(pad(c,S[i][1]+1.8,b),T[i]-.4,.17)
# pulses: motion ostinato
def pulse(a,b,bpm,m,g):
    t=a;k=0
    while t<b:
        n=np.arange(int(.35*R))/R;x=np.sin(2*np.pi*hz(m)*n)*np.exp(-n*11)+.4*np.sin(2*np.pi*hz(m+12)*n)*np.exp(-n*16)
        add(x,t,g*(1.25 if k%4==0 else .8)*min(1,(t-a)/2+.3),.25*(-1)**k);t+=60/bpm;k+=1
pulse(T[2],T[3]+4,200,45,.05);pulse(T[3]+5,T[4],200,41,.045);pulse(T[5],T[6]-.5,180,53,.035);pulse(T[7]+.5,T[8],180,55,.03);pulse(T[8],T[8]+7,240,38,.07)
def heart(a,b,s,g):
    t=a
    while t<b:add(boom(.4,50),t,g);add(boom(.35,44),t+.24,g*.7);t+=s
heart(T[0]+.5,T[1]-1,1.6,.10);heart(T[6]+.3,at(53.0),1.05,.22)  # stops at "O durursa…"
heart(T[8]+.6,T[8]+7,.75,.16)
def riser(e,d,g):
    n=int(d*R);t=np.linspace(0,1,n);x=noise(d,400,3500)*t**3;add(x,e-d,g)
for i in range(1,9):add(whoosh(),T[i]+D/2-.7,.16 if i!=8 else .06)
for a,g in((10.27,.3),(20.35,.32),(34.37,.42),(53.53,.3),(64.54,.35)):riser(at(a)-.1,1.6,.05);add(boom(),at(a)-.08,g)
add(boom(3,40),T[8]+7.3,.45);riser(T[8]+7.3,1.5,.06)
for a,ms in((23.8,(74,81)),(39.0,(77,84)),(43.45,(76,81,88)),(58.3,(74,79,83)),(60.64,(79,86))):
    for j,m in enumerate(ms):add(bell(m),at(a)+.13*j,.035,.3*(-1)**j)
for k in range(22):   # bubbles after the dive
    n=np.arange(int(.09*R))/R;add(np.sin(2*np.pi*(rng.uniform(350,800)*n+2500*n*n))*np.sin(np.pi*n/.09),T[2]+5+rng.random()*2.4,.03,rng.uniform(-.6,.6))
ir=np.stack([noise(2.2,150,5000)*np.exp(-np.arange(int(2.2*R))/R*2.6) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
M+=.35*np.stack([fftconvolve(M[:,c],ir[:,c])[:N] for c in(0,1)],1)
for i,s in enumerate(S):
    if s[6]:
        x=rd(glob.glob(U+s[0]+'*')[0],2).copy();x*=.05/rms(x);k=int(.6*R);e=np.ones(len(x));e[:k]=np.linspace(0,1,k);e[-k:]=np.linspace(1,0,k)
        if i==7:x=x[:int(8*R)]
        add(x*e[:,None],T[i],s[6]*1.6)
M*=.075/rms(M)
env=np.abs(V);w=int(.05*R);env=np.convolve(env,np.ones(w)/w,'same');g=(env>.012).astype(np.float32)
q=int(.35*R);g=np.convolve(g,np.hanning(q)/np.hanning(q).sum(),'same').clip(0,1)
M*=(1-.66*g)[:,None]
t=np.arange(N)/R;M*=np.minimum(1,np.minimum(t/.5,(END-t)/1.0)).clip(0)[:,None]
O=np.tanh((M+V[:,None])*1.0);sf.write('a.wav',O,R)
s=V[g>.9];print('voice/music dB under speech',20*np.log10(rms(s)/rms(M[g>.9])),'gap music',20*np.log10(rms(M[g<.1])),'voice',20*np.log10(rms(s)))

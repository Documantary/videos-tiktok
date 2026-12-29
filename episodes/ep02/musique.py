import numpy as np, wave
SR=44100;D=38.0;N=int(SR*D);t=np.arange(N)/SR;rng=np.random.default_rng(1)
T=[3.6,8.6,14,20,27,33.2]
L=np.zeros(N);R=np.zeros(N)
def add(x,at,g=1,pan=0):
    i=int(at*SR);n=min(len(x),N-i);L[i:i+n]+=x[:n]*g*(1-max(0,pan));R[i:i+n]+=x[:n]*g*(1+min(0,pan))
def band(n,lo,hi,seed):
    f=np.fft.rfftfreq(n,1/SR);X=np.fft.rfft(np.random.default_rng(seed).standard_normal(n));X*=1/(1+(f/hi)**4)*(1-1/(1+(f/lo)**4));x=np.fft.irfft(X,n);return x/np.abs(x).max()
# wind: darker as we sink
hi,mid,low=band(N,500,3000,2),band(N,150,900,3),band(N,40,220,4)
e=lambda xs,ys:np.interp(t,xs,ys)
w=.16*hi*e([0,3.6,14,20,38],[.5,1,.6,.05,.1])+.3*mid*e([0,4,14,22,30,38],[.3,.8,1,.35,.6,.2])+.4*low*e([0,8,20,30,35,35.3],[.2,.5,.9,1,1.3,.2])
w*=1+.3*np.sin(2*np.pi*.4*t);L+=w;R+=np.roll(w,900)
# bass drone + pluck pattern, one chord per layer
roots=[(0,49),(3.6,49),(8.6,58.27),(14,43.65),(20,41.2),(27,49),(33.2,55),(38,55)]
beat=60/116
for (a,f),(b,_) in zip(roots,roots[1:]):
    n=int((b-a)*SR);q=np.arange(n)/SR;env=np.minimum(1,q/.05)*np.minimum(1,(q[-1]-q)/.08+1e-3)
    add((np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*2*f*q)+.15*np.sin(2*np.pi*3.01*f*q))*env,a,.2)
k=0
while k*beat/2<37.5:
    at=k*beat/2;f=[r[1] for r in roots if r[0]<=at+.01][-1]
    dark=20<=at<27
    m=[0,7,12,15,12,7,19,15][k%8];q=np.arange(int(.5*SR))/SR;ff=f*4*2**(m/12)
    pl=np.sin(2*np.pi*ff*q+1.5*np.exp(-q*14)*np.sin(2*np.pi*2*ff*q))*np.exp(-q*8)
    add(pl,at,.045 if dark else .1,.4 if k%2 else -.4);add(pl,at+beat*.75,.03,-.4 if k%2 else .4)
    if k%2==0:
        q=np.arange(int(.3*SR))/SR;kick=np.sin(2*np.pi*(45*q+90*(1-np.exp(-q*30))/30*1.0))*np.exp(-q*11)
        add(kick,at,.22 if dark else .42)
    elif not dark and at>3.6:
        h=np.random.default_rng(k).standard_normal(int(.05*SR));h=np.diff(h,prepend=0)*np.exp(-np.arange(len(h))/SR*90);add(h,at,.035)
    k+=1
for j,x in enumerate(T):   # whoosh into boom
    n=int(.7*SR);q=np.linspace(0,1,n);add(band(n,300,3500,20+j)*q**2.5*np.minimum(1,(1-q)*12),x-.62,.4)
    q=np.arange(int(1.6*SR))/SR;add(np.sin(2*np.pi*(34*q+70*(1-np.exp(-q*9))/9))*np.exp(-q*3),x,.6)
for j,x in enumerate((14.2,16.4,18.3)):
    n=int(1.8*SR);q=np.arange(n)/SR;add(band(n,40,500,40+j)*np.exp(-q*2.4),x+.05,.55,.3*(-1)**j)
    n=int(.15*SR);q=np.arange(n)/SR;add(band(n,1500,9000,50+j)*np.exp(-q*30),x,.3)
for x in np.arange(0,0):
    q=np.arange(int(.1*SR))/SR;add(np.sin(2*np.pi*1350*q)*np.minimum(1,(.1-q)*60),x,.05*(1-(x-14.3)/5),.4)
o=np.stack([L,R],1);o*=np.minimum(1,(D-t)/.25)[:,None];o=np.tanh(o*1.25);o*=.89/np.abs(o).max()
f=wave.open('musique.wav','wb');f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((o*32767).astype('<i2').tobytes());f.close()

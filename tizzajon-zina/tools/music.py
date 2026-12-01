import numpy as np, wave
SR=44100; BPM=84; beat=60/BPM; DUR=50.0
N=int(SR*DUR); out=np.zeros((N,2))
rng=np.random.default_rng(7)
def note(f,t0,d,amp,kind="piano",pan=0.0):
    i0=int(t0*SR); n=int(d*SR)
    if i0>=N: return
    n=min(n,N-i0); t=np.arange(n)/SR
    if kind=="piano":
        w=(np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*3)+.12*np.sin(2*np.pi*3*f*t)*np.exp(-t*5))
        env=np.exp(-t*2.2)*(1-np.exp(-t*400))
    else:  # soft pad
        w=sum(np.sin(2*np.pi*f*(1+dt)*t) for dt in (-.003,0,.003))/3
        a=min(.8,d/3); env=np.minimum(1,t/a)*np.minimum(1,(d-t)/a)
    s=w*env*amp
    out[i0:i0+n,0]+=s*(1-pan)/1.0; out[i0:i0+n,1]+=s*(1+pan)/1.0
mf=lambda m: 440*2**((m-69)/12)
# I – V – vi – IV in C major (calm, warm)
chords=[[48,55,60,64],[43,55,59,62],[45,57,60,64],[41,53,57,60]]
arps=[[72,76,79,76],[71,74,79,74],[72,76,81,76],[69,72,77,72]]
bar=4*beat; t=0.0; k=0
while t<DUR:
    c=chords[k%4]; a=arps[k%4]
    for m in c[1:]: note(mf(m),t,bar*1.02,.05,"pad")
    note(mf(c[0]),t,bar,.09,"piano",-.1)
    if k>=1:
        for j in range(8):
            m=a[j%4]; note(mf(m),t+j*beat/2,beat*1.5,.045*(1 if j%2==0 else .75),"piano",.3*((-1)**j))
    t+=bar; k+=1
# gentle fades
fi=int(1.5*SR); fo=int(3.0*SR)
out[:fi]*=np.linspace(0,1,fi)[:,None]; out[-fo:]*=np.linspace(1,0,fo)[:,None]
# simple one-pole low-pass for softness
a=.35
for ch in range(2):
    y=np.copy(out[:,ch]); 
    for i in range(1,N): y[i]=y[i-1]+a*(out[i,ch]-y[i-1])
    out[:,ch]=y
out/=np.max(np.abs(out))*1.12
w=wave.open(f"{__import__('sys').argv[1]}",'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close()

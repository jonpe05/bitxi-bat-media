# Musica nueva del video 02 (desde la parte 3): guitarra, contrabajo y escobillas. Se activa con: import musica2
import numpy as np,audio
try: from scipy.signal import lfilter,fftconvolve
except ImportError:
    import subprocess,sys;subprocess.run([sys.executable,'-m','pip','install','-q','--break-system-packages','scipy'],check=True);from scipy.signal import lfilter,fftconvolve
sr=48000;B=.625;BAR=4*B;_C={}                          # 96 pulsaciones por minuto
hz=lambda m:440*2**((m-69)/12)
def cuerda(m,d,br,g=.996):                             # cuerda pulsada (Karplus-Strong)
    k=(m,round(d,2),br,g)
    if k not in _C:
        n=int(d*sr);P=sr/hz(m)-1;N=int(P);f=P-N;r=np.random.default_rng(m);x=np.zeros(n);e=audio.lp(r.uniform(-1,1,N+400),br)[200:200+N];q=max(2,int(N*.18));e=e-np.roll(e,q);x[:N]=e/np.abs(e).max()
        a=np.zeros(N+4);a[0]=1;a[N:N+4]-=g*np.convolve([1-f,f],[.25,.5,.25]);y=lfilter([1],a,x);k2=int(.05*sr);y[-k2:]*=np.linspace(1,0,k2);_C[k]=y-y.mean()
    return _C[k]
# bajo, notas de la guitarra (de grave a aguda)
AC=dict(G=(43,(55,59,62,67)),Em=(40,(52,59,64,67)),Am=(45,(57,60,64,67)),D=(38,(54,57,60,66)),C=(36,(55,60,64,67)),Bm=(47,(54,59,62,69)),E=(40,(56,59,62,68)),Cm=(36,(55,60,63,67)),F=(41,(53,57,60,65)))
MO=dict(alegre=(('G','Em','Am','D','G','E','Am','D'),1),curioso=(('Am','D','Bm','E','Am','D','G','G'),.85),sereno=(('G','C','G','C','Am','D','G','G'),.75),serio=(('Em','Am','Em','Bm'),.7),misterio=(('Em','C','Am','Bm'),.6))
ME={'alegre':[(0,71,1),(1.5,74,.5),(2,76,1.5),(4,74,1),(5.5,71,.5),(6,67,1.8),(8,69,1),(9.5,72,.5),(10,76,1.5),(12,74,1),(13,72,1),(14,69,1.8)],'curioso':[(1,72,.8),(2,76,1.6),(5,74,.8),(6,72,1.6),(9,71,.8),(10,74,1.6),(13,71,.8),(14,68,1.6)]}
def musica(s,a,b,modo):
    if modo=='nada' or b-a<1: return
    pr,viv=MO[modo];N=int((b-a+1.5)*sr);o=np.zeros(N);r=np.random.default_rng(int(a*10)+7)
    def put(x,t,g):
        i=int((t-a)*sr)
        if 0<=i<N and t<b-.25: n=min(len(x),N-i);o[i:i+n]+=x[:n]*g
    k0=int(np.floor(a/BAR))
    for k in range(k0,int(np.ceil(b/BAR))+1):
        T=k*BAR;ba,gu=AC[pr[(k-k0)%len(pr)]];h=lambda:r.normal(0,.006);v=lambda:r.uniform(.85,1.1)
        q=5 if ba<40 else 0;q=7 if q else -5 if ba>44 else 7;put(cuerda(ba,2.0,900,.997),T+h(),1.0)
        if viv>.7: put(cuerda(ba+q,1.0,800,.995),T+2*B+h(),.75)
        if viv>.8: P=((.5,1),(1,3),(1.5,2),(2.5,1),(3,3),(3.5,2)) if (k-k0)%2==0 else ((0,0),(1,2),(1.5,3),(2,1),(3,2),(3.5,3))
        else: P=((.5,1),(1.5,2),(2.5,3))
        for t,j in P: put(cuerda(gu[j],1.9,3000),T+t*B+(.03 if t%1 else 0)+h(),.5*v())
        if modo=='alegre':
            for j in(1,2): put(cuerda(gu[j],.5,2200,.98),T+1*B+h(),.22);put(cuerda(gu[j],.5,2200,.98),T+3*B+h(),.22)
        if viv>.8:                                      # escobillas
            for t in(1,3): n=int(.16*sr);x=audio.bp(r.normal(0,1,n+800),1800,6500)[400:400+n]*np.exp(-np.arange(n)/sr*26)*np.minimum(1,np.arange(n)/300);put(x/np.abs(x).max(),T+t*B+h(),.09*viv)
    if modo in ME:                                      # melodia: suena 4 compases y calla otros 4
        for k in range(k0,int(np.ceil(b/BAR)),8):
            for t,m,d in ME[modo]: put(cuerda(m,1.6,3800,.9965),k*BAR+t*B+r.normal(0,.008),.62)
    n=int(.9*sr);w=np.random.default_rng(1).normal(0,1,n)*np.exp(-np.arange(n)/sr*6.5);w=audio.lp(w,2600);w/=np.sqrt((w**2).sum());o=o+.16*fftconvolve(o,w)[:N]
    t=np.arange(N)/sr;o*=np.minimum(1,t/.06)*np.clip((b-a+1.2-t)/1.2,0,1);o=audio.lp(o,5200);o*=.030*(.75+.25*viv)/(o.std()+1e-9);s.add(o,a)
audio.Mix.musica=musica

# Vídeo 03: angulas, anguilas y mar. Se importa en cada parte: from peces import *
from decor import *
def _cuerpo(L,t,w,amp,sp,on):
    A=[];B=[];M=[]
    for i in range(41):
        s=i/40;px=L/2-s*L;py=amp*math.sin(s*on-t*sp)*(.18+.82*s);h=w*min(1,(s/.07+.12)**.5)*(1-.8*s**2.2);A.append((px,py-h));B.append((px,py+h));M.append((px,py,h))
    return A,B,M
def angula(c,x,y,L=300,t=0,rot=0,dirn=1,a=1,cl='paper',ojos=1,amp=None,on=7):   # cria transparente; cabeza a la derecha
    c.save();c.translate(x,y);c.rotate(rot);c.scale(dirn,1);w=L*.032;A,B,M=_cuerpo(L,t,w,L*.05 if amp is None else amp,5,on)
    poly(c,A+B[::-1],P(cl,.5*a));poly(c,A+B[::-1],P(cl,.75*a,max(1.5,L*.005)))
    q=skia.Path();q.moveTo(*M[4][:2]);[q.lineTo(m[0],m[1]) for m in M[5:38]];c.drawPath(q,P('#8a7a5c' if cl=='paper' else cl,.6*a,max(1.2,L*.007)));c.drawCircle(M[6][0],M[6][1]+w*.3,w*.3,P('red',.85*a))
    if ojos: c.drawCircle(M[2][0],M[2][1]-w*.15,w*.42,P('ink',a));c.drawCircle(M[2][0]+w*.12,M[2][1]-w*.3,w*.12,P('paper',a))
    c.restore()
def anguila(c,x,y,L=700,t=0,rot=0,dirn=1,a=1,cl='#4A4F32',cl2='#A89A5E',amp=None,on=7,sp=3):   # adulta; cabeza a la derecha
    c.save();c.translate(x,y);c.rotate(rot);c.scale(dirn,1);w=L*.04;A,B,M=_cuerpo(L,t,w,L*.06 if amp is None else amp,sp,on)
    F=[(m[0],m[1]-m[2]-w*.5*min(1,max(0,(i-11)/6))) for i,m in enumerate(M)];G=[(m[0],m[1]+m[2]+w*.4*min(1,max(0,(i-16)/6))) for i,m in enumerate(M)]
    poly(c,F[11:]+G[16:][::-1]+[M[14][:2]],P(mix(cl,'ink',.35),a));poly(c,A+B[::-1],P(cl,a));poly(c,[(m[0],m[1]+m[2]*.25) for m in M]+B[::-1],P(cl2,a))
    hx,hy,hh=M[5];c.save();c.translate(hx,hy+hh*.2);c.rotate(20);oval(c,-w*1.1,-w*.35,w*1.2,w*.7,P(mix(cl,'ink',.35),a));c.restore()
    ex,ey=M[2][:2];c.drawCircle(ex,ey-w*.35,w*.26,P('amber',a));c.drawCircle(ex+w*.04,ey-w*.35,w*.14,P('ink',a));c.drawLine(L/2-w*.05,M[0][1]+w*.2,ex-w*.3,ey+w*.3,P('ink',.7*a,max(2,w*.1)));c.restore()
def hondo(c,t,luz=1,arriba='#27505A',abajo='#0B161D'):      # bajo el mar
    grad(c,arriba,abajo);r=random.Random(3)
    for i in range(6): x=140+i*330+math.sin(t*.3+i)*40;poly(c,[(x,-10),(x+110,-10),(x-120,1090),(x-380,1090)],P('paper',.045*luz))
    for i in range(70): x=(r.uniform(0,W)+t*r.uniform(4,14))%W;y=(r.uniform(0,H)-t*r.uniform(5,22))%H;c.drawCircle(x,y,r.uniform(1.5,5),P('paper',r.uniform(.1,.35)))
def rio(c,t,y=760,cl='#2F5560'):                            # agua en corte, tapa lo de debajo de y
    q=skia.Path();q.moveTo(-20,1100);q.lineTo(-20,y);[q.lineTo(i*40,y+math.sin(i*.5+t*2)*6) for i in range(50)];q.lineTo(1960,1100);q.close();c.drawPath(q,P(cl))
    r=random.Random(9)
    for i in range(40): yy=r.uniform(y+30,1070);x=(r.uniform(0,W)+t*r.uniform(30,70))%(W+200)-100;rect(c,x,yy,r.uniform(40,150),3,P('paper',.13))
    for i in range(14): x=60+i*140;[c.drawLine(x+k*16,1090,x+k*20+math.sin(t*1.5+i+k)*14,1090-r.uniform(50,120),P('#4F7A55',.8,9)) for k in(-1,0,1)]
def moneda(c,x,y,r=34): c.drawCircle(x+3,y+5,r,P('ink',.3));c.drawCircle(x,y,r,P('#C98A2B'));c.drawCircle(x,y,r*.82,P('amber'));text(c,'€',x,y+r*.52,r*1.3,'#8a5a1c',align='c')
def equis(c,x,y,r,a,cl='red',w=26):
    if a>0: k=min(1,a*2);c.drawLine(x-r,y-r,x-r+2*r*k,y-r+2*r*k,P(cl,1,w));a>.5 and c.drawLine(x+r,y-r,x+r-2*r*(a*2-1),y-r+2*r*(a*2-1),P(cl,1,w))
def sello(c,s,x,y,z,a,cl='red',rot=-8):
    if a<=0 or not RELOJ.texto: return
    c.save();c.translate(x,y);c.rotate(rot);k=1+(1-ease(a))*.8;c.scale(k,k);w=ancho(s,z);c.drawRect(skia.Rect.MakeXYWH(-w/2-34,-z*.75,w+68,z*1.5),P(cl,a,9));text(c,s,0,z*.38,z,cl,a=a,align='c');c.restore()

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
# ---- añadido en la parte 2
def larva(c,x,y,L=400,t=0,rot=0,dirn=1,a=1,m=0,cl='paper'):   # larva con forma de hoja; cabeza a la derecha; m=1 ya es angula
    n=36;w0=L*(.15*(1-m)+.03*m);A=[];B=[];M=[]
    for i in range(n+1):
        s=i/n;px=L/2-s*L;hoja=math.sin(math.pi*min(1,s*.97+.03))**.75;tubo=min(1,(s/.07+.12)**.5)*(1-.8*s**2.2);h=w0*(hoja*(1-m)+tubo*m)+L*.004;py=L*(.022+.03*m)*math.sin(s*(5+2*m)-t*3)*(.25+.75*s);A.append((px,py-h));B.append((px,py+h));M.append((px,py,h))
    c.save();c.translate(x,y);c.rotate(rot);c.scale(dirn,1);poly(c,A+B[::-1],P(cl,.36*a));z=max(1,L*.0035)
    if m<.95:
        for i in range(4,n-1): px,py,h=M[i];q=skia.Path();q.moveTo(px-L*.012,py-h*.86);q.lineTo(px+L*.012,py);q.lineTo(px-L*.012,py+h*.86);c.drawPath(q,P(cl,.42*a*(1-m),z))
    poly(c,A+B[::-1],P(cl,.85*a,max(1.5,L*.005)));q=skia.Path();q.moveTo(*M[2][:2]);[q.lineTo(*k[:2]) for k in M[3:n]];c.drawPath(q,P(cl,.75*a,max(1.2,L*.006)))
    r=max(2,L*.0125);c.drawCircle(M[1][0]-r*.3,M[1][1]-r*.2,r,P('ink',a));c.drawCircle(M[1][0],M[1][1]-r*.5,r*.32,P('paper',a));c.restore()
def vapor(c,x,y,s,t,dirn=1):                                  # barco de vapor de 1900; linea de flotacion en y; mira a la derecha
    c.save();c.translate(x,y+math.sin(t*1.1)*5);c.scale(s*dirn,s);c.rotate(math.sin(t*.8)*1.2)
    for i in range(7): f=(t*.35+i/7)%1;c.drawCircle(-20-230*f,-250-110*f,16+44*f,P('grey',.5*(1-f)))
    c.drawLine(120,-60,120,-330,P('wood',1,9));c.drawLine(-150,-60,-150,-280,P('wood',1,9));c.drawLine(120,-320,236,-70,P('ink',.7,3));c.drawLine(120,-320,-150,-272,P('ink',.7,3));c.drawLine(-150,-272,-232,-66,P('ink',.7,3))
    rect(c,-90,-130,180,80,P('paper'));rect(c,-90,-130,180,14,P('stone2'));[c.drawCircle(q,-88,11,P('sea')) for q in(-60,-20,20,60)];rect(c,-44,-240,50,112,P('red'));rect(c,-44,-240,50,24,P('ink'));rect(c,40,-176,44,48,P('paper'));rect(c,48,-166,28,18,P('sea'))
    poly(c,[(-240,-66),(-170,-52),(170,-52),(262,-82),(206,42),(-196,42)],P('ink'));poly(c,[(-236,-52),(-170,-40),(172,-40),(252,-66),(248,-54),(172,-28),(-170,-28),(-230,-40)],P('paper'));poly(c,[(-206,20),(216,20),(206,42),(-196,42)],P('red'));c.restore()
_TI=[[(-120,75),(-80,73),(-64,60),(-56,52),(-59,50),(-66,50),(-65,47),(-60,46),(-65,43.5),(-70,43.5),(-70,41.5),(-74,40.5),(-76,37),(-76,35),(-81,31.5),(-80,27),(-80.5,25.2),(-82,27),(-84,30),(-90,29.5),(-97,28),(-97.5,22),(-95,18.5),(-91,18.7),(-90,21),(-87,21.5),(-88,16),(-83,15),(-83,10),(-80,9),(-77,8.5),(-75,11),(-71,12),(-62,10.5),(-52,5),(-44,-2),(-35,-6),(-35,-20),(-120,-20)],
 [(-59,47.6),(-55.5,51.5),(-53,47),(-56,47)],[(-85,22),(-82,23),(-75,20.5),(-77,20)],[(-74,18.5),(-72,19.9),(-68.5,18.6),(-71,17.8)],[(-45,60),(-53,66),(-54,75),(-20,75),(-24,69),(-40,65)],[(-24,65.5),(-22,64),(-18.5,63.4),(-14,65),(-16,66.4),(-22,66.3)],[(-10,52),(-6.3,52.2),(-6,54.5),(-7.5,55.3),(-10,54)],
 [(-5.5,50),(1.3,51.2),(1.7,52.7),(0,53.5),(-2,56),(-2,57.6),(-4,58.6),(-5.5,58),(-5.5,56),(-3,54.5),(-4.7,53),(-5,51.8),(-3,51.4)],[(5,59),(7,58),(11,59),(12.5,56),(17,58),(18,61),(24,66),(40,66),(40,75),(15,70),(8,63.5),(5,61.5)],
 [(-9.3,43),(-1.5,43.4),(-1.2,46),(-4.7,48.3),(-1.5,48.7),(1.6,50.5),(4,52),(8,54),(8,57),(10.5,57.5),(10.5,54.5),(14,54),(20,54.5),(25,60),(40,60),(40,41),(28,41),(23,37),(19,41),(13,45.5),(18,40),(16,38),(10,44),(3,43),(0,40),(-2,37),(-5.5,36),(-9,37),(-9.4,39)],
 [(-6,35.8),(-9.8,31),(-13,27.8),(-17,21),(-17.3,14.7),(-13,9),(-8,4.5),(10,4),(10,-20),(40,-20),(40,31),(20,31),(10,34),(10.5,37),(-2,35)]]
SARG=(-62,27);EURO=(-6,46);RUTA=(-40,46)
class Atl:                                                     # mapa del Atlantico: m=Atl(z=25);m.draw(c);m(lon,lat) da el punto en pantalla
    def __init__(s,z=25,lon=-37,lat=38): s.z,s.lon,s.lat=z,lon,lat
    def __call__(s,p): return 960+(p[0]-s.lon)*.78*s.z,540-(p[1]-s.lat)*s.z
    def draw(s,c,alga=0):
        c.drawPaint(P('#3B585C'));T=[[s(p) for p in q] for q in _TI]
        for q in range(-100,41,20): x=s((q,0))[0];c.drawLine(x,0,x,H,P('paper',.07,2))
        for q in range(-20,81,10): y=s((0,q))[1];c.drawLine(0,y,W,y,P('paper',.07,2))
        if alga>0:
            r=random.Random(7);x,y=s(SARG);k=s.z/25;oval(c,x-250*k,y-105*k,500*k,210*k,P('#8A8A3C',.4*alga))
            for i in range(46): a=r.uniform(0,6.28);d=r.uniform(0,1)**.5;c.drawCircle(x+235*k*d*math.cos(a),y+95*k*d*math.sin(a),r.uniform(3,8)*k,P('#C2A548',.85*alga))
        [poly(c,q,P('#5E7F7F',1,16)) for q in T];[poly(c,q,P('sand')) for q in T]
    def ruta(s,a,b,m,k):                                       # punto de la curva a-m-b en k (0..1) y su angulo
        a,b,m=s(a),s(b),s(m);f=lambda k:[(1-k)**2*a[i]+2*k*(1-k)*m[i]+k*k*b[i] for i in(0,1)];p,q=f(k),f(min(1,k+.02)) if k<.98 else f(1);o=f(max(0,k-.02));return p[0],p[1],math.degrees(math.atan2(q[1]-o[1],q[0]-o[0]))
    def punto(s,c,p,name,a,z=60,side=1,dy=0,cl='red'):
        if a>0: x,y=s(p);c.drawCircle(x,y,20*a,P('ink'));c.drawCircle(x,y,12*a,P(cl));label(c,name,x+50 if side>0 else x-ancho(name,z)-50,y+z*.36+dy,z,a)
# ---- añadido en la parte 3
def lomas(c,ys=((560,'#121c1e'),(680,'#0e1617')),dx=0):       # montes en silueta
    for y,cl in ys: q=skia.Path();q.moveTo(-60,1100);q.lineTo(-60,y);[q.quadTo(i*320+160+dx,y-110,i*320+320+dx,y+10) for i in range(-1,8)];q.lineTo(2300,1100);q.close();c.drawPath(q,P(cl))
def cielo(c,n=90,arriba='#07090C',abajo='#1C2730'):           # noche con estrellas
    grad(c,arriba,abajo,0,760);r=random.Random(4);[c.drawCircle(r.uniform(-40,W+40),r.uniform(-20,420),r.uniform(1,2.8),P('paper',.5)) for _ in range(n)]
def farol(c,x,y,s=1,luz=1):                                   # cuelga de (x,y)
    if luz>0: glow(c,x,y+100*s,430*s*luz,.5*luz)
    c.save();c.translate(x,y);c.scale(s,s);c.drawCircle(0,14,14,P('ink',1,5));poly(c,[(-22,28),(22,28),(38,56),(-38,56)],P('ink'));rrect(c,-34,54,68,96,6,P('ink'));rrect(c,-25,62,50,78,5,P(mix('night2','amber',luz)));luz>0 and oval(c,-8,84,16,40,P('paper',luz));c.drawLine(0,60,0,144,P('ink',.7,4));rect(c,-42,146,84,14,P('ink'));c.restore()
def cedazo(c,x,y,s=1,carga=0,t=0):                            # aro con red, visto de lado; centro en (x,y)
    c.save();c.translate(x,y);c.scale(s,s);oval(c,-150,-48,300,96,P('wood'));oval(c,-132,-37,264,74,P('stone2'));[c.drawLine(-120+i*24,-34*(1-((i-5)/6)**2)**.5,-120+i*24,34*(1-((i-5)/6)**2)**.5,P('wood',.55,3)) for i in range(11)];[c.drawLine(-125,q,125,q,P('wood',.4,3)) for q in(-16,0,16)]
    [angula(c,-60+(i%4)*40,-14+(i//4)*16,120,t*2+i,(-1)**i*9,(-1)**i,min(1,carga)) for i in range(int(12*carga+.01))];q=skia.Path();q.moveTo(-150,0);q.cubicTo(-145,66,145,66,150,0);q.lineTo(150,22);q.cubicTo(145,92,-145,92,-150,22);q.close();c.drawPath(q,P('#5a4030'));c.restore()
def angulero(c,x,y,s=1,t=0,dirn=-1,luz=1,ph=0,k=2):           # pescador con farol y cedazo; pies en (x,y); s=1 mide 280
    c.save();c.translate(x,y);c.scale(-dirn*s,s);vecino(c,0,0,1,k,ph,-1);b=math.sin(t*1.6)*4;c.drawLine(-28,-172,-155,-160,P('wood',1,7));farol(c,-155,-162,.52,luz);c.drawLine(-22,-144,-190,-6+b,P('wood',1,7));cedazo(c,-238,-2+b,.42);c.restore()
def monton(c,x,y,w,h,n,t=0,sd=1):                             # montón de angulas; base en y
    q=skia.Path();q.moveTo(x-w/2,y);q.cubicTo(x-w*.3,y-h*1.25,x+w*.3,y-h*1.25,x+w/2,y);q.close();c.save();c.drawPath(q,P('#B9B7A6'));c.clipPath(q,skia.ClipOp.kIntersect,True);r=random.Random(sd)
    for i in range(n): f=r.uniform(-.5,.5);angula(c,x+f*w,y-r.uniform(0,1)*h*(1-(2*f)**2),r.uniform(.2,.3)*max(w,300),t*.6+i,r.uniform(-28,28),(-1)**i,1,'paper' if i%3 else '#D9D5C2')
    c.restore()
def cazuela(c,x,y,s=1,t=0,aceite=1,ajo=1,guin=1,ang=1):       # cazuela de barro desde arriba
    c.save();c.translate(x,y);c.scale(s,s);c.drawCircle(12,22,330,P('ink',.35));rrect(c,-392,-46,784,92,40,P('#7E3F24'));c.drawCircle(0,0,330,P('#9C4F2C'));c.drawCircle(0,0,296,P('#6B3420'));c.drawCircle(0,0,284,P('#8A4527'));c.drawCircle(0,0,280*ease(aceite),P('#D9A441',.85))
    c.save();o=skia.Path();o.addCircle(0,0,276);c.clipPath(o,skia.ClipOp.kIntersect,True);r=random.Random(8)
    for i in range(int(70*ang)): a=r.uniform(0,6.28);d=230*r.uniform(0,1)**.5;angula(c,d*math.cos(a),d*math.sin(a),190,i,r.uniform(0,360),1,1,'paper',1,16)
    c.restore();r=random.Random(5)
    for i in range(9): a=i*.7+.3;d=95+(i%3)*68;ajo>i/9 and (oval(c,d*math.cos(a)-25,d*math.sin(a)-17,50,34,P('#C9A55A')),oval(c,d*math.cos(a)-20,d*math.sin(a)-13,40,25,P('#F1E2B4')))
    for i in range(8): a=i*.8;d=60+(i%3)*80;guin>i/8 and (c.drawCircle(d*math.cos(a),d*math.sin(a),17,P('red',1,9)))
    c.restore()
# ---- añadido en la parte 4
def camino(c,pts,k,cl='red',w=9):
    if k<=0: return
    q=skia.Path();q.moveTo(*pts[0]);q.quadTo(*pts[1],*pts[2]);m=skia.PathMeasure(q,False);L=m.getLength();d=0
    while d<L*k: o=skia.Path();m.getSegment(d,min(d+30,L*k),o,True);c.drawPath(o,P(cl,1,w));d+=52
    return m.getPosTan(L*k)
def falsa(c,x,y,L=300,rot=0,t=0,on=7,a=1):               # imitación: tira blanca de lomo gris, sin ojos
    c.save();c.translate(x,y);c.rotate(rot);w=L*.03;q=skia.Path();q.moveTo(-L/2,math.sin(-t)*L*.04)
    for i in range(1,31): s=i/30;q.lineTo(-L/2+s*L,L*.05*math.sin(s*on-t))
    c.drawPath(q,P('#EFEADB',a,w*2));c.save();c.translate(0,-w*.5);c.drawPath(q,P('#8F9292',a,w*.75));c.restore();c.restore()
def plato(c,x,y,s=1,falsas=1,n=60):                      # cazuela con la imitación
    c.save();c.translate(x,y);c.scale(s,s);cazuela(c,0,0,1,0,1,0,0,0);c.save();o=skia.Path();o.addCircle(0,0,274);c.clipPath(o,skia.ClipOp.kIntersect,True);r=random.Random(8)
    for i in range(n): a=r.uniform(0,6.28);d=230*r.uniform(0,1)**.5;falsa(c,d*math.cos(a),d*math.sin(a),190,r.uniform(0,360),i)
    c.restore();[(oval(c,d*math.cos(a)-25,d*math.sin(a)-17,50,34,P('#C9A55A')),oval(c,d*math.cos(a)-20,d*math.sin(a)-13,40,25,P('#F1E2B4'))) for a,d in((.3,95),(1.5,163),(2.9,150),(4.2,170),(5.4,120))];[c.drawCircle(d*math.cos(a),d*math.sin(a),17,P('red',1,9)) for a,d in((.9,190),(2.2,90),(3.5,200),(4.8,80),(5.9,205))];c.restore()
def lado(c,x,y,s=1,t=0):                                 # cazuela de perfil
    c.save();c.translate(x,y);c.scale(s,s);q=skia.Path();q.moveTo(-100,-44);q.quadTo(0,-92,100,-44);q.close();c.drawPath(q,P('#D8D4C4'));[falsa(c,-50+i*34,-54-(i%2)*7,80,(-1)**i*8,i) for i in range(4)];q=skia.Path();q.moveTo(-116,-48);q.lineTo(116,-48);q.cubicTo(106,0,64,0,54,0);q.lineTo(-54,0);q.cubicTo(-64,0,-106,0,-116,-48);q.close();c.drawPath(q,P('#9C4F2C'));smoke(c,0,-84,t,.45,'paper',.22,5);c.restore()
def avion(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);poly(c,[(-120,-8),(-168,-74),(-134,-74),(-76,-10)],P('red'));rrect(c,-150,-26,300,52,26,P('paper'));poly(c,[(20,4),(-60,84),(-22,84),(76,4)],P('stone2'));[c.drawCircle(-80+i*30,-6,6,P('sea')) for i in range(6)];poly(c,[(118,-18),(142,-6),(112,-4)],P('ink'));c.restore()
def interior(c,t): img(c,PARED);vel(c,.12);rect(c,-60,960,2040,220,P('#4d3827'));rect(c,-60,956,2040,10,P('#6d4b30'))
def conta(c,x,y,s,d=1,br=0,ph=0,k=0,pelo='#2b221e'):          # hombre de pelo corto, sin mochila
    a,b=GC[k%6];c.save();c.translate(x,y);c.scale(s*d,s)
    for q in(-1,1): c.drawLine(0,-122,q*4,-8,P(b,1,21));c.drawLine(q*6-2,-4,q*6+16,-4,P('paper',1,10))
    rrect(c,-27,-218,50,108,14,P(a));oval(c,-14,-262,34,40,P('skin'));q=skia.Path();q.moveTo(-16,-236);q.cubicTo(-26,-276,24,-280,21,-252);q.quadTo(4,-256,-4,-246);q.lineTo(-8,-232);q.close();c.drawPath(q,P(pelo))
    if br: c.drawLine(-2,-202,26,-202-20*br,P(a,1,16));c.drawLine(26,-202-20*br,44,-202-70*br,P(a,1,14));c.drawCircle(46,-206-74*br,7,P('skin'))
    else: c.drawLine(-2,-202,-4,-160,P(a,1,16));c.drawLine(-4,-160,8,-128,P(a,1,14));c.drawCircle(9,-124,7,P('skin'))
    c.restore()
def txoko(c,t,z=1,n=4,arr=0):                              # comedor de una sociedad gastronómica
    c.save();cam(c,z,960,760);interior(c,t);rect(c,-60,120,2040,34,P('wood'));[(c.drawLine(x,150,x,200,P('ink',1,5)),oval(c,x-26,196,52,84,P('#8A3B24')),oval(c,x-20,204,20,60,P('#A95232'))) for x in range(150,560,90)];[(c.drawCircle(1450+i*170,340,78,P('wood')),c.drawCircle(1450+i*170,340,62,P('#8a6240')),c.drawCircle(1450+i*170,340,10,P('ink'))) for i in range(3)];rect(c,1330,416,560,20,P('wood'));[(c.drawLine(x,0,x,150,P('ink',1,5)),poly(c,[(x-60,190),(x-24,140),(x+24,140),(x+60,190)],P('red')),glow(c,x,220,420,.35)) for x in(700,1180)]
    [(gente(c,x,1000,2.05,k,0,d,None,arr) if i==1 else conta(c,x,1000,2.05,d,arr*(i==3),0,k,('#8f897c','','#2b221e','#6B3B32')[i])) for i,(x,k,d) in enumerate(((330,2,1),(700,4,1),(1210,0,-1),(1590,2,-1))[:n])];rect(c,120,770,1680,40,P('#7a5535'));rect(c,140,810,1640,300,P('#5a4030'));[(rrect(c,x-13,650,26,120,8,P('#2F5B3A')),rect(c,x-6,618,12,40,P('#2F5B3A'))) for x in(520,1400)];[(poly(c,[(x-20,700),(x+20,700),(x+12,770),(x-12,770)],P('paper',.5)),poly(c,[(x-16,730),(x+16,730),(x+12,768),(x-12,768)],P('#7E1F2B'))) for x in(440,840,1080,1480)];c.restore()

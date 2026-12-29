# Dibujos del video 04 (jai alai). Se usan con: from jai import *
from decor import *
import math, random
def R(v): return math.radians(v)
def linea_(c,pts,cl,w,a=1):
    q=skia.Path();q.moveTo(*pts[0]);[q.lineTo(*p) for p in pts[1:]];p=P(cl,a,w);p.setStrokeJoin(skia.Paint.kRound_Join);c.drawPath(q,p)
def pelota(c,x,y,r,giro=0):
    c.save();c.translate(x,y);c.rotate(giro)
    c.drawCircle(0,0,r,P('#E9DFC6'));q=skia.Path();q.addCircle(0,0,r);c.save();c.clipPath(q,True);c.drawCircle(r*.42,r*.42,r*1.05,P('#F6EFDC'));c.drawCircle(-r*.95,0,r*.95,P('#B9A67F',1,r*.07));c.drawCircle(r*.95,0,r*.95,P('#B9A67F',1,r*.07));c.restore();c.restore()
def golf(c,x,y,r):
    c.drawCircle(x,y,r,P('#DADAD2'));q=skia.Path();q.addCircle(x,y,r);c.save();c.clipPath(q,True);c.drawCircle(x-r*.2,y-r*.2,r,P('#F8F7F0'))
    for i in range(-4,5):
        for j in range(-4,5): c.drawCircle(x+(i+(j%2)*.5)*r*.27,y+j*r*.24,r*.075,P('#C9C8BE'))
    c.restore()
def estela(c,x,y,r,l,cl='amber',ang=0):                 # rastro detras de una pelota que va a la derecha
    c.save();c.translate(x,y);c.rotate(ang)
    for k,a in((1,.25),(.65,.4),(.35,.6)): poly(c,[(0,-r*k),(-l*(1.25-k*.4),0),(0,r*k)],P(cl,a))
    c.restore()
def cesta(c,x,y,s=1,ang=0,dirn=1):                       # mano en (x,y); la cesta sale hacia arriba y se curva
    c.save();c.translate(x,y);c.scale(s*dirn,s);c.rotate(ang)
    q=skia.Path();q.moveTo(-16,10);q.cubicTo(-52,-90,-20,-215,96,-262);q.cubicTo(112,-262,112,-244,100,-238);q.cubicTo(30,-190,14,-90,22,10);q.close()
    c.drawPath(q,P('#B98A4B'));c.save();c.clipPath(q,True)
    for i in range(17): c.drawLine(-70,-i*18+14,130,-i*18-22,P('#8E6330',1,4))
    c.restore()
    e=skia.Path();e.moveTo(-16,10);e.cubicTo(-52,-90,-20,-215,96,-262);c.drawPath(e,P('#7A5227',1,9));e=skia.Path();e.moveTo(22,10);e.cubicTo(14,-90,30,-190,100,-238);c.drawPath(e,P('#D9B06C',1,6))
    rrect(c,-19,-14,42,44,12,P('#6E3B22'));c.restore()
def casco(c,x,y,s=1,cl='red'):
    c.save();c.translate(x,y);c.scale(s,s);q=skia.Path();q.moveTo(-50,8);q.cubicTo(-56,-66,56,-66,50,8);q.lineTo(-50,8);q.close();c.drawPath(q,P(cl));c.save();c.clipPath(q,True);rect(c,-60,-70,48,90,P('ink',.16));c.restore();rrect(c,-54,2,118,13,6,P('ink',.85));c.restore()
def pelotari(c,x,y,s=1,brazo=-20,cl='red',dirn=1,ph=0,sil=None,cang=0,conc=True,paso=0):
    # pies en (x,y); s=1 mide unos 300 px; brazo: angulo del brazo (0 abajo, 90 delante, 180 arriba, -90 atras); cang: giro extra de la cesta
    F=lambda k:sil or k
    c.save();c.translate(x,y);c.scale(s*dirn,s);w=math.sin(ph)*34 if ph else paso
    linea_(c,[(-6,-142),(-14-w*.4,-72),(-26-w,-8)],F('#D8D2C0'),32);linea_(c,[(8,-142),(24+w*.5,-74),(22+w,-8)],F('#F4EFE0'),34)
    rrect(c,-48-w,-16,52,17,8,P(F('ink')));rrect(c,2+w,-16,54,17,8,P(F('ink')))
    linea_(c,[(-18,-222),(-40,-178),(-14,-150)],F('#C98F68'),17)
    q=skia.Path();q.moveTo(-34,-236);q.cubicTo(-20,-250,24,-250,34,-234);q.lineTo(28,-136);q.lineTo(-28,-136);q.close();c.drawPath(q,P(F(cl)));
    if not sil: poly(c,[(-34,-236),(-12,-245),(-10,-136),(-28,-136)],P('ink',.15));rect(c,-29,-148,58,14,P('#23231F'))
    rect(c,-9,-262,20,24,P(F('#C98F68')));c.drawCircle(3,-280,27,P(F('#DDA57C')))
    if conc: casco(c,2,-286,.62,F('red' if cl!='red' else 'blue'))
    else:
        q=skia.Path();q.moveTo(-25,-276);q.cubicTo(-30,-318,34,-318,29,-286);q.lineTo(-8,-292);q.close();c.drawPath(q,P(F('#3A2A1E')))
    a=R(brazo);ex,ey=16+math.sin(a)*46,-222+math.cos(a)*46;b=R(brazo+18);hx,hy=ex+math.sin(b)*44,ey+math.cos(b)*44
    if sil:
        L=c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(col(sil),skia.BlendMode.kSrcIn)));cesta(c,hx,hy,.72,180-brazo+cang);c.restore()
    else: cesta(c,hx,hy,.72,180-brazo+cang)
    linea_(c,[(16,-222),(ex,ey),(hx,hy)],F('#DDA57C'),19);linea_(c,[(12,-226),(16+math.sin(a)*22,-222+math.cos(a)*22)],F(cl),26)
    c.restore();return (x+s*dirn*hx,y+s*hy)
def _fr(c):                                              # cancha vista desde la grada: frontis a la derecha
    grad(c,'#163A2B','#24573F',0,760);rect(c,0,0,1920,120,P('#10231B'))
    for i in range(6): rrect(c,120+i*300,70,150,16,8,P('#FFF3C4'));glow(c,195+i*300,80,170,.22,'#FFF3C4')
    for i in range(10):
        x=1500-i*158;c.drawLine(x,150,x,790,P('#EFE7D2',.35,5));text(c,str(i+1),x-14,762,34,'#EFE7D2',ANTON,.6,align='r')
    poly(c,[(1610,130),(1920,40),(1920,960),(1610,790)],P('#8C8B80'));poly(c,[(1610,130),(1920,40),(1920,90),(1610,170)],P('#A9A89C'))
    for i in range(1,6): c.drawLine(1610,130+i*110,1920,40+i*153,P('#6F6E65',1,3))
    for i in range(1,4): c.drawLine(1610+i*78,130-i*22,1610+i*78,790+i*43,P('#6F6E65',1,3))
    poly(c,[(1610,690),(1920,815),(1920,836),(1610,706)],P('red'))
    poly(c,[(0,790),(1610,790),(1920,960),(1920,1080),(0,1080)],P('#C9A877'));poly(c,[(0,790),(1610,790),(1660,818),(0,818)],P('ink',.13))
    for i in range(10): c.drawLine(1500-i*158,790,1560-i*170,1080,P('#A98654',.6,4))
FRONTON=cache(_fr)
def cabezas(c,y,n=26,s=1,t=0,cl='#0B1712',seed=1,anima=1):  # publico de espaldas
    r=random.Random(seed)
    for i in range(n):
        x=i*1960/n+r.uniform(-14,14);h=abs(math.sin(t*r.uniform(3,6)+i))*14*anima+r.uniform(0,26);c.drawCircle(x,y-h,30*s,P(cl));rrect(c,x-48*s,y-h+24*s,96*s,300,34*s,P(cl))
        if anima and r.random()<.22: linea_(c,[(x+36*s,y-h+40*s),(x+52*s,y-h-60*s-10*math.sin(t*5+i))],cl,17*s)
def grada(c,x,y,w,filas,lleno=1,t=0,seed=3,paso=44,r=15):  # gradas de frente, con gente
    rn=random.Random(seed);C=['#C4473A','#E8B04B','#F1E9D6','#5B8C6A','#6C8FB0','#D98E6A','#8A5A8C','#3F5F52']
    for f in range(filas):
        yy=y+f*paso;rect(c,x,yy+8,w,paso-10,P('#1B2B25' if f%2 else '#22362E'))
        for i in range(int(w/36)):
            q=rn.random();cc=rn.choice(C);k=rn.random();xx=x+18+i*36+(f%2)*9
            if xx>x+w-12: continue
            if q<lleno: b=abs(math.sin(t*(3+3*k)+i*2))*5;rrect(c,xx-r,yy-b,r*2,paso*.72,9,P(cc));c.drawCircle(xx,yy-b-r*.55,r*.72,P('#DDA57C' if k<.6 else '#9C6645'))
            else: rrect(c,xx-r*.9,yy+4,r*1.8,paso*.5,5,P('#33493F'))
USA=[(-124.7,48.4),(-123,49),(-95,49),(-94.6,48.7),(-92,48.3),(-89.6,48),(-92,46.7),(-88,47.4),(-84.8,46.5),(-87.5,45.4),(-87.8,43),(-87.4,41.7),(-86.3,42),(-86.3,44),(-84.8,45.8),(-83.3,45),(-82.5,43),(-83.3,41.8),(-81,41.8),(-79,42.8),(-79,43.3),(-76.3,43.5),(-75,45),(-71.5,45),(-70.3,46.3),(-69,47.4),(-67.8,47),(-67,44.8),(-70,43.7),(-70.8,42.5),(-70,41.7),(-71.4,41.4),(-74,40.6),(-74.5,39.3),(-75.5,38.5),(-76,37),(-75.6,35.3),(-78,33.9),(-81,32),(-81.4,30.5),(-80.5,28.3),(-80,26.8),(-80.3,25.3),(-81.2,25.2),(-82.7,27.7),(-82.8,29),(-84,30.1),(-85.3,29.7),(-87.5,30.3),(-89.5,30.2),(-89.2,29.1),(-91.5,29.4),(-94,29.6),(-97,28),(-97.3,26),(-99.2,26.5),(-101.3,29.7),(-103.2,29),(-104.8,30.5),(-106.5,31.8),(-111,31.3),(-114.8,32.5),(-117.1,32.5),(-118.5,34),(-120.6,34.6),(-122.4,37.3),(-124,40),(-124.3,43),(-124,46.3)]
NEWPORT=(-71.3,41.5);MIAMI=(-80.2,25.8)
FRONTONES=[NEWPORT,(-73.1,41.2),(-73,41.7),(-72.6,42),(-119.8,39.5),(-115.1,36.1),MIAMI,(-80.15,26.15),(-80.1,26.8),(-80.4,27.5),(-82.4,28),(-81.4,28.6),(-81.1,29.2),(-82.2,29.4),(-83,30.5),(-84.6,30.5)]
class Usa:                                               # mapa esquematico de Estados Unidos centrado en (lon,lat)
    def __init__(s,lon=-96,lat=38,k=31,cx=960,cy=560): s.a=(lon,lat,k,cx,cy)
    def p(s,q): a=s.a;return (a[3]+(q[0]-a[0])*.79*a[2],a[4]-(q[1]-a[1])*a[2])
    def draw(s,c):
        c.drawPaint(P('sea'));pts=[s.p(q) for q in USA]
        for i in range(12): c.drawLine(0,60+i*95,1920,60+i*95,P('paper',.05,3))
        c.save();c.translate(8,14);poly(c,pts,P('ink',.25));c.restore();poly(c,pts,P('#D9CDAF'));poly(c,pts,P('#8E7F5C',1,5))
    def bola(s,c,q,a,r=17):
        if a>0: x,y=s.p(q);k=a*(1+.35*math.sin(min(1,a)*3.14));c.drawCircle(x,y,r*1.5*k,P('red'));pelota(c,x,y,r*k)
def palmera(c,x,y,s=1,cl='#0B1420',t=0):
    c.save();c.translate(x,y);c.scale(s,s);linea_(c,[(0,0),(8,-150),(26,-300)],cl,17)
    for a in(-170,-135,-100,-70,-35,-5):
        a+=math.sin(t*1.3+a)*3;q=skia.Path();q.moveTo(26,-300);dx,dy=math.cos(R(a)),math.sin(R(a));q.quadTo(26+dx*80,-300+dy*80-45,26+dx*165,-300+dy*105+45);q.quadTo(26+dx*70,-300+dy*70-5,26,-300);c.drawPath(q,P(cl))
    c.restore()
def neon(c,s,x,y,size,cl='#FF5A78',a=1,align='c'):
    for w,k in((34,.10),(20,.16),(9,.35)): 
        f=skia.Font(ANTON,size);ww=f.measureText(s);xx=x-(ww/2 if align=='c' else 0);p=P(cl,k*a,w);p.setStrokeJoin(skia.Paint.kRound_Join);c.drawString(s,xx,y,f,p)
    text(c,s,x,y,size,'#FFF1EC' if a>.5 else '#5A4650',ANTON,1 if a>.5 else .55+.45*a,align=align)
def _mi(c):
    grad(c,'#141433','#7A2F5E',0,900);r=random.Random(5)
    for i in range(60): c.drawCircle(r.uniform(0,1920),r.uniform(0,380),r.uniform(1,3),P('paper',.6))
    for i in range(15):
        x=i*135-20;h=r.uniform(130,360);rect(c,x,900-h,122,h,P('#1B1B3A'))
        for a in range(4):
            for b in range(int(h/42)):
                if r.random()<.45: rect(c,x+14+a*26,900-h+18+b*40,14,20,P('amber',.75))
    rect(c,0,890,1920,190,P('#0E0E1F'))
MIAMIN=cache(_mi)
def edificio(c,x,y,s=1,on=1,letrero='JAI ALAI'):        # fronton americano de noche, base centrada en (x,y)
    c.save();c.translate(x,y);c.scale(s,s);rect(c,-430,-330,860,330,P('#E7D9BE'));rect(c,-430,-330,250,330,P('ink',.12));rect(c,-470,-360,940,40,P('#B4503F'));rect(c,-470,-110,940,24,P('#B4503F'))
    for i in range(7): rect(c,-390+i*118,-84,72,84,P('#2B3A46'));rect(c,-390+i*118,-84,72,84,P('amber',.65*on))
    rrect(c,-300,-310,600,180,18,P('#20182C'));neon(c,letrero,0,-168,138,'#FF5A78',on);c.restore()
def cruz(c,x,y,r,a,cl='red'):
    if a>0: k=min(1,a*2);c.drawLine(x-r,y-r,x-r+2*r*k,y-r+2*r*k,P(cl,1,r*.32));k=max(0,a*2-1);k>0 and c.drawLine(x+r,y-r,x+r-2*r*k,y-r+2*r*k,P(cl,1,r*.32))
def lluvia(c,t,a=.45,n=130):
    r=random.Random(9)
    for i in range(n): x=r.uniform(-100,2000);v=r.uniform(900,1400);y=(r.uniform(0,1200)+t*v)%1200-60;c.drawLine(x-y*.1,y,x-y*.1-7,y+46,P('#CFE0E6',a,3))

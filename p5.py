from tarta import *
import musica2
from p2 import lc,tx,pop_,fachada,persona59,nevera
from p3 import R,TOKB,ESTB
from p4 import cartel
BRONCE=skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.24,.40,.10,0,.05,.19,.33,.08,0,.03,.10,.18,.05,0,.01,0,0,0,1,0]))
def familiar(c,x,y,s,dirn=1,ph=0,brazo=0,pelo='#5a3a22',largo=0,del_='green',cam_='#EDE7D6'):
    """gente del bar de hoy: camisa y delantal, sin parecido con nadie"""
    c.save();c.translate(x,y-abs(math.sin(ph))*4*s);c.scale(s*dirn,s);sw=math.sin(ph)*17;M='#D8D0BA'
    for q in(-1,1): c.drawLine(0,-122,q*(sw*.8+5),-64,P('#2f3338',1,24));c.drawLine(q*(sw*.8+5),-64,q*(sw*1.6+7),-8,P('#2f3338',1,19));c.drawLine(q*(sw*1.6+7)-3,-4,q*(sw*1.6+7)+13,-4,P('ink',1,11))
    if largo: rrect(c,-29,-272,36,82,17,P(pelo))
    rrect(c,-31,-218,58,112,14,P(cam_));rrect(c,-27,-168,52,106,8,P(del_));rect(c,-13,-208,26,44,P(del_));rect(c,-27,-160,52,5,P('ink',.3))
    oval(c,-16,-264,37,44,P('skin'));c.drawCircle(1,-243,5,P('#d9a585'));q=skia.Path();q.moveTo(-18,-236);q.cubicTo(-27,-282,8,-286,22,-260);q.cubicTo(8,-264,-4,-258,-8,-244);q.lineTo(-10,-232);q.close();c.drawPath(q,P(pelo))
    if brazo: c.drawLine(0,-200,28,-200-20*brazo,P(M,1,17));c.drawLine(28,-200-20*brazo,46,-200-70*brazo,P(M,1,15));c.drawCircle(48,-204-74*brazo,8,P('skin'))
    else: c.drawLine(0,-200,-2-sw*.7,-160,P(M,1,17));c.drawLine(-2-sw*.7,-160,12-sw,-128,P(M,1,15));c.drawCircle(13-sw,-123,8,P('skin'))
    c.restore()
def sara(c,x,y,s,d=1,ph=0,b=0): familiar(c,x,y,s,d,ph,b,'#5a3a22',1)
def ismael(c,x,y,s,d=1,ph=0,b=0): familiar(c,x,y,s,d,ph,b,'#2b221e',0,'green','#CFE0E0')
def mikel(c,x,y,s,d=1,ph=0,b=0): familiar(c,x,y,s,d,ph,b,'#8f897c',0,'red')
def tartita(c,x,y,s,cl='#4E2614'): rect(c,x-21*s,y-26*s,42*s,26*s,P('#D9A052'));rect(c,x-22*s,y-15*s,44*s,15*s,P('#FFF8E6'));rect(c,x+6*s,y-26*s,15*s,26*s,P('#8F5F2C',.3));oval(c,x-22*s,y-37*s,44*s,21*s,P('#9A5A28'));oval(c,x-19*s,y-35*s,38*s,15*s,P(cl))
def choco(c,x,y,s,k=1):
    """tarta de chocolate con cobertura, nata y guindas"""
    c.save();c.translate(x,y);c.scale(s,s);oval(c,-215,-26,430,74,P('ink',.28));C,D='#6B3A22','#4A2414'
    rect(c,-180,-190,360,190,P(C));oval(c,-180,-34,360,68,P(C));rect(c,70,-190,110,200,P(D,.55));rect(c,-180,-104,360,20,P('#E9D3AE'));oval(c,-180,-118,360,60,P(C,0))
    p=skia.Path();p.moveTo(-184,-196);p.lineTo(184,-196)
    for i in range(8): X=184-i*46;L=[58,26,72,34,64,22,50,36][i];p.lineTo(X,-196+L);p.quadTo(X-15,-196+L+24,X-30,-196+L);p.lineTo(X-30,-168);p.lineTo(X-46,-168)
    p.close();c.drawPath(p,P('#2E140B'));oval(c,-184,-232,368,76,P('#2E140B'));oval(c,-150,-222,190,34,P('#5b2f1c'));oval(c,-120,-216,90,12,P('#A8693A',.6))
    for i in range(7):
        a=math.pi*2*i/7+.3;X,Y=138*math.cos(a),-196+24*math.sin(a);oval(c,X-26,Y-26,52,34,P('paper'));oval(c,X-16,Y-42,32,28,P('paper'));c.drawCircle(X,Y-44,13,P('red'));c.drawCircle(X-4,Y-48,4,P('paper',.7))
    c.restore()
def campana(c,x,y,s,g=0,a=1):
    c.save();c.translate(x,y);c.rotate(g);c.scale(s,s);q=skia.Path();q.moveTo(-250,0);q.cubicTo(-250,-350,250,-350,250,0);q.close();c.drawPath(q,P('#B9BFBE'));q=skia.Path();q.moveTo(90,0);q.cubicTo(160,-110,130,-230,60,-250);q.cubicTo(230,-220,250,-90,250,0);q.close();c.drawPath(q,P('#8d9594'));q=skia.Path();q.moveTo(-190,-50);q.cubicTo(-180,-150,-130,-200,-80,-220);c.drawPath(q,P('paper',.6,16));rrect(c,-270,-10,540,22,11,P('#D5DAD8'));c.drawCircle(0,-276,26,P('#D5DAD8'));c.restore()
def corona(c,x,y,s,g=0): c.save();c.translate(x,y);c.rotate(g);c.scale(s,s);poly(c,[(-70,0),(-86,-86),(-38,-44),(0,-104),(38,-44),(86,-86),(70,0)],P('amber'));rect(c,-70,-14,140,20,P('#B9822C'));[c.drawCircle(q,z,9,P('red')) for q,z in((-86,-90),(0,-108),(86,-90))];c.restore()
def tiendita(c,x,y,s): c.save();c.translate(x,y);c.scale(s,s);c.translate(-960,-1040);fachada(c);c.restore()
def llave(c,x,y,s,g): c.save();c.translate(x,y);c.rotate(g);c.scale(s,s);c.drawCircle(0,0,48,P('amber',1,24));rrect(c,46,-12,170,24,6,P('amber'));rect(c,160,8,18,40,P('amber'));rect(c,192,8,18,30,P('amber'));c.restore()
def instrumento(c,x,y,s,k,t,d=1):
    c.save();c.translate(x,y);c.scale(s*d,s)
    if k==0: c.save();c.translate(16,-236);c.rotate(-8+4*math.sin(t*6));rect(c,0,-5,92,10,P('amber'));rrect(c,18,-2,46,26,12,P('#B9822C',1,7));poly(c,[(84,-6),(126,-32),(126,32),(84,6)],P('amber'));c.restore();c.drawLine(0,-198,44,-222,P('ink',.35,14));c.drawCircle(46,-226,8,P('skin'))
    if k==1:
        c.drawCircle(46,-140,66,P('red'));c.drawCircle(46,-140,54,P('paper'));c.drawCircle(46,-140,20,P('green'));a=abs(math.sin(t*5));c.drawLine(-6,-196,30,-206,P('ink',.4,14));c.drawLine(30,-206,70-26*a,-214+44*a,P('#8a5d3b',1,7));c.drawCircle(70-26*a,-212+46*a,12,P('paper'))
    if k==2: q=skia.Path();q.moveTo(16,-236);q.cubicTo(70,-236,-10,-110,40,-110);q.cubicTo(90,-110,70,-200,70,-262);c.drawPath(q,P('amber',1,20));poly(c,[(58,-262),(82,-262),(122,-336),(20,-336)],P('amber'));oval(c,20,-350,102,28,P('#8f6a22'))
    c.restore()
def estatua(c,x,y,s,t,tarta_=1):
    """pedestal y estatua de bronce de un hostelero cualquiera"""
    c.save();c.translate(x,y);c.scale(s,s);oval(c,-190,-24,380,56,P('ink',.3));rect(c,-150,-40,300,46,P('stone'));rect(c,-120,-190,240,150,P('stone2'));rect(c,50,-190,70,150,P('stone'));rect(c,-140,-212,280,26,P('stone'));rrect(c,-78,-146,156,64,8,P('#8a6a3e'));tarta_ and trozo(c,0,-92,.22)
    c.saveLayer(None,BRONCE);cocinero(c,-20,-210,1.5,1,0,.85)
    if tarta_: rrect(c,-40,-620,186,14,7,P('paper'));tarta(c,53,-622,.42,0,0)
    c.restore();c.restore()
# ---- escenas
def calle(c,t):
    f=seg(RELOJ.t,at(1,'quedó')-.35,at(1,'quedó')+.35)
    if f<1: c.save();cam(c,1.02+.02*t,960,700);img(c,STREET,-190);fachada(c);glow(c,1100,720,360,.45);[gente(c,x+d*44*t,1070,1.45,k,t*4+k,d) for x,k,d in((60,1,1),(1560,2,-1),(1800,5,-1))];c.restore()
    if f>0:
        c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,W*f,H));c.save();cam(c,1.02+.02*t,960,700);img(c,STREET,-190);rect(c,-200,-200,2400,1500,P('#5a1a12',.42));[glow(c,x,1000,520,.5+.06*math.sin(t*6+x),'flame') for x in(60,1860)];[flame(c,x,1085,w,h,t+i,i) for i,(x,w,h) in enumerate(((60,330,900),(270,250,620),(440,180,380),(1480,180,380),(1650,250,620),(1860,330,900)))];smoke(c,120,560,t+4,1.8,'#1b1114',.5);smoke(c,1820,540,t+5,1.8,'#1b1114',.5);c.restore();embers(c,t+3,70);c.restore()
        f<1 and rect(c,W*f-8,0,16,H,P('paper'))
    label(c,'CALLE 31 DE AGOSTO',120,170,92,u(1,'calle'));label(c,'INCENDIO DE 1813',120,320,86,R(1,'incendio'),'red');lc(c,'QUEDÓ EN PIE',960,930,110,R(1,'pie',-.45,.05)*1,'green')
def otro(c,t):
    c.save();cam(c,1.0+.02*t,960,600);grad(c,'#26424b','#101a20');rrect(c,330,220,1260,730,30,P('ink'));c.save();c.clipRect(skia.Rect.MakeXYWH(356,246,1208,620));c.translate(356,246);c.scale(.63,.63);monte(c,'fuego',t+2);c.restore();rect(c,400,900,1160,12,P('grey',.6));rect(c,400,900,300+60*t,12,P('red'));c.drawCircle(700+60*t,906,16,P('red'))
    k=.9+.05*math.sin(t*5);c.drawCircle(960,556,104*k,P('ink',.7));poly(c,[(925,494),(925,618),(1030,556)],P('paper'));c.restore();label(c,'EN OTRO VÍDEO',120,130,86,seg(t,.1,.4),'red');label(c,'SAN SEBASTIÁN, 1813',420,350,64,R(2,'contamos'))
def cola(c,t):
    c.save();cam(c,1.08-.02*t,900,760);img(c,STREET,-190);c.save();c.translate(-380,0);fachada(c);glow(c,1100,720,360,.45);c.restore()
    for i in range(9):
        e=seg(t,i*.13,.7+i*.13);x=520+i*160;gente(c,x+700*(1-e),1075+(i%2)*8,1.5,i*5%6,t*6*(0<e<1),-1)
    x=340;gente(c,x-140*t*.6,1075,1.5,4,t*4,-1);trozo(c,x-140*t*.6-60,900,.32,t,.4);c.restore();label(c,'HOY',120,170,120,u(3,'hoy'));label(c,'COLA EN LA PUERTA',830,170,92,R(3,'cola',-.4,0),'red')
def racion(c,t):
    b=u(4,'dos',.4,-.2);v=R(5,'verano');p=R(5,'costaba',-.1,.35);c.save();cam(c,1.02+.014*t,960,800);img(c,BAR);plato(c,860,930,2.3);trozo(c,690,905,1.15,t,.35);b>0 and trozo(c,1040,905-260*(1-ease(b)),1.15,t+1,.35+.5*(b<1));c.restore()
    label(c,'UNA RACIÓN',120,170,92,u(4,'ración'));label(c,'DOS TROZOS',120,310,92,b,'green');label(c,'VERANO DE 2026',1120,170,84,v,'red');precio(c,'6 – 6,50 €',1500,470,p,6,120)
def cien(c,t):
    k=seg(RELOJ.t,at(6,'hablaba')-.2,at(6,'tartas')+.3);grad(c,'#EEF1EA','#C9D3CE');c.save();cam(c,1.0+.012*t,960,640)
    for j in range(5):
        y=470+j*122;rect(c,110,y,1700,16,P('#7a5535'));rect(c,110,y+16,1700,8,P('#5f3e27'))
        for i in range(20):
            n=j*20+i;a=seg(k,n/112,n/112+.1)
            if a>0: tartita(c,170+i*83,y-(1-a)*50,1.62*ease(a))
    c.restore();label(c,'2023',120,170,120,u(6,'2023'));label(c,'HASTA 100 TARTAS AL DÍA',520,150,92,R(6,'100'),'red');label(c,'EN TEMPORADA ALTA',520,285,64,R(6,'temporada'))
def quinientas(c,t):
    d=R(7,'podían',-.35,.05);k=seg(RELOJ.t,at(7,'podían')-.1,at(7,'500')+.4)
    if d<1:
        c.save();cam(c,1.02+.02*t,960,700);img(c,COC,0);rect(c,-60,560,2100,600,P('#8D8068'));[horno(c,330+i*420,1010,.78,t+i,1) for i in range(4)];e=t*150;x=300+e;gente(c,x,1080,1.6,0,t*5,1);rrect(c,x-30,1080-1.6*296,66,44,10,P('paper'));oval(c,x-42,1080-1.6*296-38,92,62,P('paper'));plato(c,x+62,880,.4);tarta(c,x+62,878,.4,t,.5);c.restore()
    if d>0:
        c.save();c.translate(0,(1-d)*H);fondo(c)
        for n in range(500):
            i,j=n%40,n//40;a=1 if n<100 else seg(k,(n-100)/440,(n-100)/440+.06)
            if a>0: tartita(c,160+i*41,345+j*52,.9*ease(a),'#4E2614' if n<100 else '#C4473A')
        c.restore()
    q=RELOJ.t>=at(8)-.1
    if not q: label(c,'2026',120,150,100,u(7,'2026'));label(c,'OBRADOR PROPIO',420,150,84,R(7,'obrador')*(1-d));label(c,'HASTA 500 AL DÍA',420,150,100,R(7,'500',-.3,.1),'red')
    else: label(c,'CAPACIDAD',120,150,100,R(8,'pueden',-.3,.1),'green');v=R(8,'venden',-.4,0);label(c,'VENTAS DIARIAS',700,150,100,v,'ink');v>0 and c.drawLine(680,116,680+(ancho('VENTAS DIARIAS',100)+50)*seg(RELOJ.t,at(8,'venden'),at(8,'venden')+.4),108,P('red',1,18))
def receta(c,t):
    c.save();cam(c,1.0+.016*t,960,600);img(c,DESK);z=seg(t,0,.5);carta(c,1230,620+(1-z)*800,860,800,2);tx(c,'LA RECETA',430,140,110,'red')
    for i,s in enumerate(('QUESO CREMA','HUEVOS','AZÚCAR','NATA','HARINA')):
        a=seg(RELOJ.t,at(9,'mismos')-.5+i*.24,at(9,'mismos')-.2+i*.24);y=290+i*108
        rrect(c,70,y-58,60,60,8,P('ink',1,7))
        if a>0: q=skia.Path();q.moveTo(80,y-32);q.lineTo(98,y-12);q.lineTo(80+66*a,y-12-60*a);c.drawPath(q,P('green',1,15))
        RELOJ.texto and text(c,s,170,y,76,'ink')
    c.restore();plato(c,420,850,1.55);tarta(c,420,842,1.5,t,.3);c.restore();label(c,'LOS MISMOS CINCO',120,170,78,R(9,'mismos'),'green')
def franquicias(c,t):
    n=R(11,'no',-.15,.3);m=R(11,'perdería',-.3,.4);k=seg(RELOJ.t,at(10,'ofrecieron')-.2,at(10,'franquicias')+.5);grad(c,'#8FB6C4','#EFDDB4');c.save();cam(c,1.02+.012*t,960,800);rect(c,-60,900,2100,300,P('#C9BC98'));rect(c,-60,900,2100,14,P('#A8997A'))
    n<1 and rect(c,-60,600,2100,12,P('#A8997A',(1-n)*seg(k,0,.2)))
    for i in range(8):
        a=seg(k,i*.1,i*.1+.25);g=seg(RELOJ.t,at(11,'no')+.1+i*.05,at(11,'no')+.4+i*.05)
        if a>0 and g<1: tiendita(c,170+(i%4)*527,(905 if i>3 else 600),.40*ease(a)*(1-g))
        if 0<g: x,y=170+(i%4)*527,(800 if i>3 else 500);[c.drawCircle(x+130*g*math.cos(j*1.05),y+100*g*math.sin(j*1.05),18*(1-g),P('paper')) for j in range(6)] if g<1 else None
    m>0 and (glow(c,960,730,460*m,.55*m),tiendita(c,960,900,.62*ease(m)),[c.drawPath(_estrella(960+480*math.cos(i*.9+t*.4),610+250*math.sin(i*.9+t*.4),18+9*math.sin(t*5+i)),P('amber')) for i in range(7)])
    x=520-240*n;gente(c,x,1090,1.95,4,t*5*(0<n<1),1,None,.35*(1-n));n<1 and hojita(c,x+130,730,1.25,5*math.sin(t*4));cocinero(c,1450,1090,2.0,-1,0,.7*n*(1-m));c.restore()
    label(c,'¿FRANQUICIAS?',120,170,100,R(10,'franquicias',-.3,.1));bocadillo(c,'NO',1410,490,n,130);label(c,'SE PERDERÍA LA MAGIA',120,320,86,R(11,'magia',-.5,0),'red')
def _estrella(x,y,r): p=skia.Path();[(p.moveTo if i==0 else p.lineTo)(x+(r if i%2==0 else r*.35)*math.cos(i*math.pi/4),y+(r if i%2==0 else r*.35)*math.sin(i*math.pi/4)) for i in range(8)];p.close();return p
def hojita(c,x,y,s,g): c.save();c.translate(x,y);c.rotate(g);c.scale(s,s);rect(c,-56,-73,112,146,P('paper'));rect(c,-56,-73,112,30,P('green'));[rect(c,-42,-24+i*18,[84,70,80,50][i],7,P('grey',.7)) for i in range(4)];c.restore()
def compartir(c,t):
    s=seg(RELOJ.t,at(13)-.15,at(13)+.35)
    if s<1:
        fondo(c,'#D9A757');[c.drawLine(960,1150,960+1900*math.cos(i*math.pi/9+t*.05),1150+1900*math.sin(i*math.pi/9+t*.05),P('paper',.12,90)) for i in range(18)];c.save();cam(c,1.0+.02*t,960,760);rect(c,-60,960,2100,200,P('#5f3e27'))
        for i in range(8):
            a=seg(t,.15+i*.09,.45+i*.09);d=(i//2+1)*(1 if i%2 else -1);a>0 and (c.saveLayerAlpha(None,150),tarta(c,960+d*205,960,.5*ease(a),t+i,.2),c.restore())
        plato(c,960,975,1.3);tarta(c,960,968,1.2,t,.3);cocinero(c,960,770,0.01,1);c.restore();label(c,'¿QUE LA COPIEN?',120,170,96,R(12,'copien'));label(c,'NO LE MOLESTA',120,320,92,R(12,'molesta'),'green')
    if s>0:
        T=RELOJ.t-at(13);c.save();c.translate((1-s)*W,0);c.save();cam(c,1.02+.02*T,960,720);img(c,COC,0);nevera(c,1700,800,1.0);[gente(c,x,1030,1.75,k,0,d,None,.35+.12*math.sin(t*4+k)) for x,k,d in((330,0,1),(620,3,1),(1300,1,-1),(1590,5,-1))];cocinero(c,960,1010,1.85,1,0,.5+.2*math.sin(t*3));rect(c,-60,850,2100,40,P('#A47C55'));rect(c,-60,890,2100,300,P('#7a5535'))
        for i in range(5):
            x=400+i*280;q=seg(T,.2+i*.12,.7+i*.12);X=960+(x-960)*q;plato(c,X,876,.5);trozo(c,X,872,.5,t,.4)
        c.restore();label(c,'LA COCINA, PARA COMPARTIR',120,170,92,R(13,'compartirla',-.6,-.1),'green');c.restore()
def inventos(c,t):
    p,l,g=R(15,'pistacho'),R(15,'centros'),R(15,'ganas',-.2,.4);grad(c,'#4b2a4a','#1f1222');[glow(c,x,560,430,.35) for x in(560,1360)];c.save();cam(c,1.02+.014*t,960,760);rect(c,-60,980,2100,200,P('#160c18'))
    for x in(560,1360): poly(c,[(x-210,800),(x+210,800),(x+180,1100),(x-180,1100)],P('#8f1f1c'));rect(c,x-230,776,460,34,P('amber'));plato(c,x,786,1.05)
    pop_(c,560,770,max(p,seg(t,.1,.4)),lambda:(trozo(c,0,0,1.15,t,.2,0,'#A9C46C' if p>0 else '#F6E6B4'),p>0 and [c.drawCircle(-110+j*36,-168-(j%3)*8,14,P(['#5E7F2E','#7FA043'][j%2])) for j in range(8)]))
    def liq():
        trozo(c,0,0,1.15,t,.2,0,'#F6E6B4')
        if l>0: q=skia.Path();q.moveTo(-90,-60);q.cubicTo(-60,-104,60,-104,90,-60);q.cubicTo(110,-10,150*l,30,170*l,40);q.cubicTo(80,64,-90,60,-150*l,42);q.cubicTo(-120,10,-104,-20,-90,-60);q.close();c.drawPath(q,P('#E08A2E'));oval(c,-50,-62,90,20,P('paper',.35))
    pop_(c,1360,770,max(l,seg(t,.25,.55)),liq)
    if g>0: [corona(c,x,540-260*(1-ease(g)),1.25,6*math.sin(t*3+x)) for x in(560,1360)]
    c.restore();label(c,'LOS INVENTOS',120,150,92,R(14,'inventos')*(1-R(15,'ganas',-.3,0)));lc(c,'PISTACHO',560,985,72,p,'green');lc(c,'CENTRO LÍQUIDO',1360,985,72,l);lc(c,'GANAS DE DARSE IMPORTANCIA',960,170,96,R(15,'darse',-.3,.1),'red')
def nadaencima(c,t):
    k=seg(RELOJ.t,at(16,'nada')-.15,at(16,'nada')+.5);c.save();cam(c,1.04+.02*t,960,700);img(c,COC,0);rect(c,-60,900,2100,300,P('#A47C55'));rect(c,-60,900,2100,16,P('#C09468'));sara(c,480,1120,2.4,1,0,.45+.4*k);plato(c,1230,1000,1.7);tarta(c,1230,990,1.6,t,.25+.3*k)
    c.save();c.translate(1230+1100*k,770-260*math.sin(k*2.4));c.rotate(50*k)
    for i in range(5): x=-170+i*85;oval(c,x-48,-44,96,56,P('paper'));oval(c,x-30,-74,60,46,P('paper'));c.drawCircle(x,-88,24,P('red'));poly(c,[(x-13,-108),(x+13,-108),(x,-92)],P('green'))
    c.restore();c.restore();label(c,'SARA, SU HIJA',120,170,96,R(16,'sara'));label(c,'NADA POR ENCIMA',960,170,100,R(16,'encima',-.55,-.1),'green')
def relevo(c,t):
    c.save();cam(c,1.02+.008*t,960,700);img(c,BAR);A=((480,sara,R(17,'ella',-.3,.3),'SARA','ink'),(900,ismael,R(17,'ismael',-.4,.2),'ISMAEL','ink'),(1400,mikel,R(17,'mikel',-.3,.3),'MIKEL CASTELLANOS','red'))
    c.save();c.clipRect(skia.Rect.MakeXYWH(-200,-200,2400,1012));[a>0 and f(c,x,1085+(1-ease(a))*560,2.2,1,0,.3+.12*math.sin(t*2.5+x)) for x,f,a,_,_ in A];c.restore();rect(c,-100,810,2200,34,P('#8a5d3b'));[(plato(c,x,826,.62),tarta(c,x,822,.6,t+x,.25)) for x in(690,1150)];c.restore()
    [lc(c,s,x,960,72,a,k) for x,_,a,s,k in A];label(c,'DESDE JUNIO DE 2026',120,170,86,u(17,'junio'),'green');label(c,'EL SOCIO DE SIEMPRE',1130,170,76,R(17,'socio'))
def compra(c,t):
    s=u(18,'desahucio',.35,-.15);k=seg(RELOJ.t,at(19)-.15,at(19)+.45);v=R(19,'compró',-.15,.3);c.save();cam(c,1.04+.012*t,960,700);img(c,STREET,-190);fachada(c,k>.5);rect(c,-200,-200,2400,1500,P('night',.52*(1-k)));k>0 and glow(c,1100,720,440,.5*k);cocinero(c,430,1070,1.9,1,0,.8*v);v>0 and llave(c,560,560,.95*ease(v),-20+8*math.sin(t*5));c.restore()
    if s>0 and k<1:
        for q in(-1,1):
            c.save();c.translate(1130+q*700*k,690+500*k*k);c.rotate(-5+q*50*k);c.clipRect(skia.Rect.MakeXYWH(-320 if q<0 else 0,-220,320,460));z=1+.5*(1-ease(s));c.scale(z,z);rect(c,-310,-200,620,400,P('paper'));tx(c,'DESAHUCIO',0,0,128,'red');[rect(c,-250,60+i*34,500-i*90,9,P('grey',.8)) for i in range(3)];c.restore()
    label(c,'¿RECUERDAS?',120,170,92,seg(t,.05,.35)*(1-k));label(c,'CON LO QUE GANÓ LA TARTA',120,170,80,R(19,'tarta',-.5,0))
    if v>0: z=1+.7*(1-ease(v));c.save();c.translate(1130,740);c.rotate(-7);c.scale(z,z);rrect(c,-330,-105,660,200,20,P('green'));rrect(c,-312,-87,624,164,14,P('paper',1,7));tx(c,'COMPRADO',0,50,138,'paper');c.restore()
    if v>=1: confeti(c,RELOJ.t-at(19,'compró'),50)
def dequien(c,t):
    k=R(20,'quién',-.2,.4);grad(c,'#2b1b1e','#0d0a0c');glow(c,960,700,700,.4);c.save();cam(c,1.02+.05*t,960,760);mesa(c,960,900,1300);plato(c,960,890,1.8);tarta(c,960,880,1.7,t,.3)
    if k>0: c.save();c.translate(1290,700);c.rotate(10+5*math.sin(t*3));c.scale(ease(k),ease(k));c.drawLine(-190,40,-20,0,P('amber',1,6));rrect(c,-30,-75,380,160,18,P('#D9C9A2'));c.drawCircle(4,4,13,P('ink'));tx(c,'ES DE:',130,-12,54);tx(c,'¿?',160,66,76,'red');c.restore()
    c.restore();lc(c,'¿DE QUIÉN ES?',960,220,140,R(20,'esta',-.4,.05),'red')
def hornos3(c,t):
    fondo(c,'#DCE0D2');[rect(c,i*120,0,3,1000,P('#C2C9BA')) for i in range(17)];[rect(c,0,i*120,W,3,P('#C2C9BA')) for i in range(9)];rect(c,0,980,W,100,P('#8D8068'));c.save();cam(c,1.0+.02*t,960,760)
    for i,x in enumerate((330,960,1590)): pop_(c,x,1000,seg(t,i*.16,.35+i*.16),lambda i=i:horno(c,0,0,.95,t+i,1));gente(c,x+(250 if i<2 else -270),1070,1.5,(0,3,2)[i],0,-1 if i<2 else 1,None,.5+.3*math.sin(t*6+i))
    c.restore();label(c,'LA RECETA',120,170,96,R(21,'receta'));label(c,'DE CUALQUIERA CON UN HORNO',120,310,92,R(21,'horno',-.5,0),'green')
def paneles(c,t):
    def casa(): rect(c,0,0,W,H,P('#E9D3AE'));rect(c,680,240,560,420,P('paper'));rect(c,704,264,512,372,P('#8FB6C4'));c.drawCircle(1100,350,46,P('paper'));poly(c,[(704,636),(850,470),(1000,600),(1120,500),(1216,636)],P('hill'));rect(c,952,264,14,372,P('paper'));poly(c,[(640,200),(760,200),(720,680),(640,680)],P('red'));poly(c,[(1160,200),(1280,200),(1280,680),(1200,680)],P('red'))
    for i,(w,s,b) in enumerate((('tokio','TOKIO',lambda:img(c,TOKB)),('estambul','ESTAMBUL',lambda:img(c,ESTB)),('casa','TU CASA',casa))):
        x0=i*644;a=1 if i==0 else R(22,w,-.45,-.05);
        c.save();c.clipRect(skia.Rect.MakeXYWH(x0,0,632,H))
        if a<1: rect(c,x0,0,632,H,P('green' if i==2 else 'red'));tx(c,'?',x0+316,720+12*math.sin(t*5),420,'paper')
        if a>0: c.save();c.translate(0,(1-a)*H*(1 if i%2 else -1));c.save();c.translate(x0+316-960,0);cam(c,1.02+.02*t,960,700);b();c.restore();rect(c,x0,880,632,200,P('#7a5535'));rect(c,x0,880,632,16,P('#a47c55'));plato(c,x0+316,960,1.05);tarta(c,x0+316,954,1.0,t+i,.3);c.restore()
        c.restore();lc(c,s,x0+316,230,96,R(22,w,-.25,.1),'green' if i==2 else 'ink')
    [rect(c,q,0,12,H,P('paper')) for q in(632,1276)]
def historia(c,t):
    k=seg(RELOJ.t,at(23,'quitó')-.2,at(23,'galleta')+.45);d=R(23,'quitó',-.6,0);c.save();cam(c,1.0+.05*t,960,820);img(c,STREET,-190);fachada(c);rect(c,-200,-200,2400,1500,P('night',.4));glow(c,1100,720,620,.6);cocinero(c,715,1050,1.55,1);c.restore();label(c,'LA HISTORIA',120,170,96,R(23,'historia'));label(c,'DE UN BAR PEQUEÑO',120,320,86,R(23,'pequeño',-.4,0),'green')
    if d>0: c.save();c.translate(1430,700+(1-ease(d))*700);c.drawCircle(0,0,330,P('ink'));c.drawCircle(0,0,312,P('#F3E7C6'));plato(c,0,150,1.1);c.save();c.translate(620*k,120+60*k-160*math.sin(k*3));c.rotate(60*k);oval(c,-190,-20,380,70,P('#A8743A'));oval(c,-190,-40,380,70,P('#8F5F2C'));c.restore();tarta(c,0,138-40*(1-seg(k,.4,.9)),1.0,t,.6*k,0);c.restore();label(c,'SIN GALLETA',1180,1010,84,R(23,'galleta',-.1,.3),'red')
def _plaza(c):
    img(c,STREET,-190);poly(c,[(0,1000),(W,1000),(W,H),(0,H)],P('#C9BC98'));rect(c,0,1000,W,10,P('#A8997A'))
PLAZA=cache(_plaza)
def fiesta(c,t):
    f,b,e=R(24,'fiesta',-.3,.3),R(24,'banda',-.4,.3),R(24,'estatua',-.4,.3);c.save();cam(c,1.02+.008*t,960,760);img(c,PLAZA);f>0 and bandera(c,t,60+(1-ease(f))*-300,18)
    [gente(c,x,1075,1.5,k,0,d,None,.4+.4*math.sin(t*6+k)*f) for x,k,d in((90,0,1),(1800,5,-1))]
    h=R(24,'hijo',-.5,0)*(1-R(24,'fiesta',-.35,.05));g=R(24,'pensó',-.25,.15)
    if h>0:
        c.save();c.translate(0,(1-ease(h))*700);ismael(c,900,1080,2.2,1)
        if g>0: [c.drawCircle(1010+i*62,520-i*48,13+i*9,P('paper',g)) for i in range(3)];c.save();c.translate(1330,330);c.scale(ease(g),ease(g));oval(c,-190,-140,380,280,P('paper'));c.drawCircle(0,-22,66,P('amber'));rect(c,-28,38,56,46,P('#7d8586'));[c.drawLine(92*math.cos(q),-22+92*math.sin(q),118*math.cos(q),-22+118*math.sin(q),P('amber',.6+.4*math.sin(t*8),9)) for q in(-2.7,-2.1,-1.57,-1.0,-.4)];c.restore()
        c.restore()
    if e>0: c.save();c.translate(0,(1-ease(e))*760);oval(c,1190,1030,420,70,P('ink',.25));rect(c,1250,1030,300,36,P('stone'));rect(c,1280,880,240,150,P('stone2'));rect(c,1450,880,70,150,P('stone'));w=6*math.sin(t*3);q=skia.Path();q.moveTo(1250+w,900);q.cubicTo(1290,700,1300,480,1390,440);q.cubicTo(1500,430,1500,700,1550-w,900);q.cubicTo(1500,880,1450,920,1400,896);q.cubicTo(1350,880,1300,920,1250+w,900);q.close();c.drawPath(q,P('red'));q=skia.Path();q.moveTo(1420,450);q.cubicTo(1450,600,1430,760,1470,900);q.cubicTo(1500,890,1530,890,1550-w,900);q.cubicTo(1500,700,1500,440,1420,450);q.close();c.drawPath(q,P('#8f1f1c'));tx(c,'?',1390,740,150,'paper');c.restore()
    for i in range(3):
        a=seg(b,i*.15,.6+i*.15);x=330+i*270-700*(1-a)
        if b>0: gente(c,x,1080-8*abs(math.sin(t*5+i)),1.65,(1,2,4)[i],t*5*(a<1),1);instrumento(c,x,1080-8*abs(math.sin(t*5+i)),1.65,(0,1,2)[i],t)
    if b>=1: [(c.drawCircle(420+i*240+20*math.sin(t*2+i),470-((t*70+i*90)%190),14,P('ink')),c.drawLine(433+i*240+20*math.sin(t*2+i),470-((t*70+i*90)%190),433+i*240+20*math.sin(t*2+i),410-((t*70+i*90)%190),P('ink',1,6))) for i in range(3)]
    c.restore();f>=1 and confeti(c,t,70);label(c,'LA IDEA DE SU HIJO',120,170,84,R(24,'hijo'));label(c,'FIESTA',120,310,84,f,'red');label(c,'BANDA',420,310,84,b,'green');label(c,'¡Y ESTATUA!',1160,170,96,e,'red')
def laestatua(c,t):
    k=R(25,'tarta',-.5,.1);c.save();cam(c,1.0+.03*t,960,640);monte(c,'dia',t);rect(c,-60,900,2100,300,P('#C9BC98'));rect(c,-60,900,2100,14,P('#A8997A'));glow(c,960,520,620,.35,'paper');estatua(c,960,1050,1.32,t)
    k>0 and [c.drawPath(_estrella(1034+210*math.cos(i*.9+t*.6),190+130*math.sin(i*.9+t*.6),20*k+8*math.sin(t*6+i)),P('amber')) for i in range(7)];[gente(c,x,1075,1.45,q,0,d,None,.75) for x,q,d in((420,3,1),(1530,0,-1))];c.restore();label(c,'CON TARTA, CLARO',120,170,92,k,'green')
def comer(c,t):
    c.save();cam(c,1.04+.02*t,960,700);img(c,BAR);[f(c,x,1085,2.1,d) for x,f,d in((420,sara,1),(720,ismael,1),(1520,mikel,-1))];cocinero(c,1120,1085,2.2,-1);rect(c,-100,810,2200,34,P('#8a5d3b'));rect(c,-100,844,2200,300,P('#5f3e27'));c.restore();bocadillo(c,'¿Y PARA COMER?',760,420,seg(t,0,.25),96)
def final(c,t):
    m=R(27,'mundo',-.4,.5);k=seg(RELOJ.t,at(28)-.05,at(28)+.75);ch=R(28,'chocolate',-.3,.1);z=seg(RELOJ.t,at(27,'claro')-.2,at(28));grad(c,'#2b1b1e','#120d0f');c.save();c.saveLayerAlpha(None,int(110*m*(1-k)));cam(c,1.0+.01*t,960,540);img(c,MUNDO)
    r=random.Random(5);[tarta(c,x,(y+t*170)%1300-60,.3,t+i,.5) for i,(x,y) in enumerate([(90+i*145,r.randint(0,1300)) for i in range(13)])];c.restore();c.restore()
    glow(c,960,620,820,.3+.35*k);c.save();cam(c,1.0+.06*z+.03*seg(t,3,7),960,760);mesa(c,960,880,1300);plato(c,960,872,1.6)
    if k>0: choco(c,960,862,1.35);[c.drawPath(_estrella(960+470*math.cos(i*.785+t*.4),640+260*math.sin(i*.785+t*.4),22*k+8*math.sin(t*6+i)),P('amber')) for i in range(8)]
    k<1 and campana(c,960+320*k+4*z*math.sin(t*38)*(k<=0),860-1000*k,1.42,25*k);c.restore()
    RELOJ.t<at(28)-.1 and (tx(c,'?',960,800,230) if m<=0 else None,lc(c,'LLENÓ EL MUNDO DE TARTAS DE QUESO',960,190,92,R(27,'mundo',-.2,.2)),lc(c,'LO TIENE CLARO',960,330,92,R(27,'claro',-.4,0),'green'))
    lc(c,'LA DE CHOCOLATE',960,230,150,ch,'red');k>=.6 and confeti(c,RELOJ.t-at(28)-.4,110)
SC=[(calle,1),(otro,2),(cola,3),(racion,4),(cien,6),(quinientas,7),(receta,9),(franquicias,10),(compartir,12),(inventos,14),(nadaencima,16),(relevo,17),(compra,18),(dequien,20),(hornos3,21),(paneles,22),(historia,23),(fiesta,24),(laestatua,25),(comer,26),(final,27)]
MUS=[(1,'sereno'),(3,'alegre'),(10,'curioso'),(17,'sereno'),(20,'curioso'),(23,'sereno'),(24,'alegre'),(27,'misterio'),(28,'alegre')]
SON=[('boom',(1,'incendio'),0,.05),('swish',2,-.1),('pasos',3,-.1,.05),('pop',(4,'dos')),('ding',(5,'costaba')),('pop',(6,'100')),('ding',(7,'500')),('wood',(8,'venden')),('pop',(9,'mismos')),('pop',(10,'franquicias')),('wood',(11,'no')),('bell',(11,'magia'),0,.05),('swish',13,-.2),('pop',(15,'pistacho')),('pop',(15,'centros')),('ding',(15,'ganas')),('swish',(16,'nada'),-.1),('pop',(17,'ella')),('pop',(17,'ismael')),('pop',(17,'mikel')),('swish',19,-.1),('ding',(19,'compró')),('pop',(20,'quién')),('pop',(22,'estambul'),-.3),('pop',(22,'casa'),-.3),('swish',(23,'quitó')),('txala',(24,'fiesta'),0,.05),('pop',(24,'estatua')),('ding',(25,'tarta')),('pop',26),('swish',28,-.05),('ding',(28,'chocolate'))]

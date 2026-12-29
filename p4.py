from tarta import *
import musica2
from p2 import lc,tx,pop_,fachada,NYC,persona59
from p3 import R
def zoom(c,z,x,y,X=960,Y=600): c.translate(X,Y);c.scale(z,z);c.translate(-x,-y)
def _hk(c):
    grad(c,'#1b2340','#6b4a66');poly(c,[(0,640),(300,470),(620,390),(900,500),(1250,360),(1600,480),(1920,420),(1920,900),(0,900)],P('#232a45'));r=random.Random(12)
    for l,cl in((0,'#3a4263'),(1,'#262c47')):
        for i in range(19):
            x=i*106-30+l*40;h=r.randint(190,520)-l*110;w=r.randint(58,88);rect(c,x,840-h,w,h,P(cl));[rect(c,x+10+a*22,858-h+b*34,11,16,P('amber',.7)) for a in range(3) for b in range(h//40) if r.random()<.5]
            if l and i%4==1: rrect(c,x+w*.3,870-h,26,130,6,P(['red','green','amber'][i//4%3]))
    rect(c,0,840,W,240,P('#1c2742'));[rect(c,r.randint(0,1850),850+r.randint(0,90),r.randint(30,120),4,P(r.choice(['amber','red','paper']),.35)) for i in range(50)]
HKB=cache(_hk)
def mochi(c,x,y,s,q=0):
    c.save();c.translate(x,y);c.scale(s*(1+.04*q),s*(1-.06*q));oval(c,-108,-20,216,40,P('ink',.3));p=skia.Path();p.moveTo(-100,-4);p.cubicTo(-122,-120,-60,-140,0,-140);p.cubicTo(60,-140,122,-120,100,-4);p.cubicTo(60,12,-60,12,-100,-4);p.close();c.drawPath(p,P('#F6E6B4'))
    p=skia.Path();p.moveTo(-88,-92);p.cubicTo(-60,-150,60,-150,88,-92);p.cubicTo(50,-74,30,-96,0,-82);p.cubicTo(-30,-70,-50,-92,-88,-92);p.close();c.drawPath(p,P('#7A3F1E'));oval(c,-44,-130,66,16,P('#A8693A',.8));rect(c,0,0,1,1,P('ink',0));c.restore()
def caramelo(c,x,y,s,g=0,cl='#7A3F1E'):
    c.save();c.translate(x,y);c.rotate(g);c.scale(s,s);[poly(c,[(q*52,0),(q*122,-46),(q*106,0),(q*122,46)],P('amber')) for q in(-1,1)];rrect(c,-66,-42,132,84,30,P(cl));rrect(c,-66,8,132,34,17,P('#F6E6B4'));rrect(c,-44,-30,66,11,5,P('paper',.45));c.restore()
def helado(c,x,y,s,g=0):
    c.save();c.translate(x,y);c.rotate(g);c.scale(s,s);poly(c,[(-62,-150),(62,-150),(0,30)],P('#C98A45'));[c.drawLine(-50+i*28,-146,-8+i*9,-10,P('#8F5F2C',1,5)) for i in range(4)];c.drawCircle(0,-196,76,P('#F6E6B4'));p=skia.Path();p.moveTo(-76,-204);p.cubicTo(-70,-300,70,-300,76,-204);p.cubicTo(50,-172,34,-214,8,-190);p.cubicTo(-14,-166,-40,-214,-76,-204);p.close();c.drawPath(p,P('#7A3F1E'));oval(c,-42,-262,40,16,P('#A8693A'));rrect(c,-70,-160,140,22,11,P('#8F5F2C'));c.restore()
def _ba(c):
    grad(c,'#8FB6C4','#EFDDB4');r=random.Random(6)
    for i in range(12):
        h=r.randint(330,560);x=i*170-60;rect(c,x,940-h,160,h,P(['#C9B48C','#B9A27A','#D8C7A0'][i%3]));[rect(c,x+18+a*46,965-h+b*62,28,40,P('#6f7f80')) for a in range(3) for b in range(h//62)];rect(c,x-6,930-h,172,14,P('#9c8762'))
    poly(c,[(250,940),(350,940),(334,260),(266,260)],P('paper'));poly(c,[(306,940),(350,940),(334,260),(306,260)],P('#CFC7B2'));poly(c,[(266,260),(334,260),(300,190)],P('#E4DAC0'));rect(c,0,930,W,150,P('#77787c'));rect(c,0,930,W,16,P('#B8B5A6'))
BAB=cache(_ba)
def palmera(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);p=skia.Path();p.moveTo(-20,0);p.cubicTo(-10,-200,20,-330,60,-470);p.lineTo(84,-464);p.cubicTo(54,-330,30,-180,24,0);p.close();c.drawPath(p,P('#8a6a3e'));c.translate(72,-466)
    for i in range(7):
        a=-math.pi+i*math.pi/6+.05*math.sin(t*1.7+i);L=250;p=skia.Path();ex,ey=L*math.cos(a),L*.55*math.sin(a)+70;p.moveTo(0,0);p.quadTo(ex*.5,ey-130,ex,ey);p.quadTo(ex*.45,ey-70,0,18);p.close();c.drawPath(p,P(['#2F5D45','#3f7a57'][i%2]))
    [c.drawCircle(q,16,15,P('#6b4a30')) for q in(-14,14)];c.restore()
def resto(c,x,y,s,cl='red'):
    c.save();c.translate(x,y);c.scale(s,s);rect(c,-90,-130,180,130,P('#EFE3C4'));rect(c,-70,-84,54,84,P('#5f3e27'));rect(c,0,-84,72,50,P('#F4D98f'));[poly(c,[(-100+i*40,-150),(-60+i*40,-150),(-58+i*40,-98),(-102+i*40,-98)],P(cl if i%2==0 else 'paper')) for i in range(5)];c.restore()
def movil(c,x,y,s,g=0):
    c.save();c.translate(x,y);c.rotate(g);c.scale(s,s);rrect(c,-80,-300,160,300,24,P('ink'));rrect(c,-68,-278,136,256,12,P('paper'));rrect(c,-54,-250,108,34,17,P('#DDD3BB'));c.drawCircle(-34,-233,8,P('red',1,5));c.drawLine(-28,-227,-21,-220,P('red',1,5));trozo(c,4,-120,.34);[rect(c,-50,-92+i*20,[100,84,62][i],8,P('grey',.6)) for i in range(3)];c.restore()
def balanza(c,g,t):
    """balancin: movil (izq.) y plato (dcha.); g>0 baja la izquierda"""
    poly(c,[(960,700),(1070,960),(850,960)],P('red'));poly(c,[(960,700),(1070,960),(980,960)],P('#8f1f1c'));c.save();c.translate(960,700);c.rotate(-g);rrect(c,-620,-16,1240,32,14,P('#7a5535'));movil(c,-460,-16,1.15);plato(c,440,-24,.85);tarta(c,440,-28,.82,t,.3);c.restore();c.drawCircle(960,700,24,P('amber'))
def pantx(c,x,y,s,k=0,a=(1,1,1)):
    """pantxineta de lado; k separa las capas; a=opacidad de base, crema y tapa"""
    c.save();c.translate(x,y);c.scale(s,s);oval(c,-240,-18,480,50,P('ink',.28))
    def hoj(y,cl='#D9A052'): rrect(c,-220,y-44,440,44,16,P(cl));[rect(c,-212,y-36+i*11,424,4,P('#B97A35')) for i in range(3)]
    if a[0]>0: hoj(0)
    if a[1]>0: y1=-40-70*k;rrect(c,-208,y1-58,416,60,24,P('#F7DF8E'));rrect(c,-180,y1-48,250,12,6,P('#FFF3C2'))
    if a[2]>0:
        y2=-92-150*k;hoj(y2);oval(c,-220,y2-66,440,50,P('#C98A45'));r=random.Random(3);[(c.save(),c.translate(-190+i*20,y2-46+r.randint(-14,10)),c.rotate(r.randint(-60,60)),oval(c,-15,-7,30,14,P('#F3DDAE' if i%3 else '#E2BE80')),c.restore()) for i in range(20)];[c.drawCircle(-170+i*42,y2-54+(i%2)*14,4,P('paper',.9)) for i in range(9)]
    c.restore()
def pasteleria(c,ab=1):
    rect(c,480,330,960,720,P('#6b2f2a'));rect(c,500,350,920,150,P('#3d1715'));rect(c,510,360,900,4,P('amber'));rect(c,510,486,900,4,P('amber'));rect(c,530,540,560,360,P('#F4D98f'));rect(c,1150,540,240,510,P('#3d1715'));rect(c,1176,566,188,360,P('#F4D98f',.8));rect(c,1340,740,10,60,P('amber'));rect(c,530,900,560,22,P('#3d1715'));rect(c,560,950,500,70,P('#7f3b34'))
    tx(c,'OTAEGUI',960,464,120,'amber')
def cartel(c,x,y,w,h,g,cl='paper'): c.save();c.translate(x,y);c.rotate(g);rrect(c,-w/2+10,-h/2+12,w,h,14,P('ink',.4));rrect(c,-w/2,-h/2,w,h,14,P(cl))
# ---- escenas
def hongkong(c,t):
    c.save();cam(c,1.02+.02*t,960,760);img(c,HKB);rect(c,-60,930,2100,220,P('#5f3e27'));rect(c,-60,930,2100,16,P('#8a5d3b'))
    for i,x in enumerate((520,960,1400)): pop_(c,x,1000,seg(t,.05+i*.22,.4+i*.22),lambda i=i:(plato(c,0,16,.72),mochi(c,0,4,1.35,math.sin(t*5+i))))
    c.restore();label(c,'HONG KONG',120,170,100,u(1,'hong',.4,-.2));label(c,'2023',120,170 if RELOJ.t<at(1,'hong')-.25 else 320,100,u(1,'2023'),'red');lc(c,'MOCHIS',1560,330,100,u(1,'mochis',.4,-.1),'green')
def asia(c,t):
    h=R(3,'helado');c.save();zoom(c,3.2+.05*t,1560,520);img(c,MUNDO);c.restore();z=3.2+.05*t;q=lambda p:(960+(mp(p)[0]-1560)*z,600+(mp(p)[1]-520)*z)
    for p,a in(('HK',1),((138,36),R(2,'japón')),('MAN',R(3,'filipinas'))):
        if a>0: x,y=q(p);c.drawCircle(x,y,34*ease(a),P('red',.3));c.drawCircle(x,y,16*ease(a),P('red'))
    r=[(1420,300,-14),(1610,390,12),(1450,500,8),(1690,230,-20)]
    for i,(x,y,g) in enumerate(r): pop_(c,x,y,seg(RELOJ.t,at(2)-.15+i*.13,at(2)+.15+i*.13),lambda g=g,i=i:caramelo(c,0,0,1.1,g+6*math.sin(t*4+i)))
    pop_(c,1200,1010,h,lambda:helado(c,0,0,1.25,5*math.sin(t*4)));lc(c,'JAPÓN',930,270,86,R(2,'japón'));lc(c,'FILIPINAS',590,930,86,R(3,'filipinas'))
def baires(c,t):
    j=R(4,'joaquín',-.2,.3);o=R(4,'abrió',-.2,.5);c.save();cam(c,1.02+.012*t,1000,700);img(c,BAB);rect(c,700,360,900,600,P('#E4DAC0'));rect(c,740,560,540,310,P('#4a3a30'));rect(c,740,560,540,310,P('#F4D98f',.25+.75*o));glow(c,1010,720,380,.45*o);rect(c,740,866,540,20,P('#7a5535'))
    [(plato(c,850+i*160,864,.34),tarta(c,850+i*160,862,.36,t,.3)) for i in range(3)];rect(c,1340,560,200,400,P('#3a2a20'));rect(c,1340,560,200*(1-.7*o),400,P('#2F5D45'));rect(c,680,370,940,140,P('green'));j>0 and RELOJ.texto and text(c,'JOAQUÍN VASCO',1150,474,104,'paper',a=ease(j),align='c')
    for i in range(3): e=seg(t,1.2+i*.5,3.6+i*.4);gente(c,-120+(560+i*190)*e+(0),1070,1.7,i+1,t*5*(0<e<1),1)
    c.restore();label(c,'BUENOS AIRES',120,170,92,R(4,'buenos'));label(c,'AGOSTO DE 2024',120,170 if RELOJ.t<at(4,'buenos')-.25 else 310,72,u(4,'agosto'),'red')
def dulce(c,t):
    k=seg(RELOJ.t,at(5)+.1,at(5,'leche')+.5);D='#A85B22';grad(c,'#F0DDB6','#D9A75F');c.save();cam(c,1.04+.03*t,960,720);mesa(c,960,930,1800);plato(c,960,930,2.1);trozo(c,960,915,2.5,t,.3);X=1010+30*math.sin(t*2)
    c.save();c.translate(X+150,190);c.rotate(-58);rrect(c,-100,-130,200,260,26,P('#D7E2E0',.9));rrect(c,-88,-60,176,176,20,P(D));rrect(c,-100,-90,200,60,8,P('paper'));c.restore()
    if k>0:
        y1=230+320*min(1,k*2.5);c.drawLine(X,230,X+6*math.sin(t*9),y1,P(D,1,30))
        g=seg(k,.3,1)
        if g>0:
            c.drawLine(X,230,X,540,P(D,1,30));oval(c,960-340*g,500,700*g,110,P(D));oval(c,960-220*g,512,330*g,26,P('#D08A4A',.8))
            for x,l in((-300,150),(-170,250),(-30,190),(110,290),(240,170)): 
                if abs(x)<340*g: c.drawLine(960+x,560,960+x,560+l*seg(g,.4,1),P(D,1,44))
    c.restore();label(c,'CON DULCE DE LECHE',120,170,92,u(5,'dulce',.4,-.1),'red')
def matcha(c,t):
    m=R(6,'corazón',-.2,.9);c.save();cam(c,1.02+.02*t,960,760);img(c,NYC);rect(c,0,880,W,220,P('#8a5d3b'));rect(c,0,880,W,14,P('#a47c55'));plato(c,960,980,2.1);trozo(c,960,962,2.4,t,.3)
    if m>0:
        c.save();c.translate(960,962);c.scale(2.4,2.4);q=skia.Path();q.moveTo(-86,-4);q.cubicTo(-60,-92*m-4,66,-96*m-4,104,-4);q.close();c.drawPath(q,P('#7E9F45'));q=skia.Path();q.moveTo(-50,-4);q.cubicTo(-36,-62*m-4,40,-64*m-4,66,-4);q.close();c.drawPath(q,P('#9DBB5C'));oval(c,-130*m,-12,240*m,34*m,P('#7E9F45'));oval(c,-80*m,-4,120*m,10,P('#B5CC7C',.8));c.restore()
    c.restore();label(c,'NUEVA YORK',120,170,92,u(6,'nueva',.4,-.1));label(c,'2026',120,170 if RELOJ.t<at(6,'nueva')-.15 else 330,100,u(6,'2026'),'red');tag(c,'TÉ MATCHA',1010,860,1330,330,u(6,'matcha',.4,-.2))
def florida(c,t):
    if RELOJ.t<at(7,'grandes')-.75:
        p=R(7,'pistacho',-.4);grad(c,'#7FC0CB','#F6E3B0');c.drawCircle(1500,300,100,P('#FFF3C2'));c.save();cam(c,1.02+.02*t,960,700);rect(c,-60,600,2100,200,P('sea'));[rect(c,(i*230+40*math.sin(t+i))%1900,620+i%5*28,120,5,P('paper',.45)) for i in range(12)];rect(c,-60,760,2100,400,P('#E9D3A0'));palmera(c,300,900,1.15,t);palmera(c,1640,860,.95,t+2);plato(c,960,990,1.8);trozo(c,960,975,2.0,t,.4,0,'#F6E6B4' if p<=0 else '#C3D08C')
        if p>0: r=random.Random(4);[oval(c,960+r.randint(-230,210),700+r.randint(-24,14)-240*(1-ease(p)),30,18,P(['#8FA84E','#6E8A3A'][i%2])) for i in range(22)]
        c.restore();label(c,'FLORIDA',120,170,100,u(7,'florida',.4,-.1));label(c,'DE PISTACHO',120,320,92,p,'green')
    else:
        T=RELOJ.t-at(7,'grandes')+.75;grad(c,'#8FB6C4','#EFE3C4');[nube(c,300+i*600-30*T,230+i%2*90,1.1) for i in range(4)];rect(c,0,830,W,250,P('#6d6f6c'));rect(c,0,830,W,24,P('#B8B5A6'));[rect(c,(i*260-330*T)%2340-200,960,150,12,P('paper',.7)) for i in range(9)]
        for i in range(7):
            x=(i*520-240*T)+60;resto(c,x,832,2.2,'red');c.drawLine(x+230,832,x+230,440,P('#4b4238',1,14));c.drawCircle(x+230,400,92,P('red'));c.drawCircle(x+230,400,78,P('paper'));trozo(c,x+234,440,.4)
        label(c,'GRANDES CADENAS',120,170,92,R(7,'grandes',-.4),'red')
def sube(c,t):
    fondo(c);d=RELOJ.t>=at(9)-.1;g=9*math.sin(t*2.4);c.save();cam(c,1.0+.012*t,960,700);rect(c,-60,960,2100,200,P('#D8C9A3'));rect(c,-60,960,2100,10,P('#B9A67C'));balanza(c,g,t);c.restore()
    if not d: s=u(8,'sube',.35,-.1);b=u(8,'baja',.35,-.1);lc(c,'¿SUBE...',620,230,130,s,'green');lc(c,'...O BAJA?',1320,230,130,b,'red')
    else: lc(c,'DEPENDE',960,230,130,u(9,None,.35),'ink')
def informe(c,t):
    r=random.Random(15);z=3.9+.05*t;c.save();zoom(c,z,355,440,960,640);img(c,MUNDO);c.restore();pts=[(-120+i*5.4+(j%2)*2.7+r.uniform(-.5,.5),33.6+j*3.3) for j in range(5) for i in range(8-(j%2)) if j or i];pts.sort(key=lambda p:-p[1])
    for i,p in enumerate(pts):
        a=seg(RELOJ.t,at(10,'contó')-.3+(i*7%len(pts))*.075,at(10,'contó')+(i*7%len(pts))*.075)
        if a>0: x,y=mp(p);pop_(c,960+(x-355)*z,640+(y-440)*z+20,a,lambda i=i:resto(c,0,0,.5,['red','green'][i%2]))
    label(c,'ESTADOS UNIDOS',1130,170,84,R(10,'estados'));label(c,'NOVIEMBRE DE 2026',120,170,78,u(10,'noviembre'),'red')
def doble(c,t):
    fondo(c);k=seg(RELOJ.t,at(11)-.1,at(11,'doble')+.5);c.save();cam(c,1.0+.01*t,960,600)
    for i in range(10): pop_(c,420+i*145,470,seg(t,i*.03,.2+i*.03),lambda:resto(c,0,0,.72,'grey'))
    for i in range(20):
        a=seg(k,i/21,i/21+.1)
        if a>0:
            x,y=420+(i%10)*145,750+(i//10)*170;c.save()
            if i==19: c.clipRect(skia.Rect.MakeXYWH(x-75,y-120,90,130))
            c.translate(x,y);c.scale(.72*ease(a),.72*ease(a));resto(c,0,0,1,'red');c.restore()
    c.restore();label(c,'HACE UN AÑO',110,320,66,seg(t,.05,.35));label(c,'AHORA',110,592,66,u(11,'casi',.4,-.2),'red');lc(c,'CASI EL DOBLE',1330,200,120,u(11,'doble',.4,-.2),'red')
def busquedas(c,t):
    fondo(c);k=seg(RELOJ.t,at(12,'búsquedas')-.2,at(12,'27')+.2);q=seg(RELOJ.t,at(13,'tres')-.2,at(13,'subir')+.3);Y=lambda v:900-v*5.6;X=lambda m:330+m*106;A,B,C_=(X(0),Y(100)),(X(9),Y(59.8)),(X(12),Y(73))
    c.save();cam(c,1.0+.004*t,960,620);rect(c,330,900,1330,8,P('ink'));rect(c,322,330,8,578,P('ink'));[rect(c,330,900-i*140,1330,2,P('grey',.35)) for i in range(1,5)]
    a=min(1,k/.75);b=max(0,(k-.75)/.25);pt=lambda p,r,z:(p[0]+(r[0]-p[0])*z,p[1]+(r[1]-p[1])*z)
    if k>0:
        e=pt(A,B,a);poly(c,[(330,900),A,e,(e[0],900)],P('red',.14));c.drawLine(*A,*e,P('red',1,18))
        if b>0: e=pt(B,C_,b);poly(c,[(B[0],900),B,e,(e[0],900)],P('red',.14));c.drawLine(*B,*e,P('red',1,18))
        if q>0: f=pt(B,C_,q);poly(c,[(B[0],900),B,f,(f[0],900)],P('green',.25));c.drawLine(*B,*f,P('green',1,26));e=f if q<1 else e
        c.drawCircle(*A,18,P('ink'));c.drawCircle(*B,18,P('ink')) if a>=1 else None;movil(c,e[0]+(20 if b<=0 else 90),e[1]-20 if b<=0 else e[1]+60,.62,5*math.sin(t*4)) if 0 else c.drawCircle(*e,24,P('ink'))
    movil(c,1770,700,.9,4*math.sin(t*2));c.restore();tx(c,'hace un año',400,975,44);tx(c,'hace 3 meses',X(9),975,44) if a>=1 and k>0 else None;tx(c,'dic. 2026',X(12)+10,975,44) if b>=1 else None
    label(c,'BÚSQUEDAS EN INTERNET',120,170,84,R(12,'búsquedas'));lc(c,'−27 % EN UN AÑO',1290,420,110,R(12,'27',-.1),'red') if RELOJ.t<at(13)-.1 else lc(c,'VUELVEN A SUBIR',1290,420,100,R(13,'volvían'),'green')
def menosmas(c,t):
    m=R(14,'menos',-.35,.3);s=R(14,'más',-.45,.2);grad(c,'#33525a','#1b2d33');c.save();cam(c,1.04+.02*t,960,700);rect(c,-60,960,2100,200,P('#16252a'));balanza(c,13*m+2*s+1.2*math.sin(t*7)*(m>=1),t);c.restore();lc(c,'SE BUSCA MENOS',500,220,92,R(14,'busca',-.1));lc(c,'SE SIRVE MÁS',1420,220,92,R(14,'sirve',-.1),'red')
def clasico(c,t):
    k=R(15,'clásico',-.4,.3);c.save();cam(c,1.03+.02*t,960,700);grad(c,'#2F5D45','#17332a');rect(c,-100,980,2200,200,P('#10251e'));glow(c,960,560,700,.4+.35*k);poly(c,[(760,800),(1160,800),(1130,1080),(790,1080)],P('paper'));poly(c,[(1040,800),(1160,800),(1130,1080),(1040,1080)],P('#CFC7B2'));rect(c,730,770,460,40,P('paper'));rect(c,730,800,460,10,P('#B8AE95'));tarta(c,960,772,1.15,t,.6*(1-k),1)
    a=skia.Rect.MakeXYWH(700,360-500*(1-ease(k)),520,820)
    if k>0: y=770-420*0-600*(1-ease(k));p=skia.Path();p.moveTo(715,y);p.lineTo(715,y-200);p.cubicTo(715,y-430,1205,y-430,1205,y-200);p.lineTo(1205,y);p.close();c.drawPath(p,P('#DDEBEC',.26));c.drawPath(p,P('paper',.8,6));c.drawCircle(960,y-385,22,P('amber'));c.drawLine(770,y-60,770,y-220,P('paper',.55,14))
    c.restore();c.save();c.translate(960,935);f=math.cos(math.pi*k);c.scale(1,max(.04,abs(f)));w=330;rrect(c,-w/2,-58,w,116,12,P('red' if f>0 else 'green'));tx(c,'¿MODA?' if f>0 else 'CLÁSICO',0,30,84,'paper');c.restore()
def aplauden(c,t):
    n=R(16,'todos',-.4,.3);c.save();cam(c,1.03+.02*t,960,760);monte(c,'dia',t);rect(c,-60,850,2100,300,P('#C9BC98'));rect(c,-60,850,2100,16,P('#A8997A'));[rect(c,i*110-40,770,10,82,P('paper')) for i in range(20)];rect(c,-60,762,2100,14,P('paper'))
    plato(c,960,1000,.9);tarta(c,960,996,.88,t,.4)
    for i,x in enumerate((230,440,650)): gente(c,x,1080,1.75,i,0,1,None,.5+.14*math.sin(t*16+i))
    for i,x in enumerate((1240,1430,1620)): gente(c,x+90*n,1080,1.75,i+3,t*5*(0<n<1),1 if n>.3 else -1)
    c.restore();label(c,'EN CASA...',120,170,92,R(16,'casa'));label(c,'...NO TODOS APLAUDEN',830,170,84,n,'red')
def vega(c,t):
    v=R(17,'vasca',-.35,.4);n=R(17,'ana');c.save();cam(c,1.0+.014*t,960,600);img(c,DESK)
    for i,cl in enumerate(('green','#33525a','red')): c.save();c.translate(400+i*18,800-i*40);c.rotate(-9+i*6);rrect(c,-200,-130,400,260,10,P('ink',.35));rrect(c,-208,-140,400,260,10,P(cl));rect(c,-208,-140,32,260,P('ink',.25));rect(c,-120,-70,240,36,P('paper',.8));c.restore()
    cartel(c,1130,650,900,600,-2);trozo(c,0,20,1.3,t);tx(c,'TARTA DE QUESO',0,150,92);tx(c,'VASCA',0,272,104,'red');v>0 and c.drawLine(-160,232,-160+320*v,232,P('ink',1,20));c.restore();c.restore()
    label(c,'ANA VEGA',120,170,104,n);label(c,'HISTORIADORA DE LA COCINA',120,300,60,R(17,'historiadora'),'green');0<v<1 and pluma(c,1130-160+320*v,880)
def abuelas(c,t):
    if RELOJ.t<at(18,'salió')-.25:
        a=R(18,'abuelas',-.1,.5);c.save();cam(c,1.04+.02*t,960,700);img(c,COCINA);hoguera(c,420,900,1.0,t);vecino(c,1240,1070,2.3,1,0,-1,woman=1);mesa(c,860,860,560);queso(c,860,850,.9,0);c.restore();label(c,'¿RECETA DE ABUELAS?',120,170,92,seg(t,.1,.45));a>0 and aspa(c,1240,760,230,a,40)
    else: c.save();T=RELOJ.t-at(18,'salió');cam(c,1.12+.05*T,960,760);img(c,STREET,-190);fachada(c);glow(c,1100,720,420,.45);cocinero(c,1470,1070,1.8,-1);c.restore();label(c,'SALIÓ DE UN SOLO BAR',120,170,92,R(18,'solo'),'green')
def unica(c,t):
    k=seg(t,.15,.8);c.save();cam(c,1.06+.03*t,960,720);img(c,BAR);plato(c,960-360*k,830,1.15);tarta(c,960-360*k,824,1.12,t,.3);x=1320+900*(1-k);plato(c,x,830,1.15);tarta(c,x,824,1.12,t+1,.3,0,.8);c.restore();lc(c,'NO ERA LA ÚNICA',960,200,110,R(19,'única'),'red')
def zuberoa(c,t):
    c.save();cam(c,1.02+.012*t,1000,700);img(c,PRADO);arbol(c,300,960,1.5);arbol(c,1760,950,1.3);caserio(c,1120,980,1.75,1);[gente(c,430+i*150+30*t,1070,1.35,i+2,t*4+i,1) for i in range(2)];c.restore()
    label(c,'OIARTZUN',120,170,86,u(20,'oiartzun'));label(c,'RESTAURANTE ZUBEROA',120,310,80,R(20,'zuberoa'),'red');x=1590;pop_(c,x,560,R(20,'tarta'),lambda:(c.drawCircle(0,-60,190,P('ink')),c.drawCircle(0,-60,176,P('#EFE3C4')),plato(c,0,20,.72),tarta(c,0,16,.68,t,.3,0,.8)))
def azul(c,t):
    b=R(21,'masa',-.3,.4);q=R(21,'azul',-.35,.4);grad(c,'#2F5D45','#17332a');glow(c,960,640,800,.35);c.save();cam(c,1.02+.02*t,960,760);mesa(c,960,900,1300);plato(c,960,900,2.1);trozo(c,960,880,2.3,t,.3,b)
    if q>0: r=random.Random(11);c.save();c.translate(960,880-26*2.3*(b>0));c.scale(2.3,2.3);[(oval(c,x,y,17*ease(q),10*ease(q),P('#4C7391')),oval(c,x+5,y+3,6*ease(q),4*ease(q),P('#2C4A66'))) for x,y in [(-128+i*23+r.randint(-6,6),-98+(i*41%74)) for i in range(11)]];c.restore()
    c.restore();label(c,'LA DE ZUBEROA',120,170,92,seg(t,0,.3));tag(c,'MASA DEBAJO',800,885,560,430,b);tag(c,'UN TOQUE DE QUESO AZUL',1110,700,1100,330,q)
def otaegui(c,t):
    o=seg(t,0,1.1);k=R(22,'1886');c.save();cam(c,1.02+.014*t,960,700);img(c,STREET,-190);pasteleria(c);glow(c,810,720,360,.4);[(plato(c,650+i*150,898,.3),pantx(c,650+i*150,894,.26)) for i in range(3)]
    for i,(x,d) in enumerate(((160,1),(1560,-1),(1780,-1))): persona59(c,x+d*36*t,1075,1.5,i+1,t*4,d,i%2)
    c.restore();label(c,'PASTELERÍA OTAEGUI',120,170,92,R(22,'pastelería'));label(c,'1886',1560,300,130,k,'red')
def pantxineta(c,t):
    h,m,a=R(23,'hojaldre'),R(23,'crema'),R(23,'almendra');s=seg(RELOJ.t,at(23,'pantxineta')+.4,at(23,'hojaldre')+.1);fondo(c,'#E9D9B8');glow(c,960,640,700,.3);c.save();cam(c,1.0+.02*t,960,760);mesa(c,960,930,1800);plato(c,960,930,2.3);pantx(c,960,905,1.75,s);c.restore()
    label(c,'PANTXINETA',120,170,110,R(23,'pantxineta'),'red');tag(c,'HOJALDRE',700,870,200,620,h);tag(c,'CREMA',1250,660,1500,640,m);tag(c,'ALMENDRA',1060,390,1330,300,a)
def ciudadno(c,t):
    n=R(24,'no',-.1,.6);c.save();cam(c,1.02+.014*t,960,640);monte(c,'dia',t);rect(c,-60,830,2100,330,P('#C9BC98'));rect(c,-60,830,2100,14,P('#A8997A'))
    for x,h,cl in((620,190,'red'),(1300,110,'#7d8b88')): rect(c,x-250,1080-h,500,h+60,P(cl));rect(c,x-250,1080-h,500,14,P('paper',.6))
    plato(c,620,888,1.0);pantx(c,620,880,.85);x=1300+0*n;plato(c,x,970,1.0);tarta(c,x,966,.95,t,.5);c.restore();label(c,'PARA OTAEGUI',120,170,80,seg(t,.05,.35));lc(c,'NO REPRESENTA A LA CIUDAD',1220,330,80,R(24,'representa'),'red');n>0 and aspa(c,1310,905,150,n,34)
def pesar(c,t):
    v=R(25,'venden',-.7,.1);p=R(26,'pesar',-.35,.1);T=max(0,RELOJ.t-at(26)+.2);z=1.18+.015*t+.05*seg(T,0,.5);c.save();cam(c,z,840,760);img(c,STREET,-190);pasteleria(c);glow(c,810,720,360,.4);c.save();c.clipRect(skia.Rect.MakeXYWH(530,540,560,360));persona59(c,980,1060,1.45,1,0,-1,1);c.restore();[(plato(c,x,898,.3),pantx(c,x,894,.26)) for x in(610,)]
    if v>0: x=930-170*ease(v);plato(c,x,898,.42);tarta(c,x,896,.42,t,.4)
    c.restore();label(c,'OCTUBRE DE 2025',120,170,84,u(25,'octubre'));label(c,'TAMBIÉN LA VENDEN',1000,1010,84,R(25,'también')*(p<=0),'green');label(c,'A SU PESAR',1220,1010,110,p,'red')
def yel(c,t):
    c.save();cam(c,1.06+.05*t,960,640);img(c,BAR);rect(c,-200,-200,2400,1500,P('#0d1112',.72));poly(c,[(880,-60),(1040,-60),(1330,1080),(590,1080)],P('flame',.16));glow(c,960,600,480,.45);c.save();c.clipRect(skia.Rect.MakeXYWH(-200,-200,2400,1012));cocinero(c,960,1085,2.4,-1);c.restore();rect(c,-100,810,2200,34,P('#6b4630'));rect(c,-100,844,2200,300,P('#3a2518'));plato(c,700,822,.9);tarta(c,700,818,.86,t,.3);c.restore()
    label(c,'¿Y QUÉ OPINA ÉL?',120,170,110,R(27,'opina'),'red')
SC=[(hongkong,1),(asia,2),(baires,4),(dulce,5),(matcha,6),(florida,7),(sube,8),(informe,10),(doble,11),(busquedas,12),(menosmas,14),(clasico,15),(aplauden,16),(vega,17),(abuelas,18),(unica,19),(zuberoa,20),(azul,21),(otaegui,22),(pantxineta,23),(ciudadno,24),(pesar,25),(yel,27)]
MUS=[(1,'alegre'),(8,'curioso'),(14,'alegre'),(16,'curioso'),(20,'sereno'),(24,'curioso'),(27,'misterio')]
SON=[('pop',(1,'mochis')),('pop',2),('pop',(3,'helado')),('bell',(4,'abrió'),0,.05),('swish',(6,'corazón')),('pop',(7,'pistacho')),('swish',8,-.3),('pop',(10,'contó')),('ding',(11,'doble')),('swish',(12,'27'),-.2),('ding',(13,'subir')),('wood',(14,'menos')),('ding',(15,'clásico')),('txala',16,-.4,.05),('swish',(17,'vasca')),('pop',(18,'abuelas')),('pop',(19,'única')),('pop',(21,'masa')),('pop',(21,'azul')),('bell',(22,'1886'),0,.05),('pop',(23,'hojaldre')),('pop',(23,'crema')),('pop',(23,'almendra')),('wood',(24,'representa')),('pop',(25,'venden')),('wood',(26,'pesar'))]

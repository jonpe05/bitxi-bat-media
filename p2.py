from jai import *
import jai
CH='#7A6A4B'                                             # chaqueta de Gantxiki, como en el final de la parte 1
def lz(a,b,k): return a+(b-a)*k
def cestaK(c,x,y,s=1,ang=0,dirn=1,k=1.0):                # cesta que crece: k=0 chistera corta, k=1 cesta punta
    f=lambda a,b:[lz(p,q,k) for p,q in zip(a,b)]
    o=f((-36,-40,-36,-105,34,-146),(-52,-90,-20,-215,96,-262));i=f((22,-108,12,-52,22,10),(30,-190,14,-90,22,10));e=f((40,-126),(100,-238))
    c.save();c.translate(x,y);c.scale(s*dirn,s);c.rotate(ang)
    q=skia.Path();q.moveTo(-16,10);q.cubicTo(*o);q.quadTo(o[4]+14,o[5]+4,*e);q.cubicTo(*i);q.close();c.drawPath(q,P('#B98A4B'));c.save();c.clipPath(q,True)
    for n in range(19): c.drawLine(-70,-n*16+14,130,-n*16-22,P('#8E6330',1,4))
    c.restore();a=skia.Path();a.moveTo(-16,10);a.cubicTo(*o);c.drawPath(a,P('#7A5227',1,9));a=skia.Path();a.moveTo(*e);a.cubicTo(*i);c.drawPath(a,P('#D9B06C',1,6));rrect(c,-19,-14,42,44,12,P('#6E3B22'));c.restore()
def chica(c,x,y,s=1,ang=0,dirn=1): cestaK(c,x,y,s,ang,dirn,0)
def mano(c,x,y,s=1,ang=0,dirn=1): c.drawCircle(x,y,17*s,P('#DDA57C'))
def guante(c,x,y,s=1,ang=0,dirn=1):
    c.save();c.translate(x,y);c.scale(s*dirn,s);c.rotate(ang);q=skia.Path();q.moveTo(-26,24);q.cubicTo(-50,-40,-40,-120,6,-132);q.cubicTo(44,-130,40,-60,28,24);q.close();c.drawPath(q,P('#6E3B22'));c.save();c.clipPath(q,True);oval(c,-8,-112,60,130,P('#8F5233'));c.restore()
    for i in range(4): c.drawLine(-34+i*2,-20-i*24,-22+i*2,-24-i*24,P('#D9B06C',1,4))
    rrect(c,-30,10,62,22,8,P('#4A2616'));c.restore()
FR_={'cerezas':['red','#A8322A'],'manzanas':['#7D9B3E','red','#C4473A'],'alubias':['#5A1F22','#7a2f28']}
def cesto(c,x,y,s=1,ang=0,dirn=1,fruta=None,k=1):        # cesto ovalado; (x,y) es el borde de abajo o la mano
    c.save();c.translate(x,y);c.scale(s*dirn,s);c.rotate(ang)
    if fruta:
        r=random.Random(3);g={'cerezas':17,'manzanas':32,'alubias':13}[fruta];n={'cerezas':34,'manzanas':11,'alubias':60}[fruta]
        for i in range(int(n*k)): xx=r.uniform(-112,112);yy=-86-r.uniform(0,44)*(1-abs(xx)/125);fruta=='alubias' and oval(c,xx-15,yy-9,30,19,P(FR_[fruta][i%2])) or c.drawCircle(xx,yy,g,P(FR_[fruta][i%len(FR_[fruta])]))
    q=skia.Path();q.moveTo(-150,-92);q.quadTo(0,-58,150,-92);q.quadTo(122,4,0,4);q.quadTo(-122,4,-150,-92);q.close();c.drawPath(q,P('#B98A4B'));c.save();c.clipPath(q,True)
    for i in range(14): c.drawLine(-160+i*24,-100,-140+i*24,10,P('#8E6330',1,5))
    c.drawLine(-160,-40,160,-40,P('#D9B06C',.5,5));c.restore();a=skia.Path();a.moveTo(-150,-92);a.quadTo(0,-58,150,-92);c.drawPath(a,P('#7A5227',1,10));c.restore()
def cestoM(c,x,y,s=1,ang=0,dirn=1):                      # el mismo cesto, cogido por un extremo
    c.save();c.translate(x,y);c.scale(s*dirn,s);c.rotate(ang-90);cesto(c,132,82,.95);c.restore()
def nada(*a,**k): pass
def pel(c,x,y,s,tool,brazo,cl=CH,dirn=1,ph=0,boina=1,venda=0,cang=0):
    o=jai.cesta;jai.cesta=tool
    try: h=pelotari(c,x,y,s,brazo,cl,dirn,ph,None,cang,False)
    finally: jai.cesta=o
    if boina: c.save();c.translate(x,y);c.scale(s*dirn,s);oval(c,-34,-322,72,30,P('ink'));rect(c,0,-328,5,10,P('ink'));c.restore()
    if venda: c.drawCircle(*h,17*s,P('#F6EFDC'));c.drawLine(h[0]-12*s,h[1]-6*s,h[0]+12*s,h[1]+4*s,P('#CFC4A8',1,4*s))
    return h
def bz(p): p%=1;return 100-170*seg(p,.45,.86) if p<.88 else -70+170*seg(p,.88,1)
def bola(c,p,x0,y0,x1,y1,suelo,r):                       # ida y vuelta: p=0 golpe, .35 pared, .75 bote
    p%=1
    if p<.35: f=p/.35;x=lz(x0,x1,f);y=lz(y0,y1,f)-60*math.sin(f*3.14)
    elif p<.75: f=(p-.35)/.4;x=lz(x1,lz(x0,x1,.35),f);y=lz(y1,suelo,f*f)
    else: f=(p-.75)/.25;x=lz(lz(x0,x1,.35),x0,f);y=lz(suelo,y0,f)-70*math.sin(f*3.14)
    pelota(c,x,y,r,p*700);.33<p<.45 and flash(c,x1,y1,(p-.33)/.12,60)
def _pl(c):                                              # fronton de pueblo, al aire libre
    img(c,PRADO);rect(c,0,860,1920,220,P('#C9B48A'));rect(c,0,860,1920,16,P('ink',.12))
    q=[(1500,250),(1920,150),(1920,1010),(1500,870)];poly(c,q,P('stone'));p=skia.Path();p.moveTo(*q[0]);[p.lineTo(*z) for z in q[1:]];p.close();c.save();c.clipPath(p,True)
    for i in range(1,8): c.drawLine(1500,250+i*78,1920,150+i*108,P('stone2',1,5));[c.drawLine(1500+n*105+(i%2)*50,130+i*90-n*18,1500+n*105+(i%2)*50,232+i*90-n*18,P('stone2',1,5)) for n in range(5)]
    c.restore();poly(c,[(1500,250),(1920,150),(1920,120),(1490,226)],P('roof'))
PLAZA=cache(_pl)
def _cu(c):                                              # el cuartito, con la ventana de la parte 1
    img(c,PARED);rect(c,0,900,1920,180,P('#7A5434'));[c.drawLine(0,900+i*46,1920,900+i*46,P('#5E3F26',1,4)) for i in range(4)];poly(c,[(1640,0),(1920,0),(1920,1080),(1640,900)],P('ink',.28))
CUARTO=cache(_cu)
def cuarto(c,t,balda=0):
    img(c,CUARTO);c.save();c.translate(330,120);R4=skia.Rect.MakeXYWH(0,0,560,430);c.save();c.clipRect(R4);grad(c,'#55707B','#8FA39F',0,430);poly(c,[(0,430),(0,330),(170,250),(360,320),(560,270),(560,430)],P('hill2'));lluvia(c,t,.75,260);c.restore()
    for r in((-20,-20,600,24),(-20,426,600,30),(-20,-20,24,470),(556,-20,24,470),(270,0,18,430),(0,200,560,16)): rect(c,*r,P('wood'))
    c.restore()
def antes(c,t):
    T=RELOJ.t;g=T>=at(1,'guante')-.15;c.save();cam(c,1.03+.012*t,1000,700);img(c,PLAZA);p=t/1.5+.55
    vecino(c,250,935,1.1,1,0,1);vecino(c,400,930,1.05,3,0,1,1);pel(c,830,985,1.7,guante if g else mano,bz(p),'red' if g else '#3C4A5A');bola(c,p,1010,600,1660,480,960,20);c.restore()
    label(c,'CON LA MANO',120,170,84,u(1,'mano')*(1-g));label(c,'CON GUANTE DE CUERO',120,170,84,u(1,'guante'),'red')
def pesado(c,t):
    img(c,DESK);k=min(1,(max(0,t-.02)/.32)**2);y=lz(-500,800,k);b=1+.05*math.sin(min(1,max(0,t-.34)/.25)*3.14);c.save();cam(c,1.02+.02*t,960,560);oval(c,720,820,500,90,P('ink',.4*k));guante(c,960,y,4.4*b,-10);0<t-.34<.5 and dust(c,960,860,(t-.34)/.5);c.restore();label(c,'PESADOS',120,190,110,u(2,'pesados',.3),'red')
def senpe(c,t):
    m=Map(-1.6,43.28,560+34*t);m.draw(c);m.pin(c,'DONOSTIA','DONOSTIA',.9,'green',-1,46);m.pin(c,'BAIONA','BAIONA',.9,'green',1,46);m.pin(c,(-1.55,43.35),'SAINT-PÉE',u(3,'pée',.4) if 0 else seg(t,.3,.8),'red',1,72)
    k=seg(RELOJ.t,at(3,'Jean')-.4,at(3,'Jean')+.3)
    if k>0: vel(c,.45*k);pel(c,430-700*(1-k),1090,2.5,mano,14+6*math.sin(t*2),boina=0)
    label(c,'JEAN DITHURBIDE',800,790,100,u(3,'Jean'));label(c,'«GANTXIKI»',800,960,130,u(3,'Gantxiki'),'red')
def vecina(c,t):
    img(c,DESK);c.save();cam(c,1.04+.02*t,960,560);carta(c,960,590,860,920,-4);escribe(c,90,130,680,14,seg(t,-.3,2.2));c.restore();pluma(c,1480,900-10*math.sin(t*9));c.restore();label(c,'LA CARTA DE UN VECINO',120,190,76,u(4,'carta'))
def lluvioso(c,t):
    c.save();cam(c,1.02+.012*t,960,640);cuarto(c,t);p=t/1.35+.6;pel(c,860,1000,1.75,mano,bz(p),boina=0);bola(c,p,1040,610,1700,520,980,20);c.restore();label(c,'UN CUARTITO DE SU CASA',120,1010,70,u(4,'cuartito'))
def carta4(c,t):
    d=at(4,'días')-.1-at(4)
    vecina(c,t) if t<d else lluvioso(c,t-d)
def cestos(c,t):
    c.save();cam(c,1.02+.01*t,960,700);img(c,PARED);vel(c,.12);rect(c,0,790,1920,290,P('#8A5F36'));rect(c,0,790,1920,22,P('#A97A4A'))
    for i,f in enumerate(('alubias','cerezas','manzanas')): x=370+i*590;oval(c,x-250,800,500,70,P('ink',.3));k=seg(RELOJ.t,at(5,f)-.45,at(5,f)+.2);cesto(c,x,840,1.75,0,1,f,k)
    c.restore();label(c,'CESTOS OVALADOS',120,190,90,u(5,'ovalados'))
    for i,f in enumerate(('alubias','cerezas','manzanas')): label(c,f.upper(),370+i*590-ancho(f.upper(),66)/2,985,66,u(5,f),'red')
def prueba(c,t):
    T=RELOJ.t;H=[at(6,'dio')+.1,at(7,'una') if 0 else at(7)+.15,at(7,'dos'),at(7,'tres')];g=at(6,'agarró');c.save();cam(c,1.02+.012*t,1000,680);cuarto(c,t)
    k=seg(T,g-.3,g+.1);x=520+330*seg(t,0,g-at(6)+.2);n=[h for h in H if h<=T];nx=[h for h in H if h>T];lst=n[-1] if n else None;br=20
    if k<1: cesto(c,1010,1000,.95*1.3)if k<=0 else None
    if nx and nx[0]-T<.45: br=20-90*seg(T,nx[0]-.45,nx[0]-.13) if nx[0]-T>.13 else -70+170*(1-(nx[0]-T)/.13)
    elif lst: br=100-80*seg(T,lst+.1,lst+.5)
    if k<1: br=20+40*seg(T,g-.5,g-.1)
    pel(c,x,1000,1.75,cestoM if k>0 else mano,br,ph=t*9 if k<=0 else 0,boina=0)
    if lst is None:
        if T>H[0]-.7: f=(T-H[0]+.7)/.7;pelota(c,lz(1500,1075,f),lz(960,600,f)-120*math.sin(f*3.14),20,t*400)
    else:
        d=(nx[0]-lst) if nx else 1.2;f=(T-lst)/d;bola(c,min(.999,f),1075,600,1700,500,980,20);T-lst<.25 and flash(c,1075,600,(T-lst)/.25,90)
    c.restore()
    for i,w in enumerate(('1','2','3')): a=seg(T,H[i+1]-.05,H[i+1]+.2);a>0 and label(c,w,1130+i*170,250,150,a,'red' if i==2 else 'ink')
def funciona(c,t):
    fondo(c,'amber');c.save();c.translate(960,640);c.rotate(t*9)
    for i in range(18): c.save();c.rotate(i*20);poly(c,[(0,0),(1500,-110),(1500,110)],P('red',.85));c.restore()
    c.restore();s=1+.35*seg(t,0,.5);pel(c,860,1230,3.1*s/1.2,cestoM,150+6*math.sin(t*14),boina=0);label(c,'¡FUNCIONÓ!',120,250,150,u(8,'funcionó',.2))
def fecha(c,t):
    img(c,DESK);c.save();cam(c,1.03+.02*t,960,560);carta(c,960,570,900,960,3);escribe(c,90,140,720,5,1);escribe(c,90,660,720,5,1,3);c.restore();c.restore();a=seg(RELOJ.t,at(9,'1857')-.05,at(9,'1857')+.25)
    if a>0 and RELOJ.texto: c.save();c.translate(960,600);c.rotate(-6);z=2-a;c.scale(z,z);rrect(c,-330,-150,660,270,20,P('red',a,16));text(c,'1857',0,85,250,'red',ANTON,a,align='c');c.restore()
def trece(c,t):
    fondo(c);y=900;k=seg(t,.1,1.6);c.drawLine(250,y,250+1105*k,y,P('ink',1,12));T=RELOJ.t
    for i in range(14):
        x=250+i*85
        if k>=i/13.6: c.drawLine(x,y-(34 if i in(0,13) else 18),x,y+(34 if i in(0,13) else 18),P('ink',1,8))
    text(c,'1844',250,1010,72,'ink',ANTON,seg(t,.1,.4),align='c');text(c,'1857',1355,1010,72,'red',ANTON,seg(k,.85,1),align='c');h=.6+1.3*k;pel(c,290+970*k,y-6,h,cestoM if k>.95 else nada,20+60*seg(t,1.7,2.1),ph=t*9 if k<.98 else 0,boina=0)
    label(c,'SI LA CARTA ES CIERTA…',120,180,64,u(10));label(c,'UNOS 13 AÑOS',120,390,150,u(10,'trece'),'red')
def dudas(c,t):
    img(c,DESK);ficha(c,230,270,660,480,'LA CARTA','green',[('1857',1)],seg(t,-.1,.4),-3,170);ficha(c,1030,300,660,480,'OTRAS FUENTES','red',[('1860',u(11,'1860'))],u(11,'fuentes'),3,170)
def chistera(c,t):
    fondo(c,'#22362E');glow(c,1330,560,760,.55);oval(c,1050,930,560,70,P('ink',.4));chica(c,1270,900+8*math.sin(t*2),4.6,-4+5*math.sin(t*1.4));label(c,'CHISTERA',130,600,230,u(12,'chistera',.4),'red')
def rota(c,t):
    fondo(c,'#8E2A2A');k=seg(RELOJ.t,at(13,'muñeca')-.2,at(13,'muñeca')+.9);c.save();cam(c,1.02+.03*t,960,560);c.translate(960,600);c.rotate(-14)
    linea_(c,[(-1200,40),(-120,0)],'#3C4A5A',230);linea_(c,[(-240,4),(170,0)],'#DDA57C',150);rrect(c,150,-105,230,200,70,P('#DDA57C'));[linea_(c,[(350,-75+i*48),(500-abs(i-1.3)*26,-80+i*52)],'#DDA57C',44) for i in range(4)];linea_(c,[(210,-80),(300,-180)],'#C98F68',50)
    for i in range(7):
        if k*7>i: q=min(1,k*7-i);c.save();c.translate(-60+i*42,0);c.rotate(12);rrect(c,-32,-96,64,192*q,12,P('#F6EFDC' if i%2 else '#E4DAC0'));c.restore()
    c.restore();label(c,'UNA MUÑECA ROTA',120,200,110,u(13,'muñeca'))
SAM=[(-77,8),(-72,12),(-62,10.5),(-51,4),(-50,0),(-44,-2.5),(-35,-6),(-35,-9),(-39,-14),(-41,-22),(-48,-26),(-49,-29),(-53,-34),(-58,-34.5),(-57,-38),(-62,-39),(-65,-42),(-66,-47),(-69,-52),(-74,-52),(-74,-42),(-71,-30),(-70,-18),(-76,-14),(-81,-5),(-80,1),(-77,4)]
AFR=[(-6,36),(10,37),(12,33),(60,31),(60,-34),(18,-34),(12,-17),(9,0),(9,4),(-8,4.5),(-13,8),(-17,14.5),(-17,21),(-10,30)]
EUR=[(-9,43.5),(-9,37),(-5.5,36),(-2,36.8),(0,39),(3,42),(7,43.5),(12,42),(16,38),(18,40),(13,45),(60,45),(60,70),(20,70),(8,56),(4,52),(-1.5,49),(-4.5,48.5),(-1.5,46),(-1.8,43.4)]
def oceano(c,t):
    c.drawPaint(P('sea'));[c.drawLine(0,60+i*95,1920,60+i*95,P('paper',.05,3)) for i in range(12)];p=lambda q:(1270+(q[0]+30)*10.5,560-(q[1]-6)*10.5)
    for g in(SAM,AFR,EUR): v=[p(q) for q in g];c.save();c.translate(7,12);poly(c,v,P('ink',.25));c.restore();poly(c,v,P('#D9CDAF'));poly(c,v,P('#8E7F5C',1,5))
    A,B=p((-1.9,43.3)),p((-58.4,-34.6));k=seg(RELOJ.t,at(14,'Errenteria')+.3,at(14,'Buenos'));M=(p((-32,0))[0],p((-32,12))[1]);flecha(c,[A,M,B],k);q=k
    if 0<k<1: x=(1-q)**2*A[0]+2*q*(1-q)*M[0]+q*q*B[0];y=(1-q)**2*A[1]+2*q*(1-q)*M[1]+q*q*B[1];ship(c,x,y,.38,t)
    pel(c,300,1060,2.3,chica,20+4*math.sin(t*2),'#3C4A5A',venda=0);label(c,'MELCHOR GURUCEAGA',120,190,84,u(14,'Melchor'),'red');a=u(14,'Errenteria');a>0 and tag(c,'ERRENTERIA',*A,A[0]-110,A[1]-40,a);a=u(14,'Buenos');a>0 and tag(c,'BUENOS AIRES',*B,B[0]+110,B[1]+50,a)
def flojo(c,t):
    c.save();cam(c,1.05,900,700);img(c,PLAZA);L=.75;br=-70*seg(t,0,.5) if t<L-.12 else -70+150*seg(t,L-.12,L+.25);pel(c,640,990,1.85,chica,br,'#3C4A5A',venda=1);d=t-L
    if d>0: f=min(1,d/.75);x=850+330*f+60*seg(d,.75,1.6);y=600+365*f*f-50*math.sin(f*3.14)-(abs(math.sin((d-.75)*7))*50*max(0,1-(d-.75)) if d>.75 else 0);pelota(c,x,y,22,x)
    c.restore();label(c,'SIN FUERZA',120,190,110,u(15,'fuerza'),'red')
def crece(c,t):
    T=RELOJ.t;k=.5*seg(T,at(16,'larga')-.2,at(16,'larga')+.5)+.5*seg(T,at(16,'curva')-.2,at(16,'curva')+.5);img(c,DESK);S=3.2;c.save();c.translate(0,20);chica(c,430,900,S,-6);X,Y=1130,900;oval(c,X-190,Y+40,460,60,P('ink',.3));cestaK(c,X,Y,S,0,1,k)
    e=at(16,'pelota');d=at(16,'disparada')-.05;Z=((100,-238),(30,-190),(14,-90),(22,10));B=lambda p:tuple(sum(w*z[j] for w,z in zip(((1-p)**3,3*p*(1-p)**2,3*p*p*(1-p),p**3),Z)) for j in(0,1));r=15
    if T>e-.3:
        f=seg(T,e-.3,e);g=seg(T,e,e+.7);o=(T-d)/.22
        if f<1: q=B(0);bx,by=q[0]+16+(1-f)*200,q[1]+10-(1-f)*60
        elif o<=0: q=B(.72*g);bx,by=q[0]+17+math.sin(t*9)*.8,q[1]+4
        elif o<1: q=B(.72*(1-o));bx,by=q[0]+17,q[1]+4
        else: q=B(0);bx,by=q[0]+16+(o-1)*140,q[1]+10-(o-1)*52
        x,y=X+bx*S,Y+by*S;o>=1 and estela(c,x,y,44,300,'red',-20);x<2100 and pelota(c,x,y,r*S,t*300)
    c.restore();label(c,'ANTES',330,1010,60,seg(t,.1,.5));label(c,'MÁS LARGA',120,190,84,u(16,'larga'),'red');label(c,'MÁS CURVA',560,190,84,u(16,'curva'),'red');a=u(16,'instante')*(T<d);a and tag(c,'UN INSTANTE DENTRO',1240,640,1330,900,a)
def honda(c,t):
    grad(c,'#E8B04B','#F1DDB0',0,900);poly(c,[(0,1080),(0,820),(500,700),(1100,800),(1920,690),(1920,1080)],P('hill2'));L=at(17,'honda')-at(17)+.3;h=pel(c,760,1000,2,nada,165,'#4C5B4A');w=-2.2 if t>L else t*15-L*15-2.2;l=230;x,y=h[0]+math.cos(w)*l,h[1]+math.sin(w)*l
    if t<=L: c.drawArc(skia.Rect.MakeXYWH(h[0]-l,h[1]-l,2*l,2*l),math.degrees(w)-110,110,False,P('paper',.45,14))
    c.drawLine(*h,x,y,P('#6E3B22',1,9));c.drawLine(h[0]+8,h[1],x+14,y+6,P('#6E3B22',1,6));oval(c,x-26,y-15,52,30,P('#6E3B22'))
    if t<=L: c.drawCircle(x,y,20,P('stone2'))
    else: d=t-L;bx=x+d*2300;by=y-d*260;estela(c,bx,by,24,360,'red',-7);c.drawCircle(bx,by,24,P('stone2'))
    label(c,'COMO UNA HONDA',1050,900,96,seg(t,.1,.5),'red')
def reves(c,t):
    T=RELOJ.t;L=at(18,'revés');c.save();cam(c,1.04+.012*t,960,700);img(c,PLAZA);br=100+25*seg(T,L-.7,L-.15) if T<L-.12 else 125-225*seg(T,L-.12,L+.16);h=pel(c,860,990,1.95,cesta,br+(0 if T<L+.8 else 95*seg(T,L+1,L+1.7)),'#3C4A5A',-1);d=T-L-.12
    if 0<d<.5: x=1080+d*1300;y=560-d*160;estela(c,x,y,24,min(380,d*1100),'red',-7);pelota(c,x,y,24)
    elif .5<=d<.85: flash(c,1730,480,(d-.5)/.35,100)
    a=u(18,'hombro')
    if a>0: c.drawCircle(860-16*1.95,990-222*1.95,62*a,P('amber',a,12))
    c.restore();label(c,'DE REVÉS',120,190,110,u(18,'revés'),'red');label(c,'DESCANSA EL HOMBRO',120,340,72,a)
def apellido(c,t):
    img(c,DESK);s=['¿GURUCEAGA?','¿GURU…?','¿O DE OTRA FORMA?'];pos=[(620,430,-6),(1420,500,5),(900,800,-2)]
    for i,(x,y,r) in enumerate(pos):
        k=seg(t,.1+i*.75,.45+i*.75)
        if k>0: c.save();c.translate(0,(1-k)*700);carta(c,x,y,760,270,r);text(c,s[i],380,172,96 if i<2 else 78,'red' if i==0 else 'ink',SERIF,align='c');c.restore();c.restore()
    lupa(c,1500+70*math.sin(t*1.6),840+20*math.cos(t*2),1.1)
def punta(c,t):
    c.save();fondo(c,'#A8202C');c.translate(960,1000);[(c.save(),c.rotate(-90+i*15-82+t*2),poly(c,[(0,0),(1700,-90),(1700,90)],P('ink',.16)),c.restore()) for i in range(12)];c.restore();k=seg(t,0,.6);c.save();cam(c,1+.015*t,1350,600);oval(c,1090,930,560,70,P('ink',.35));cesta(c,1290,890,3.1*(.8+.2*k),-3+4*math.sin(t*1.5));c.restore();label(c,'DE UN ARREGLO',130,390,90,u(20,'arreglo'));label(c,'A LA',130,530,70,u(20,'origen'));label(c,'CESTA PUNTA',130,790,170,u(20,'cesta'),'paper','red')
def _ta(c): img(c,PARED);vel(c,.25);rect(c,0,860,1920,220,P('#8A5F36'));rect(c,0,860,1920,26,P('#A97A4A'));rect(c,90,170,520,16,P('wood'));[linea_(c,[(140+i*80,186),(140+i*80+10*math.sin(i),420+30*(i%3))],'#C9A05C',12) for i in range(6)]
TALLER=cache(_ta)
def tejido(c,x,y,s,w,rot=0):                             # w de 0 a 1: el mimbre va cubriendo el armazon
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(rot);q=skia.Path();q.moveTo(-16,10);q.cubicTo(-52,-90,-20,-215,96,-262);q.cubicTo(112,-262,112,-244,100,-238);q.cubicTo(30,-190,14,-90,22,10);q.close()
    for j in range(5): f=j/4;p=skia.Path();p.moveTo(lz(-16,22,f),10);p.cubicTo(lz(-52,14,f),-90,lz(-20,30,f),lz(-215,-190,f),lz(96,100,f),lz(-262,-238,f));c.drawPath(p,P('#7A5227' if j in(0,4) else '#A9793F',1,8 if j in(0,4) else 4))
    c.save();c.clipPath(q,True);N=34;n=int(N*w)
    for i in range(n): c.drawLine(-70,-i*8.6+16,130,-i*8.6-20,P('#D9B06C' if i%2 else '#B98A4B',1,9))
    c.restore()
    if 0<w<1: yy=-n*8.6;xx=20+max(0,-yy-130)*.62;linea_(c,[(xx-10,yy),(xx+50,yy-14),(xx+105,yy+30)],'#D9B06C',5)
    c.restore();return x+s*(20+max(0,w*292-130)*.62+50),y-s*(w*292)
def manos(c,t):
    c.save();cam(c,1.02+.012*t,960,600);img(c,TALLER);oval(c,820,880,480,60,P('ink',.35));w=.12+.7*seg(RELOJ.t,at(21,'armazón')+.6,at(21,'tejido')+.7);hx,hy=tejido(c,1000,880,2.75,0 if RELOJ.t<at(21,'armazón')+.5 else w);g=14*math.sin(t*9)
    linea_(c,[(1960,1000),(1620,760),(hx+20+g,hy)],'#C98F68',62);linea_(c,[(1990,1010),(1700,820)],'green',110);c.drawCircle(hx+20+g,hy,46,P('#DDA57C'));c.restore()
    label(c,'HECHAS A MANO',120,190,84,u(21,'mano'));tag(c,'ARMAZÓN DE MADERA',955,690,760,560,u(21,'armazón'));tag(c,'MIMBRE TEJIDO',1000,800,760,980,u(21,'mimbre'))
def treinta(c,t):
    T=RELOJ.t;k=seg(T,at(22,'tardan'),at(22,'horas')+.5);c.save();cam(c,1.01+.008*t,960,600);img(c,TALLER);gente(c,420,1010,2.15,4,0,1,None,.25+.1*math.sin(t*7));gente(c,1130,1010,2.15,2,0,-1,None,.25+.1*math.sin(t*7+2));rect(c,0,880,1920,200,P('#8A5F36'));rect(c,0,880,1920,24,P('#A97A4A'));tejido(c,745,890,1.75,.05+.95*k);c.restore()
    cx,cy=1560,500;c.drawCircle(cx,cy,215,P('ink'));c.drawCircle(cx,cy,190,P('paper'))
    for i in range(12): a=R(i*30);c.drawLine(cx+math.sin(a)*155,cy-math.cos(a)*155,cx+math.sin(a)*180,cy-math.cos(a)*180,P('ink',1,9))
    for l,v,w in((150,30*k*360,10),(100,30*k*30,16)): a=R(v);c.drawLine(cx,cy,cx+math.sin(a)*l,cy-math.cos(a)*l,P('red' if w==10 else 'ink',1,w))
    label(c,'BIDART',120,190,100,u(22,'Bidart'));label(c,'HERMANOS TAMBOURINDEGUY',120,330,62,u(22,'hermanos'));s=f'{int(30*k)} HORAS';k>0 and label(c,s,1560-ancho('30 HORAS',110)/2,860,110,1,'red')
def sinnombre(c,t):
    fondo(c,'#22362E');glow(c,960,520,800,.35);w=math.sin(t*3)*1.5;c.save();c.translate(960,120);c.rotate(w);[c.drawLine(x,-140,x,200,P('#8E6330',1,10)) for x in(-420,420)];rrect(c,-600,200,1200,420,24,P('wood'));rrect(c,-570,230,1140,360,16,P('#A97A4A'));RELOJ.texto and text(c,'¿?',0,500,260,'paper',ANTON,align='c');c.restore()
def baroja(c,t):
    T=RELOJ.t;J=at(24,'jai');k=seg(T,J-.45,J+.35);c.save();cam(c,1.02+.01*t,960,600);img(c,SALA);glow(c,560,700,900,.5)
    x=470;c.save();c.translate(x,1130);c.scale(2.7,2.7);rrect(c,-62,-215,124,240,34,P('#2f2a28'));poly(c,[(-18,-215),(18,-215),(0,-150)],P('paper'));c.drawCircle(0,-256,40,P('skin'));q=skia.Path();q.moveTo(-40,-256);q.cubicTo(-46,-312,46,-312,40,-256);q.quadTo(24,-296,-40,-256);q.close();c.drawPath(q,P('#4A3A2E'));q=skia.Path();q.moveTo(-39,-250);q.quadTo(-20,-232,0,-240);q.quadTo(20,-232,39,-250);q.quadTo(36,-196,0,-192);q.quadTo(-36,-196,-39,-250);q.close();c.drawPath(q,P('#4A3A2E'));c.drawCircle(-14,-264,4,P('ink'));c.drawCircle(14,-264,4,P('ink'));c.restore()
    rect(c,0,900,1920,180,P('wood'));rect(c,0,900,1920,20,P('#A97A4A'));vela(c,820,900,t);c.restore()
    if k>0: vel(c,.35*k)
    c.save();c.translate(0,900*(1-seg(T,J-1,J-.5)));carta(c,1300,560,900,520,3);w=ancho('Jai Alai',220,SERIF);x0=450-w/2;c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,x0+(w+20)*k,520));text(c,'Jai Alai',x0,330,220,'red',SERIF);c.restore();c.restore();pluma(c,1300-w/2+w*k,600+12*math.sin(t*22)*(0<k<1)+(160*seg(T,J+.4,J+.8)));c.restore()
    b=1-seg(T,J-1,J-.8);label(c,'SERAFÍN BAROJA',900,470,110,u(24,'Serafín')*b,'red');label(c,'PADRE DE PÍO BAROJA',900,620,66,u(24,'padre')*b)
def fiesta(c,t):
    grad(c,'#1B2A4A','#8E3B4A',0,900);[caserio(c,300+i*660,930,.8,1) for i in range(3)];rect(c,0,920,1920,160,P('#2A2521'))
    for j in range(2):
        for i in range(20): x=i*104;y=110+j*110+90*math.sin((i%10)/10*3.14);poly(c,[(x,y),(x+56,y),(x+28,y+64)],P(['red','paper','green'][(i+j)%3]))
    for i in range(8): (vecino(c,160+i*230,1040-abs(math.sin(t*6+i))*46,1.05,i,t*7+i,1 if i%2 else -1,i%2))
    confeti(c,t+1);label(c,'JAI = FIESTA',250,560,130,u(25,'fiesta'),'red');label(c,'ALAI = ALEGRE',1000,560,130,u(25,'alegre'),'green')
def mundo(c,t):
    T=RELOJ.t;k=seg(T,at(26,'acabó')-.2,at(26,'acabó')+.7)
    if k<1:
        c.save();cam(c,1.03+.02*t,960,600);grad(c,'#9CC3CC','#F1E4C4',0,860);rect(c,0,890,1920,190,P('#C9B48A'));rect(c,360,330,1200,570,P('#E7D9BE'));rect(c,360,330,300,570,P('ink',.08));poly(c,[(320,330),(960,170),(1600,330)],P('#A8322A'));rect(c,320,326,1280,30,P('#7a2f28'))
        for i in range(5): x=440+i*225;rect(c,x,690,140,210,P('#3B2A20'));c.drawCircle(x+70,690,70,P('#3B2A20'))
        rrect(c,560,410,800,180,14,P('green'));text(c,'JAI ALAI',960,560,160,'paper',ANTON,align='c');[vecino(c,(200+i*330+t*40)%2000,1010,1,i,t*6+i,1,i%2) for i in range(5)];c.restore()
    if k>0:
        c.saveLayerAlpha(None,int(255*k));c.drawPaint(P('ink'));r=random.Random(2);[c.drawCircle(r.uniform(0,1920),r.uniform(0,1080),r.uniform(1,3.5),P('paper',.6)) for _ in range(90)];X,Y,Rr=960,600,370*(.7+.3*k);c.drawCircle(X,Y,Rr,P('sea'));p=skia.Path();p.addCircle(X,Y,Rr);c.save();c.clipPath(p,True)
        for g in(SAM,AFR,EUR,[(q[0],q[1]) for q in USA]): poly(c,[(X+(q[0]+48-t*3)*7.6,Y-(q[1]-8)*7.6) for q in g],P('#D9CDAF'))
        c.drawCircle(X-110,Y-110,Rr*1.25,P('ink',.0));c.drawCircle(X,Y,Rr-14,P('ink',.18,28));c.restore()
        for i in range(3): a=t*1.6+i*2.09;pelota(c,X+math.cos(a)*560,Y+math.sin(a)*190,34,t*300)
        c.restore()
    label(c,'EL NOMBRE DE UN FRONTÓN',120,170,70,u(26,None,.4)*(1-k));label(c,'EL NOMBRE DE UN DEPORTE',120,170,84,u(26,'deporte'),'red')
def tres(c,t):
    fondo(c);ps=[(400,'cesta'),(960,'pelota'),(1520,'nombre')]
    for x,w in ps:
        k=u(27,w,.35);rrect(c,x-240,250,480,560,26,P('ink',.10));rrect(c,x-230,240,460,560,26,P('#FBF5E4'))
        if k>0:
            c.save();c.translate(x,520);c.scale(.6+.4*ease(k),.6+.4*ease(k))
            if w=='cesta': cesta(c,-50,180,1.45)
            elif w=='pelota': pelota(c,0,0,140,t*40)
            else: rrect(c,-190,-90,380,180,14,P('green'));text(c,'JAI ALAI',0,38,98,'paper',ANTON,align='c')
            c.restore();c.drawCircle(x+200,260,58*k,P('green'));linea_(c,[(x+174,262),(x+194,284),(x+230,238)],'paper',14,k);label(c,w.upper(),x-ancho(w.upper(),72)/2,930,72,k)
def escuela(c,t):
    c.save();cam(c,1.02+.02*t,1300,600);img(c,PLAZA);p=t/1.4+.5
    for i,x in enumerate((330,620)): pel(c,x,985-i*22,1.05,chica,bz(p+.5*i),['#6B3B32','green'][i],ph=0)
    h=pel(c,980,1000,1.2,cesta,bz(p),'red');bola(c,p,1140,700,1660,540,980,17);c.restore();label(c,'¿DÓNDE SE APRENDE?',120,190,96,u(28,'lugar'),'red')
def bizkaia(c,t):
    m=Map(-2.6,43.2,430+170*seg(t,0,2.2));m.draw(c);m.pin(c,'BILBAO','BILBAO',.9,'green',-1,46);a=u(29,'pequeño',.4);x,y=m((-2.5,43.27))
    if a>0:
        for i in range(2): f=(t*.8+i*.5)%1;c.drawCircle(x,y,40+190*f,P('red',(1-f)*.7*a,10))
        c.drawCircle(x,y,74*ease(a),P('red'));RELOJ.texto and text(c,'?',x,y+42,118,'paper',ANTON,a,align='c')
    label(c,'BIZKAIA',120,190,130,u(29,'Bizkaia'))
SC=[(antes,1),(pesado,2),(senpe,3),(carta4,4),(cestos,5),(prueba,6),(funciona,8),(fecha,9),(trece,10),(dudas,11),(chistera,12),(rota,13),(oceano,14),(flojo,15),(crece,16),(honda,17),(reves,18),(apellido,19),(punta,20),(manos,21),(treinta,22),(sinnombre,23),(baroja,24),(fiesta,25),(mundo,26),(tres,27),(escuela,28),(bizkaia,29)]
MUS=[(1,'curioso'),(6,'alegre'),(9,'curioso'),(13,'misterio'),(16,'curioso'),(19,'sereno'),(23,'misterio'),(25,'alegre'),(28,'misterio')]
SON=[('pop',(1,'guante')),('boom',2,.34,.25),('ding',(3,'Gantxiki')),('pop',(5,'alubias')),('pop',(5,'cerezas')),('pop',(5,'manzanas')),('wood',(6,'dio'),.1),('wood',7,.15),('wood',(7,'dos')),('wood',(7,'tres')),('ding',(8,'funcionó')),('wood',(9,'1857')),('ding',(12,'chistera')),('boom',(13,'muñeca'),0,.3),('swish',(14,'Buenos')),('swish',(16,'larga')),('swish',(16,'disparada')),('swish',(18,'revés')),('ding',(20,'cesta')),('ding',(22,'horas')),('swish',(24,'jai')),('txala',25,-.3,.05),('pop',(27,'cesta')),('pop',(27,'pelota')),('pop',(27,'nombre')),('bell',(29,'Bizkaia'))]

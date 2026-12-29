from peces import *
ORIA=[(-2.24,43.0),(-2.19,43.05),(-2.09,43.12),(-2.03,43.2),(-2.03,43.255),(-2.08,43.285),(-2.11,43.31),(-2.135,43.365)]
IRURA=(-2.066,43.166)
def curva(c,pts,k,p):
    if k<=0: return
    q=skia.Path();q.moveTo(*pts[0]);[q.quadTo(*pts[i],(pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2) for i in range(1,len(pts)-1)];q.lineTo(*pts[-1]);m=skia.PathMeasure(q,False);o=skia.Path();m.getSegment(0,m.getLength()*k,o,True);c.drawPath(o,p)
def camino(c,pts,k,cl='red',w=9):
    if k<=0: return
    q=skia.Path();q.moveTo(*pts[0]);q.quadTo(*pts[1],*pts[2]);m=skia.PathMeasure(q,False);L=m.getLength();d=0
    while d<L*k: o=skia.Path();m.getSegment(d,min(d+30,L*k),o,True);c.drawPath(o,P(cl,1,w));d+=52
    return m.getPosTan(L*k)
# ---------- dibujos propios de esta parte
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
def palito(c,x,y,L=420,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);h=L*.2;rrect(c,-L/2+8,-h/2+12,L,h,h*.3,P('ink',.3));rrect(c,-L/2,-h/2,L,h,h*.3,P('#F4EEE0'));c.save();c.clipRect(skia.Rect.MakeXYWH(-L/2,-h/2,L,h*.46));rrect(c,-L/2,-h/2,L,h,h*.3,P('red'));c.restore();[c.drawLine(-L/2+20,-h*.5+h*q,L/2-20,-h*.5+h*q,P('stone2',.6,3)) for q in(.62,.76,.9)];c.restore()
def cangrejo(c,x,y,s=1,t=0):
    c.save();c.translate(x,y);c.scale(s,s);w=math.sin(t*6)*6
    for d in(-1,1):
        for i in range(3): c.drawLine(d*110,10+i*26,d*(190+i*4),-14+i*44+w*(-1)**i,P('#A81F30',1,15));c.drawLine(d*(190+i*4),-14+i*44+w*(-1)**i,d*(206-i*8),40+i*48,P('#A81F30',1,12))
        c.drawLine(d*100,-30,d*180,-110,P('#A81F30',1,24));c.save();c.translate(d*196,-150);c.rotate(d*(18+w));oval(c,-42,-62,84,112,P('red'));poly(c,[(-10,-70),(16,-70),(2,-8)],P('ink',.55));c.restore();c.drawLine(d*36,-60,d*42,-104,P('#A81F30',1,9));c.drawCircle(d*42,-110,15,P('paper'));c.drawCircle(d*42,-110,8,P('ink'))
    oval(c,-150,-72,300,172,P('red'));c.save();c.clipRect(skia.Rect.MakeXYWH(-150,24,300,90));oval(c,-150,-72,300,172,P('#A81F30'));c.restore();c.restore()
def pez(c,x,y,s=1,dirn=1,cl='#DDE2DC'):
    c.save();c.translate(x,y);c.scale(s*dirn,s);poly(c,[(-150,0),(-250,-78),(-226,0),(-250,78)],P('#AEB9B6'));poly(c,[(-60,-60),(20,-118),(70,-60)],P('#AEB9B6'));q=skia.Path();q.moveTo(-170,0);q.cubicTo(-60,-110,140,-100,210,0);q.cubicTo(140,100,-60,110,-170,0);c.drawPath(q,P(cl));q=skia.Path();q.moveTo(-170,0);q.lineTo(210,0);q.cubicTo(140,100,-60,110,-170,0);c.drawPath(q,P('#F6F3EA'));c.drawCircle(148,-22,15,P('ink'));c.drawLine(96,-58,96,54,P('#AEB9B6',1,7));c.restore()
def avion(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);poly(c,[(-120,-8),(-168,-74),(-134,-74),(-76,-10)],P('red'));rrect(c,-150,-26,300,52,26,P('paper'));poly(c,[(20,4),(-60,84),(-22,84),(76,4)],P('stone2'));[c.drawCircle(-80+i*30,-6,6,P('sea')) for i in range(6)];poly(c,[(118,-18),(142,-6),(112,-4)],P('ink'));c.restore()
def maleta(c,x,y,s=1): c.save();c.translate(x,y);c.scale(s,s);rrect(c,-16,-14,32,24,6,P('ink',1,6));rrect(c,-42,0,84,60,8,P('#7a5535'));rect(c,-42,24,84,7,P('#5a4030'));c.restore()
def copa(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);[c.drawArc(skia.Rect.MakeXYWH(d*150-60,-330,120,150),0,360,False,P('#C98A2B',1,20)) for d in(-1,1)];q=skia.Path();q.moveTo(-150,-370);q.lineTo(150,-370);q.cubicTo(150,-160,60,-130,0,-120);q.cubicTo(-60,-130,-150,-160,-150,-370);c.drawPath(q,P('amber'));q=skia.Path();q.moveTo(40,-370);q.lineTo(150,-370);q.cubicTo(150,-160,60,-130,0,-120);q.cubicTo(50,-170,60,-260,40,-370);c.drawPath(q,P('#C98A2B'));rect(c,-22,-130,44,70,P('#C98A2B'));rect(c,-90,-64,180,64,P('ink'));rect(c,-46,-48,92,30,P('amber'));c.restore()
def cactus(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);g='#3F6B45';rrect(c,-28,-330,56,336,28,P(g));[(rrect(c,min(d*28,d*110),yy,82,40,20,P(g)),rrect(c,d*92-20,yy-110,40,148,20,P(g))) for d,yy in((-1,-170),(1,-215))];rrect(c,6,-320,14,316,7,P('#2C4E33'));c.restore()
def fabrica(c,x,y,s=1,t=0,k=1):
    c.save();c.translate(x,y);c.scale(s,s);c.clipRect(skia.Rect.MakeXYWH(-420,-520*k,900,520*k+2));rect(c,250,-430,54,300,P('roof2'));rect(c,250,-430,54,26,P('paper'));k>=1 and smoke(c,277,-440,t,.8,'paper',.3)
    for i in range(4): poly(c,[(-340+i*150,-230),(-340+i*150,-330),(-190+i*150,-230)],P('red' if i%2==0 else '#A81F30'))
    rect(c,-340,-232,680,232,P('wall'));rect(c,-340,-60,680,60,P('stone2'));[(rect(c,-300+i*120,-190,80,80,P('sea')),rect(c,-262+i*120,-190,6,80,P('wall'))) for i in range(5)];rect(c,-60,-96,120,96,P('ink'));c.restore()
def interior(c,t): img(c,PARED);vel(c,.12);rect(c,-60,960,2040,220,P('#4d3827'));rect(c,-60,956,2040,10,P('#6d4b30'))
def conta(c,x,y,s,d=1,br=0,ph=0,k=0,pelo='#2b221e'):          # hombre de pelo corto, sin mochila
    a,b=GC[k%6];c.save();c.translate(x,y);c.scale(s*d,s)
    for q in(-1,1): c.drawLine(0,-122,q*4,-8,P(b,1,21));c.drawLine(q*6-2,-4,q*6+16,-4,P('paper',1,10))
    rrect(c,-27,-218,50,108,14,P(a));oval(c,-14,-262,34,40,P('skin'));q=skia.Path();q.moveTo(-16,-236);q.cubicTo(-26,-276,24,-280,21,-252);q.quadTo(4,-256,-4,-246);q.lineTo(-8,-232);q.close();c.drawPath(q,P(pelo))
    if br: c.drawLine(-2,-202,26,-202-20*br,P(a,1,16));c.drawLine(26,-202-20*br,44,-202-70*br,P(a,1,14));c.drawCircle(46,-206-74*br,7,P('skin'))
    else: c.drawLine(-2,-202,-4,-160,P(a,1,16));c.drawLine(-4,-160,8,-128,P(a,1,14));c.drawCircle(9,-124,7,P('skin'))
    c.restore()
def cartel(c,x,y,w,h,rot=0,cl='#F6F1E2'): c.save();c.translate(x,y);c.rotate(rot);rrect(c,-w/2+12,-h/2+16,w,h,18,P('ink',.4));rrect(c,-w/2,-h/2,w,h,18,P(cl));c.restore()
# ---------- escenas
def texas(c,t):
    k=ease(u(1,'sino',.6,-.15));c.save();cam(c,1.05+.015*t,900,700);cielo(c);lomas(c);rio(c,t,800,'#14303A');q=skia.Path();q.moveTo(980,1100);q.cubicTo(1060,950,1120,850,1260,840);q.lineTo(2000,830);q.lineTo(2000,1100);q.close();c.drawPath(q,P('#1A231C'));angulero(c,1480,856,2.0,t);c.restore()
    label(c,'RÍO ORIA, GIPUZKOA',130,240,110,seg(t,.15,.6));equis(c,960,640,250,u(1,'río',.5,.15),w=60)
    if k<=0: return
    c.save();c.clipRect(skia.Rect.MakeXYWH(W*(1-k),0,W+5,H));grad(c,'#E9A24A','#F3DDA8');c.drawCircle(1350,430,170,P('#F6EBCB'));[poly(c,[(x,760),(x+60*z,760-250*z),(x+330*z,760-250*z),(x+400*z,760)],P(cl)) for x,z,cl in((120,1,'#B4552F'),(1450,1.2,'#A34A2A'),(760,.6,'#C46A3C'))];rect(c,0,750,W,340,P('#D08A4B'));poly(c,[(900,750),(1000,750),(1500,1090),(500,1090)],P('#5a4a42'));[poly(c,[(946-z,q),(954+z,q),(956+z*1.6,q+h),(944-z*1.6,q+h)],P('paper')) for z,q,h in((1,790,24),(4,850,40),(10,940,70))];cactus(c,330,960,1.25);cactus(c,1620,900,.9);c.restore()
    label(c,'TEXAS',640,380,260,u(1,'texas',.4,-.1),'red')
def premio(c,t):
    b=RELOJ.t>=at(2,'mandó')-.1
    if not b:
        c.save();cam(c,1.03+.015*t,1300,700);fondo(c,'green');[poly(c,[(1330,560),(1330+1700*math.cos(a),560+1700*math.sin(a)),(1330+1700*math.cos(a+.13),560+1700*math.sin(a+.13))],P('paper',.09)) for a in(i*.3927+t*.12 for i in range(16))];k=ease(seg(t,.3,.9));copa(c,1330,1000+600*(1-k),1.75);c.restore();label(c,'1986',130,430,230,u(2,'1986'),'red');label(c,'LA EMPRESA GANA UN PREMIO',130,640,88,u(2,'empresa'));return
    z=RELOJ.t-at(2,'mandó')+.1;k=seg(z,.1,4);fondo(c,'#2B5E6B');[c.drawLine(i*160,0,i*160,H,P('paper',.07,3)) for i in range(13)];[c.drawLine(0,i*160,W,i*160,P('paper',.07,3)) for i in range(7)];A=(1620,500);B=(250,560);p=camino(c,[A,(930,-60),B],k);[(c.drawCircle(*q,26,P('red')),c.drawCircle(*q,11,P('paper'))) for q in(A,B)]
    if p: v=p[1];avion(c,p[0].x(),p[0].y()-10,.95,0) if 0 else (c.save(),c.translate(p[0].x(),p[0].y()),c.rotate(math.degrees(math.atan2(-v.y(),-v.x()))),c.scale(-1,1),avion(c,0,0,.95),c.restore())
    label(c,'GIPUZKOA',1480,610,64,1);label(c,'TEXAS',170,760,64,1);e=ease(u(2,'contable',.5,-.4));conta(c,960,1130+500*(1-e),2.3,-1);maleta(c,925,825+500*(1-e),1.6)
    label(c,'UN CONTABLE JOVEN',1150,800,76,u(2,'contable'));label(c,'ÁLVARO AZPEITIA',1150,940,96,u(2,'álvaro',.5),'red')
def sala(c,t,f,z=1):
    c.drawColor(skia.Color(14,17,20));glow(c,960,430,1100,.22,'paper');rect(c,380,90,1160,620,P('ink'));c.save();c.clipRect(skia.Rect.MakeXYWH(400,110,1120,580));f();[rect(c,400,(110+i*14+t*20)%700,1120,3,P('ink',.10)) for i in range(50)];c.restore()
    for j,(y,s) in enumerate(((930,1),(1080,1.4))): [(c.drawCircle(x,y-90*s,54*s,P('#07090b' if j else '#1a2126')),rrect(c,x-90*s,y-40*s,180*s,260*s,60*s,P('#07090b' if j else '#1a2126'))) for x in range(120+j*110,1960,250+j*60)]
def video(c,t):
    def f():
        rect(c,400,110,1120,580,P('#F1E6CC'));c.drawCircle(960,350,150,P('red'));poly(c,[(560,690),(890,370),(1030,370),(1360,690)],P('#3B6270'));poly(c,[(822,436),(890,370),(1030,370),(1098,436),(1030,420),(990,456),(940,418),(890,452)],P('paper'));q=skia.Path();q.moveTo(400,650);[q.lineTo(400+i*30,650+12*math.sin(i*.9+t*3)) for i in range(39)];q.lineTo(1560,700);q.lineTo(400,700);q.close();c.drawPath(q,P('sea'))
    c.save();cam(c,1.02+.03*t,960,400);sala(c,t,f);c.restore();label(c,'UN VÍDEO JAPONÉS',560,880,120,u(3,'vídeo'),'red')
def falso(c,t):
    k=u(4,'convertido',.7);c.save();cam(c,1.02+.012*t,960,560);fondo(c,'#1E3A44');[rect(c,0,i*18,W,4,P('ink',.16)) for i in range(60)];cartel(c,470,500,740,560,-2);cartel(c,1450,500,740,560,2);pez(c,480,500+8*math.sin(t*3),1.15);e=ease(u(4,'falso',.5,-.3));e>0 and [palito(c,1450,400+i*105,520*e,-6) for i in range(3)];flecha(c,[(850,500),(1070,500)],k,'amber',34);c.restore();label(c,'PESCADO BLANCO',190,920,104,u(4,'pescado'));label(c,'FALSO MARISCO',1170,920,104,u(4,'falso'),'red')
def palitos(c,t):
    c.save();cam(c,1.03+.02*t);img(c,DESK);c.drawCircle(972,520,376,P('ink',.35));c.drawCircle(960,500,370,P('paper'));c.drawCircle(960,500,290,P('#DCD3BC'));[palito(c,960+dx,500+dy-500*(1-ease(seg(t,.12*i,.12*i+.35))),430,r) for i,(dx,dy,r) in enumerate(((-20,-130,-8),(30,-30,5),(-10,75,-4),(20,175,7)))];c.drawLine(1420,140,1560,860,P('#5a2a20',1,20));c.drawLine(1490,130,1600,850,P('#7a3a2a',1,20));c.restore();label(c,'PALITOS DE CANGREJO',500,980,120,u(5,'palitos'),'red')
def pregunta(c,t):
    def f(): rect(c,400,110,1120,580,P('#F1E6CC'));[palito(c,960,250+i*150,620,-5) for i in range(3)]
    c.save();cam(c,1.12+.02*t,900,600);sala(c,t,f);c.restore();vel(c,.35);glow(c,1330,560,620,.5);conta(c,1330,1180,2.9,-1,ease(u(6,'hizo',.5)));bocadillo(c,'¿Y SI...?',1050,480,u(6,'pregunta',.4,-.3),130);label(c,'LA PREGUNTA DEL MILLÓN',130,960,96,u(6,'millón',.5,-.3),'red')
def imitar(c,t):
    b=u(7,'por',.5,-.1);fondo(c,'#DCD3BC');rect(c,960,0,960,H,P('green'));c.save();cangrejo(c,480,470,1.35,t);c.restore();e=ease(u(7,'imitar',.5));e>0 and palito(c,480,760,440*e,-4)
    label(c,'CANGREJO',250,960,120,u(7,'cangrejo'));b>0 and angula(c,1440,480+10*math.sin(t*3),760,t,-6,1,1);b>0 and grande_q(c,1440,810,ease(b));label(c,'¿Y UNA ANGULA?',1130,960,120,u(7,'angula',.4,-.55),'red')
def grande_q(c,x,y,a): RELOJ.texto and text(c,'¿?',x,y,230,'amber',a=a,align='c')
def surimi(c,t):
    c.save();cam(c,1.03+.012*t,1200,620);img(c,DESK);rrect(c,872,292,900,620,40,P('ink',.35));rrect(c,860,270,900,620,40,P('#B98A56'));[rect(c,880,340+i*110,860,4,P('#8f6638')) for i in range(5)];k=ease(u(8,'carne',.8,-1.2));r=random.Random(4)
    if k<1: c.saveLayerAlpha(None,int(255*(1-k)));pez(c,1290,590,1.45);c.restore()
    if k>0:
        for i in range(int(130*k)): a=r.uniform(0,6.28);d=r.uniform(0,1)**.5;c.save();c.translate(1290+300*d*math.cos(a),610+170*d*math.sin(a));c.rotate(r.uniform(0,180));rrect(c,-28,-15,56,30,10,P(('#F4EEE0','#E6D9C6','#EFD3C6')[i%3]));c.restore()
    h=abs(math.sin(t*7))*90 if .5<t<3.8 else 90;c.save();c.translate(1290+130*math.sin(t*1.7),420-h);c.rotate(-6);poly(c,[(-260,0),(200,0),(200,130),(-200,130),(-260,70)],P('stone'));rect(c,-250,112,450,18,P('paper'));rrect(c,200,16,210,54,18,P('ink'));c.restore();c.restore()
    label(c,'SURIMI',110,400,230,u(8,'surimi'),'red');label(c,'CARNE PICADA',110,590,110,u(8,'carne'));label(c,'HARAGI TXIKITUA',110,730,70,u(8,'picada',.4,-.3),'green')
def proceso(c,t):
    fondo(c);X=(340,960,1580);A=(u(9,'pica'),u(9,'pasta',.5,-.35),u(9,'forma',.5,-.8))
    for i,(x,a) in enumerate(zip(X,A)):
        if a<=0: continue
        c.save();c.translate(x,480);c.scale(ease(a),ease(a));c.drawCircle(8,12,250,P('ink',.25));c.drawCircle(0,0,250,P(('#2F5560','green','red')[i]))
        if i==0: pez(c,-10,30,.8);c.save();c.translate(10,-110+55*abs(math.sin(t*7)));poly(c,[(-130,-60),(90,-60),(90,20),(-90,20),(-130,-20)],P('stone'));rrect(c,90,-52,100,32,10,P('ink'));c.restore()
        if i==1: oval(c,-170,-70,340,120,P('paper'));oval(c,-150,-58,300,94,P('#EFD9CB'));q=skia.Path();q.moveTo(-170,-10);q.cubicTo(-160,170,160,170,170,-10);q.quadTo(0,110,-170,-10);c.drawPath(q,P('stone2'));c.drawLine(40*math.sin(t*6),-20+12*math.cos(t*6),110,-210,P('wood',1,22))
        if i==2: [falsa(c,0,-110+j*56,330,(-1)**j*5,t*2+j) for j in range(5)]
        c.restore()
    for i in(0,1): flecha(c,[(X[i]+265,480),(X[i+1]-300,480)],seg(A[i+1],0,1),'ink',24)
    label(c,'1. PICAR',215,880,100,A[0]);label(c,'2. PASTA',830,880,100,A[1]);label(c,'3. OTRA FORMA',1290,880,100,A[2],'red')
def viajes(c,t):
    if RELOJ.t<at(10,'científicos')-.25:
        fondo(c,'#2B5E6B');[c.drawLine(i*160,0,i*160,H,P('paper',.07,3)) for i in range(13)];[c.drawLine(0,i*160,W,i*160,P('paper',.07,3)) for i in range(7)];A=(300,700);B=(1600,600);c.drawCircle(*B,150,P('paper'));c.drawCircle(*B,84,P('red'));p=camino(c,[A,(950,60),B],seg(t,.1,1.5),'amber');c.drawCircle(*A,28,P('red'));p and avion(c,p[0].x(),p[0].y()-20,1.1,math.degrees(math.atan2(p[1].y(),p[1].x())));label(c,'GIPUZKOA',160,840,90,1);label(c,'JAPÓN',1500,890,90,u(10,'japón'),'red');return
    z=RELOJ.t-at(10,'científicos')+.25;c.save();cam(c,1.03+.012*z,960,700);interior(c,t);vel(c,.2,'sea');[gente(c,x,1010,2.3,k,0,d,'#10181c' if 0 else None,.4) for x,k,d in((330,2,1),(1640,4,-1))];[rrect(c,x-62,1010-500,116,300,20,P('paper')) for x in(330,1640)];mesa(c,960,800,1150)
    for i in range(6):
        x=520+i*176;f=seg(z,.15*i,.15*i+.3);cl=('red','amber','green')[i%3];rrect(c,x-30,600,60,200,28,P('paper',.35));rrect(c,x-30,800-120*f,60,120*f,24,P(cl,.85));[c.drawCircle(x-10+j*10,760-((z*90+j*40+i*20)%90),6,P('paper',.6)) for j in range(3)]
    c.restore();label(c,'CIENTÍFICOS',130,220,110,u(10,'científicos'))
    for i in range(9): equis(c,660+i*78,370,26,seg(RELOJ.t,at(10,'muchísimas')+.1*i,at(10,'muchísimas')+.1*i+.2),w=13)
    label(c,'PRUEBAS Y MÁS PRUEBAS',980,220,84,u(10,'muchísimas'),'red')
def reunion(c,t,z,zoom=1.02):
    c.save();cam(c,zoom+.012*t,960,640);interior(c,t);rect(c,1010,170,330,330,P('ink'));rect(c,1026,186,298,298,P('sea2'));poly(c,[(1026,484),(1110,330),(1190,410),(1260,340),(1324,430),(1324,484)],P('hill'));rect(c,1168,186,12,298,P('ink'));conta(c,430,1040,2.5,1,0,0,2,'#8f897c');conta(c,1490,1040,2.5,-1,z);mesa(c,960,800,1300);c.restore()
def socio(c,t):
    reunion(c,t,0);k=u(11,'palitos',.4,-.3)
    if k>0: e=ease(k);c.save();c.translate(635,430);c.scale(e,e);rrect(c,-250,-290,600,240,34,P('paper'));poly(c,[(-170,-60),(-110,-60),(-190,0)],P('paper'));palito(c,50,-200,440,-4);palito(c,50,-115,440,3);c.restore()
    label(c,'EL SOCIO JAPONÉS',130,1010,84,u(11,'socio'));label(c,'¿UNA FÁBRICA DE PALITOS?',960,1010,84,u(11,'fábrica'),'red')
def convence(c,t):
    c.save();cam(c,1.03+.02*t);img(c,DESK);c.save();carta(c,960,500,1500,760,-1.5,'#1F4A66');[c.drawLine(i*75,0,i*75,760,P('paper',.1,2)) for i in range(1,20)];[c.drawLine(0,i*76,1500,i*76,P('paper',.1,2)) for i in range(1,10)];rect(c,26,26,1448,708,P('paper',.7,5));k=u(12,'hacer',.4);palito(c,750,190,560,-2);equis(c,750,190,110,u(12,'convenció',.5),w=30)
    if k>0: c.save();c.clipRect(skia.Rect.MakeXYWH(200,300,1100*ease(k),360));[falsa(c,750,400+i*95,960,0,t*1.5+i) for i in range(3)];c.restore()
    c.restore();c.restore();label(c,'ANGULAS FALSAS',560,990,150,u(12,'angulas'),'red')
def irura(c,t):
    c.save();cam(c,1.02+.01*t,960,700);img(c,PRADO);[arbol(c,x,800,s) for x,s in((80,1.1),(1130,.8),(1800,1))];caserio(c,1010,800,.45);fabrica(c,490,812,1.15,t,ease(seg(t,.4,1.5)));c.restore();rio(c,t,850,'#3B6B74')
    label(c,'IRURA',130,230,190,u(13,'irura'),'red');k=ease(u(13,'pequeño',.5,-.2))
    if k>0:
        c.save();c.translate(700*(1-k),0);cartel(c,1500,400,640,620,2);c.save();o=skia.Path();o.addRect(skia.Rect.MakeXYWH(1205,115,590,570));c.clipPath(o,skia.ClipOp.kIntersect,True);rect(c,1205,115,590,570,P('hill'));F=lambda q:(1500+(q[0]+2.066)*1500,400-(q[1]-43.2)*1700);p=[F(q) for q in ORIA];rect(c,1205,115,590,F((0,43.33))[1]-115,P('sea'));curva(c,p,1,P('#7FB4BD',1,20));q=F(IRURA);c.drawCircle(*q,24+5*math.sin(t*5),P('red'));c.drawCircle(*q,10,P('paper'));RELOJ.texto and (text(c,'IRURA',q[0]-36,q[1]+16,62,'paper',align='r'),text(c,'MAR',1230,170,44,'paper'));c.restore();c.restore()
    label(c,'EL MISMO RÍO ORIA',980,960,110,u(13,'oria',.5,-.4),'green')
def examen(c,t):
    c.save();cam(c,1.04+.03*t);img(c,DESK);vel(c,.25);c.save();carta(c,960,520,820,860,-3,'#F6F1E2');RELOJ.texto and text(c,'EXAMEN',410,150,130,'ink',align='c');rect(c,60,190,700,6,P('ink'));[(rect(c,70,260+i*110,56,56,P('ink',1,6)),escribe(c,160,276+i*110,560,1,1,i,40)) for i in range(5)];c.restore();c.restore();label(c,'EL MÁS DIFÍCIL',560,960,150,u(14,'más'),'red')
def cena(c,t):
    k=ease(u(15,'era',.45,1.0));k=ease(seg(RELOJ.t,at(15,'cena')-.65,at(15,'cena')-.2));interior(c,t);vel(c,.45,'sea');mesa(c,960,800,1300)
    for x,cl,w in((600,'red',1),(960,'green',1.3),(1320,'amber',1)): c.save();c.translate(x,800);c.scale(w,w);poly(c,[(-26,-250),(26,-250),(26,-150),(110,0),(-110,0),(-26,-150)],P('paper',.4));poly(c,[(-56,-90),(56,-90),(106,-4),(-106,-4)],P(cl,.85));rect(c,-36,-262,72,16,P('paper',.6));c.restore()
    label(c,'¿UN LABORATORIO?',130,250,120,u(15,'laboratorio')*(1-k));equis(c,960,640,230,u(15,'laboratorio',.4,.25)*(k<1),w=56)
    if k>0: c.save();c.clipRect(skia.Rect.MakeXYWH(0,H*(1-k),W,H));txoko(c,t,1.15);c.restore();label(c,'UNA CENA',660,270,190,u(15,'cena',.3,-.3),'red')
def txoko(c,t,z=1,n=4,arr=0):                              # comedor de una sociedad gastronómica
    c.save();cam(c,z,960,760);interior(c,t);rect(c,-60,120,2040,34,P('wood'));[(c.drawLine(x,150,x,200,P('ink',1,5)),oval(c,x-26,196,52,84,P('#8A3B24')),oval(c,x-20,204,20,60,P('#A95232'))) for x in range(150,560,90)];[(c.drawCircle(1450+i*170,340,78,P('wood')),c.drawCircle(1450+i*170,340,62,P('#8a6240')),c.drawCircle(1450+i*170,340,10,P('ink'))) for i in range(3)];rect(c,1330,416,560,20,P('wood'));[(c.drawLine(x,0,x,150,P('ink',1,5)),poly(c,[(x-60,190),(x-24,140),(x+24,140),(x+60,190)],P('red')),glow(c,x,220,420,.35)) for x in(700,1180)]
    [(gente(c,x,1000,2.05,k,0,d,None,arr) if i==1 else conta(c,x,1000,2.05,d,arr*(i==3),0,k,('#8f897c','','#2b221e','#6B3B32')[i])) for i,(x,k,d) in enumerate(((330,2,1),(700,4,1),(1210,0,-1),(1590,2,-1))[:n])];rect(c,120,770,1680,40,P('#7a5535'));rect(c,140,810,1640,300,P('#5a4030'));[(rrect(c,x-13,650,26,120,8,P('#2F5B3A')),rect(c,x-6,618,12,40,P('#2F5B3A'))) for x in(520,1400)];[(poly(c,[(x-20,700),(x+20,700),(x+12,770),(x-12,770)],P('paper',.5)),poly(c,[(x-16,730),(x+16,730),(x+12,768),(x-12,768)],P('#7E1F2B'))) for x in(440,840,1080,1480)];c.restore()
def sociedad(c,t):
    if RELOJ.t<at(16,'clubes')-.15:
        c.save();cam(c,1.05+.02*t,900,650);img(c,STREET);rect(c,520,250,900,760,P('stone'));rect(c,520,250,900,24,P('stone2'));q=skia.Path();q.moveTo(760,1010);q.lineTo(760,600);q.cubicTo(760,430,1180,430,1180,600);q.lineTo(1180,1010);q.close();c.drawPath(q,P('green'));c.drawLine(970,474,970,1010,P('ink',.6,8));[c.drawCircle(x,760,14,P('amber')) for x in(940,1000)];glow(c,970,560,420,.3);c.restore();label(c,'PAÍS VASCO',130,250,130,u(16,'país'));label(c,'SOCIEDAD GASTRONÓMICA',420,900,120,u(16,'sociedades'),'red');label(c,'ELKARTE GASTRONOMIKOA',420,1020,64,u(16,'gastronómicas'),'green');return
    z=RELOJ.t-at(16,'clubes');txoko(c,t,1.02+.012*z,4,1);[lado(c,x,770,.95,t+i) for i,x in enumerate((640,960,1280))];label(c,'AMIGOS',130,990,110,u(16,'amigos'));label(c,'COCINAR',700,990,110,u(16,'cocinar'),'green');label(c,'Y COMER',1310,990,110,u(16,'comer',.4,-.35),'red')
def publico(c,t):
    c.save();cam(c,1.25+.05*t,960,560);txoko(c,t);c.restore();vel(c,.35,'red');label(c,'AQUÍ NO SE PERDONA',430,960,150,u(17,'perdona',.5,-.3),'red');[bocadillo(c,s,x,390,seg(t,.15+i*.3,.4+i*.3),84,d) for i,(s,x,d) in enumerate((('A VER...',590,1),('HUM...',1200,-1),('¿Y ESTO?',1660,-1)))]
def sirve(c,t):
    k=ease(seg(t,0,.8));c.save();cam(c,1.03+.02*t);img(c,DESK);[(c.drawCircle(x+6,y+10,150,P('ink',.3)),c.drawCircle(x,y,146,P('paper')),c.drawCircle(x,y,108,P('#DCD3BC'))) for x,y in((250,260),(1680,260),(250,880),(1680,880))];y=1500-960*k;c.drawLine(700,y+560,760,y+250,P('red',1,120));c.drawLine(1220,y+560,1160,y+250,P('red',1,120));[c.drawCircle(x,y+225,58,P('skin')) for x in(772,1148)];plato(c,960,y,1.15);c.restore();label(c,'SU INVENTO',700,190,140,u(18,'invento',.4,-.2),'red')
def prueban(c,t):
    c.save();txoko(c,t,1.1+.01*t);c.restore();lado(c,960,800,1.7,t);bocadillo(c,'¡DE FRANCIA!',600,410,u(19,'francia',.4,-.1),100);bocadillo(c,'¡DE MARRUECOS!',1320,410,u(19,'marruecos',.4,-.1),100,-1);label(c,'¡CUELA!',760,1010,150,u(19,'marruecos',.25,.3),'green')
def mira(c,t):
    k=ease(seg(t,.3,1.7));c.save();cam(c,1.1+.5*k,960,560);img(c,DESK);plato(c,960,560,1.2);c.restore();x=1700-700*k;y=250+300*k;lupa(c,x,y,2.3);label(c,'ALGUIEN SE FIJÓ',130,240,120,u(20,'alguien',.5),'ink');label(c,'DE CERCA',130,980,150,u(20,'cerca',.4,-.2),'red')
def mirada(c,t):
    img(c,DESK);vel(c,.2);c.save();o=skia.Path();o.addCircle(960,520,440);c.clipPath(o,skia.ClipOp.kIntersect,True);c.drawPaint(P('#D9A441'));r=random.Random(3)
    for i in range(16): falsa(c,r.uniform(560,1360),130+i*52,900,r.uniform(-24,24),i+t*.5,6)
    c.restore();c.drawCircle(960,520,452,P('ink',1,44));c.drawLine(1290,850,1560,1120,P('ink',1,90));label(c,'¿HOLA?',130,300,130,seg(t,.1,.5));label(c,'NADIE MIRA',1330,300,130,u(21,'devolvió',.4,.5),'red')
def ojos(c,t):
    fondo(c,'green');rect(c,0,540,W,540,P('red'));c.save();cam(c,1+.02*t);angula(c,1000,290,1350,t,0,1,1);k=u(22,'tenían',.5,-.3);[falsa(c,1000,750,1350,0,t*2)];c.restore();o=(1605,258)
    c.drawCircle(*o,86,P('amber',seg(t,.1,.4),14));label(c,'DE VERDAD',110,160,96,seg(t,.05,.4));label(c,'FALSA',110,680,96,seg(t,.3,.7));label(c,'SIN OJOS',640,1020,160,k,'ink');k>0 and c.drawCircle(1640,750,86,P('amber',k,14))
def venta(c,t):
    c.save();cam(c,1.02+.015*t,960,650);interior(c,t);vel(c,.1);[rect(c,700,y,1160,26,P('wood')) for y in(420,680,940)]
    for i in range(18):
        f=seg(t,.05*i,.05*i+.25);x=730+(i%6)*188;y=(940,680,420)[i//6]
        if f>0: y-=60*(1-f);rrect(c,x,y-190,160,190,10,P('green' if i%2 else 'ink'));rrect(c,x+16,y-150,128,92,8,P('#DCD3BC'));c.save();c.clipRect(skia.Rect.MakeXYWH(x+16,y-150,128,92));[falsa(c,x+80,y-140+j*18,150,(-1)**j*8,j) for j in range(5)];c.restore();rect(c,x+16,y-42,128,16,P('red'))
    c.restore();label(c,'1991',130,580,220,u(23,'1991',.4,-.2),'red');label(c,'A LA VENTA',130,250,100,u(23,'venta'))
def navidad(c,t):
    c.save();cam(c,1.03+.01*t,960,700);cielo(c,60,'#0F2029','#28444C');rect(c,-60,930,2040,240,P('#E8E6DC'));caserio(c,1400,950,1.0,1)
    c.save();c.translate(430,950);rect(c,-24,-80,48,84,P('wood'));[poly(c,[(-w,-y),(0,-y-240),(w,-y)],P(g)) for w,y,g in((260,70,'#1F5B38'),(205,210,'#256B43'),(150,350,'#2E7A4E'))];[c.drawCircle(x,-y,17,P(q,.65+.35*math.sin(t*5+x))) for x,y,q in((-160,100,'red'),(-40,130,'amber'),(110,105,'paper'),(-100,250,'amber'),(60,270,'red'),(-50,400,'paper'),(50,430,'amber'))];c.drawCircle(0,-606,30,P('amber'));c.restore();r=random.Random(6);[c.drawCircle((r.uniform(0,W)+30*math.sin(t+i))%W,(r.uniform(0,H)+t*r.uniform(70,130))%H,r.uniform(4,9),P('paper',.8)) for i in range(110)];c.restore()
    k=seg(RELOJ.t,at(24,'cincuenta')-.5,at(24,'toneladas'));label(c,'LAS PRIMERAS NAVIDADES',560,200,100,u(24,'primeras')*(k<=0));vel(c,.6*seg(k,0,.3));k>0 and cuenta(c,50,k,'VENDIDAS EN LAS PRIMERAS NAVIDADES',560,300,'UNAS ',' TONELADAS')
def precios(c,t):
    fondo(c,'#1E2A2E');rect(c,0,900,W,200,P('#141c1f'));a=u(25,'treinta',.4,-.3);b=seg(RELOJ.t,at(25,'auténtica')-.1,at(25,'mil')+.2);a>0 and moneda(c,480,850-300*(1-ease(a)),54);falsa(c,480,680,420,0,t*2);n=int(33*b+.01)
    [moneda(c,1180+(i%6)*112,850-(i//6)*106,52) for i in range(n)];angula(c,1460,215,560,t,-4)
    label(c,'LA IMITACIÓN',250,300,96,u(25,'imitación'));label(c,'UNOS 30 € EL KILO',190,1010,96,a,'green');label(c,'LA AUTÉNTICA',1130,130,80,u(25,'auténtica'));label(c,'UNOS 1.000 € EL KILO',1060,1010,96,u(25,'mil',.4,-.6),'red')
def feliz(c,t):
    c.save();cam(c,1.03+.02*t,960,600);grad(c,'#E9A24A','#F6E2B0');c.drawCircle(960,640,250,P('#F6EBCB'));poly(c,[(-60,760),(300,470),(560,640),(820,520),(1150,690),(1500,430),(1990,760)],P('hill2'));caserio(c,1500,790,.6);rio(c,t,770,'#3B6B74');[angula(c,240+i*290,800-170*abs(math.sin(t*2.6+i*.9)),260,t*2+i,-22+30*math.sin(t*2.6+i),1) for i in range(6)];c.restore();confeti(c,t+2.5,90);label(c,'FINAL FELIZ',560,420,190,u(26,'final'),'red');label(c,'(PARECÍA)',830,560,80,u(26,'perfecto',.4,-.2))
def descanso(c,t):
    img(c,PARED);vel(c,.1);k=ease(u(27,'verdad',.6,-.3));mesa(c,960,430,1500);[lado(c,x,430,1.35,t+i) for i,x in enumerate((420,780,1140,1500))];label(c,'LA FALSA, AL PLATO',130,190,96,u(27,'falsa'),'red')
    if k>0:
        c.save();c.translate(0,520*(1-k));rio(c,t,620,'#1D4A56');[oval(c,x,1000,w,130,P('#4b5a5c')) for x,w in((180,300),(820,360),(1440,320))];[angula(c,x,y+5*math.sin(t*1.5+i),380,t*.25+i,r) for i,(x,y,r) in enumerate(((420,930,4),(1000,950,-3),(1560,920,5)))];RELOJ.texto and [text(c,'Z',620+i*580+j*34+8*math.sin(t*2+j),880-j*42,40+j*14,'paper',a=.8) for i in range(3) for j in range(3)];c.restore()
    label(c,'LA DE VERDAD, A DESCANSAR',130,770,96,u(27,'descansar',.5,-.3),'green')
def contrario(c,t):
    fondo(c,'red');k=ease(seg(t,.1,1.3));c.save();cam(c,1+.03*t);[angula(c,(200+i*230-520*t*(1+i%3*.3))%2100-100,250+(i%4)*200,300,t*3+i,0,-1,.55*(1-.7*k)) for i in range(9)];flecha(c,[(260,740),(900,740),(1640,200)],k,'ink',54);c.restore();label(c,'PERO...',150,280,150,seg(t,.05,.4));label(c,'JUSTO LO CONTRARIO',430,980,170,u(28,'justo',.4,-.1))
SC=[(texas,1),(premio,2),(video,3),(falso,4),(palitos,5),(pregunta,6),(imitar,7),(surimi,8),(proceso,9),(viajes,10),(socio,11),(convence,12),(irura,13),(examen,14),(cena,15),(sociedad,16),(publico,17),(sirve,18),(prueban,19),(mira,20),(mirada,21),(ojos,22),(venta,23),(navidad,24),(precios,25),(feliz,26),(descanso,27),(contrario,28)]
MUS=[(1,'curioso'),(8,'alegre'),(14,'misterio'),(18,'curioso'),(23,'alegre'),(28,'misterio')]
SON=[('ding',(1,'texas')),('bell',(2,'premio')),('swish',(2,'mandó')),('swish',(4,'convertido')),('pop',(5,'palitos')),('pop',(6,'pregunta')),('ding',(7,'angula')),('wood',(8,'carne')),('pop',(9,'pasta')),('swish',(10,'viajes')),('pop',(11,'palitos')),('ding',(12,'angulas')),('bell',(13,'irura')),('swish',(15,'cena')),('txala',(16,'clubes'),-.2,.05),('wood',(18,'sirvió')),('pop',(19,'francia')),('pop',(19,'marruecos')),('boom',(22,'ojos')),('ding',(23,'1991')),('bell',(24,'navidades')),('pop',(25,'treinta')),('ding',(25,'mil')),('swish',(27,'verdad')),('boom',(28,'contrario'))]

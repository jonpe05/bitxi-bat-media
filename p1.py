from peces import *
def mano(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);S='skin';D='#C08E68'
    rrect(c,-900,-150,520,310,20,P('red'));rrect(c,-430,-170,70,350,16,P('#a81c2e'))
    c.save();c.translate(-60,-150);c.rotate(-38);rrect(c,-60,-58,330,104,52,P(D));c.restore()
    rrect(c,-390,-165,520,350,110,P(S))
    for i,(yy,l) in enumerate(((-160,330),(-72,390),(16,370),(104,290))): rrect(c,30,yy,l+60,80,40,P(S));c.drawLine(120,yy+80,l+20,yy+80,P(D,.8,5))
    q=skia.Path();q.moveTo(-300,-110);q.quadTo(-120,-20,-170,160);c.drawPath(q,P(D,.8,7));q=skia.Path();q.moveTo(-200,-60);q.quadTo(-40,-30,80,-100);c.drawPath(q,P(D,.8,7));c.restore()
def palma(c,t):
    c.save();cam(c,1.0+.02*t,960,560);hondo(c,t,1,'#1F6350','#0A2A22');mano(c,960,700,1.15);angula(c,960,690,640,t,-3);c.restore()
    label(c,'TRANSPARENTE',150,250,96,u(1,'transparente'));label(c,'1.000 € EL KILO',1070,300,120,u(1,'mil euros'),'red')
def nadie(c,t):
    c.save();cam(c,1+.02*t);hondo(c,t,.6);glow(c,960,330,560,.22,'paper');angula(c,900+26*t,330+math.sin(t)*14,760,t);c.restore()
    grande(c,'NADIE LO HA VISTO NACER','EN LIBERTAD',u(2,'visto'),u(2,'libertad'),780,170);label(c,'NI UNA SOLA VEZ',760,1010,70,u(3),'red')
def luna(c,t):
    grad(c,'#07090C','#141B24');r=random.Random(1);[c.drawCircle(r.uniform(0,W),r.uniform(0,H),r.uniform(1,3),P('paper',.4+.4*math.sin(t*2+i))) for i in range(130)]
    c.save();cam(c,1+.03*t,1180,560);c.drawCircle(1200,560,360,P('#A9A595'));c.save();q=skia.Path();q.addCircle(1200,560,360);c.clipPath(q,skia.ClipOp.kIntersect,True);r=random.Random(4)
    for i in range(34): x,y,z=r.uniform(850,1550),r.uniform(210,910),r.choice((14,22,34,56));c.drawCircle(x,y,z,P('#8D897A'));c.drawCircle(x+z*.14,y+z*.16,z*.82,P('#9A9687'))
    c.drawCircle(1420,650,480,P('#A9A595',0));c.drawCircle(1000,460,420,P('paper',.12));c.restore()
    x=420+60*t;y=420-26*t;c.save();c.translate(x,y);c.rotate(12);rect(c,-170,-34,110,68,P('blue'));rect(c,60,-34,110,68,P('blue'));[rect(c,q,-34,4,68,P('paper',.5)) for q in(-134,-98,96,132)];rect(c,-60,-5,120,10,P('grey'));rrect(c,-44,-56,88,112,12,P('#D9D3C0'));c.drawCircle(20,6,22,P('ink'));c.drawCircle(26,2,8,P('sea2'));c.restore();c.restore()
    k=u(4,'cara',.6);0<k<1 and vel(c,.75*(1-k),'paper');label(c,'LA CARA OCULTA DE LA LUNA',150,960,84,u(4,'cara'))
def huevos(c,t):
    hondo(c,t,.7,'#1E3A44','#070E13');q=skia.Path();q.moveTo(-20,1100);q.lineTo(-20,900);[q.quadTo(i*300+150,840+(i%2)*70,i*300+300,900) for i in range(7)];q.lineTo(2200,1100);q.close();c.drawPath(q,P('#22343a'))
    for i in range(9): x=80+i*230;[c.drawLine(x+k*14,1000,x+k*24+math.sin(t*1.3+i+k)*20,860-(i%3)*40,P('#2F5A4A',1,12)) for k in(-1,0,1)]
    x=420+660*seg(t,0,3.2);y=560+math.sin(t*2.4)*120;glow(c,x,y,330,.35,'amber');lupa(c,x,y,1.7)
    tit(c,'HUEVOS ENCONTRADOS EN EL MAR',u(5,'encontrado',.5,-.6));k=u(5,'huevos',.4);k>0 and RELOJ.texto and text(c,'0',1660,960,420*(1.3-.3*ease(k)),'red',a=k,align='c')
def cria(c,t):
    hondo(c,t,1,'#2B6A5A','#0C2620');angula(c,440,430,330,t);k=u(6,'cría',.7);k>0 and anguila(c,1180-60*(1-ease(k)),650,1180,t,0,1,ease(k))
    label(c,'ANGULA',330,300,92,u(6,'angula'));flecha(c,[(640,440),(860,430),(980,540)],u(6,'cría'),'amber');label(c,'ANGUILA',1080,930,110,u(6,'anguila'),'red')
def cartel(c,x,y,s,a):
    if a>0: a=ease(a);c.save();c.translate(x,y+(1-a)*160);rect(c,-9,-190,18,220,P('wood'));w=ancho(s,60)+60;rrect(c,-w/2,-280,w,104,10,P('paper'));RELOJ.texto and text(c,s,0,-206,60,'ink',align='c');c.restore()
def rios(c,t):
    c.save();cam(c,1.08,960,600,dx=-14*t+30);img(c,PRADO);[arbol(c,x,770,s) for x,s in((160,1),(880,.8),(1720,1.1))];c.restore()
    for x,s,w in((430,'EBRO','ríos'),(1000,'LOIRA','ríos'),(1520,'TÁMESIS','ríos')): cartel(c,x,790,s,u(9,w,.4,-.7+(x-430)/1800))
    rio(c,t);[anguila(c,(x+t*v)%2500-250,y,L,t+i) for i,(x,y,L,v) in enumerate(((200,880,520,90),(980,960,640,70),(1600,870,460,110)))];tit(c,'NO ES UN ANIMAL EXÓTICO',u(9,'exótico',.5,-.4))
def casa(c,t):
    c.save();cam(c,1.05+.015*t,960,700);img(c,HOY,0,-130);gente(c,1240,850,1.05,0,0,-1);gente(c,1340,850,.95,3,0,-1);rect(c,0,846,W,60,P('stone'));rect(c,0,846,W,10,P('stone2'));rio(c,t,900);anguila(c,300+330*t,985,760,t);c.restore()
    bocadillo(c,'¿AQUÍ?',1200,520,u(10,'cerca'))
def balanza(c,t):
    fondo(c);k=seg(t,.3,3.6);g=7*k-2;c.save();c.translate(960,0);poly(c,[(-120,960),(120,960),(20,900),(-20,900)],P('ink'));rect(c,-14,400,28,520,P('ink'));c.save();c.translate(0,400);c.rotate(g);rect(c,-520,-11,1040,22,P('ink'));c.restore();c.drawCircle(0,400,30,P('red'))
    for sg in(-1,1):
        a=math.radians(g);x=sg*510*math.cos(a);y=400+sg*510*math.sin(a);[c.drawLine(x,y,x+d,y+250,P('ink',1,6)) for d in(-170,170)];q=skia.Path();q.moveTo(x-210,y+250);q.quadTo(x,y+400,x+210,y+250);q.close()
        if sg<0:
            [angula(c,x+random.Random(i).uniform(-70,70),y+238-i*9,220,t+i,random.Random(i).uniform(-12,12),1,1,'#6E726B') for i in range(7)]
        else:
            for i in range(24):
                f=(t-.2-i*.13)/.35
                if f>0: rw=(0,7,13,18,21,24);j=next(j for j in range(5) if i<rw[j+1]);n=rw[j+1]-rw[j];moneda(c,x+(i-rw[j]-(n-1)/2)*54,y+222-j*46-(1-min(1,f))**2*300)
        c.drawPath(q,P('green' if sg<0 else 'red'))
    c.restore();tit(c,'¿POR QUÉ PAGAMOS TANTO',u(11,'pagamos'));tit(c,'POR UN PEZ CASI DESCONOCIDO?',u(11,'pez'),1)
def _grecia(c):
    grad(c,'#AFC6C4','#F3E6C6',0,800);c.drawCircle(1560,220,70,P('#F9F0D8'));rect(c,0,640,W,440,P('sea2'));poly(c,[(0,1080),(0,700),(500,660),(1250,690),(1500,860),(1920,900),(1920,1080)],P('#B9A777'));poly(c,[(0,1080),(0,900),(900,880),(1920,980),(1920,1080)],P('#9C8D60'))
    rect(c,90,660,860,30,P('stone'));rect(c,60,690,920,30,P('stone2'))
    for i in range(6): x=130+i*142;rect(c,x,330,70,330,P('#E9E1CB'));rect(c,x+46,330,24,330,P('#CFC4A4'));rect(c,x-12,312,94,22,P('#DCCFB0'));rect(c,x-10,644,90,18,P('#DCCFB0'))
    rect(c,96,262,848,52,P('#E9E1CB'));poly(c,[(70,262),(520,120),(970,262)],P('#DCCFB0'));poly(c,[(180,246),(520,142),(860,246)],P('roof'))
GRECIA=cache(_grecia)
def sabio(c,x,y,s,t=0,sil=None):
    Q=lambda n:sil or n;c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-34,-214),(26,-214),(48,-6),(-52,-6)],P(Q('paper')));poly(c,[(-34,-214),(0,-214),(44,-70),(46,-30),(-20,-130)],P(Q('red')));[c.drawLine(q,-120,q*1.25,-14,P(Q('#CFC7B0'),1,4)) for q in(-24,-4,16)]
    oval(c,-20,-266,42,48,P(Q('skin')));q=skia.Path();q.moveTo(-6,-234);q.lineTo(26,-238);q.cubicTo(30,-200,10,-176,-2,-190);q.close();c.drawPath(q,P(Q('#D8D3C6')));q=skia.Path();q.moveTo(-22,-226);q.cubicTo(-34,-284,26,-286,22,-258);q.lineTo(-4,-250);q.close();c.drawPath(q,P(Q('#D8D3C6')));a=math.sin(t*2)*4;c.drawLine(0,-190,46,-168+a,P(Q('paper'),1,20));c.drawLine(46,-168+a,78,-182+a,P(Q('skin'),1,13));c.restore()
def grecia(c,t):
    c.save();cam(c,1.02+.012*t,1300,700);img(c,GRECIA);sabio(c,1130,960,1.75,t);oval(c,1330,930,460,90,P('roof'));oval(c,1350,936,420,62,P('sea'));c.save();q=skia.Path();q.addOval(skia.Rect.MakeXYWH(1350,936,420,62));q.addRect(skia.Rect.MakeXYWH(1300,700,560,265));c.clipPath(q);anguila(c,1560,942,330,t,-4,-1);c.restore();c.restore()
    tit(c,'ARISTÓTELES',u(13,'aristóteles'));tit(c,'ANTIGUA GRECIA',u(13,'fijó'),1);bocadillo(c,['¿Y LOS HUEVOS?','¿Y LAS CRÍAS?'],1230,480,u(14,'encontraba'))
def barro(c,t):
    grad(c,'#C9B98E','#EADFBF',0,700)
    for i,(x,h) in enumerate(((330,250),(720,330),(1130,290),(1540,350))):
        k=seg(t,.9+i*.3,1.9+i*.3);k>0 and anguila(c,x,760-h*k+240,560,t*1.4+i,-90+(-1)**i*8,1,1,amp=26)
    q=skia.Path();q.moveTo(-20,1100);q.lineTo(-20,760);[q.quadTo(i*240+120,700+(i%2)*60,i*240+240,760+math.sin(t+i)*5) for i in range(9)];q.lineTo(2200,1100);q.close();c.drawPath(q,P('#6B4B32'));q=skia.Path();q.moveTo(-20,1100);q.lineTo(-20,900);[q.quadTo(i*300+150,850,i*300+300,900) for i in range(7)];q.lineTo(2200,1100);q.close();c.drawPath(q,P('#573B27'))
    for i in range(12): f=(t*.7+i*.37)%1;x=90+i*160;oval(c,x-26*f,800-20*f+(i%3)*30,52*f,40*f,P('#8A6545',1-f))
    label(c,'«NACEN DEL BARRO»',560,1000,130,u(15,'barro',.5,-.3),'red')
def siglos(c,t):
    fondo(c);k=seg(t,.1,3.6);x0,x1=300,1620;c.drawLine(x0,600,x0+(x1-x0)*k,600,P('ink',1,12))
    for i,(a,s) in enumerate((('SIGLO IV A. C.','DEL BARRO'),('SIGLO V','¿?'),('SIGLO XV','¿?'),('1876','¿?'))):
        x=x0+i*(x1-x0)/3;q=seg(t,.1+i*1.05,.5+i*1.05);c.drawCircle(x,600,26*q,P('ink'));c.drawCircle(x,600,15*q,P('red'))
        if RELOJ.texto: text(c,a,x,530,72,'ink',a=q,align='c');text(c,s,x,710,64 if i==0 else 100,'red',a=q,align='c')
    anguila(c,x0-120+(x1-x0)*k,860,520,t*1.6);tit(c,'MÁS DE DOS MIL AÑOS SIN RESPUESTA',u(16,'siglos'))
def encargo(c,t):
    c.save();cam(c,1.02+.015*t);img(c,DESK);carta(c,1230,600,900,820,3);RELOJ.texto and text(c,'ENCARGO',70,150,96,'red');escribe(c,70,230,740,3,seg(t,.4,2.4),3,56);k=u(17,'estudiante');RELOJ.texto and (text(c,'ESTUDIANTE',70,470,80,'ink',a=k),text(c,'20 AÑOS',70,570,80,'ink',a=u(17,'veinte')));escribe(c,70,650,740,2,seg(t,3.6,5),5,56);c.restore();pluma(c,1700,900)
    angula(c,430,860,440,t,-14);c.restore();RELOJ.texto and text(c,'1876',160,560,300,'paper',a=u(17,'mil' if 0 else '1876'))
def trieste(c,t):
    K=128+3*t;f=lambda p:(960+(p[0]-14.6)*.7*K,520-(p[1]-45.2)*K);c.drawPaint(P('sand'));r=random.Random(3)
    for i in range(26): x,y=f((r.uniform(6.5,14),r.uniform(46.1,47.3)));poly(c,[(x-30,y+18),(x,y-36),(x+30,y+18)],P('hill',.8));poly(c,[(x,y-36),(x+30,y+18),(x+5,y+18)],P('hill2',.8))
    for S in([(12.3,45.3),(13.1,45.65),(13.77,45.66),(13.5,45.2),(13.9,44.8),(14.4,45.3),(15.2,44.2),(16.4,43.5),(18.1,42.6),(19.4,41.9),(19.4,40.4),(20,37),(17,37),(16.9,40.4),(18.4,39.8),(18.5,40.2),(17,41.1),(16.2,41.8),(15.2,42.0),(14.2,42.5),(13.5,43.6),(12.4,44.3)],[(8.9,44.4),(10.2,43.9),(10.6,42.9),(12.2,41.7),(14.2,40.8),(15.7,40),(16,37),(0,37),(0,43.2),(6.5,43.1),(7.6,43.8)]): poly(c,[f(p) for p in S],P('#5E7F7F',1,22));poly(c,[f(p) for p in S],P('#3B585C'))
    V=f((16.37,48.2));T=f((13.77,45.66));flecha(c,[V,(V[0]-60,V[1]+190),(T[0]+26,T[1]-18)],u(18,'destino',.9))
    for (x,y),s,a,z in((V,'VIENA',1,60),(T,'TRIESTE',u(18,'trieste'),84)):
        if a>0: c.drawCircle(x,y,20*a,P('ink'));c.drawCircle(x,y,12*a,P('red'));w=ancho(s,z);label(c,s,x+56 if s=='VIENA' else x-w-60,y+z*.36,z,a)
    k=u(18,'mar');x,y=f((15.55,43.05));RELOJ.texto and (c.save(),c.translate(x,y),c.rotate(38),text(c,'MAR ADRIÁTICO',0,0,54,'paper',a=k,align='c',track=3),c.restore())
def mision(c,t):
    c.save();cam(c,1.04+.015*t,960,760);img(c,SALA);vecino(c,520,1010,2.1,2,0,1);mesa(c,1080,800,1240);[(rrect(c,x,680,70,120,12,P('paper',.3)),rect(c,x+6,730,58,66,P(q,.8)),rect(c,x+14,664,42,18,P('wood'))) for x,q in((1490,'green'),(1580,'amber'))]
    rrect(c,760,776,640,26,12,P('paper'));anguila(c,1080,752,560,t*.4,0,1,amp=10);lupa(c,1080+130*math.sin(t*1.6),735,1.05);c.restore();tit(c,'MISIÓN:',u(19,'misión'));tit(c,'ENCONTRAR LOS TESTÍCULOS DE LA ANGUILA',u(19,'testículos',.6,-.4),1)
def cuatro(c,t):
    img(c,DESK);n=1 if RELOJ.t<at(21) else 2 if RELOJ.t<at(21,'otra más') else 3
    k=(RELOJ.t-at(22))/1.25
    if k<0:
        for i in range(n): anguila(c,960,330+i*210,1000,t*.6+i*2,0,-1 if i%2 else 1,amp=22)
        RELOJ.texto and text(c,str(n),1700,980,300,'paper',align='c')
    else:
        m=int(3+397*ease(k))
        for i in range(m): c.save();c.translate(70+(i%16)*119,30+(i//16)*43);c.scale(1,2.1);anguila(c,0,0,112,t+i,0,-1 if i%2 else 1,1,'#727C44','#D2C27C',amp=3);c.restore()
        vel(c,.62*min(1,k*2));cuenta(c,400,min(1,k),'ANGUILAS ABIERTAS',620,420,de=3)
def informe(c,t):
    c.save();cam(c,1.02+.015*t);img(c,DESK);carta(c,960,560,1060,900,-2);RELOJ.texto and text(c,'INFORME',90,160,110,'ink');escribe(c,90,260,860,9,seg(t,.1,3),7,62);c.restore();pluma(c,1640,840);c.restore()
    sello(c,'¡ENCONTRADOS!',960,480,130,u(23,'encontrado',.3),'green');sello(c,'SIN CONFIRMAR',960,800,150,u(24,'confirmó',.3),'red',5)
def adios(c,t):
    c.save();cam(c,1.09,960,700,dx=-16*t+20);img(c,SALA);mesa(c,560,800,760);[anguila(c,430+i*110,785-i*16,420,t*.3+i,0,1,amp=8) for i in range(3)];x=1000+190*t;vecino(c,x,1010,2,2,t*8,1);c.restore()
    label(c,'OTROS MISTERIOS',1060,300,96,u(25,'otros'),'red');flecha(c,[(1240,400),(1480,400)],u(25,'misterios'),'paper')
def mente(c,t):
    fondo(c,'#D9CDAF');c.save();cam(c,1+.02*t,1080,540);q=skia.Path();q.moveTo(420,1100);q.cubicTo(450,960,440,900,380,800);q.cubicTo(250,560,330,190,680,180);q.cubicTo(960,180,1040,360,1010,480);q.lineTo(1080,610);q.quadTo(1080,645,1020,645);q.lineTo(1020,700);q.quadTo(1035,725,1005,745);q.quadTo(1030,770,1000,790);q.cubicTo(1000,880,930,890,850,870);q.cubicTo(820,930,850,1010,880,1100);q.close();c.drawPath(q,P('ink'))
    glow(c,670,440,300,.3,'amber');k=skia.Path()
    for i in range(150): a=i*.13+t*.9;r=230-i*1.45;p=(670+r*math.cos(a),440+r*.85*math.sin(a));k.moveTo(*p) if i==0 else k.lineTo(*p)
    c.drawPath(k,P('red',1,17));a=t*.9;x,y=670+230*math.cos(a),440+195*math.sin(a);c.drawCircle(x,y,17,P('red'));c.drawCircle(x,y-4,6,P('paper'));c.restore()
    label(c,'LA MENTE HUMANA',1180,360,86,u(26,'mente'));label(c,'SIGMUND',1180,640,170,u(27,'sigmund'),'red');label(c,'FREUD',1180,890,170,u(27,'freud',.4,-.2),'red')
def marcador(c,t):
    hondo(c,t,.8,'#0E5A3C','#062418');anguila(c,300+150*t,900,900,t,-3);rrect(c,310,230,1300,480,24,P('ink'));rect(c,958,260,4,420,P('paper',.3))
    if RELOJ.texto: a=u(28,'aristóteles',.3);b=u(28,'freud',.3);text(c,'ANGUILA',635,340,84,'amber',align='c');text(c,'SABIOS',1285,340,84,'amber',align='c');n='2' if b>0 else '1' if a>0 else '0';p=b if b>0 else a;text(c,n,635,640,300*(1.25-.25*ease(p)) if p>0 else 300,'paper',align='c');text(c,'0',1285,640,300,'paper',align='c')
def dentro(c,t):
    hondo(c,t);anguila(c,960,580,1500,t*.7,0,1);lupa(c,820,570,2.1);equis(c,820,570,170,u(29,'dentro'));label(c,'DENTRO DEL PEZ, NO',150,260,96,u(29,'dentro'))
def oceano(c,t):
    c.save();cam(c,1.35-.32*seg(t,0,2.4),960,640);mar(c,t);ship(c,1000+16*t,700,.62,t);anguila(c,560+30*t,930,460,t,0,1,.45,'#16272b','#16272b');c.restore();grande(c,'TODO UN OCÉANO','',u(30,'todo'),None,300,210,'ink')
def farol(c,t):
    c.save();cam(c,1.2+.02*t,1400,760,dx=-190);angulero(c,t,u(7,'pescaba',.7));c.restore();label(c,'RÍOS VASCOS',130,220,110,u(7,'ríos vascos'),'red')
def falsa(c,t):
    fondo(c);rect(c,956,280,8,640,P('stone2',.8));k=u(8,'alguien');angula(c,480,560,620,t,-4,1,1,'#6E726B');label(c,'LA AUTÉNTICA',285,860,84,u(8,'fue'))
    if k>0: angula(c,1440,560,620,t+1,-4,1,2*k,'ink',0);RELOJ.texto and text(c,'?',1440,480,240,'red',a=k,align='c');label(c,'LA INVENTADA',1240,860,84,k,'red')
    tit(c,'SE INVENTÓ AQUÍ',u(8,'atrevió'))
SC=[(palma,1),(nadie,2),(luna,4),(huevos,5),(cria,6),(farol,7),(falsa,8),(rios,9),(casa,10),(balanza,11),(grecia,12),(barro,15),(siglos,16),(encargo,17),(trieste,18),(mision,19),(cuatro,20),(informe,23),(adios,25),(mente,26),(marcador,28),(dentro,29),(oceano,30)]
MUS=[(1,'misterio'),(12,'curioso'),(26,'nada'),(28,'curioso')]
SON=[('ding',(1,'mil euros')),('boom',3),('shot',(4,'cara'),0,.03),('pop',(6,'cría')),('swish',11),('pop',(15,'barro')),('swish',(18,'destino')),('pop',(19,'testículos')),('wood',(23,'encontrado')),('wood',(24,'confirmó')),('bell',(27,'freud')),('ding',(28,'aristóteles')),('ding',(28,'freud')),('boom',30),('swish',7),('pop',(8,'alguien'))]

from peces import *
def regla(c,x,y,w,a=1,cl='amber'):
    if a<=0: return
    rect(c,x,y,w*a,46,P(cl));[c.drawLine(x+i*w/24,y,x+i*w/24,y+(26 if i%4==0 else 14),P('ink',1,3)) for i in range(25) if i/24<=a]
def pista(c,t):
    c.save();cam(c,1.02+.02*t,960,560);hondo(c,t,1,'#1F6350','#0A2A22');k=u(1,'otro',.7);k>0 and angula(c,990,800,1300,t,0,1,.85*ease(k),'ink',0);larva(c,960,540,900,t,-3);c.restore()
    label(c,'PRIMERA PISTA',150,250,100,u(1,'primera'),'red');k>0 and RELOJ.texto and text(c,'¿?',1560,360,260,'amber',a=k,align='c')
def planas(c,t):
    hondo(c,t,1,'#27505A','#0B161D')
    for i,(x,y,L,v,r) in enumerate(((560,360,400,60,8),(1150,240,330,45,-10),(1500,520,480,60,6),(780,640,620,55,-6),(160,560,340,40,-12),(1450,890,420,50,9))): larva(c,x+v*t,y+math.sin(t+i)*18,L,t+i,r)
    label(c,'PLANAS',150,250,110,u(2,'planas'));label(c,'TRANSPARENTES',150,980,110,u(2,'transparentes'))
def hoja(c,t):
    c.save();cam(c,1.02+.012*t);img(c,DESK);carta(c,960,540,1500,880,-1.5);c.save();c.translate(390,300);c.rotate(-8);q=skia.Path();q.moveTo(290,0);q.cubicTo(120,-150,-160,-130,-290,0);q.cubicTo(-160,130,120,150,290,0);c.drawPath(q,P('green'));q=skia.Path();q.moveTo(290,0);q.cubicTo(120,150,-160,130,-290,0);q.close();c.drawPath(q,P('#00522f'));c.drawLine(-335,6,270,0,P('#8FB59A',1,8))
    for i in range(6): x=-210+i*76;c.drawLine(x,0,x+50,-70+abs(i-2)*9,P('#8FB59A',.8,4));c.drawLine(x,0,x+50,70-abs(i-2)*9,P('#8FB59A',.8,4))
    c.restore();RELOJ.texto and text(c,'=',750,350,170,'red',a=u(3,'hoja'),align='c');k=u(3,'hoja',.5);k>0 and larva(c,1110,300,600,t,-8,1,k,0,'sea');k=u(3,'nombre')
    if RELOJ.texto: text(c,'NOMBRE CIENTÍFICO',750,570,56,'red',a=k,align='c');text(c,'Leptocephalus',750,730,170,'ink',SERIF,u(3,'científico'),align='c')
    c.restore();c.restore()
def grassi(c,t):
    c.save();cam(c,1.04+.015*t,1000,760);img(c,SALA);vecino(c,480,1010,2.15,3,0,1);mesa(c,1160,820,1080);rect(c,840,520,640,300,P('sea2',.75));c.save();c.clipRect(skia.Rect.MakeXYWH(840,490,640,330));[larva(c,960+i*200+math.sin(t+i*2)*24,610+(i%2)*110,250,t+i,(-1)**i*7) for i in range(3)];c.restore();rect(c,840,520,640,34,P('paper',.45));q=P('ink',1,10);c.drawRect(skia.Rect.MakeXYWH(840,490,640,330),q);c.restore()
    tit(c,'GIOVANNI GRASSI',u(4,'giovanni'));tit(c,'ITALIA, FINALES DEL SIGLO XIX',u(4,'italiano',.5,-.5),1)
def etapas(c,t):
    fondo(c);r=u(5,'hojas',.4);larva(c,360,560,430,t,0,1,max(.01,r),0,'sea');k=u(5,'anguilas',.4);flecha(c,[(610,560),(740,560)],k);angula(c,930,560,300,t,0,1,k,'#6E726B');q=u(5,'recién',.4);flecha(c,[(1110,560),(1230,560)],q);q>0 and anguila(c,1560,560,560,t,0,1,q)
    label(c,'LARVA',280,800,80,r,'red');label(c,'ANGULA',830,800,80,k);label(c,'ANGUILA',1460,800,80,q);tit(c,'EL MISMO ANIMAL',u(5,'anguilas'))
def delmar(c,t):
    c.save();cam(c,1.04,960,600,dx=10*t-10);mar(c,t);[anguila(c,1500-i*330-110*t,790+(i%2)*110+(i//2)*40,430,t+i,3,-1,.55,'#16272b','#16272b') for i in range(4)];c.restore()
    flecha(c,[(1500,560),(1000,440),(560,560)],u(6,'venían',.7));label(c,'VENÍAN DEL MAR',980,330,120,u(6,'venían'))
def inmenso(c,t):
    k=seg(t,.1,1.7);m=Atl(110-85*k,-8-29*k,45-7*k);m.draw(c);vel(c,.62*u(7,'muy'));grande(c,'¿EN QUÉ PARTE?','',u(7,'grande',.4,-.3),None,600,230)
def cubierta(c,t):
    b=math.sin(t*.9)*10;c.save();cam(c,1.06,960,640,dy=b);mar(c,t);c.restore();c.save();cam(c,1.02+.008*t,900,800);[rect(c,q,690,14,220,P('paper')) for q in range(20,1960,190)];rect(c,-60,680,2100,20,P('red'));rect(c,-60,780,2100,10,P('paper'));rect(c,-60,890,2100,260,P('#7A5A40'));[rect(c,-60,q,2100,5,P('wood',.7)) for q in(930,985,1050)]
    rect(c,1640,60,34,860,P('wood'));c.drawLine(1657,120,1240,420,P('wood',1,18));c.drawLine(1240,420,1240,560,P('ink',1,4));poly(c,[(1130,560),(1350,560),(1262,850),(1218,850)],P('paper',.35));[c.drawLine(1130+i*31,560,1218+i*6,850,P('paper',.8,3)) for i in range(8)];[c.drawLine(1130+i*17,560+i*58,1350-i*17,560+i*58,P('paper',.8,3)) for i in range(6)];rect(c,1120,550,240,14,P('ink'));vecino(c,760,1010,2.3,2,0,1);c.restore()
    tit(c,'JOHANNES SCHMIDT',u(8,'johannes'));tit(c,'DINAMARCA',u(8,'danés'),1);RELOJ.texto and text(c,'1904',560,310,250,'ink',a=u(8,'1904')*(1-u(8,'danés',.3)))
def idea(c,t):
    fondo(c);rect(c,956,250,8,720,P('stone2',.8*u(10)));tit(c,'UNA IDEA SENCILLA Y GENIAL',u(9,'idea'));a=u(9,'sencilla',.6);b=u(10,None,.3);d=u(11,None,.3)
    if a>0 and b<1: larva(c,960,600,900*ease(a),t,-3,1,1-b,0,'sea')
    if b>0:
        larva(c,480,480,680,t,0,1,b,0,'sea');regla(c,140,610,680,u(10,'grande',.6));k=u(10,'tiempo',.9);[c.drawCircle(150+i*52,760+math.sin(i*.8)*26,8,P('red')) for i in range(int(14*k))];label(c,'GRANDE: VIENE DE LEJOS',130,920,72,u(10,'tiempo'))
    if d>0:
        larva(c,1440,480,190,t,0,1,d,0,'sea');regla(c,1345,610,190,u(11,'pequeña',.5));k=u(11,'nacido',.4);[c.drawCircle(1388+i*52,760,8,P('red')) for i in range(int(3*k+.01))];label(c,'PEQUEÑA: NACIÓ CERCA',1070,920,72,u(11,'nacido'),'red')
def fila(c,t):
    hondo(c,t,1,'#1F6350','#0A2A22');c.save();cam(c,1+.1*t,300,560);X=1560
    for i in range(7): L=560*.68**i;larva(c,X,560+math.sin(t*1.5+i)*14+(i%2)*30,L,t+i,0,-1);X-=L*.92+36
    glow(c,X+80,560,150,.5*u(12,'pequeñas'));c.restore();label(c,'SEGUIR A LAS PEQUEÑAS',560,900,110,u(12,'seguir'),'red')
def red(c,t):
    grad(c,'#AEB9B0','#EFE3C6',0,400);poly(c,[(0,380),(1920,380),(1920,1080),(0,1080)],P('sea'));r=random.Random(5);[rect(c,(r.uniform(0,W)+t*30)%W,r.uniform(400,1070),r.uniform(40,160),4,P('paper',.12)) for _ in range(50)]
    k=seg(t,.1,1.1);x=520-22*t;y=420+400*k;c.drawLine(x+130,350,x+300,y,P('ink',1,4));poly(c,[(x+300,y-90),(x+300,y+90),(x+560,y+26),(x+560,y-26)],P('paper',.3))
    for i in range(7): c.drawLine(x+300,y-90+i*30,x+560,y-26+i*8.7,P('paper',.8,3));c.drawLine(x+300+i*43,y-90+i*10.6,x+300+i*43,y+90-i*10.6,P('paper',.8,3))
    [larva(c,x+390+(i%2)*80,y-36+i*24,110,t+i,(-1)**i*9) for i in range(4) if k>.6+i*.08];vapor(c,x,372,.95,t,-1);label(c,'ECHAR LA RED',120,980,72,u(13,'echaba'))
    a=ease(u(13,'medía',.4))
    if a>0: c.save();carta(c,1500+500*(1-a),330,680,420,3);RELOJ.texto and text(c,'MEDIR',50,95,72,'red');larva(c,340,210,470,t,0,1,1,0,'sea');regla(c,105,310,470,u(13,'larvas',.5));c.restore();c.restore()
    a=ease(u(13,'apuntaba',.4))
    if a>0: c.save();carta(c,1500+500*(1-a),800,680,400,-3);RELOJ.texto and text(c,'APUNTAR',50,95,72,'red');escribe(c,50,190,570,3,seg(RELOJ.t,at(13,'apuntaba'),at(13,'lugar')+.4),4,64);c.restore();c.restore()
def oeste(c,t):
    m=Atl(26,-36,38);m.draw(c);P0,P1,PM=(-12,47),(-56,29),(-34,44);D=at(16)-at(14);k=.06+.94*seg(t,0,D-1.1)
    for i in range(7):
        f=i/6.4
        if k>f: x,y,_=m.ruta(P0,P1,PM,f);z=min(1,(k-f)*14);c.drawCircle(x,y,10,P('red'));larva(c,x+30,y+84,(190-25*i)*ease(z),t+i,-52+4*i)
    q=skia.Path();[(q.moveTo if j==0 else q.lineTo)(*m.ruta(P0,P1,PM,k*j/40)[:2]) for j in range(41)];c.drawPath(q,P('red',.9,6));x,y,_=m.ruta(P0,P1,PM,k);vapor(c,x,y,.42,t,-1)
    label(c,'MÁS AL OESTE',130,200,90,u(14,'oeste',.5,-.4)*(1-u(15,None,.2)));tit(c,'MÁS LEJOS DE EUROPA,',u(15,'alejaba'));tit(c,'MÁS PEQUEÑAS',u(15,'pequeñas'),1)
def veinte(c,t):
    c.save();cam(c,1.04+.02*t,960,700);mar(c,t,1);r=random.Random(2);[c.drawCircle(r.uniform(0,W),r.uniform(0,420),r.uniform(1,3),P('paper',.6)) for _ in range(80)];vapor(c,1180-40*t,900,.8,t,-1);c.restore();grande(c,'CASI 20 AÑOS','BUSCANDO LAS MÁS PEQUEÑAS',u(16,'veinte'),u(16,'pregunta'),330,180)
def diminuta(c,t):
    hondo(c,t,.8,'#1E3A44','#070E13');x=1180-60*seg(t,0,2);y=520+math.sin(t*1.4)*14;glow(c,x,y,420,.4,'amber');larva(c,x,y,150,t,-4,1);lupa(c,x,y,2.2);label(c,'LAS MÁS DIMINUTAS',150,300,96,u(17,'diminutas'));label(c,'AL OTRO LADO DEL ATLÁNTICO',150,960,96,u(17,'otro'),'red')
def lejos(c,t):
    m=Atl(25,-37,38);m.draw(c,1);E=(-9,43);k=seg(t,.1,2);a,b=m(E),m(SARG);c.drawLine(a[0],a[1],a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,P('red',1,12));m.punto(c,E,'EUROPA',u(18),60,1,-90);k>=1 and c.drawCircle(b[0],b[1],22,P('ink')) is None and c.drawCircle(b[0],b[1],14,P('red'))
    if RELOJ.texto: n=int(round(6500*ease(k)/50)*50);s='UNOS '+f'{n:,}'.replace(',','.')+' KM';label(c,s,720,1000,160,u(18,None,.3))
def alga(c,x,y,s,t,i=0):
    c.save();c.translate(x,y+math.sin(t*1.3+i)*6);c.scale(s,s);r=random.Random(i)
    for j in range(9): a=r.uniform(-1.2,1.2)+(3.14 if j%2 else 0);l=r.uniform(60,130);X=l*math.cos(a);Y=l*math.sin(a)*.5+10;c.drawLine(0,0,X,Y,P('#8A7A2E',1,9));[oval(c,X*f-15,Y*f-7+(-1)**n*13,34,14,P('#B08E36' if n%2 else '#9A7F30')) for n,f in enumerate((.35,.55,.75,.95))];c.drawCircle(X,Y,9,P('#D8B557'));c.drawCircle(X*.6,Y*.6-8,8,P('#D8B557'))
    c.restore()
def sargazos(c,t):
    c.save();cam(c,1.02+.015*t,960,500);grad(c,'#B7CBD0','#F1E7CD',0,400);c.drawCircle(1500,170,64,P('#F9F0D8'));rect(c,-60,400,2040,760,P('#24606A'));r=random.Random(3);[poly(c,[(x,400),(x+110,400),(x-60,1100),(x-280,1100)],P('paper',.05)) for x in(300,760,1240,1700)]
    [larva(c,(180+i*330+30*t)%2100-80,720+(i%3)*120,120+(i%2)*40,t+i,(-1)**i*8) for i in range(7)];[alga(c,(60+i*150+10*t),404+(i%3)*34,1.05+.2*(i%2),t,i) for i in range(14)];c.restore()
    label(c,'MAR DE LOS SARGAZOS',330,250,150,u(19,'sargazos',.5,-.3),'red');label(c,'ALGAS FLOTANTES',640,1010,84,u(19,'algas'))
def origen(c,t):
    m=Atl(25,-37,38);m.draw(c,1);m.punto(c,SARG,'SARGAZOS',u(20,'allí'),70,1,110);m.punto(c,EURO,'EUROPA',u(20,'europa',.4,-.3),70,-1,-150)
    k=u(20,'vienen',1.8);q=u(21,None,.4)
    if k>0: a,b,z=m(SARG),m(EURO),m(RUTA);flecha(c,[a,z,(b[0]-24,b[1]+4)],ease(k),'red',14)
    if q>0:
        for i in range(9): f=((RELOJ.t-at(21))*.16+i/9)%1;x,y,r=m.ruta(SARG,EURO,RUTA,f);larva(c,x+(i%3-1)*16,y-46+(i%2)*92,90+70*f,t+i,r,1,q*min(1,f*8,(1-f)*8))
    tit(c,'SEGÚN TODAS LAS PISTAS',u(20,'según')*(1-u(21,None,.2)));tit(c,'CON AYUDA DE LAS CORRIENTES',u(21,'ayuda'))
def cambio(c,t):
    hondo(c,t,1,'#2B6A5A','#0C2620');q=skia.Path();q.moveTo(700,1100);q.cubicTo(1100,1000,1300,960,1500,700);q.cubicTo(1620,560,1760,520,1940,500);q.lineTo(1940,1100);q.close();c.drawPath(q,P('#4A4A38'));[c.drawCircle(x,y,z,P('#3A3B2E')) for x,y,z in((1500,900,40),(1680,760,56),(1800,940,70),(1320,1030,34))]
    m=u(22,'cambian',1.5);larva(c,620+90*t,520-14*t,900-260*ease(m),t,-4,1,1,ease(m));label(c,'CAMBIA DE CUERPO',150,250,92,u(22,'cambian')*(1-u(22,'angulas',.2,-.4)));label(c,'ANGULA',150,280,170,u(22,'angulas',.5,-.2),'red')
def subir(c,t):
    c.save();cam(c,1.06,960,600,dx=16*t-24);img(c,PRADO);[arbol(c,x,770,s) for x,s in((260,.9),(1040,1.1),(1660,.8))];c.restore();rio(c,t);k=u(23,'crecen',.8)
    if k<1: [angula(c,1500-i*210-130*t+(i%2)*40,850+(i%3)*75,250,t+i,2,-1,1-k) for i in range(7)]
    if k>0: anguila(c,1150-60*t,920,420+640*u(23,'crecen',1.6),t,0,-1,k)
    label(c,'SUBEN POR LOS RÍOS',140,220,92,u(23,'suben'));label(c,'CRECEN DURANTE AÑOS',900,400,92,u(23,'crecen'),'red')
def vuelta(c,t):
    grad(c,'#0E141C','#2A3642',0,760);c.drawCircle(1500,230,70,P('#E9E3CF',.9))
    for y,cl in((600,'#1d2b2a'),(720,'#18231f')): q=skia.Path();q.moveTo(-20,1100);q.lineTo(-20,y);[q.quadTo(i*320+160,y-90,i*320+320,y+10) for i in range(7)];q.lineTo(2200,1100);q.close();c.drawPath(q,P(cl))
    rio(c,t,740,'#1D3A44');k=seg(RELOJ.t,at(24,'dan')-.35,at(24,'dan')+.35);d=-1+2*k;d=d if abs(d)>.12 else .12*(1 if d>=0 else -1);x=1000-60*min(t,1)+(420*max(0,RELOJ.t-at(24,'dan')-.3));anguila(c,x,910,900,t,0,d,1,'#59626B','#C9CDC6');label(c,'MEDIA VUELTA',150,260,130,u(24,'dan'),'red')
def ayuno(c,t):
    hondo(c,t,.8,'#1E3A44','#070E13');anguila(c,980,560,1640,t*.6,0,-1,1,'#59626B','#C9CDC6',30);k=u(25,'atrofia',1.0,-.3);A=1-.75*ease(k);w=1640*.04;q=skia.Path()
    for i in range(60):
        s=.14+.46*i/59;px=980-(820-s*1640);py=560+30*math.sin(s*7-t*.6*3)*(.18+.82*s)+math.sin(i*.9)*w*.42*A;(q.moveTo if i==0 else q.lineTo)(px,py)
    c.drawPath(q,P('red',.45+.55*A,5+19*A));label(c,'DEJAN DE COMER',150,250,110,u(25,'dejan'));label(c,'SU APARATO DIGESTIVO SE ATROFIA',480,940,96,u(25,'aparato'),'red')
def regreso(c,t):
    m=Atl(25+.3*t,-37,38);m.draw(c,1);R=(-34,24);k=seg(t,.1,2.2);a,b,z=m(EURO),m(SARG),m(R);flecha(c,[a,z,b],k,'amber',14);x,y,r=m.ruta(EURO,SARG,R,max(.03,k*.93));anguila(c,x,y,230,t,r,1,1,'#59626B','#C9CDC6');label(c,'EL OCÉANO ENTERO',560,220,110,u(26,'océano'));label(c,'UNA SOLA VEZ',760,1010,140,u(26,'una sola'),'red')
def gran(c,t):
    c.save();cam(c,1.25-.1*t,960,600);hondo(c,t,1.2,'#2B6A7A','#081218');[anguila(c,x-70*t,y,L,t+i,r,-1,a,'#59626B','#C9CDC6') for i,(x,y,L,r,a) in enumerate(((1500,360,420,3,.5),(620,300,360,-3,.4),(1080,640,980,0,1)))];c.restore();label(c,'UNO DE LOS GRANDES VIAJES',300,960,120,u(27,'grandes'))
def faltan(c,t):
    hondo(c,t,.7,'#1E3A44','#070E13');r=random.Random(6);k=u(28,'no llegaban',1.2)
    for i in range(24): x=150+(i%6)*300+r.uniform(-40,40)+36*t;y=400+(i//6)*160+r.uniform(-30,30);v=i%3!=1;f=max(0,min(1,k*1.8-r.uniform(0,.8)));angula(c,x,y+(90*f if v else 0),240,t+i,(60*f if v else 0),1,1-f*.93 if v else 1)
    label(c,'MUCHAS NO LLEGABAN',480,230,120,u(28,'no llegaban'),'red')
def orilla(c,t):
    k=u(29,'alguien',.8);c.save();cam(c,1.02+.02*t,1240,700);grad(c,'#07090C','#1C2730',0,760);r=random.Random(4);[c.drawCircle(r.uniform(0,W),r.uniform(0,400),r.uniform(1,2.6),P('paper',.5)) for _ in range(80)]
    for y,cl in((560,'#121c1e'),(680,'#0e1617')): q=skia.Path();q.moveTo(-20,1100);q.lineTo(-20,y);[q.quadTo(i*320+160,y-110,i*320+320,y+10) for i in range(7)];q.lineTo(2200,1100);q.close();c.drawPath(q,P(cl))
    rio(c,t,790,'#14303A');[angula(c,-60+i*150+95*t,860+(i%4)*52,200,t+i,-3) for i in range(8)]
    q=skia.Path();q.moveTo(1300,1100);q.cubicTo(1380,900,1420,770,1560,760);q.lineTo(1960,750);q.lineTo(1960,1100);q.close();c.drawPath(q,P('#1A231C'))
    if k>0: glow(c,1370,600,560*ease(k),.55,'amber')
    vecino(c,1640,772,1.75,2,0,-1);c.drawLine(1590,470,1370,500,P('wood',1,12));c.drawLine(1370,500,1370,540,P('ink',1,5));rrect(c,1338,540,64,92,10,P('ink'));rrect(c,1348,554,44,64,6,P('amber' if k>0 else 'night2'));c.drawLine(1338,540,1402,540,P('ink',1,10))
    c.drawLine(1600,520,1290,770,P('wood',1,12));oval(c,1130,744,200,64,P('wood'));oval(c,1144,752,172,46,P('stone2'));[c.drawLine(1160+i*28,756,1160+i*28,794,P('wood',.6,3)) for i in range(6)];c.restore()
    label(c,'RÍO VASCO, DE NOCHE',150,240,96,u(29,'río'));label(c,'ALGUIEN LAS ESPERABA',150,400,96,u(29,'alguien'),'red')
SC=[(pista,1),(planas,2),(hoja,3),(grassi,4),(etapas,5),(delmar,6),(inmenso,7),(cubierta,8),(idea,9),(fila,12),(red,13),(oeste,14),(veinte,16),(diminuta,17),(lejos,18),(sargazos,19),(origen,20),(cambio,22),(subir,23),(vuelta,24),(ayuno,25),(regreso,26),(gran,27),(faltan,28),(orilla,29)]
MUS=[(1,'misterio'),(8,'curioso'),(17,'sereno'),(28,'misterio')]
SON=[('pop',(1,'otro')),('wood',(3,'científico')),('ding',(5,'anguilas')),('swish',7),('bell',(8,'1904')),('ding',(9,'genial')),('swish',(13,'echaba')),('wood',(13,'apuntaba')),('bell',(16,'veinte')),('pop',(17,'diminutas')),('ding',(19,'sargazos')),('swish',(21,'cruzan')),('pop',(22,'angulas')),('swish',(24,'dan')),('wood',(25,'atrofia')),('boom',(28,'no llegaban')),('pasos',(29,'alguien'))]

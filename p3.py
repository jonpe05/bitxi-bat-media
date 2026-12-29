from peces import *
ORIA=[(-2.24,43.0),(-2.19,43.05),(-2.09,43.12),(-2.03,43.2),(-2.03,43.255),(-2.08,43.285),(-2.11,43.31),(-2.135,43.365)]
def curva(c,pts,k,p):
    q=skia.Path();q.moveTo(*pts[0]);[q.quadTo(*pts[i],(pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2) for i in range(1,len(pts)-1)];q.lineTo(*pts[-1]);m=skia.PathMeasure(q,False);o=skia.Path();m.getSegment(0,m.getLength()*k,o,True);c.drawPath(o,p)
def mapa(c,t):
    m=Map(-2.2,43.19,900+800*seg(t,0,1.3));m.draw(c);vel(c,.28,'night');k=seg(t,.1,1.5);p=[m(q) for q in ORIA];[(poly(c,[(x-70*z,y+40*z),(x,y-70*z),(x+70*z,y+40*z)],P('hill')),poly(c,[(x,y-70*z),(x+70*z,y+40*z),(x+14*z,y+40*z)],P('hill2'))) for (x,y),z in((m(q),z) for q,z in(((-2.33,43.12),1),((-2.27,43.09),1.3),((-2.0,43.1),1.2),((-1.94,43.14),1),((-2.3,43.0),1.1),((-1.93,43.03),1.4)))];curva(c,p,k,P('ink',.5,34));curva(c,p,k,P('#7FB4BD',1,22));m.pin(c,'DONOSTIA','DONOSTIA',seg(t,.5,1),sz=54)
    label(c,'RÍO ORIA',130,330,170,u(1,'río'),'red');label(c,'GIPUZKOA',130,560,130,u(1,'gipuzkoa'))
def lluvia(c,t,n=90,a=.3):
    r=random.Random(11)
    for i in range(n): x=(r.uniform(0,W+300)-t*260)%(W+300)-100;y=(r.uniform(0,H)+t*1250)%(H+100)-60;c.drawLine(x,y,x-14,y+62,P('paper',a,3))
def invierno(c,t):
    c.save();cam(c,1.03+.02*t,1100,600);img(c,CASERIO);c.restore();lluvia(c,t);label(c,'INVIERNO',150,250,120,u(2,'invierno'));label(c,'DE NOCHE',150,430,120,u(2,'noche'))
    label(c,'Y UN FRÍO TERRIBLE',150,960,120,u(2,'frío'),'red')
def casa(c,t):
    c.save();cam(c,1.04+.015*t,900,700);img(c,COCINA);hoguera(c,420,900,1.15,t);vecino(c,820,1000,1.9,1,0,-1,1);vecino(c,1420,1000,2,4,0,-1);c.restore();bocadillo(c,['¿SALIR','AHORA?'],1390,425,u(3,'todo'),70);bocadillo(c,'¡NI LOCA!',850,450,u(3,'horrible',.4,-.2),70)
def perfecta(c,t):
    c.save();cam(c,1.08+.02*t,900,700);cielo(c);lomas(c);rio(c,t,800,'#14303A');q=skia.Path();q.moveTo(980,1100);q.cubicTo(1060,950,1120,850,1260,840);q.lineTo(2000,830);q.lineTo(2000,1100);q.close();c.drawPath(q,P('#1A231C'));angulero(c,1420,856,2.2,t);c.restore()
    label(c,'ANGULERO',150,250,120,u(4,'angulero'));label(c,'LA NOCHE PERFECTA',150,420,96,u(4,'perfecta',.5,-.4),'red')
def temporada(c,t):
    fondo(c);tit(c,'LA TEMPORADA DE LA ANGULA',u(5,'temporada'));M=(('OCTUBRE','URRIA'),('NOVIEMBRE','AZAROA'),('DICIEMBRE','ABENDUA'),('ENERO','URTARRILA'),('FEBRERO','OTSAILA'));A=at(5,'octubre');B=at(5,'febrero')
    for i,(e,b) in enumerate(M):
        a=seg(RELOJ.t,A+(B-A)*i/4-.2,A+(B-A)*i/4+.2);x=110+i*344
        if a>0:
            c.save();c.translate(x+162,520);c.rotate((-1)**i*1.5);c.scale(.7+.3*a,.7+.3*a);rect(c,-152,-196,324,420,P('ink',.3));rect(c,-162,-210,324,420,P('#F6F1E2'));rect(c,-162,-210,324,96,P('red' if i==4 or i==0 else 'ink'));[c.drawCircle(q,-210,13,P('stone2')) for q in(-90,90)]
            RELOJ.texto and (text(c,e,0,-140,58,'paper',align='c'),text(c,b,0,190,54,'green',align='c'))
            c.save();c.translate(0,10);nubc='#7F8A8C';[c.drawCircle(q,-30+w,z,P(nubc)) for q,w,z in((-48,0,38),(0,-18,52),(52,0,36))];rrect(c,-86,-20,176,34,17,P(nubc))
            for j in range(5): f=(t*1.3+j*.37)%1;c.drawLine(-64+j*32,26+f*56,-70+j*32,48+f*56,P('sea',1-f*.6,6))
            c.restore();c.restore()
    label(c,'CON EL PEOR TIEMPO DEL AÑO',480,950,104,u(5,'peor'),'red')
def luna(c,t):
    k=ease(u(6,'buscaban',1.5));c.save();cam(c,1.04,960,600,dx=8*t-16);cielo(c,140,mix('#1B2836','#050709',k),mix('#3A4D58','#141D24',k));glow(c,1420,260,380,.35*(1-k),'paper');c.drawCircle(1420,260,120,P('#E9E3CF'));[c.drawCircle(1420+a,260+b,z,P('#CFC8B2')) for a,b,z in((-40,-30,24),(34,20,32),(-20,52,16))];c.save();o=skia.Path();o.addCircle(1420,260,123);c.clipPath(o,skia.ClipOp.kIntersect,True);c.drawCircle(1420+260*(1-k),260,124,P('#0A0E12'));c.restore();c.drawCircle(1420,260,121,P('paper',.25*k,3))
    lomas(c,((600,'#16211f'),(700,'#101917')));rio(c,t,760,'#17343E');[angula(c,-160+i*170+(70+70*k)*t,840+(i%4)*56,230,t+i,-2,1,.35+.65*k) for i in range(12)];c.restore()
    label(c,'SE MUEVEN A OSCURAS',130,250,92,u(6,'oscuridad'));label(c,'NOCHES SIN LUNA',130,420,130,u(6,'noches',.5,-.2),'red')
def equipo(c,t):
    c.save();cam(c,1.02+.01*t);img(c,DESK);vel(c,.2);c.restore();a=ease(u(7,'farol',.4,-.15));b=ease(u(7,'cedazo',.4,-.15))
    if a>0: farol(c,560,200-60*(1-a),3.1,a)
    if b>0: c.save();c.translate(1330,500);c.rotate(-14);c.drawLine(120,30,560,240,P('ink',.3,34));c.drawLine(120,10,560,220,P('wood',1,30));cedazo(c,0,0,1.75);c.restore()
    label(c,'FAROL',330,880,110,a);label(c,'FAROLA, EN EUSKERA',330,990,50,u(7,'farol',.35,.35),'green');label(c,'CEDAZO',1080,880,110,b);label(c,'BAHEA, EN EUSKERA',1080,990,50,u(7,'cedazo',.35,.1),'green');tit(c,'TODO EL EQUIPO',u(7,'equipo'))
def luz(c,t):
    k=u(8,'red',1.3,-.1);cielo(c,40);y=330;rio(c,t,y,'#12303A');glow(c,960,y+60,900,.42+.03*math.sin(t*5));farol(c,960,-10,1.5,1);poly(c,[(900,y),(1020,y),(1500,1100),(420,1100)],P('amber',.13));lift=ease(k);X,Y=960,930-520*lift
    c.drawLine(X+150,Y,1560+60*lift,150-150*lift,P('wood',1,18));cedazo(c,X,Y,1.25)
    for i in range(18):
        an=i*2.4;d=980*(1-seg(t,-.3+.03*i,1.7+.03*i))+90+(i%5)*26;x=960+d*math.cos(an);yy=720+d*.36*math.sin(an);f=lift;x=x*(1-f)+(X-100+(i%6)*40)*f;yy=yy*(1-f)+(Y-20+(i//6)*16)*f
        angula(c,x,max(yy,Y-24 if f>.4 else y+30),170-40*f,t*1.5+i,(-1)**i*8,1 if math.cos(an)<0 else -1)
    label(c,'LA LUZ LAS ATRAE',130,250,84,u(8,'luz'));label(c,'LA RED LAS SACA',130,960,100,u(8,'red'),'red')
def horas(c,t):
    c.save();cam(c,1.2+.015*t,1080,760);cielo(c);lomas(c,((520,'#121c1e'),(640,'#0e1617')));c.restore();c.save();cam(c,1.02,960,600);angulero(c,1230,1010,2.7,t);rio(c,t,770,'#14303A');[c.drawOval(skia.Rect.MakeXYWH(1230-150-z,775-z*.16,300+2*z,26+z*.32),P('paper',.35*(1-z/170),4)) for z in((t*60)%170,(t*60+85)%170)];c.restore();lluvia(c,t,60,.22)
    h=t*300;c.drawCircle(420,420,190,P('ink'));c.drawCircle(420,420,170,P('paper'));[c.drawLine(420+145*math.sin(i*.5236),420-145*math.cos(i*.5236),420+162*math.sin(i*.5236),420-162*math.cos(i*.5236),P('ink',1,8)) for i in range(12)];[c.drawLine(420,420,420+l*math.sin(math.radians(g)),420-l*math.cos(math.radians(g)),P(q,1,w)) for g,l,w,q in((h/12+240,85,15,'ink'),(h,130,9,'red'))]
    label(c,'HORAS Y HORAS',170,722,76,u(9,'horas'));label(c,'EN AGUA HELADA',170,960,120,u(9,'metidos',.5,.3),'red')
def aginaga(c,t):
    c.save();cam(c,1.03+.012*t,960,620);img(c,PRADO);[arbol(c,x,790,s) for x,s in((90,1),(980,.8),(1840,1.1))];caserio(c,420,800,.62);caserio(c,1360,800,.72);caserio(c,860,780,.42);c.restore();rio(c,t,830,'#3B6B74');poly(c,[(700+20*t,880),(1180+20*t,880),(1130+20*t,940),(750+20*t,940)],P('wood'));rect(c,700+20*t,872,480,12,P('#5a4030'));vecino(c,900+20*t,900,.95,2,0,1)
    label(c,'UN OFICIO, UN PUEBLO',130,160,60,u(10,'pueblecito'));label(c,'AGINAGA',130,390,180,u(10,'aginaga',.4,-.1),'red')
def benito(c,t):
    c.save();cam(c,1.02+.012*t);img(c,DESK);c.save();carta(c,600,540,740,880,-3,'#F3ECD8');rect(c,50,50,640,640,P('#B7A47C'));c.save();c.clipRect(skia.Rect.MakeXYWH(50,50,640,640))
    q=skia.Path();q.moveTo(0,500);q.quadTo(200,280,400,430);q.quadTo(560,300,760,470);q.lineTo(760,760);q.lineTo(0,760);q.close();c.drawPath(q,P('#8F7D58'));s='#3A3022';q=skia.Path();q.moveTo(130,720);q.cubicTo(140,520,240,480,370,480);q.cubicTo(500,480,600,520,610,720);q.close();c.drawPath(q,P(s));rrect(c,325,400,90,120,30,P(s));oval(c,275,220,190,240,P(s));oval(c,220,190,300,96,P('#1f1a14'));rrect(c,360,172,16,26,6,P('#1f1a14'));c.restore()
    RELOJ.texto and text(c,'Aginaga, 1923',370,800,84,'ink',SERIF,u(11,'nació',.5,.3),align='c');c.restore();c.restore();label(c,'BENITO',1080,430,150,u(11,'benito'));label(c,'ARANBURU',1080,630,150,u(11,'aranburu'));label(c,'NACIDO EN 1923',1080,800,84,u(11,'1923',.4,-.3),'red')
def nino(c,t):
    c.save();cam(c,1.05,960,650,dx=-10*t);cielo(c,arriba='#10202B',abajo='#3B4A52');lomas(c,((600,'#1b2a2a'),(730,'#152020')),-20*t);caserio(c,1560,800,.5,1);rect(c,-80,860,2100,300,P('#1E2A20'));rect(c,-80,858,2100,14,P('#33452F'));x=620+95*t;vecino(c,x+290,960,2.1,2,t*4,1);farol(c,x+420,560,1.1);c.drawLine(x+330,590,x+424,570,P('wood',1,12));vecino(c,x-20,960,1.2,4,t*5,1);c.restore()
    label(c,'CON 7 AÑOS',150,270,160,u(12,'siete'),'red');label(c,'AL RÍO CON SU PADRE',150,440,84,u(12,'padre',.5,-.4))
def cien(c,t):
    k=seg(RELOJ.t,at(13,'pescaban'),at(13,'kilos')+.3);c.save();cam(c,1.03+.012*t,960,700);img(c,PARED);vel(c,.25);rect(c,-60,930,2040,240,P('#4d3827'));rect(c,900,640,120,290,P('ink'));rrect(c,690,880,540,70,12,P('ink'));rect(c,420,620,1080,40,P('stone2'));rect(c,420,650,1080,14,P('ink',.4));monton(c,960,622,980*(.4+.6*k),330*(.15+.85*k),int(40+70*k),t);c.drawCircle(960,770,112,P('paper'));c.drawCircle(960,770,112,P('ink',1,12));g=-120+240*k;c.drawLine(960,770,960+84*math.sin(math.radians(g)),770-84*math.cos(math.radians(g)),P('red',1,9));c.restore()
    if RELOJ.texto and k>0: label(c,f'{int(round(100*k))} KG',150,300,190,1,'red')
    label(c,'DE ANGULAS',1130,260,100,u(13,'angulas',.4,-.35))
def euros(c,t):
    c.save();img(c,DESK);vel(c,.5);r=random.Random(3)
    for i in range(80): f=seg(t,.02*i-.2,.02*i+.3);x=100+(i%16)*116+r.uniform(-16,16);y=1040-(i//16)*(62)*(1-abs((i%16)-7.5)/14);f>0 and moneda(c,x,y-500*(1-f),52)
    c.restore();k=seg(RELOJ.t,at(14,'serían')-.2,at(14,'euros'));k>0 and cuenta(c,100000,k,'100 KG, A PRECIO DE HOY',480,290,suf=' €')
def tesoro(c,t):
    img(c,SALA);vel(c,.35);k=seg(t,.1,.7);glow(c,960,620,620,.45*k);c.save();c.translate(960,900);c.save();c.translate(0,-250);c.scale(1,.35+.65*k);q=skia.Path();q.moveTo(-330,0);q.cubicTo(-330,-230,330,-230,330,0);q.close();c.drawPath(q,P('#5a4030'));rect(c,-30,-172,60,172,P('#C98A2B'));c.restore();c.restore();monton(c,960,680,600,170*k,60,t,4)
    c.save();c.translate(960,900);rrect(c,-340,-250,680,260,10,P('#7a5535'));[rect(c,q,-250,34,260,P('#C98A2B')) for q in(-300,266)];rect(c,-340,-250,680,22,P('#C98A2B'));rrect(c,-48,-210,96,110,10,P('amber'));c.drawCircle(0,-165,15,P('ink'));rect(c,-6,-165,12,40,P('ink'));c.restore();sello(c,'NO ERA UN TESORO',960,330,150,u(15,'tesoro',.3,-.35))
def diario(c,x,y,rot,a,ano,n):
    if a<=0: return
    c.save();c.translate(0,900*(1-ease(a)));carta(c,x,y,520,700,rot,'#E6DDC4');rect(c,40,110,440,5,P('ink'));RELOJ.texto and (text(c,'PERIÓDICO',260,92,72,'ink',align='c'),text(c,ano,260,215,96,'red',align='c'));rect(c,40,250,210,150,P('#A79C80'));angula(c,145,325,170,n,-10,1,1,'ink');escribe(c,280,276,200,3,1,n,44);escribe(c,40,450,440,5,1,n+3,44);c.restore();c.restore()
def prensa(c,t):
    c.save();cam(c,1.02+.012*t);img(c,DESK)
    for i,(x,y,r,a) in enumerate(((330,520,-7,'1925'),(760,570,4,'1950'),(1190,510,-3,'1980'),(1600,560,6,'2024'))): diario(c,x,y,r,seg(t,.1+i*.4,.6+i*.4),a,i+1)
    k=seg(t,1.8,2.4);k>0 and lupa(c,560+190*max(0,t-1.8),650,1.7*k);c.restore();label(c,'CASI UN SIGLO DE PRECIOS',390,1000,110,u(16,'siglo'),'red')
def precio(c,t):
    c.save();cam(c,1.03+.012*t,1000,700);img(c,MERC);vel(c,.15);vecino(c,1420,1010,2,1,0,-1,1);mesa(c,900,800,900);cedazo(c,800,750,1.4,1,t);k=u(17,'costaba',.4)
    if k>0: c.save();c.translate(1120,640);c.rotate(5);c.scale(ease(k),ease(k));c.drawLine(0,60,0,170,P('wood',1,12));rrect(c,-130,-90,260,160,12,P('paper'));RELOJ.texto and (text(c,'1 KG',0,-14,62,'ink',align='c'),text(c,'¿?' if u(17,'cinco')<=0 else '< 5 €',0,52,62,'red',align='c'));c.restore()
    c.restore();label(c,'1925',130,300,190,u(17,'1925'),'red');label(c,'MENOS DE 5 € DE HOY POR KILO',130,1000,92,u(17,'cinco'))
def cinco(c,t):
    fondo(c,'red');c.save();cam(c,1+.04*t);k=u(18,'cinco',.35,-.1);[moneda(c,480+i*240,430-(1-seg(t,.12*i,.12*i+.3))*700,100) for i in range(5)];c.restore();grande(c,'CINCO EUROS','EL KILO DE ANGULAS, EN 1925',k,None,790,230)
def popular(c,t):
    c.save();cam(c,1.04+.012*t,960,700);img(c,SALA);[vecino(c,x,980,1.85,k,0,d,w) for x,k,d,w in((400,4,1,0),(760,3,1,1),(1180,5,-1,0),(1540,1,-1,1))];mesa(c,960,770,1500)
    for i,x in enumerate((360,660,960,1260,1560)): q=skia.Path();q.moveTo(x-110,724);q.lineTo(x+110,724);q.cubicTo(x+100,776,x+60,776,x+50,776);q.lineTo(x-50,776);q.cubicTo(x-60,776,x-100,776,x-110,724);q.close();monton(c,x,728,190,50,14,t,i);c.drawPath(q,P('#9C4F2C'));smoke(c,x,690,t+i,.45,'paper',.22,5)
    c.restore();label(c,'HASTA FINALES DE LOS 70',130,220,84,u(19,'setenta',.5,-.4));label(c,'ABUNDANTE Y POPULAR',130,380,110,u(19,'abundante'),'red')
def receta(c,t):
    c.save();cam(c,1.02+.012*t);img(c,DESK);cazuela(c,960,560,1.25,t,u(20,'aceite',.5,-.1),u(20,'ajo',.4),u(20,'guindilla',.5));c.restore();label(c,'ACEITE',130,420,110,u(20,'aceite'));label(c,'AJO',130,640,110,u(20,'ajo'));label(c,'GUINDILLA',1440,560,110,u(20,'guindilla'),'red');label(c,'AYER Y HOY',130,200,84,u(20,'prepara',.5,.2),'green')
def secreto(c,t):
    img(c,PARED);vel(c,.62);k=seg(t,0,1.6);glow(c,960,600,620,.35);cazuela(c,960,600,.95);c.save();c.translate(0,-620*u(21,'secreto',.7,-.2));q=skia.Path();q.moveTo(590,690);q.cubicTo(600,200,1320,200,1330,690);q.close();c.drawPath(q,P('stone2'));q=skia.Path();q.moveTo(680,640);q.cubicTo(700,330,860,300,900,290);c.drawPath(q,P('paper',.5,16));rect(c,560,680,800,28,P('stone'));c.drawCircle(960,300,34,P('stone'));c.restore();label(c,'UN SECRETO POCO APETITOSO',380,1000,104,u(21,'secreto'),'red')
def nicotina(c,t):
    k=u(22,'nicotina',.8,-.2);c.save();cam(c,1.02+.012*t,960,700);img(c,PARED);vel(c,.35);rect(c,-60,940,2040,220,P('#4d3827'));q=skia.Path();q.moveTo(520,520);q.lineTo(1400,520);q.lineTo(1330,950);q.lineTo(590,950);q.close();c.drawPath(q,P(mix('#4F8790','#6E6234',ease(k))));c.save();c.clipPath(q,skia.ClipOp.kIntersect,True);[angula(c,640+(i%5)*160,600+(i//5)*105+(i%2)*30,190,t*(1-k)+i*1.7,((i*37)%50-25)*(.4+.6*k),(-1)**(i//2)) for i in range(15)];k>0 and [c.drawCircle(960+(i-3)*60*k,560+i%3*50*k,130*k,P('#4A3A18',.18)) for i in range(7)];c.restore();[c.drawLine(*l,P('wood',1,34)) for l in((520,500,592,950),(1400,500,1328,950),(580,950,1340,950))]
    c.save();c.translate(1120,300);c.rotate(-128);rrect(c,-60,-150,120,200,18,P('#5A3E1E'));rect(c,-26,-215,52,70,P('#5A3E1E'));rect(c,-46,-100,92,90,P('paper'));c.restore()
    for i in range(4): f=(t*1.6+i/4)%1;k>0 and c.drawCircle(950,350+f*170,11,P('#6B4A1E'))
    c.restore();label(c,'EN EL AGUA...',130,260,96,u(22,'agua'));label(c,'NICOTINA',1290,400,130,k,'red')
def tabaco(c,t):
    fondo(c);k=ease(u(23,'tabaco',.4,-.3));c.save();cam(c,1.02+.03*t);
    for x,y,r,s,cl in((620,560,-24,1.15,'#6B7A35'),(840,600,14,1.2,'#8A6A2E')):
        c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);q=skia.Path();q.moveTo(0,-330);q.cubicTo(230,-190,210,130,0,290);q.cubicTo(-210,130,-230,-190,0,-330);c.drawPath(q,P(cl));q=skia.Path();q.moveTo(0,-330);q.cubicTo(230,-190,210,130,0,290);q.close();c.drawPath(q,P('ink',.14));c.drawLine(0,-300,0,350,P('#D8C58A',1,9));[c.drawLine(0,-190+i*80,d*(125-abs(i-2)*16),-250+i*80,P('#D8C58A',.7,5)) for i in range(5) for d in(-1,1)];c.restore()
    c.save();c.translate(1400,640);q=skia.Path();q.moveTo(-130,-110);q.lineTo(60,-110);q.cubicTo(60,60,40,120,-40,120);q.cubicTo(-120,120,-130,40,-130,-110);q.close();c.drawPath(q,P('#5A3320'));oval(c,-130,-128,190,38,P('#2b1a10'));q=skia.Path();q.moveTo(-10,80);q.cubicTo(160,70,200,-60,340,-110);c.drawPath(q,P('ink',1,30));c.restore();smoke(c,1365,500,t,1.1,'ink',.28);c.restore();label(c,'LA DEL TABACO',1000,330,130,k,'red')
def caja(c,x,y): rect(c,x+6,y+8,230,130,P('ink',.35));monton(c,x+115,y+14,214,56,9,0,int(x+y)%9);rect(c,x,y,230,130,P('#8a6240'));[rect(c,x,y+q,230,6,P('#5a4030')) for q in(40,84)];[rect(c,x+q,y,18,130,P('#6d4b30')) for q in(0,212)]
def millon(c,t):
    img(c,PARED);vel(c,.2);rect(c,0,960,1920,120,P('#4d3827'))
    for i in range(32): f=seg(t,.08*i-.1,.08*i+.25);f>0 and caja(c,40+(i%8)*232,830-(i//8)*196-700*(1-f))
    k=seg(RELOJ.t,at(24,'millón')-1.1,at(24,'millón')+.3);vel(c,.62*seg(RELOJ.t,at(24,'millón')-1.4,at(24,'millón')-.9));label(c,'1977',130,270,170,u(24,'1977')*(1-u(24,'millón',.3,-1.4)),'red');label(c,'UNA SOLA EMPRESA',130,430,96,u(24,'empresa',.4,-.4)*(1-u(24,'millón',.3,-1.4)));k>0 and cuenta(c,1000000,k,'DE ANGULAS, UNA SOLA EMPRESA, EN 1977',560,280,suf=' KG')
def infinito(c,t):
    hondo(c,t,1.2,'#2B6A7A','#0C1E28');r=random.Random(12);[angula(c,(r.uniform(0,2300)+(150+60*(i%3))*t)%2300-190,r.uniform(60,1040),r.uniform(130,330),t+i,r.uniform(-8,8),1,r.uniform(.45,1)) for i in range(75)];label(c,'¿NO SE ACABARÍA NUNCA?',380,590,140,u(25,'acabar',.5,-.2),'red')
def caida(c,t):
    fondo(c);tit(c,'LA MISMA EMPRESA, 12 AÑOS DESPUÉS',u(26,'doce'));k=seg(RELOJ.t,at(26),at(26,'vendía')+.6);barras(c,[('1977',1000000),('1989',100000)],k,330,360,1080,200,suf=' KG');label(c,'10 VECES MENOS',760,900,170,u(26,'diez'),'red')
def vacio(c,t):
    c.save();cam(c,1.1-.02*t,900,700);cielo(c);lomas(c);rio(c,t,790,'#14303A');[angula(c,120+i*170+50*t,870+(i%3)*66,220,t+i,-3,1,max(0,1-max(0,t*1.3-.12*((i*7)%10)))) for i in range(10)];q=skia.Path();q.moveTo(1180,1100);q.cubicTo(1260,900,1300,780,1440,770);q.lineTo(2000,760);q.lineTo(2000,1100);q.close();c.drawPath(q,P('#1A231C'));angulero(c,1560,785,1.75,t,-1,1-.55*seg(t,.6,1.9));c.restore();label(c,'DESAPARECÍAN',150,300,150,u(27,'desapareciendo',.5,-.2),'red')
def engranaje(c,x,y,r,g,cl): c.save();c.translate(x,y);c.rotate(g);[(c.save(),c.rotate(i*36),rect(c,-r*.16,-r*1.22,r*.32,r*.4,P(cl)),c.restore()) for i in range(10)];c.drawCircle(0,0,r,P(cl));c.drawCircle(0,0,r*.42,P('#1F4A66'));c.restore()
def idea(c,t):
    c.save();cam(c,1.02+.012*t);img(c,DESK);c.save();carta(c,960,540,1640,900,-1,'#1F4A66');[c.drawLine(i*82,0,i*82,900,P('paper',.1,2)) for i in range(1,20)];[c.drawLine(0,i*82,1640,i*82,P('paper',.1,2)) for i in range(1,11)];rect(c,30,30,1580,840,P('paper',.7,5))
    k=seg(t,.1,1.4);c.save();c.clipRect(skia.Rect.MakeXYWH(200,150,1000*k,460));angula(c,690,370,900,0,0,1,1,'paper');c.restore();q=u(28,'locura',.5,-.2);c.drawLine(240,540,240+900*k,540,P('amber',1,5));[c.drawLine(x,515,x,565,P('amber',1,5)) for x in(240,1140) if k>.99 or x==240];engranaje(c,1390,300,96,t*40,'red');engranaje(c,1500,474,70,-t*55+10,'amber');c.restore();c.restore()
    label(c,'¿UNA LOCURA?',220,250,96,u(28,'locura')*(1-u(28,'fabricarlas',.2,-.3)));label(c,'¿FABRICARLAS?',480,900,190,u(28,'fabricarlas',.4,-.15),'red')
SC=[(mapa,1),(invierno,2),(casa,3),(perfecta,4),(temporada,5),(luna,6),(equipo,7),(luz,8),(horas,9),(aginaga,10),(benito,11),(nino,12),(cien,13),(euros,14),(tesoro,15),(prensa,16),(precio,17),(cinco,18),(popular,19),(receta,20),(secreto,21),(nicotina,22),(tabaco,23),(millon,24),(infinito,25),(caida,26),(vacio,27),(idea,28)]
MUS=[(1,'misterio'),(10,'sereno'),(15,'curioso'),(21,'misterio'),(24,'curioso'),(27,'misterio')]
SON=[('ding',(1,'gipuzkoa')),('pasos',(4,'angulero')),('wood',(5,'octubre')),('pop',(7,'farol')),('pop',(7,'cedazo')),('swish',(8,'red')),('bell',(10,'aginaga')),('wood',(11,'1923')),('pasos',(12,'río')),('ding',(14,'cien mil')),('wood',(15,'tesoro')),('swish',(16,'revisado')),('ding',(18,'cinco')),('pop',(20,'ajo')),('pop',(20,'guindilla')),('swish',(21,'secreto')),('boom',(24,'millón')),('swish',(26,'diez')),('ding',(28,'fabricarlas'))]

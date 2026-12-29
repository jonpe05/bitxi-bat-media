from jai import *
from p2 import pel,bola,bz,lz,nada,SAM,AFR,EUR
from p3 import NEGRO,moneda,no,GK,MK
def dolar(c,x,y,r,cl='amber'): moneda(c,x,y,r,cl);text(c,'$',x,y+r*.52,r*1.35,'ink',ANTON,.75,align='c')
def tx(c,*a,**k): RELOJ.texto and text(c,*a,**k)
def boleto(c,x,y,s=1,rot=0,n='3-5',cl='#F1E6C6'):          # boleto de apuesta
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rrect(c,-240,-118,500,260,14,P('ink',.35));rrect(c,-250,-130,500,260,14,P(cl));rrect(c,-250,-130,500,60,14,P('red'));rect(c,-250,-90,500,20,P('red'))
    for i in range(9): c.drawCircle(130,-52+i*22,4,P('ink',.4))
    tx(c,'APUESTA',-225,-82,44,'paper');tx(c,n,-60,82,130,'ink',ANTON,align='c');[rect(c,155+i*10,-45,4+(i*7%5),150,P('ink')) for i in range(8)];c.restore()
def maleta(c,x,y,s=1,ang=0,dirn=1,ces=1):                  # cogida por el asa en (x,y)
    c.save();c.translate(x,y);c.scale(s,s);ces and cesta(c,95,60,1,16);rrect(c,-34,-10,68,50,16,P('#4A2616',1,12));rrect(c,-150,30,300,200,20,P('#8F5233'));rrect(c,-150,150,300,80,20,P('ink',.13));[rect(c,q,30,24,200,P('#4A2616')) for q in(-100,76)];[rrect(c,q-6,62,36,24,5,P('amber')) for q in(-100,76)];c.restore()
def cartel(c,t):
    img(c,PARED);vel(c,.12);c.save();cam(c,1.02+.03*t,960,560);k=seg(t,0,.4);c.translate(960,570);c.scale(1.5-.5*k,1.5-.5*k);c.translate(-960,-570);carta(c,960,570,800,930,-3)
    rect(c,30,30,740,870,P('red',1,10));tx(c,'SE BUSCAN',400,190,150,'ink',ANTON,align='c');rect(c,70,225,660,480,P('#E8B04B'));c.save();c.clipRect(skia.Rect.MakeXYWH(70,225,660,480));pelotari(c,340,700,1.35,125+10*math.sin(t*4),'red',1,0,'#1B120C',0,True,14);c.restore()
    tx(c,'JUGADORES',400,858,140,'red',ANTON,u(1,'jugadores',.25,-.1),align='c');c.restore();[c.drawCircle(x,y,13,P('ink')) for x,y in((600,155),(1290,120))];c.restore()
def miamif(c,t):
    T=RELOJ.t;d=at(2,'1934')-.35
    if T<d:
        g=seg(T,at(2,'gran')-.1,at(2,'gran')+.2);f=g*(.4 if .3<g<.6 else 1);c.save();cam(c,1.03+.015*t,960,800);img(c,MIAMIN);edificio(c,960,970,1.4,f);glow(c,960,730,900,.22*f,'#FF5A78');palmera(c,170,1010,2,t=t);palmera(c,1760,1010,2.1,t=t+2);[gente(c,(120+i*330+t*70)%2100-100,1060,.95,i,t*7+i,1) for i in range(6)];c.restore()
        label(c,'MIAMI',120,200,130,u(2,'Miami',.3),'red');label(c,'DESDE LOS AÑOS VEINTE',120,350,72,u(2,'años'))
    else:
        z=T-d;fondo(c,'#22362E');glow(c,960,560,900,.35);[boleto(c,*q,.62,r+z*3,n) for q,r,n in(((330,860),-18,'1-4'),((1610,330),14,'6-2'),((1600,880),-9,'8-5'))]
        k=seg(z,0,.35);boleto(c,960,520+500*(1-k),1.75,-4,'');a=seg(T,at(2,'legales')-.05,at(2,'legales')+.22)
        if a>0 and RELOJ.texto: c.save();c.translate(1010,560);c.rotate(-15);q=2-a;c.scale(q,q);rrect(c,-300,-120,600,230,20,P('green',a,16));text(c,'LEGAL',0,72,200,'green',ANTON,a,align='c');c.restore()
        label(c,'1934',120,250,190,u(2,'1934'),'red');label(c,'APUESTAS LEGALES',610,980,96,u(2,'apuestas'))
def faltan(c,t):
    T=RELOJ.t;k=u(3,'faltaban',.4);c.save();cam(c,1.02+.02*t,960,600);img(c,FRONTON);vel(c,.5*k,'#0B1712');k>0 and (poly(c,[(880,-20),(1040,-20),(1330,960),(590,960)],P('#FFF3C4',.16*k)),oval(c,590,890,740,120,P('#FFF3C4',.25*k)));cabezas(c,990,26,1,t,'#0B1712',2,1-k*.8);cabezas(c,1080,20,1.25,t+1,'#050B09',4,1-k*.8)
    k>0 and RELOJ.texto and text(c,'?',960,810+12*math.sin(t*4),360,'amber',ANTON,k,align='c');c.restore();label(c,'PÚBLICO: SÍ',120,190,100,u(3,'público'));label(c,'ARTISTAS: NO',120,335,100,u(3,'artistas',.3,-.15),'red')
def escuela(c,x,y,s,k,n):                                 # escuela con su fronton al lado
    if k<=0: return
    c.save();c.translate(x,y);c.scale(s,s*ease(k));rect(c,170,-400,210,400,P('stone'));rect(c,170,-400,50,400,P('stone2'));[c.drawLine(220,-400+i*66,380,-400+i*66,P('stone2',1,5)) for i in range(6)];rect(c,220,-120,160,12,P('red'));rect(c,-330,-270,500,270,P('#EDE3CC'));rect(c,-330,-270,150,270,P('ink',.08));poly(c,[(-370,-265),(-80,-400),(210,-265)],P('roof'));rrect(c,-275,-250,390,86,8,P('green'));tx(c,f'ESCUELA {n}',-80,-182,66,'paper',ANTON,align='c');rrect(c,-125,-130,90,130,8,P('wood'))
    [rect(c,q,-130,70,64,P('#4D6A73')) for q in(-290,-215,10,85)];c.restore()
def escuelas(c,t):
    T=RELOJ.t;p=at(4,'pagaron');c.save();cam(c,1.02+.012*t,960,760);img(c,PRADO);rect(c,0,900,1920,180,P('#C9B48A'));a=at(4,'dos')
    for i,x in enumerate((520,1390)): escuela(c,x,915,1.2,seg(T,a-.25+i*.3,a+.15+i*.3),i+1)
    r=random.Random(3)
    for i in range(26):
        f=(T-p+.3-i*.055)/.9;x=r.uniform(120,1800)
        if 0<f<1: dolar(c,x,-60+1000*f*f,r.uniform(30,48))
        elif f>=1: oval(c,x-36,940+(i%5)*22,72,24,P('#A87A28'));oval(c,x-36,934+(i%5)*22,72,24,P('amber'))
    q=T-a-.4
    if q>0: [pelotari(c,x,1040,.92*min(1,q*4),bz(q*.8+j*.3),cl,1,conc=False) for j,(x,cl) in enumerate(((190,'red'),(940,'blue'),(1690,'green')))]
    c.restore();label(c,'DINERO AMERICANO',120,170,84,u(4,'empresas'));label(c,'MARKINA',120,320,110,u(4,'Markina',.3,-.1),'red')
def espilla(c,t):
    T=RELOJ.t;d=at(5,'hizo')-.25
    if T<d:
        m=Map(-2.52,43.3,1500+90*t);m.draw(c);m.pin(c,MK,'MARKINA',.9,'green',-1,56);m.pin(c,(-2.466,43.312),'BERRIATUA',u(5,'Berriatua',.3,-.1),'red',1,96);label(c,'FÉLIX ESPILLA',120,200,120,u(5,'Félix'),'red')
    else:
        z=T-d;c.save();cam(c,1.02+.012*z,900,760);img(c,PRADO);rect(c,0,930,1920,150,P('#C9B48A'));caserio(c,500,935,1.35);arbol(c,1000,935,1.2);vecino(c,330,1000,1,2,0,1);vecino(c,440,1000,1,3,0,1,1);x=780+150*z;pel(c,x,1020,1.85,lambda cc,a,b,s=1,ang=0,dirn=1:maleta(cc,a,b,.55),12,'red',1,z*6,0);c.restore()
        label(c,'1978',1240,215,150,u(5,'1978'),'red');label(c,'UNOS 16 AÑOS',1240,338,72,u(5,'dieciséis') if 0 else seg(T,at(5,'dieci')-.05,at(5,'dieci')+.4))
def nubes(c,y,t,cl='paper'):
    for i in range(12): c.drawCircle(i*185-40+20*math.sin(t+i),y+30*math.sin(i*2.1),150,P(cl))
    rect(c,0,y+60,1920,500,P(cl))
def cartera(c,x,y,s,o): 
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(-8);rrect(c,-250,-150,500,300,30,P('#4A2616'));rrect(c,-225,-130,450,120,16,P('#2A150C'));rrect(c,-250,-60,500,210,30,P('#8F5233'));rrect(c,-228,-38,456,166,20,P('#D9B06C',.7,4));rrect(c,130,10,150,70,24,P('#6E3B22'));c.drawCircle(175,45,14,P('amber'));c.restore()
def dioses(c,t):
    T=RELOJ.t;d=at(6,'aunque')-.15;k=seg(T,d-.15,d+.2)
    if k<1:
        fondo(c,'amber');c.save();c.translate(960,560);c.rotate(t*8);[(c.save(),c.rotate(i*20),poly(c,[(0,0),(1500,-120),(1500,120)],P('#F6D58A')),c.restore()) for i in range(18)];c.restore();glow(c,960,480,700,.8,'paper');y=1010-60*seg(t,0,1.4);nubes(c,1060,t+3,'#E9DFC6');pelotari(c,900,y,2.5,150+6*math.sin(t*2),'red');c.drawOval(skia.Rect.MakeXYWH(800,y-860,220,56),P('paper',1,14));nubes(c,1130,t);label(c,'«COMO DIOSES»' if 0 else 'COMO DIOSES',120,220,130,u(6,'dioses',.3,-.15),'red')
    if k>0:
        c.save();c.translate(0,1080*(1-k));fondo(c,'#22362E');glow(c,1300,560,700,.35);cartera(c,1300,520,1.35,1);z=T-d;f=(z-.4)/.8
        if f>0: y=700+min(1,f*f)*240-(abs(math.sin((f-1)*4))*70*max(0,1.7-f) if f>1 else 0);dolar(c,1180,y,58)
        oval(c,1090,1000,190,30,P('ink',.35));c.restore();label(c,'PERO NADIE',120,470,120,u(6,'nadie',.3,-.1));label(c,'SE HIZO RICO',120,640,150,u(6,'hizo',.3,-.1),'red')
def neones(c,t):
    T=RELOJ.t;k=seg(T,at(7,'a los')-.25,at(7,'neones')+.1);img(c,CASERIO);x=130+t*130;pel(c,x,1010,1.6,lambda cc,a,b,s=1,ang=0,dirn=1:maleta(cc,a,b,.55),12,'red',1,t*8,0);label(c,'DEL CASERÍO…',120,190,100,seg(t,.1,.4))
    if k>0:
        w=2100*k;c.save();q=skia.Path();q.addPoly([skia.Point(1920-w,0),skia.Point(1920,0),skia.Point(1920,1080),skia.Point(1920-w+180,1080)],True);c.clipPath(q,True);img(c,MIAMIN);rect(c,120,330,360,570,P('#2A1D45'));rect(c,1430,270,380,630,P('#2A1D45'));edificio(c,955,935,1.05);f=lambda i:1 if math.sin(T*9+i*2)>-.8 else .3
        neon(c,'HOTEL',300,445,105,'#46D5E8',f(0));neon(c,'BAR',300,565,105,'#FFC24A',f(1));neon(c,'CLUB',1620,440,130,'#FFC24A',f(2));neon(c,'MIAMI',1620,610,130,'#46D5E8',f(3));pel(c,x,1050,1.6,lambda cc,a,b,s=1,ang=0,dirn=1:maleta(cc,a,b,.55),12,'red',1,t*8,0);c.restore();label(c,'…A LOS NEONES',120,190,110,u(7,'neones',.25,-.1),'red')
def busto(c,x,y,s,tipo,cl='#1B1B22',piel='#DDA57C',pelo='#3A2A1E',t=0):  # de frente, sin cara
    c.save();c.translate(x,y+5*math.sin(t*2+x));c.scale(s,s);q=skia.Path();q.moveTo(-150,220);q.cubicTo(-150,20,-90,0,0,0);q.cubicTo(90,0,150,20,150,220);q.close();c.drawPath(q,P(cl));poly(c,[(-46,0),(46,0),(0,130)],P('paper'));rect(c,-24,-40,48,60,P(mix(piel,'#000000',.12)));oval(c,-62,-170,124,150,P(piel));q=skia.Path();q.moveTo(-68,-90);q.cubicTo(-84,-206,84,-206,68,-90);q.cubicTo(56,-140,10,-146,-20,-138);q.cubicTo(-50,-132,-60,-110,-68,-90);q.close();c.drawPath(q,P(pelo))
    if tipo=='actor': [rrect(c,q,-112,52,34,13,P('ink')) for q in(-56,4)];c.drawLine(-8,-102,8,-102,P('ink',1,8));poly(c,[(0,24),(-34,6),(-34,44)],P('red'));poly(c,[(0,24),(34,6),(34,44)],P('red'))
    elif tipo=='actriz': [rrect(c,q,-112,52,38,16,P('ink')) for q in(-56,4)];c.drawLine(-8,-102,8,-102,P('ink',1,8));[c.drawCircle(-36+i*12,8+(1-abs(i-3)/3)*20,8,P('paper')) for i in range(7)];rrect(c,-86,-120,34,130,16,P(pelo));rrect(c,52,-120,34,130,16,P(pelo))
    else: poly(c,[(-12,4),(12,4),(20,110),(0,132),(-20,110)],P(['red','green'][int(x)%2]));c.drawCircle(72,70,11,P('amber'))
    c.restore()
def famosos(c,t):
    T=RELOJ.t;k=seg(T,at(8,'políticos')-.35,at(8,'políticos'));c.save();c.drawPaint(P('#0E1A15'));cam(c,1.02+.015*t,960,540);grada(c,-60,40,2040,14,1,t,3,62,21);vel(c,.5,'#0E1A15');r=random.Random(2)
    for i in range(12): z=(t*1.6+r.random()*3)%3;x,y=r.uniform(60,1860),r.uniform(120,560);z<.3 and (flash(c,x,y,z/.3,70),glow(c,x,y,170,.7*(1-z/.3),'paper'))
    c.save();c.translate(-1920*k,0)
    for x,tp,cl,pi,pe in((420,'actor','#1B1B22','#DDA57C','#3A2A1E'),(960,'actriz','#A8322A','#E8BE9C','#D9A441'),(1500,'actor','#3C4A5A','#9C6645','#17110D')): busto(c,x,740,1.75,tp,cl,pi,pe,t)
    for x,cl,pi,pe in((2380,'#2B3A46','#DDA57C','#8D8D86'),(2921,'#1B1B22','#E8BE9C','#5A3A22'),(3420,'#4A4744','#9C6645','#17110D')): busto(c,x,740,1.75,'pol',cl,pi,pe,t)
    c.restore();c.restore();label(c,'ACTORES DE HOLLYWOOD',120,190,100,u(8,'actores')*(k<=0),'red');label(c,'Y POLÍTICOS',120,190,100,u(8,'políticos',.3,-.1))
def negocio(c,t):
    T=RELOJ.t;d=at(9,'años')-.25
    if T<d:
        img(c,DESK);c.save();cam(c,1.02+.03*t,960,560);carta(c,960,570,1000,900,-3);tx(c,'INFOGRAFÍA',90,150,96,'green');rect(c,90,185,820,8,P('ink'));cesta(c,250,690,1.6,10+3*math.sin(t*2));pelota(c,560,340,70,t*40);escribe(c,560,480,340,7,seg(t,0,1.4));c.restore();[c.drawCircle(x,y,12,P('red')) for x,y in((500,190),(1420,150))];c.restore();label(c,'SEGÚN IBERDROLA',120,1000,84,u(9,'Iberdrola',.3,-.2))
    else:
        z=T-d;m=Usa(-96,38,31+.5*z,900,590);m.draw(c);r=random.Random(7)
        for i,q in enumerate(sorted(FRONTONES,key=lambda q:-q[1])):
            x,y=m.p(q);n=int(9*seg(z,.1+i*.1,1.4+i*.1))
            for j in range(n): oval(c,x-34,y-j*15-10,68,26,P('#A87A28'));oval(c,x-34,y-j*15-16,68,26,P('amber'))
        label(c,'AÑOS 70',120,190,120,u(9,'años'),'red');a=u(9,'mayor',.4,-.1);label(c,'EL MAYOR NEGOCIO',330,880,120,a);label(c,'DE APUESTAS DEL PAÍS',330,1020,84,u(9,'apuestas'),'red')
def lento(c,t):
    T=RELOJ.t;d=at(10,'así')-.2;k=seg(T,d,d+.35);c.save();cam(c,1.03+.01*t,960,620);img(c,FRONTON);p=t/4.4+.55;pelotari(c,560,900,1.35,bz(p),'red');pelotari(c,1120,870,1.25,30,'blue');bola(c,p,720,560,1690,430,870,17);cabezas(c,1050,24,1.05,0,'#0B1712',2,0);c.restore()
    c.save();c.translate(1560,760);rrect(c,-200,-150,400,300,30,P('ink'));c.drawCircle(0,0,122,P('paper'));[c.drawLine(math.sin(R(i*30))*92,-math.cos(R(i*30))*92,math.sin(R(i*30))*110,-math.cos(R(i*30))*110,P('ink',1,7)) for i in range(12)];linea_(c,[(0,0),(math.sin(t*2.4)*92,-math.cos(t*2.4)*92)],'red',8);linea_(c,[(0,0),(math.sin(t*.35)*62,-math.cos(t*.35)*62)],'ink',11);c.restore()
    label(c,'DEMASIADO LENTO',120,200,110,u(10,'lento',.3,-.1)*(k<=0))
    if k>0: c.save();c.translate(0,-1080*(1-k));fondo(c,'red');[poly(c,[(-200+i*300+t*60,0),(-60+i*300+t*60,0),(-360+i*300+t*60,1080),(-500+i*300+t*60,1080)],P('#A8322A',.6)) for i in range(9)];tx(c,'NUEVAS',960,520,300,'paper',ANTON,align='c');tx(c,'REGLAS',960,860,300,'ink',ANTON,align='c');c.restore()
CO=['red','blue','amber','#8A5A8C','#46A5B8','#D98E6A','#7A6A4B','#F1E9D6']
def chapa(c,x,y,n,s=1): c.drawCircle(x,y,40*s,P('ink'));c.drawCircle(x,y,34*s,P(CO[n]));tx(c,str(n+1),x,y+19*s,52*s,'ink' if n in(2,4,5,7) else 'paper',ANTON,align='c')
def ocho(c,t):
    T=RELOJ.t;img(c,FRONTON);rect(c,0,850,1920,230,P('#10231B'));rect(c,0,850,1920,8,P('amber'));w=at(12,'Quien');g=at(12,'gana');l=at(12,'quien lo');b=at(12,'vuelve')-.2;k=seg(T,b,b+.9);e=seg(T,b+.45,b+1.3)
    slot=lambda i:(470+i*235,1050);X0,X1=480,1120;p=t/1.25+.5;P1=(X1,830)
    for n in range(8):
        a=seg(t,-.1+n*.09,.15+n*.09)
        if a<=0: continue
        if n==0: x,y,s=X0,830,1.35
        elif n==1: q=slot(5);x,y,s=lz(P1[0],q[0],k),lz(P1[1],q[1],k)-150*math.sin(k*3.14)*0,lz(1.35,.56,k)
        elif n==2: q=slot(0);x,y,s=lz(q[0],P1[0],e),lz(q[1],P1[1],e),lz(.56,1.35,e)
        else: q0,q1=slot(n-2),slot(n-3);x,y,s=lz(q0[0],q1[0],e),q0[1],.56
        s*=a;mv=(n==1 and 0<k<1) or (n>1 and 0<e<1);j=s>.9
        br=(bz(p) if n==0 else bz(p+.5)) if (j and T<l) else (165 if n==0 and T<b+1.3 else 20);pelotari(c,x,y,s,br,CO[n],-1 if n==1 and k>0 or (n>2 and mv) else 1,T*9 if mv else 0,conc=s>.9);chapa(c,x-(95 if j else 70),y-(300*s if j else 60),n,1.1 if j else .72)
    T<l and bola(c,p,640,520,1690,420,820,17);tx(c,'COLA',60,1000,84,'amber',ANTON,seg(t,.3,.6))
    label(c,'8 EQUIPOS, 2 EN LA CANCHA',120,170,84,u(11,'ocho')*(T<w-.1));label(c,'GANA: SE QUEDA',120,200,100,u(12,'gana'),'green');label(c,'PIERDE: A LA COLA',880,200,92,u(12,'pierde',.3),'red')
def quinielas(c,t):
    T=RELOJ.t;k=u(13,'locos',.3,-.2);c.save();c.translate(k*8*math.sin(T*47),k*6*math.sin(T*39));c.drawPaint(P('#1B1430'));glow(c,960,330,1100,.35,'#FF5A78');rrect(c,330,250,1260,430,30,P('#0B0914'));rrect(c,330,250,1260,430,30,P('#FFC24A',1,12))
    [c.drawCircle(330+i*63,250 if q==0 else 680,13,P('#FFF3C4' if (i+int(T*8))%2 else '#8E6330')) for i in range(21) for q in(0,1)];a=u(13,'quinielas',.25,-.1);neon(c,'QUINIELAS',960,560,270,'#FF5A78',a*(1 if math.sin(T*23)>-.85 else .4));r=random.Random(4)
    for i in range(30): x=r.uniform(0,1920);y=(r.uniform(0,1300)+T*r.uniform(150,320))%1300-100;z=.13+.12*r.random();k>0 and boleto(c,x,y,z,T*90+i*40,str(1+i%8),'#F1E6C6')
    cabezas(c,860,22,1.1,T*(1+k),'#0B0914',2);cabezas(c,960,18,1.45,T*(1+k)+1,'#050308',5);c.restore();label(c,'APOSTANTES, LOCOS',120,170,92,k,'red')
def planto(c,t):
    T=RELOJ.t;d=at(14,'plantaron')-.25;k=seg(T,d-.35,d+.05);c.save();cam(c,1.02+.015*t,960,700);img(c,FRONTON);vel(c,.38,'#0B1712');C=['red','blue','green','#8A5A8C','#7A6A4B']
    for i in range(5):
        x=260+i*330;f=min(1,max(0,(T-d-i*.05)/.3))
        if f<=0: pelotari(c,x,905,1.6,40-15*k,C[i],1,conc=False)
        else: pel(c,x,905,1.6,nada,lz(25,-8,f),C[i],1,0,0);y=lz(650,975,f*f);cesta(c,x-90,y,1.12,lz(120,88,f));f>=1 and T-d-i*.05<.8 and dust(c,x+40,980,(T-d-i*.05-.3)/.5)
    c.restore();label(c,'1988',120,290,220,u(14,'1988'),'red');label(c,'SE PLANTAN',680,290,150,u(14,'plantaron',.3,-.1))
def piden(c,t):
    T=RELOJ.t;fondo(c,'#7E241E');c.save();cam(c,1+.012*t,960,560);[c.drawLine(-100,i*150+t*12,2020,i*150-120+t*12,P('ink',.07,40)) for i in range(9)]
    for x,w,l1,l2,rt in((500,'mejores','MEJORES','CONDICIONES',-3),(1420,'residir','RESIDENCIA','LEGAL',3)):
        a=seg(T,at(15,w)-.25,at(15,w)+.15)
        if a<=0: continue
        carta(c,x,590+700*(1-a),720,780,rt)
        if x<900: moneda(c,250,240,86);moneda(c,370,240,86);c.drawLine(560,310,560,170,P('green',1,22));poly(c,[(505,190),(560,110),(615,190)],P('green'))
        else: rrect(c,210,110,300,240,18,P('green'));c.drawCircle(290,205,42,P('#E9DFC6'));rrect(c,235,255,110,70,28,P('#E9DFC6'));[rect(c,370,170+i*42,110,16,P('#E9DFC6')) for i in range(4)]
        tx(c,l1,360,500,112,'ink',ANTON,align='c');tx(c,l2,360,640,112,'red',ANTON,align='c');c.restore()
    c.restore();label(c,'PEDÍAN…',120,170,92,seg(t,.05,.35)) 
def sustitutos(c,t):
    T=RELOJ.t;k=seg(T,at(16,'sustituyeron')-.3,at(16,'sustituyeron')+.7);c.save();cam(c,1.02+.01*t,960,620);img(c,FRONTON);z=T-at(16,'sustituyeron')-.7
    if k<1: [pel(c,x-1500*k,950,1.6,nada,-8,cl,-1,T*9 if k>0 else 0,0) for x,cl in((520,'red'),(900,'blue'),(1280,'green'))]
    if k>0:
        for i,x in enumerate((520,900,1280)): b=(z*.75+i*.37)%1 if z>0 else 0;pelotari(c,x+1500*(1-k)+40*math.sin(T*2+i),950,1.6,lz(100,-60,abs(math.sin(z*3+i))) if z>0 else 20,'#8D8D86',1 if i%2==0 or k<1 else -1,T*9 if k<1 else T*5,None,0,True)
        if z>0:
            for i,x in enumerate((560,960)): f=(z*.8+i*.45)%1;xx=lz(1700,x-420,f);yy=430+520*min(1,(f/.6)**2) if f<.6 else 950-abs(math.sin((f-.6)*8))*170;pelota(c,xx,yy,20,T*400)
        z>.5 and tx(c,'¡UY!',1400,390,110,'amber',ANTON,seg(z,.5,.7),align='c')
    c.restore();label(c,'SUSTITUTOS',120,200,120,u(16,'sustituyeron'),'red');label(c,'CON MENOS EXPERIENCIA',120,345,80,u(16,'menos',.4,-.1))
def pancarta(c,t):
    T=RELOJ.t;p=u(17,'pancarta',.3,-.35);c.save();cam(c,1.02+.015*t,960,700);grad(c,'#8FB7C4','#F1E4C4',0,900);r=random.Random(5)
    for i in range(15): h=r.uniform(130,360);rect(c,i*135-20,900-h,122,h,P('#B9C4BE'))
    edificio(c,960,905,1.25,0);palmera(c,130,960,1.9,'#3B5A48',t);palmera(c,1790,960,1.9,'#3B5A48',t+1);rect(c,0,900,1920,180,P('#A9A89C'));C=['#8A5A8C','red','blue','green','#7A6A4B']
    for i in range(5):
        x=300+i*330;s=1.35;y=1055
        if p<=0: pelotari(c,x,y,s,150,C[i],1,T*5+i,conc=False);continue
        pel(c,x,y,s,nada,170,C[i],1,T*5+i,0);hx,hy=x+38,y-420;g=math.sin(T*3+i)*4;c.save();c.translate(hx,hy);c.rotate(g);rect(c,-9,-260*p,18,300*p,P('wood'));c.translate(0,-300);c.scale(p,p);rrect(c,-150,-100,300,200,8,P('ink',.3));rrect(c,-155,-108,300,200,8,P('paper' if i%2 else 'red'));tx(c,['HUELGA','CONTRATO','HUELGA','CONTRATO','HUELGA'][i],-5,24,[92,72,92,72,92][i],'red' if i%2 else 'paper',ANTON,align='c');c.restore()
    c.restore();label(c,'LOS MEJORES DEL MUNDO',120,170,88,u(17,'mejores'))
def duracion(c,t):
    T=RELOJ.t;fondo(c);k=seg(T,at(18,'duró')-.2,at(18,'años')+.4)*2.86;b=u(18,'más larga',.4)
    for i in range(3):
        x=180+i*540;q=max(0,min(1,k-i));y=250;rrect(c,x+12,y+16,480,470,20,P('ink',.25));rrect(c,x,y,480,470,20,P('paper'));rrect(c,x,y,480,120,20,P('red'));rect(c,x,y+60,480,60,P('red'));[rrect(c,x+e,y-30,24,70,10,P('ink')) for e in(110,346)];tx(c,f'AÑO {i+1}',x+240,y+98,88,'paper',ANTON,align='c')
        for n in range(12):
            X,Y=x+38+(n%4)*105,y+150+(n//4)*102;rrect(c,X,Y,90,84,8,P('#D9CDAF'));f=max(0,min(1,q*12-n));f>0 and cruz(c,X+45,Y+42,24,f)
    label(c,'CASI TRES AÑOS',180,160,100,u(18,'casi'),'red');label(c,'LA HUELGA MÁS LARGA',180,860,110,b);label(c,'DEL DEPORTE PROFESIONAL EN EE. UU.',180,1000,76,u(18,'deporte'))
def contrato(c,t):
    img(c,DESK);k=seg(t,.05,.75);c.save();cam(c,1.03+.03*t,960,560);carta(c,1210,570,900,960,2);tx(c,'CONTRATO',450,160,130,'ink',ANTON,align='c');escribe(c,100,250,700,7,1);q=skia.Path();q.moveTo(180,720)
    n=int(60*k);[q.lineTo(180+i*7.5,720+45*math.sin(i*.55)*(1-i/90)) for i in range(n)];c.drawPath(q,P('blue',1,9));rect(c,150,780,600,4,P('ink',.5));pluma(c,180+n*7.5,720+45*math.sin(n*.55)*(1-n/90));c.restore();c.restore();label(c,'LO LOGRARON',120,200,120,u(19,'Lograron',.25),'red')
def vuelta(c,t):
    T=RELOJ.t;c.drawPaint(P('#0E1A15'));c.save();cam(c,1.1-.02*t,960,700);k=seg(T,at(20,'público')-.2,at(20,'ido'));grada(c,-60,120,2040,10,lz(.35,.012,k),0,8,62,21);rect(c,0,760,1920,320,P('#C9A877'));rect(c,0,760,1920,14,P('red'));vel(c,.3,'#0E1A15')
    for x,cl,d in((760,'red',1),(1160,'blue',-1)): pelotari(c,x,1010,1.55,12,cl,d,conc=False)
    c.restore();label(c,'EL PÚBLICO SE HABÍA IDO',120,190,100,u(20,'público'),'red')
def loteria(c,t):
    T=RELOJ.t;c.drawPaint(P('#24406B'));k=seg(T,at(21,'casinos')-.35,at(21,'casinos'));c.save();c.translate(480*(1-k),0);glow(c,480,500,620,.4);r=random.Random(6);cx,cy=480,500;c.drawCircle(cx,cy,300,P('paper',.14));C=['red','amber','green','#46A5B8','#D98E6A']
    rrect(c,300,790,360,150,20,P('ink'))
    for i in range(17): a=r.uniform(0,6.28)+T*r.uniform(1.5,3.5)*(1 if i%2 else -1);d=r.uniform(40,175);x,y=cx+math.cos(a)*d,cy+math.sin(a*1.3)*d;c.drawCircle(x,y,46,P(C[i%5]));c.drawCircle(x,y,28,P('paper'));tx(c,str(1+i*3%49),x,y+15,38,'ink',ANTON,align='c')
    c.drawCircle(cx,cy,300,P('paper',1,16));label(c,'LOTERÍA',480-ancho('LOTERÍA',110)/2,1010,110,u(21,'lotería',.3,-.1),'red');c.restore()
    if k>0:
        c.save();c.translate(960+960*(1-k),0);c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,960,1080));c.drawPaint(P('#4A1530'));glow(c,480,500,700,.4,'#FF5A78');rrect(c,120,190,720,660,60,P('red'));rrect(c,160,230,640,130,24,P('ink'));neon(c,'CASINO',480,335,110,'#FFC24A')
        for i in range(3):
            c.save();c.clipRect(skia.Rect.MakeXYWH(170+i*215,410,190,260));c.drawPaint(P('paper'));v=(T*(3.1+i*.7))%1
            for j in(-1,0,1): y=540+(j+v)*220;(tx(c,'7',265+i*215,y+75,210,'red',ANTON,align='c') if (j+i)%2 else dolar(c,265+i*215,y,76))
            c.restore();rect(c,170+i*215,410,190,260,P('ink',1,10))
        rrect(c,250,740,460,60,20,P('ink'));c.drawLine(870,620,870,420,P('grey',1,18));c.drawCircle(870,400,38,P('amber'));c.restore();c.restore();a=u(21,'todas',.3);label(c,'A TODAS HORAS',1440-ancho('A TODAS HORAS',110)/2,1010,110,a)
def domino(c,t):
    T=RELOJ.t;c.save();cam(c,1.02+.01*t,960,700);img(c,MIAMIN);vel(c,.2);s0=at(22,'cayeron')-.45
    for i in reversed(range(6)):
        x=120+i*290;f=min(1,max(0,(T-s0-i*.24)/.5));f=f*f;a=f*(84 if i==5 else 62);c.save();c.translate(x+190,935);c.rotate(a);rect(c,-190,-470,190,470,P('#E7D9BE'));rect(c,-190,-470,50,470,P('ink',.12));rect(c,-206,-500,222,40,P('#B4503F'));rrect(c,-172,-430,154,250,12,P('#20182C'));neon(c,'JAI',-95,-325,86,'#FF5A78',1-f);neon(c,'ALAI',-95,-215,80,'#FF5A78',1-f);[rect(c,-170+j*54,-90,36,90,P('amber',.8*(1-f)+.1)) for j in range(3)];c.restore();0<T-s0-i*.24-.45<.8 and dust(c,x+420,935,(T-s0-i*.24-.45)/.8)
    c.restore();label(c,'UNO TRAS OTRO',120,200,120,u(22,'uno'),'red')
def galgo(c,x,y,s,ph,cl,n):
    c.save();c.translate(x,y-abs(math.sin(ph))*18*s);c.scale(s,s);d=mix(cl,'#000000',.2);w=math.sin(ph)
    for X,f,k in((95,1,d),(-95,-1,d),(115,.75,cl),(-115,-.75,cl)): a=f*w*70;linea_(c,[(X,-95),(X+a*.6,-50),(X+a*1.25,-2-abs(a)*.12)],k,15)
    q=skia.Path();q.moveTo(-150,-125);q.cubicTo(-90,-175,60,-160,130,-150);q.cubicTo(175,-130,150,-60,95,-62);q.cubicTo(20,-70,-40,-110,-100,-85);q.cubicTo(-150,-75,-165,-100,-150,-125);q.close();c.drawPath(q,P(cl));linea_(c,[(-145,-115),(-215,-95),(-265,-125)],cl,9);linea_(c,[(125,-125),(185,-180)],cl,42);poly(c,[(165,-205),(210,-212),(292,-176),(286,-162),(190,-152)],P(cl));poly(c,[(172,-200),(140,-222),(196,-206)],P(d));c.drawCircle(224,-188,5,P('ink'));c.drawCircle(289,-170,7,P('ink'));q=skia.Path();q.addRect(skia.Rect.MakeXYWH(-40,-170,120,110));rrect(c,-35,-162,115,84,14,P(CO[n]));tx(c,str(n+1),22,-94,72,'paper',ANTON,align='c');c.restore()
def canodromo(c,t):
    grad(c,'#8FB7C4','#F1E4C4',0,520);c.save();c.clipRect(skia.Rect.MakeXYWH(0,250,1920,250));grada(c,-60,300,2040,5,.6,t,3,50,17);c.restore();rect(c,0,500,1920,120,P('#5B8C6A'));rect(c,0,620,1920,460,P('#C9A877'));[rect(c,(i*260-t*1500)%2340-260,560,16,75,P('paper')) for i in range(9)];rect(c,0,560,1920,14,P('paper'));[rect(c,(i*300-t*1900)%2400-300,700+(i%4)*95,150,6,P('#A98654')) for i in range(8)]
    for y,s,o,cl,n in((760,1,330,'#8D8D86',1),(890,1.2,-60,'#B98A4B',0),(1030,1.4,160,'#4A4744',3)): x=760+o+90*math.sin(t*1.5+n)+120*t;galgo(c,x,y,s,t*15+n,cl,n);dust(c,x-250*s,y,(t*2+n*.3)%1)
    label(c,'DE FRONTÓN A CANÓDROMO',120,190,96,u(23,'canódromo',.35,-.45),'red')
def newport(c,t):
    T=RELOJ.t;k=seg(t,0,.7);m=Usa(-79+2*k,40.2+.5*k,95+45*k);m.draw(c);x,y=m.p(NEWPORT);g=at(24,'dejó');on=1 if T<g else (0 if T>g+.6 or int((T-g)*14)%2 else 1);glow(c,x,y,420,.6*on,'amber');c.drawCircle(x,y,56,P('red' if on else 'grey'));pelota(c,x,y,42);on or c.drawCircle(x,y,56,P('ink',.5));tag(c,'NEWPORT',x,y+10,x-90,y+220,u(24,'Newport',.3))
    vel(c,.35*(1-on));label(c,'EL DEL RÉCORD: 302 KM/H',120,170,84,u(24,'récord'));cruz(c,x,y,80,u(24,'jugar',.3));label(c,'2003',120,470,260,u(24,'2003',.3),'red')
def sueno(c,t):
    T=RELOJ.t;d=at(25,'apagaba')-.7;c.drawPaint(P('#0E0E1F'));r=random.Random(5);[c.drawCircle(r.uniform(0,1920),r.uniform(0,1080),r.uniform(1,3),P('paper',.4)) for _ in range(70)];c.save();cam(c,1+.03*t,960,540);[rect(c,x,760,26,400,P('#2B2B3F')) for x in(480,1414)];rrect(c,220,300,1480,470,40,P('#1B1430'));rrect(c,220,300,1480,470,40,P('#4A3A5A',1,14));f=skia.Font(ANTON,380);S='JAI ALAI';W0=f.measureText(S);xx=960-W0/2;o=[3,1,6,4,0,7,2,5]
    for i,h in enumerate(S):
        w=f.measureText(h);k=o[i];z=T-(d+k*.16);on=1 if z<0 else (.0 if z>.18 or int(z*30)%2 else 1);h!=' ' and (neon(c,h,xx+w/2,690,380,'#FF5A78',on),glow(c,xx+w/2,550,300,.14*on,'#FF5A78'));xx+=w
    c.restore()
def golpe(c,t):
    T=RELOJ.t;c.drawPaint(P('sea'));[c.drawLine(0,60+i*95,1920,60+i*95,P('paper',.05,3)) for i in range(12)];S=15.5;p=lambda q:(1010+(q[0]+38)*S,470-(q[1]-34)*S);c.save();cam(c,1.01+.02*t,960,560)
    for g in(SAM,AFR,EUR,USA): v=[p(q) for q in g];c.save();c.translate(7,12);poly(c,v,P('ink',.25));c.restore();poly(c,v,P('#D9CDAF'));poly(c,v,P('#8E7F5C',1,5))
    A,B=p(MIAMI),p(GK);D=math.dist(A,B);h=at(26,'casa');k=max(0,(T-at(26)+.1)/(h-at(26)+.1))
    for i in range(4): rr=D*k-i*70;rr>0 and c.drawCircle(*A,rr,P('red',max(0,.85-i*.2)*(1 if k<1 else max(0,1.6-k)),12))
    c.drawCircle(*A,20,P('red'));tag(c,'MIAMI',*A,A[0]-70,A[1]+110,1);k>=1 and flash(c,*B,min(1,(T-h)/.4),110);c.drawCircle(*B,16+14*(k>=1),P('red'));c.restore();label(c,'Y TAMBIÉN EN CASA',120,1000,120,u(26,'casa',.3,-.1),'red')
def excavadora(c,x,y,s,a):                                # brazo a la izquierda; a sube el cazo
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-190,-90,400,90,44,P('ink'));[c.drawCircle(-145+i*78,-45,28,P('grey')) for i in range(5)];rect(c,-130,-130,290,44,P('#8E6330'));rrect(c,-120,-290,300,170,18,P('amber'));rrect(c,60,-290,120,170,18,P('#C98A2E'));rrect(c,-110,-420,170,190,14,P('amber'));rrect(c,-94,-402,136,120,10,P('#4D6A73'));linea_(c,[(-90,-200),(-330,-480-a*40),(-560,-350-a*80)],'amber',50);linea_(c,[(-90,-200),(-330,-480-a*40),(-560,-350-a*80)],'#C98A2E',14);c.translate(-560,-350-a*80);c.rotate(-20+a*25);poly(c,[(-70,-20),(60,-30),(70,60),(-10,110),(-80,70)],P('#4A4744'));[poly(c,[(-80+i*24,72+i*9),(-62+i*24,78+i*9),(-84+i*24,112+i*9)],P('paper')) for i in range(3)];c.restore()
def derribo(c,t):
    T=RELOJ.t;w=seg(T,at(27,'amenazada')-.6,at(27,'amenazada')+.3);c.save();cam(c,1.02+.012*t,900,700);grad(c,mix('#8FB7C4','#4B4F55',w),mix('#F1E4C4','#A79A80',w),0,860);poly(c,[(0,860),(0,560),(420,470),(960,600),(1500,470),(1920,580),(1920,860)],P(mix('hill2','#4E5A50',w)));rect(c,0,880,1920,200,P('#B9B2A0'));rect(c,140,330,1240,560,P('#EDE3CC'));rect(c,140,330,260,560,P('ink',.07));rect(c,110,300,1300,44,P('#A8322A'));[rect(c,180+i*110,380,60,130,P('#4D6A73')) for i in range(11)]
    rrect(c,440,360,640,170,12,P('green'));tx(c,'JAI ALAI',760,498,146,'paper',ANTON,align='c');rect(c,520,600,480,290,P('#6B3B24'));c.drawLine(760,600,760,890,P('ink',.5,6));vel(c,.18*w)
    if w>0: excavadora(c,1650+700*(1-w),1010,1.12,.5+.5*math.sin(T*2.2));b=u(27,'derribo',.5,-.3);b>0 and (c.save(),c.clipRect(skia.Rect.MakeXYWH(0,0,1920*b,1080)),[(rect(c,i*120-60,905,60,46,P('amber')),rect(c,i*120,905,60,46,P('ink'))) for i in range(12)],c.restore())
    c.restore();label(c,'LA CATEDRAL DE GERNIKA',120,190,92,u(27,'Catedral'));label(c,'AMENAZA DE DERRIBO',120,1030,110,u(27,'derribo',.35,-.25),'red')
def final(c,t):
    T=RELOJ.t;c.save();cam(c,1.02+.025*t,960,760);img(c,NEGRO);vel(c,.62);k=seg(t,0,.6);poly(c,[(880,-20),(1040,-20),(1400,960),(520,960)],P('#FFF3C4',.15*k));oval(c,520,860,880,170,P('#FFF3C4',.22*k));oval(c,700,945,520,44,P('ink',.4));cesta(c,730,935,1.75,82);h=abs(math.cos(t*3.1))*260*max(0,1-t/2.6)**1.6;oval(c,1235,948,70,18,P('ink',.4));pelota(c,1270,928-h,30,t*60*max(0,1-t/2.6));c.restore()
    label(c,'¿SE ACABABA',120,240,150,u(28,'acababa',.35,-.15));label(c,'TAMBIÉN AQUÍ?',120,440,150,u(28,'también',.35),'red')
SC=[(cartel,1),(miamif,2),(faltan,3),(escuelas,4),(espilla,5),(dioses,6),(neones,7),(famosos,8),(negocio,9),(lento,10),(ocho,11),(quinielas,13),(planto,14),(piden,15),(sustitutos,16),(pancarta,17),(duracion,18),(contrato,19),(vuelta,20),(loteria,21),(domino,22),(canodromo,23),(newport,24),(sueno,25),(golpe,26),(derribo,27),(final,28)]
MUS=[(1,'curioso'),(4,'alegre'),(14,'serio'),(19,'sereno'),(20,'misterio'),(21,'curioso'),(22,'serio'),(28,'misterio')]
SON=[('wood',(1,'jugadores')),('ding',(2,'gran')),('wood',(2,'legales')),('ding',(4,'pagaron')),('pasos',(5,'maleta')),('bell',(6,'dioses')),('pop',(6,'rico')),('swish',(7,'neones'),-.3),('pop',(8,'actores')),('ding',(9,'mayor')),('swish',(10,'así')),('pop',(11,'ocho')),('swish',(12,'vuelve')),('bell',(13,'quinielas')),('wood',(14,'plantaron')),('pop',(15,'mejores')),('pop',(15,'residir')),('swish',(16,'sustituyeron')),('pop',(17,'pancarta')),('boom',(18,'más larga'),0,.2),('ding',19,.6),('pop',(21,'lotería')),('ding',(21,'casinos')),('boom',(22,'cayeron'),0,.2),('swish',23),('wood',(24,'jugar')),('swish',(26,'casa')),('boom',(27,'derribo'),0,.2),('wood',28,.5)]

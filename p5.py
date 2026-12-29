from peces import *
# ---------- dibujos propios de esta parte
def T(c,s,x,y,z,cl='ink',a=1,al='c'): RELOJ.texto and a>0 and text(c,s,x,y,z,cl,a=a,align=al)
def alga(c,x,y,s,t,i=0):
    c.save();c.translate(x,y+math.sin(t*1.3+i)*6);c.scale(s,s);r=random.Random(i)
    for j in range(9): a=r.uniform(-1.2,1.2)+(3.14 if j%2 else 0);l=r.uniform(60,130);X=l*math.cos(a);Y=l*math.sin(a)*.5+10;c.drawLine(0,0,X,Y,P('#8A7A2E',1,9));[oval(c,X*f-15,Y*f-7+(-1)**n*13,34,14,P('#B08E36' if n%2 else '#9A7F30')) for n,f in enumerate((.35,.55,.75,.95))];c.drawCircle(X,Y,9,P('#D8B557'))
    c.restore()
def sabio(c,x,y,s,sil):                                     # Aristóteles en silueta
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-34,-214),(26,-214),(48,-6),(-52,-6)],P(sil));oval(c,-20,-266,42,48,P(sil));poly(c,[(-6,-234),(26,-238),(20,-186),(-2,-190)],P(sil));q=skia.Path();q.moveTo(-22,-226);q.cubicTo(-34,-284,26,-286,22,-258);q.lineTo(-4,-250);q.close();c.drawPath(q,P(sil));c.drawLine(0,-190,46,-168,P(sil,1,20));c.drawLine(46,-168,82,-186,P(sil,1,13));c.restore()
def orilla(c,x0=980): q=skia.Path();q.moveTo(x0,1100);q.cubicTo(x0+80,950,x0+140,850,x0+280,840);q.lineTo(2100,830);q.lineTo(2100,1100);q.close();c.drawPath(q,P('#1A231C'))
def satelite(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);[(rect(c,q,-40,150,80,P('blue')),[c.drawLine(q+30*i,-40,q+30*i,40,P('paper',.45,3)) for i in range(1,5)],c.drawLine(q,0,q+150,0,P('paper',.45,3))) for q in(-230,80)];rect(c,-80,-6,160,12,P('grey'));rrect(c,-52,-62,104,124,12,P('#D9D3C0'));rect(c,14,-62,38,124,P('stone2'));c.drawArc(skia.Rect.MakeXYWH(-46,40,92,70),180,180,True,P('paper'));c.drawLine(0,74,0,104,P('ink',1,6));c.drawCircle(0,106,8,P('red'));c.restore()
def emisor(c,x,y,s,t,hilo=1):                               # emisor atado al lomo, con antena y luz
    c.save();c.translate(x,y);c.scale(s,s);hilo and c.drawLine(0,44,0,10,P('ink',1,6));rrect(c,-52,-22,104,38,18,P('red'));rrect(c,-52,-22,40,38,18,P('paper'));c.drawLine(-40,-16,-84,-76,P('ink',1,5));b=(t*1.4)%1;c.drawCircle(-84,-78,9,P('amber'));c.drawCircle(-84,-78,14+60*b,P('amber',1-b,5));c.restore()
def persona(c,x,y,s,t,d=-1,k=3,pelo='#2b221e',luz=1):        # angulero de hoy, con farol en alto
    conta(c,x,y,s,d,.45,0,k,pelo);farol(c,x+d*46*s,y-240*s,.62*s/2,luz)
def algas_mar(c,t,n=14):
    grad(c,'#B7CBD0','#F1E7CD',0,300);rect(c,-60,300,2040,860,P('#24606A'));[poly(c,[(x,300),(x+110,300),(x-90,1100),(x-310,1100)],P('paper',.05)) for x in(300,760,1240,1700)];[alga(c,(60+i*150+10*t),304+(i%3)*30,1.0+.2*(i%2),t,i) for i in range(n)]
# ---------- escenas
def menos(c,t):
    k=seg(RELOJ.t,at(1,'angulas')-.3,at(1,'ellas')+.2);c.save();cam(c,1.03+.012*t,960,650);img(c,PRADO);caserio(c,300,790,.6);caserio(c,690,770,.4);arbol(c,1860,790,1);c.restore();rio(c,t,800,'#2F5F6A')
    [angula(c,130+(i%7)*285+30*t,870+(i//7)*85,240,t*1.5+i,-3,1,1-seg(k,.05+.055*((i*5)%14),.18+.055*((i*5)%14)) if i!=4 else 1) for i in range(14)]
    n=int(30*k+1);[moneda(c,1180+(i%5)*108,770-(i//5)*92,50) for i in range(n)]
    label(c,'RÍO ORIA, GIPUZKOA',110,170,84,seg(t,.05,.4));label(c,'MENOS ANGULAS',110,1010,100,u(1,'angulas'));label(c,'MÁS EUROS',1290,1010,100,u(1,'pagaba',.5,-.1),'red')
def lote(c,t):
    if RELOJ.t<at(2,'primer')-.15:
        m=Map(-3.7,43.3,560+25*t);m.draw(c);m.pin(c,(-5.06,43.46),'RIBADESELLA',u(2,'ribadesella',.4,-.2),sz=80);m.pin(c,'DONOSTIA','DONOSTIA',seg(t,.1,.5),'green',-1,56,64);label(c,'2015',130,960,200,u(2,'2015'),'red');return
    z=RELOJ.t-at(2,'primer')+.15;c.save();cam(c,1.03+.015*z);img(c,DESK);vel(c,.15);c.drawCircle(972,632,300,P('ink',.35));rrect(c,560,430,800,460,24,P('#8a6240'));rrect(c,590,460,740,400,14,P('#5a4030'));c.save();c.clipRect(skia.Rect.MakeXYWH(590,460,740,400));r=random.Random(2);[angula(c,960+r.uniform(-300,300),660+r.uniform(-170,170),300,t*.8+i,r.uniform(-60,60),(-1)**i,1) for i in range(46)];c.restore()
    c.restore();k=seg(RELOJ.t,at(2,'pasó')-.3,at(2,'euros'));label(c,'EL PRIMER LOTE',130,190,110,seg(z,.05,.4)*(k<=0));vel(c,.66*seg(k,0,.25));k>0 and cuenta(c,6000,k,'EL KILO DE ANGULAS, EN RIBADESELLA',560,320,'MÁS DE ',' €')
def _pto(r,a): return 960+r*math.cos(a),560+r*.56*math.sin(a)
def remolino(c,t,g=1):
    grad(c,'#1C4E5A','#0C2229')
    for j in range(7):
        q=skia.Path()
        for i in range(60): R=1300*(1-i/60)**1.5+40;p=_pto(R,j*.8976+2.4*math.log(1300/R)+t*.9);(q.moveTo if i==0 else q.lineTo)(*p)
        c.drawPath(q,P('paper',.10,46));c.drawPath(q,P('#7FB4BD',.45,8))
    for z,cl in((150,'#0A1B21'),(100,'#060F13'),(56,'#020506')): oval(c,960-z*1.15,560-z*.62,z*2.3,z*1.24,P(cl))
    for i in range(26):
        f=(i/26+t*.085*g)%1;R=1150*(1-f)**1.25+60;a=i*2.4+2.4*math.log(1300/R)+t*.9;x,y=_pto(R,a);x2,y2=_pto(R*.97,a+.06);angula(c,x,y,90+210*(R/1150),t*2+i,math.degrees(math.atan2(y2-y,x2-x)),1,min(1,f*8,(1-f)*7),'paper',1,None,5)
def vortice(c,t):
    z=RELOJ.t-at(4);k=ease(seg(z,-.2,1.2));c.save();cam(c,1.02+.015*t+.45*k,960,560);remolino(c,t,1+.4*k);c.restore();b=u(4,None,.25,-.2)
    label(c,'VÓRTICE DE EXTINCIÓN',430,200,140,u(3,'vórtice',.5,-.1)*(1-b),'red');label(c,'DESAGERTZE-ZURRUNBILOA',560,1000,80,u(3,'extinción',.4,-.4)*(1-b),'green');label(c,'UN REMOLINO',620,990,140,u(4,'remolino',.4,-.35))
def ciclo(c,t):
    fondo(c);N=((960,300),(1500,790),(420,790));A=(u(5,'raro',.4,-.1),u(5,'caro',.4,-.35),u(6,'compensando',.4,-.1));F=(([(1190,330),(1480,390),(1510,570)],A[1]),([(1270,880),(960,980),(660,880)],A[2]),([(410,570),(440,390),(730,330)],u(6,'buscar',.6)))
    [flecha(c,p,k,'ink',30) for p,k in F]
    for i,((x,y),a) in enumerate(zip(N,A)):
        if a<=0: continue
        c.save();c.translate(x,y);b=ease(a)*(1+.02*math.sin(t*4+i));c.scale(b,b);c.drawCircle(8,12,205,P('ink',.25));c.drawCircle(0,0,205,P(('#2F5560','red','green')[i]))
        if i==0: angula(c,0,-20,310,t*2,-6)
        if i==1: [moneda(c,(j-1)*96,-20-(j%2)*56,56) for j in range(3)]
        if i==2: cedazo(c,-10,0,.95,.3,t);c.drawLine(116,-20,170,-130,P('wood',1,16))
        c.restore()
    label(c,'RARO',855,470,96,A[0]);label(c,'CARO',1400,965,96,A[1],'red');label(c,'SE BUSCA',300,965,96,A[2],'green');e=u(6,'último',.4,-.4);label(c,'HASTA LO ÚLTIMO',705,680,80,e)
def quedan5(c,t):
    fondo(c,'#14272D');k=seg(RELOJ.t,at(7,'caído')-.2,at(7,'ciento')-.1);r=random.Random(5);o=list(range(100));r.shuffle(o)
    for i in range(100):
        x=135+(i%20)*87;y=300+(i//20)*120;j=o[i];a=1 if j>=95 else 1-seg(k*95,j,j+4);angula(c,x,y,84,t*2+i,-24,1,1,'paper',1) if a>=1 else None
        if a<1: angula(c,x,y+60*(1-a),84,0,-24,1,.22+.78*a,'paper',1) if a>0 else angula(c,x,y,84,0,-24,1,.22,'paper',0)
        j>=95 and k>=1 and c.drawCircle(x,y,50,P('amber',1,7))
    label(c,'DESDE 1980',110,180,110,u(7,'1980',.4,-.2));label(c,'ANGULAS QUE LLEGAN A EUROPA',800,170,72,u(7,'llegada'));label(c,'UNAS 95 DE CADA 100, PERDIDAS',330,990,120,u(7,'noventa',.5,-.1),'red')
def sinfaroles(c,t):
    c.save();cam(c,1.03+.012*t,960,700);cielo(c,120);lomas(c);caserio(c,1276,770,.38,1);rect(c,-60,760,2060,90,P('#1A231C'));D=at(8,'faroles')
    for i in range(6):
        x=170+i*316;k=1-seg(RELOJ.t,at(8,'hay')-.5+i*.2,at(8,'hay')-.3+i*.2);c.drawLine(x-40,850,x-40,560,P('wood',1,14));c.drawLine(x-44,566,x+34,566,P('wood',1,12));farol(c,x+30,566,1.05,k)
        k>0 and [rect(c,x+30-w/2,y,w,7,P('amber',.35*k)) for w,y in((120,900),(80,940),(50,980))]
    rio(c,t,850,'#14303A');[rect(c,170+i*316-20,890+j*36+4*math.sin(t*3+j),100-24*j,6,P('amber',.4*(1-seg(RELOJ.t,at(8,'hay')-.5+i*.2,at(8,'hay')-.3+i*.2)))) for i in range(6) for j in range(3)];c.restore()
    label(c,'RÍOS DE EUSKADI',110,210,120,u(8,'invierno',.5,-.3));label(c,'ESTE INVIERNO',110,370,84,u(8,'invierno',.5,.1));label(c,'SIN ANGULEROS PROFESIONALES',440,1010,110,u(8,'anguleros',.4,-.1),'red')
def suspende(c,t):
    c.save();cam(c,1.02+.012*t);fondo(c,'green');[c.drawLine(i*240-200,0,i*240-500,H,P('paper',.05,60)) for i in range(11)];c.restore()
    for i,(s,x,a,b) in enumerate((('2025-2026',560,seg(t,.15,.5),u(9,'suspendido',.4)),('2026-2027',1360,seg(t,.35,.7),u(9,'segundo',.4)))):
        e=ease(a);c.save();c.translate(x,560+700*(1-e));c.rotate((-1)**(i+1)*2);rect(c,-318,-268,660,560,P('ink',.35));rect(c,-330,-280,660,560,P('#F6F1E2'));rect(c,-330,-280,660,130,P('ink'));[c.drawCircle(q,-280,18,P('stone2')) for q in(-200,200)];T(c,s,0,-180,100,'paper');T(c,'CAMPAÑA DE LA ANGULA',0,-80,54);angula(c,0,60,460,t,-3,1,1,'sea');T(c,'ANGULA-KANPAINA',0,248,50,'green');c.restore();sello(c,'SUSPENDIDA',x,612,112,b)
    label(c,'GOBIERNO VASCO',110,170,100,u(9,'gobierno'));label(c,'SEGUNDO AÑO SEGUIDO',560,1010,100,u(9,'segundo',.4,.1),'red')
def protesta(c,t):
    if RELOJ.t<at(10,'dicen')+.35:
        c.save();cam(c,1.04+.02*t,960,760);img(c,HOY,0);[conta(c,x,1020,2.1,1 if x<960 else -1,.7+.25*math.sin(t*5+i),0,k,p) for i,(x,k,p) in enumerate(((330,2,'#8f897c'),(690,0,'#2b221e'),(1230,4,'#6B3B32'),(1590,2,'#2b221e')))]
        c.save();c.translate(960,610+6*math.sin(t*3));rrect(c,-560,-110,1120,220,8,P('ink',.35));rrect(c,-570,-122,1140,220,8,P('paper'));rect(c,-570,-122,1140,18,P('red'));rect(c,-570,80,1140,18,P('green'));T(c,'ANGULEROS',0,48,170);c.restore();c.restore();label(c,'PROTESTAN',650,230,140,u(10,'protestan',.4),'red');return
    z=RELOJ.t-at(10,'dicen')-.35;c.save();cam(c,1.03+.012*z,960,700);cielo(c);lomas(c);rio(c,t,800,'#14303A');orilla(c,1080);poly(c,[(-60,1100),(-60,810),(420,830),(560,900),(640,1100)],P('#141c17'))
    k=ease(u(10,'furtivos',.5,-.6));x=390-130*k;gente(c,x,850,1.75,0,t*5*(0<k<1),-1,mix('#1d2a2f','#41525a',k),0);c.save();c.translate(x+110,790);cedazo(c,0,0,.5);c.restore();k>0 and poly(c,[(1400,560),(60,430),(60,900)],P('amber',.13*k));persona(c,1500,856,2.1,t);c.restore()
    label(c,'VIGILABAN EL RÍO',1080,220,100,u(10,'también',.4));label(c,'FURTIVOS',130,220,100,u(10,'furtivos',.35,-.5),'red')
def misterio(c,t):
    c.save();cam(c,1.02+.04*t);hondo(c,t,1,'#1E3A44','#070E13');glow(c,960,520,700,.25,'amber');anguila(c,960,790,1250,t);c.restore();T(c,'¿?',960,600,430*(.8+.2*ease(seg(t,0,.3))),'amber',seg(t,0,.25));label(c,'¿Y EL MISTERIO?',640,1030,110,u(11,'misterio',.35,-.2),'red')
def estudio(c,t):
    c.save();cam(c,1.03+.015*t);img(c,DESK);c.save();carta(c,1290,560,860,980,3,'#F6F1E2');T(c,'ESTUDIO CIENTÍFICO',60,110,72,'red',1,'l');rect(c,60,140,740,6,P('ink'));escribe(c,60,200,740,3,seg(t,.1,1),2,50);rect(c,60,370,740,330,P('#3B585C'));q=skia.Path();q.moveTo(720,430);q.quadTo(420,440,180,600);c.drawPath(q,P('amber',1,7));c.drawCircle(720,430,15,P('red'));c.drawCircle(180,600,60,P('red',1,7));poly(c,[(760,370),(800,370),(800,700),(740,700),(770,520)],P('sand'));escribe(c,60,750,740,4,seg(t,.6,2),5,50);c.restore();c.restore();lupa(c,1180+110*math.sin(t*.9),800,1.4);c.restore()
    label(c,'2022',110,420,260,u(12,'2022',.4,-.2),'red');label(c,'LO MÁS CERCA',110,620,120,u(12,'cerca',.4,-.3));label(c,'QUE HEMOS ESTADO',110,770,90,u(12,'estado',.4,-.4))
AZ=(-28,38.4)
def islas(c,m): [c.drawCircle(*m((-28+a,38.4+b)),r,P('sand')) for a,b,r in((-3.1,1,8),(-.8,.2,11),(-.2,.5,8),(.8,.3,10),(2.5,-.6,14),(2.9,-1.4,8))]
def marcar(c,t):
    if RELOJ.t<at(13,'islas')-.35:
        n=u(13,'veintiséis',.5,-.1);c.save();cam(c,1.05+.02*t);hondo(c,t,1.1,'#2B6A7A','#0B1B22');n>0 and [anguila(c,220+(i%5)*390,300+(i//5)*150+20*(i%2),250,t+i,0,1,.4*n,'#59626B','#C9CDC6') for i in range(25) if i//5 not in(1,2)];anguila(c,960,600,1300,t*.7,0,1,1,'#59626B','#C9CDC6',34);e=ease(u(13,'emisores',.4,-.3));e>0 and emisor(c,1130,520-260*(1-e)+4*math.sin(t*2),1.25,t);c.restore()
        label(c,'EMISOR',1330,420,100,u(13,'emisores',.4,-.1),'red');label(c,'26 ANGUILAS',620,990,150,n);return
    z=RELOJ.t-at(13,'islas')+.35;m=Atl(38+3*z,-24,40);m.draw(c);islas(c,m);x,y=m(AZ);b=(t*1.2)%1;c.drawCircle(x,y,60+90*b,P('red',1-b,7));m.punto(c,(-2.4,43.3),'EUSKADI',seg(z,.1,.4),54,-1,0,'green');label(c,'ISLAS AZORES',x-300,y+190,130,u(13,'azores',.35,-.5),'red')
def sat(c,t):
    c.save();cam(c,1.02+.01*t);grad(c,'#07090C','#24505C',0,640);r=random.Random(8);[c.drawCircle(r.uniform(0,W),r.uniform(0,420),r.uniform(1,3),P('paper',.6)) for _ in range(90)];rect(c,-60,640,2040,480,P('#1F5560'));X=440+80*t;poly(c,[(X-10,330),(X+10,330),(X+260,1000),(X-260,1000)],P('amber',.13));[c.drawCircle(X,330+((t*.8+i/3)%1)*420,20+((t*.8+i/3)%1)*90,P('amber',.7*(1-(t*.8+i/3)%1),5)) for i in range(3)];satelite(c,X,230,1.25,6*math.sin(t));anguila(c,X-20,850,560,t,0,1,1,'#59626B','#C9CDC6');emisor(c,X+50,806,.6,t);c.restore()
    label(c,'POR SATÉLITE',1130,250,120,u(14,'satélite'));k=u(14,'año',1,-.6)
    if k>0: [rrect(c,1140+(i%6)*112,390+(i//6)*112,96,96,12,P('red' if k*12>i else 'paper',1 if k*12>i else .25)) for i in range(12)];label(c,'ALGUNAS, UN AÑO ENTERO',950,990,90,u(14,'año',.4,-.4),'red')
def ritmo(c,t):
    hondo(c,t,1,'#2B6A7A','#0B1B22');f=lambda km:160+km*132;rect(c,f(0),620,f(12)-f(0),14,P('paper'));[(rect(c,f(i)-4,590 if i%3==0 else 606,8,74 if i%3==0 else 42,P('paper')),i%3==0 and T(c,str(i),f(i),760,80,'paper')) for i in range(13)];k=seg(RELOJ.t,at(15,'tres')-.5,at(15,'doce')+.2);x=f(0)+(f(12)-f(0))*k;rect(c,f(0),612,x-f(0),30,P('red'));k>=.2 and rect(c,f(3),612,max(0,x-f(3)),30,P('amber'));anguila(c,max(x-180,200),490,430,t*2,0,1,1,'#59626B','#C9CDC6');label(c,'DE 3 A 12 KM AL DÍA',500,960,150,u(15,'doce',.4,-.3),'red');tit(c,'LA VELOCIDAD DE UNA ANGUILA',seg(t,.05,.4))
def paseo(c,t):
    k=ease(seg(RELOJ.t,at(16,'pero')-.25,at(16,'pero')+.25));h=1080-540*k;c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,W,h));c.save();cam(c,1.06,960,700,dx=-12*t+30,dy=-330*k);img(c,PRADO);caserio(c,1660,800,.6);arbol(c,300,800,1.1);gente(c,1040+90*t,960,1.7,0,t*4.5,1);gente(c,890+90*t,970,1.7,3,t*4.5+1,1);c.restore();c.restore()
    if k>0: c.save();c.clipRect(skia.Rect.MakeXYWH(0,h,W,H-h));c.save();c.translate(0,540);hondo(c,t,1,'#1E4A58','#0A171D');anguila(c,1000+60*(t-2),240,900,t*1.4,0,1,1,'#59626B','#C9CDC6');c.restore();c.restore();rect(c,0,h-7,W,14,P('ink'))
    label(c,'TÚ: UN BUEN PASEO',110,170,100,u(16,'paseo',.4,-.4));label(c,'ELLA: UN OCÉANO',110,690,100,u(16,'océano',.4,-.4),'red');label(c,'Y SIN COMER',1240,1000,110,u(16,'comer',.4,-.45))
def tragada(c,t):
    k=ease(seg(t,.35,1.05));hondo(c,t,.6,'#1E3A44','#05090C');x=-500+1150*k+50*t;c.save();c.translate(x,540);q=skia.Path();q.moveTo(-1250,0);q.cubicTo(-700,-330,200,-420,640,-90);o=170*(1-seg(t,.8,1.1));q.lineTo(560,-20);q.lineTo(300,10);q.lineTo(590,40+o);q.cubicTo(200,360,-700,300,-1250,0);q.close();c.drawPath(q,P('#0B1418'));c.drawPath(q,P('#3B5a64',1,5));poly(c,[(-150,230),(-330,470),(40,250)],P('#0B1418'));c.drawCircle(400,-120,16,P('paper',.85));s=seg(t,.95,1.2);s>0 and emisor(c,-60,20,1.5*s,t,0);c.restore()
    s<1 and anguila(c,1180-430*seg(t,.8,1.1),550,520*(1-.7*s),t*2,0,1,1-s,'#59626B','#C9CDC6');label(c,'DENTRO DE OTRO ANIMAL',520,1000,130,u(17,'dentro',.4,-.1),'red')
def cinco(c,t):
    c.save();cam(c,1.02+.015*t);algas_mar(c,t);[(anguila(c,(-160+i*315+470*ease(seg(t,0,1.4))),500+(i%3)*150,430,t+i,-3,1,1,'#59626B','#C9CDC6'),emisor(c,(-160+i*315+470*ease(seg(t,0,1.4)))+40,500+(i%3)*150-34,.45,t+i*.3)) for i in range(5)];c.restore();T(c,'5',250,420,430,'ink',0);label(c,'5 DE 26',130,220,170,u(18,'cinco',.35,-.1),'red');label(c,'MAR DE LOS SARGAZOS',620,1000,120,u(18,'sargazos',.4,-.6))
def solouna(c,t):
    z=1+.05*t;m=Atl(33*z,-46-1.2*t,33-.7*t);m.draw(c,1);islas(c,m);S=(-65,26.6);k=seg(t,0,1.1);[(lambda p:(c.drawCircle(p[0],p[1],11,P('paper',.8)),))(m.ruta(AZ,e,(-42,36+j),k)) for j,e in enumerate(((-54,29),(-52.5,27.2),(-53,25.4),(-55,24.2)))]
    K=.62*k+.38*seg(RELOJ.t,at(19,'llegó')-.3,at(19,'zona')+.3);q=skia.Path();[(q.moveTo if j==0 else q.lineTo)(*m.ruta(AZ,S,(-46,37),K*j/40)[:2]) for j in range(41)];c.drawPath(q,P('red',1,9));a=u(19,'zona',.5,-.2);x,y=m(S)
    if a>0: [c.drawArc(skia.Rect.MakeXYWH(x-130,y-90,260,180),i*30+t*12,18,False,P('amber',a,10)) for i in range(12)]
    x1,y1,r=m.ruta(AZ,S,(-46,37),max(.03,K));anguila(c,x1,y1,190,t*2,r,1,1,'#59626B','#C9CDC6');label(c,'SOLO UNA',900,960,170,u(19,'solo',.4,-.1),'red');label(c,'LA ZONA DE SCHMIDT',130,1000 if 0 else 200,96,u(19,'schmidt',.4,-.2));x,y=m(AZ);label(c,'AZORES',x-60,y+120,56,seg(t,.1,.4))
def razon(c,t):
    b=math.sin(t*.9)*10;c.save();cam(c,1.06,960,640,dy=b);mar(c,t);ship(c,1560,700,.3,t) if 0 else vapor(c,1500,690,.5,t);c.restore();c.save();cam(c,1.03+.02*t,760,760);[rect(c,q,690,14,220,P('paper')) for q in range(20,1960,190)];rect(c,-60,680,2100,20,P('red'));rect(c,-60,780,2100,10,P('paper'));rect(c,-60,890,2100,260,P('#7A5A40'));[rect(c,-60,q,2100,5,P('wood',.7)) for q in(930,985,1050)];vecino(c,640,1010,2.7,2,0,1);c.restore();label(c,'SCHMIDT',930,250,120,seg(t,.05,.35));label(c,'TENÍA RAZÓN',930,490,170,u(20,'tenía',.4,-.1),'red')
def ninada(c,t):
    hondo(c,t,.6,'#1E3A44','#05090C');[alga(c,(60+i*170+10*t),30+(i%3)*24,1.1,t,i) for i in range(12)];x=520+880*seg(t,.1,2.6);y=520+60*math.sin(t*2.2);glow(c,x,y,330,.35,'amber');lupa(c,x,y,1.8);label(c,'NI UN HUEVO',150,330,150,u(21,'huevo',.4,-.3));label(c,'NI UN NACIMIENTO',760,980,150,u(21,'nacimiento',.4,-.5),'red')
def responde(c,t):
    txoko(c,t,1.05+.02*t,4,0);[lado(c,x,770,.95,t+i) for i,x in enumerate((640,960,1280))];vel(c,.18);label(c,'¿POR QUÉ PAGAMOS TANTO?',420,320,130,u(22,'responder',.4,-.3),'red')
def sabor(c,t):
    c.save();cam(c,1.04+.03*t);img(c,DESK);cazuela(c,1180,540,1.35,t);[(moneda(c,x,y,58)) for x,y in((180,760),(300,840),(150,900),(1800,150),(1790,960))];c.restore();label(c,'NO SOLO',110,330,150,u(23,'solo',.4,-.2));label(c,'POR SU SABOR',110,510,120,u(23,'sabor',.4,-.5),'red')
def casino(c,t):
    c.save();cam(c,1.12+.05*t,1180,540);img(c,DESK);cazuela(c,1180,540,1.35,t,1,1,1,0);r=random.Random(8);[angula(c,1180+320*math.cos(i*2.4)*(i/14)**.5,540+320*math.sin(i*2.4)*(i/14)**.5,260,i,i*77,1,1-seg(t,.05+.05*i,.25+.05*i) if i else 1,'paper',1,18) for i in range(15)];c.restore();label(c,'CASI NO',110,420,170,u(24,'casi',.35,-.2));label(c,'QUEDAN',110,640,190,u(24,'quedan',.35,-.4),'red')
def detras(c,t):
    grad(c,'#C9702F','#F0C77A',0,800);c.drawCircle(1500,560,230,P('#F6EBCB'));q=skia.Path();q.moveTo(-20,1100);q.lineTo(-20,800);q.quadTo(500,770,1000,800);q.quadTo(1060,830,1080,1100);q.close();rect(c,0,830,W,260,P('#1F4A56'));[rect(c,(i*197+40*t)%2000-80,860+(i%5)*42,110,5,P('paper',.2)) for i in range(20)];s='#17191a'
    a,b,d=(ease(u(25,w,.5,-.3)) for w in('aristóteles','freud','barcos'));c.drawPath(q,P('#2A2320'));a>0 and sabio(c,250-250*(1-a)+10*t,805,1.9,s);b>0 and vecino(c,690-300*(1-b)+10*t,802,1.9,0,0,1) if 0 else (b>0 and (c.saveLayer(None,skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(23,25,26),skia.BlendMode.kSrcIn))),vecino(c,690-250*(1-b)+10*t,802,1.9,2,0,1),c.restore()));d>0 and vapor(c,1270-0+14*t,850,.95*d,t)
    anguila(c,1330+40*t,985,620,t*1.6,-2,1,1);label(c,'ARISTÓTELES',90,180,84,u(25,'aristóteles',.4,-.1));label(c,'FREUD',600,180,84,u(25,'freud',.4,-.1));label(c,'100 AÑOS DE BARCOS',980,180,84,u(25,'siglo',.4,-.1));label(c,'SU SECRETO',130,1010,120,u(25,'secreto',.4,-.5),'red')
def carrera(c,t):
    rect(c,0,0,W,540,P('green'));rect(c,0,540,W,540,P('red'));[rect(c,(i*240-420*t)%2400-240,y,120,10,P('paper',.25)) for i in range(10) for y in(120,430,660,970)];k=seg(t,0,2.6)
    for y in(0,540): [rect(c,1700+(j%3)*40,y+j//3*40,40,40,P('paper' if (j%3+j//3)%2 else 'ink')) for j in range(42) if y+j//3*40<y+540]
    angula(c,420+700*k+30*math.sin(t*3),270,620,t*3,0);angula(c,380+760*k-30*math.sin(t*3),810,620,t*3+1,0);label(c,'DOS FINALES',620,585,150,u(26,'dos',.4,-.2))
def ultima(c,t):
    k=ease(seg(RELOJ.t,at(27,'desaparecer')-.75,at(27,'desaparecer')-.25));c.save();cam(c,1.03+.02*t,960,560);hondo(c,t,1.2,'#1F6350','#0A2A22');X=960-480*k;glow(c,X,520,520,.5,'amber');c.drawCircle(X,520,190,P('paper',.16));c.drawCircle(X,520,190,P('paper',.75,7));c.drawCircle(X-70,450,30,P('paper',.35));larva(c,X,530,150+130*seg(t,0,1.4),t*2,-8);[c.drawCircle(X+a,520+b,34,P('paper',.28)) for a,b in((-300,150),(290,-170),(270,190),(-260,-180))];c.restore()
    if k>0:
        z=RELOJ.t-at(27,'desaparecer');c.save();c.translate(960+960*(1-k),0);c.clipRect(skia.Rect.MakeXYWH(0,0,960,H));c.save();c.translate(-960,0);cielo(c);lomas(c,((470,'#121c1e'),(560,'#0e1617')));caserio(c,1690,640,.42,1);rect(c,900,636,1100,60,P('#1A231C'));rio(c,t,680,'#14303A');angula(c,1410+20*t,790,520,t,-3,1,1-.8*seg(z,.3,2.2));c.restore();c.restore();rect(c,960+960*(1-k)-7,0,14,H,P('ink'))
    label(c,'¿LA PRIMERA?',330,980,120,u(27,'primera',.4,-.4)*(1 if k<=0 else 0));k>=1 and (label(c,'¿LA PRIMERA?',240,980,110,1),label(c,'¿O LA ÚLTIMA?',1180,980,110,u(27,'última',.4,-.6),'red'));k>=1 and label(c,'RÍO ORIA',1580,150,64,u(27,'desaparecer',.4,.1))
SC=[(menos,1),(lote,2),(vortice,3),(ciclo,5),(quedan5,7),(sinfaroles,8),(suspende,9),(protesta,10),(misterio,11),(estudio,12),(marcar,13),(sat,14),(ritmo,15),(paseo,16),(tragada,17),(cinco,18),(solouna,19),(razon,20),(ninada,21),(responde,22),(sabor,23),(casino,24),(detras,25),(carrera,26),(ultima,27)]
MUS=[(1,'curioso'),(3,'misterio'),(8,'serio'),(11,'misterio'),(13,'curioso'),(17,'misterio'),(22,'sereno'),(26,'misterio')]
SON=[('ding',(1,'pagaba')),('wood',(2,'primer')),('ding',(2,'seis mil')),('swish',3),('pop',(5,'raro')),('ding',(5,'caro')),('boom',(7,'noventa')),('wood',(8,'faroles')),('wood',(9,'suspendido')),('wood',(9,'segundo')),('pasos',(10,'furtivos')),('bell',(12,'2022')),('pop',(13,'emisores')),('ding',(14,'satélite')),('swish',(16,'pero')),('boom',(17,'dentro')),('pop',(18,'cinco')),('ding',(19,'zona')),('txala',22,-.3,.05),('pop',(23,'sabor')),('swish',(25,'barcos')),('swish',26),('bell',(27,'primera'))]

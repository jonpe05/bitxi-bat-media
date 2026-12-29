from tarta import *
import musica2
from p2 import lc,tx,pop_,antes,fachada,maleta,NYC
def R(p,w,a=-.2,b=.4): return seg(RELOJ.t,at(p,w)+a,at(p,w)+b)
def viajero(c,x,y,s,k,ph,d,col=0): maleta(c,x-d*92*s,y,.42*s,9*d if ph else 0);gente(c,x,y,s,k,ph,d)
def avion(c,x,y,s,g=0):
    c.save();c.translate(x,y);c.rotate(g);c.scale(s,s);poly(c,[(-40,-20),(60,-20),(-70,-190),(-120,-190)],P('#9AA5A6'));poly(c,[(-330,-30),(-250,-30),(-330,-190),(-390,-190)],P('red'));rrect(c,-370,-62,740,124,62,P('paper'));rrect(c,-360,10,720,52,26,P('#CFCDBF'));rrect(c,-340,-2,680,14,4,P('green'))
    [rrect(c,-240+i*54,-38,28,30,10,P('#33525a')) for i in range(9)];poly(c,[(300,-34),(346,-20),(356,-2),(300,-2)],P('#33525a'));poly(c,[(-60,26),(90,26),(-110,220),(-170,220)],P('#B9C1C0'));c.restore()
def sobre(c,x,y,s,g=0,cl='red'):
    c.save();c.translate(x,y);c.rotate(g);c.scale(s,s);rect(c,-74,-44,160,104,P('ink',.35));rect(c,-80,-52,160,104,P('paper'));poly(c,[(-80,-52),(80,-52),(0,16)],P('#DDD3BB'));c.drawCircle(0,8,15,P(cl));c.restore()
def curva(a,b,k): (x1,y1),(x2,y2)=mp(a),mp(b);mx,my=(x1+x2)/2,min(y1,y2)-abs(x2-x1)*.22;q=1-k;return q*q*x1+2*q*k*mx+k*k*x2,q*q*y1+2*q*k*my+k*k*y2
def hoja(c,x,y,s,g):
    c.save();c.translate(x,y);c.rotate(g);c.scale(s,s);rect(c,-50,-66,112,146,P('ink',.3));rect(c,-56,-73,112,146,P('paper'));rect(c,-56,-73,112,30,P('red'));trozo(c,2,10,.24);[rect(c,-42,24+i*14,[84,70,50][i],6,P('grey',.7)) for i in range(3)];c.restore()
def cupula(c,x,y,r,cl,k=2):
    c.drawCircle(x,y,r,P(cl));rect(c,x-r,y,2*r,500,P(cl));c.drawLine(x,y-r-36,x,y-r+4,P(cl,1,7))
def minarete(c,x,y,h,cl): rect(c,x-13,y-h,26,h+300,P(cl));poly(c,[(x-17,y-h),(x+17,y-h),(x,y-h-90)],P(cl));rect(c,x-22,y-h+70,44,13,P(cl));rect(c,x-22,y-h+190,44,13,P(cl))
def _est(c):
    grad(c,'#C9604A','#F3CE8C');c.drawCircle(1420,470,120,P('#FBEBC0',.9));A,B='#A65A4E','#5b3440'
    for x,r in((250,70),(420,50),(1700,80),(1560,48)): cupula(c,x,690,r,A)
    [minarete(c,x,760,h,A) for x,h in((130,330),(1840,350))]
    rect(c,560,700,800,300,P(B));cupula(c,960,610,170,B);[cupula(c,x,700,96,B) for x in(720,1200)];[cupula(c,x,770,52,B) for x in(590,1330)];[minarete(c,x,800,h,B) for x,h in((480,470),(620,390),(1300,390),(1440,470))]
    rect(c,0,860,W,220,P('#33525a'));r=random.Random(2);[rect(c,r.randint(0,1850),870+r.randint(0,70),r.randint(50,150),4,P('#F3CE8C',.4)) for i in range(26)]
ESTB=cache(_est)
def _lon(c):
    grad(c,'#8FA3A8','#D9D8C6');A,B='#7C8C8F','#4B565C';r=random.Random(5)
    for i in range(13): h=r.randint(150,360);rect(c,i*155-30,880-h,140,h,P(A));poly(c,[(i*155-30,880-h),(i*155+110,880-h),(i*155+40,880-h-60)],P(A)) if i%2 else None
    rect(c,1440,300,150,600,P('#8a6f46'));rect(c,1540,300,50,600,P('#6f5836'));rect(c,1420,280,190,190,P('#9c7f52'));c.drawCircle(1515,375,74,P('paper'));c.drawLine(1515,375,1515,322,P('ink',1,8));c.drawLine(1515,375,1552,392,P('ink',1,8));poly(c,[(1420,280),(1610,280),(1515,90)],P(B));[rect(c,1462+i*38,500,14,330,P('#5b482c')) for i in range(3)]
    rect(c,0,860,W,220,P('#6d6f6c'));rect(c,0,860,W,24,P('#B8B5A6'));[rect(c,i*260,985,150,12,P('paper',.7)) for i in range(8)]
LON=cache(_lon)
def bus(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-300,-400,600,380,26,P('red'));rect(c,-300,-212,600,14,P('#8f1f1c'));rect(c,240,-380,60,340,P('#8f1f1c'))
    for i in range(5): rrect(c,-276+i*104,-372,88,110,8,P('#CFE0E0'));rrect(c,-276+i*104,-180,88,92,8,P('#CFE0E0'))
    for q in(-180,180): c.drawCircle(q,-18,48,P('ink'));c.drawCircle(q,-18,22,P('grey'));c.drawLine(q,-18,q+20*math.cos(t*6),-18+20*math.sin(t*6),P('paper',1,5))
    c.restore()
def _tok(c):
    grad(c,'#1d2233','#57405a');r=random.Random(9)
    for i in range(15):
        h=r.randint(380,860);x=i*134-20;rect(c,x,960-h,124,h,P(['#2b3147','#343a54','#262b3e'][i%3]));[rect(c,x+16+a*34,980-h+b*50,20,26,P('amber',.6)) for a in range(3) for b in range(h//52) if r.random()<.45]
        if i%3==0: rrect(c,x+40,1000-h,46,200,8,P(['red','green','amber'][i//3%3]))
    rect(c,0,930,W,150,P('#3b3a45'));rect(c,0,930,W,12,P('#5b5966'))
TOKB=cache(_tok)
def tienda(c,t,a):
    rect(c,480,360,960,620,P('#D8B07A'));[rect(c,480+i*60,360,4,620,P('#B98F58')) for i in range(17)];rect(c,530,560,560,330,P('#F8E3A6'));glow(c,810,720,360,.35);rect(c,530,880,560,20,P('#7a5535'));rect(c,1140,560,240,420,P('#4a3526'));rect(c,1160,580,200,400,P('#F8E3A6',.8))
    [(plato(c,640+i*170,872,.36),tarta(c,640+i*170,870,.36,t,.3)) for i in range(3)]
    [poly(c,[(1130+i*66,540),(1192+i*66,540),(1190+i*66+5*math.sin(t*2+i),690),(1132+i*66+5*math.sin(t*2+i),690)],P('red')) for i in range(4)]
    rect(c,450,340,1020,30,P('#4a3526'));rect(c,560,384,800,140,P('ink'));a>0 and RELOJ.texto and text(c,'GAZTA',960,502,132,'paper',a=ease(a),align='c',track=14)
    for x in(420,1500): c.drawLine(x,330,x,430,P('ink',1,5));c.save();c.translate(x,430);c.rotate(4*math.sin(t*1.6+x));glow(c,0,70,190,.45,'flame');oval(c,-58,0,116,150,P('red'));[rect(c,-50+abs(i-1.5)*5,30+i*28,100-abs(i-1.5)*10,3,P('#8f1f1c')) for i in range(4)];rect(c,-28,-6,56,14,P('ink'));rect(c,-28,142,56,14,P('ink'));c.restore()
def mini(c,x,y,s,k=0):
    c.save();c.translate(x,y);c.scale(s,s);oval(c,-78,-12,160,26,P('ink',.25));poly(c,[(-66,0),(66,0),(80,-74),(-80,-74)],P('paper'));poly(c,[(20,0),(66,0),(80,-74),(24,-74)],P('#DDD3BB'));rect(c,-70,-52,140,24,P(['green','red'][k%2]));oval(c,-80,-104,160,58,P('#7A3F1E'));oval(c,-68,-98,136,44,P('#4E2614'));oval(c,-44,-92,50,14,P('#A8693A',.7));c.restore()
def _est2(c):
    grad(c,'#EEF1EA','#C9D3CE')
    for y in(400,650,900): rect(c,100,y,1720,24,P('#93a19d'));rect(c,100,y+24,1720,16,P('red'))
    rect(c,70,150,30,930,P('#7d8b88'));rect(c,1820,150,30,930,P('#7d8b88'));rect(c,0,1000,W,80,P('#A9B5B0'))
EST2=cache(_est2)
# ---- escenas
def llegan(c,t):
    c.save();cam(c,1.02+.014*t,960,640);monte(c,'dia',t);rect(c,-60,850,2100,300,P('#C9BC98'));rect(c,-60,850,2100,16,P('#A8997A'))
    [rect(c,i*110-40,770,10,82,P('paper')) for i in range(20)];rect(c,-60,762,2100,14,P('paper'));rect(c,-60,806,2100,8,P('paper'))
    for i in range(6): viajero(c,-120+i*330+80*t+(i%2)*40,1040-(i%2)*36,1.35,i,t*4+i,1)
    c.restore();label(c,'SAN SEBASTIÁN',120,170,92,u(1,'san'));label(c,'PLAN DEL VIAJE: COMER',120,310,74,u(1,'comer',.4,-.3),'red')
def descubren(c,t):
    d=R(2,'descubrieron');c.save();cam(c,1.03+.02*t,960,720);img(c,BAR);glow(c,960,740,420,.25+.35*d);plato(c,960,826,1.25);tarta(c,960,820,1.2,t,.3+.5*d)
    for i,(x,q) in enumerate(((250,1),(500,1),(1450,-1),(1700,-1))): k=seg(t,i*.15,i*.15+1.1);gente(c,x-q*420*(1-k),1090,1.75,[0,2,3,4][i],t*6*(k<1),q,None,d*(.6+.25*math.sin(t*5+i)))
    c.restore();label(c,'AÑOS 2000',120,180,110,u(2,'años'));label(c,'¡LA DESCUBREN!',120,330,80,d,'red')
def vuelo(c,t):
    grad(c,'#6FA3B5','#EAD9B0');[nube(c,(i*430-70*t*(1+i%2*.6))%2300-200,(230,820,480,930,150)[i],1+.3*(i%3)) for i in range(5)]
    y=700+14*math.sin(t*2);k=u(3,'cómo',.4,-.3);avion(c,820+60*t,y,1.35,-5+math.sin(t*2));bocadillo(c,'¿CÓMO SE HACE?',1010+60*t,y-105,k,118);label(c,'DE VUELTA A CASA',120,170,80,u(3,'casa',.4,-.2)*(1-R(3,'cómo',-.7,-.4)))
def rumor(c,t):
    k=R(4,'secreto');grad(c,'#23303a','#0f1418');glow(c,1240,620,620,.22);c.save();cam(c,1.02+.03*t,1100,640);rect(c,-100,980,2200,200,P('#1a2126'))
    c.save();c.translate(1260,990);oval(c,-330,-30,660,70,P('ink',.5));rrect(c,-300,-600,600,600,22,P('#59666b'));rrect(c,-262,-562,524,524,14,P('#74838a'));rrect(c,-240,-540,480,480,10,P('#5f6d73'));c.drawCircle(0,-300,130,P('#3a4449'));c.drawCircle(0,-300,104,P('#B9C1C0'))
    c.save();c.translate(0,-300);c.rotate(t*70);[c.drawLine(80*math.cos(a),80*math.sin(a),-80*math.cos(a),-80*math.sin(a),P('#3a4449',1,16)) for a in(0,math.pi/3,2*math.pi/3)];c.drawCircle(0,0,28,P('red'));c.restore();[rrect(c,-318,q,40,90,8,P('#3a4449')) for q in(-500,-190)];c.restore()
    cocinero(c,680,1010,2.15,1);c.restore();label(c,'EL RUMOR',120,170,92,u(4,'rumor'));lc(c,'¿RECETA SECRETA?',1260,300,92,k,'red')
def australia(c,t):
    p=seg(RELOJ.t,at(5,'decidió')-.2,at(5,'receta')+.5);v=seg(RELOJ.t,at(6)-.15,at(6)+.95);c.save();cam(c,1.06+.012*t,1150,600);img(c,MUNDO);ruta(c,'MEL','DON',p);ruta(c,'DON','MEL',v,'green') if v>0 else None
    ciudad(c,'MEL','AUSTRALIA',u(5,'australia'),-330,-10,60);ciudad(c,'DON','LA VIÑA',seg(t,.1,.5),-225,-50,60);x,y=curva('MEL','DON',p) if v<=0 else curva('DON','MEL',v);p>0 and sobre(c,x,y,1.15,8*math.sin(t*5),'green' if v>0 else 'red');c.restore()
    a=u(5,'receta',.35,-.3)*(1-seg(RELOJ.t,at(6)-.25,at(6)-.05));label(c,'«¿ME DAS LA RECETA?»'.strip('«»'),120,170,92,a);label(c,'SE LA MANDA',120,170,120,u(6,None,.35),'green')
def guia(c,t):
    k=R(7,'impresa',-.3);c.save();cam(c,1.05+.014*t,900,740);img(c,STREET,-120);X=640
    gente(c,X,1070,2.0,0,0,1,None,.75+.15*math.sin(t*6));c.drawLine(X+92,560,X+92,360,P('ink',1,8));poly(c,[(X+92,360),(X+230+8*math.sin(t*5),395),(X+92,440)],P('red'))
    for i in range(4): e=seg(t,.1+i*.12,1.1+i*.12);gente(c,1060+i*220+500*(1-e),1080,1.75,[1,2,4,5][i],t*5*(e<1),-1,None,.45*(t>1.6+i*.45))
    for i in range(4):
        q=seg(t,1.3+i*.45,1.9+i*.45)
        if q>0: x1=1060+i*220-70;hoja(c,X+80+(x1-X-80)*q,760-140*math.sin(q*math.pi),.95,-14*(1-q)+4*math.sin(t*3+i))
    c.restore();label(c,'UNA GUÍA LA REPARTE',120,170,86,u(7,'guía'));label(c,'RECETA IMPRESA, GRATIS'.split(',')[0],120,310,74,k,'red')
def ny08(c,t):
    n=R(9,'nadie');c.save();cam(c,1.0+.008*t,960,700);img(c,NYC);rect(c,0,860,W,220,P('#4a4b50'));rect(c,0,860,W,14,P('#77787c'));puesto(c,960,950,1.5,'green',0) if 0 else None
    rect(c,620,430,680,520,P('#2c3a35'));rect(c,650,560,620,270,P('#F4D98f'));glow(c,960,700,330,.4);rect(c,650,820,620,20,P('#8a5d3b'));[poly(c,[(600+i*90,430),(690+i*90,430),(696+i*90,540),(594+i*90,540)],P(['green','paper'][i%2])) for i in range(8)]
    gente(c,820,930,1.05,3,0,1) if 0 else None
    c.save();c.clipRect(skia.Rect.MakeXYWH(650,540,620,280));gente(c,790,990,1.5,0,0,1,None,.35);rrect(c,752,560,68,40,8,P('paper'));c.restore();plato(c,1040,826,.72);tarta(c,1040,822,.68,t,.3)
    for i in range(6): d=1 if i%2 else -1;x=(i*390+d*(150+30*i)*t)%2400-240;gente(c,x,1070,1.55,i,t*5+i,d)
    c.restore();label(c,'NUEVA YORK',120,170,80,u(8,'nueva'));label(c,'2008',120,340,130,u(8,'2008'),'red');label(c,'CASI NADIE SE FIJA',1130,170,80,n,'red')
def estambul(c,t):
    s=u(11,'san',.4,-.2);c.save();cam(c,1.03+.012*t,960,700);img(c,ESTB);rect(c,-60,930,2100,220,P('#7a3b35'));rect(c,-60,930,2100,14,P('#C9A24B'));plato(c,600,1010,1.25);trozo(c,600,1000,1.25,t,.4)
    c.save();c.translate(280,1000);poly(c,[(-46,-130),(46,-130),(26,-60),(42,0),(-42,0),(-26,-60)],P('#D98A4A',.9));oval(c,-46,-140,92,20,P('#B5402C'));oval(c,-80,-10,160,28,P('paper'));c.restore();smoke(c,280,850,t,.35,'paper',.35);c.restore()
    label(c,'ESTAMBUL',120,170,92,u(10,'estambul',.4,-.2));label(c,'ENTRE 2012 Y 2014',120,170 if RELOJ.t<at(10,'estambul')-.25 else 310,76,u(10,'2012'),'red')
    if s>0: c.save();c.translate(1370,640+(1-ease(s))*600);c.rotate(3);rect(c,-290,-250,610,560,P('ink',.4));rect(c,-300,-260,600,560,P('#EFE6CC'));rect(c,-280,-240,560,520,P('red',1,6));tx(c,'MENÚ',0,-120,96,'red');tx(c,'SAN SEBASTIAN',0,30,92);[rect(c,-200,90+i*50,400-60*i,10,P('grey',.6)) for i in range(3)];c.restore()
def londres(c,t):
    v=R(12,'propia',-.3);c.save();cam(c,1.02+.012*t,960,700);img(c,LON);bus(c,-420+330*t,960,.95,t);rect(c,-60,1000,2100,160,P('#5f3e27'));rect(c,-60,1000,2100,14,P('#8a5d3b'))
    pop_(c,960,1030,v,lambda:(plato(c,0,0,1.25),tarta(c,0,-6,1.2,t,.5,0)));c.restore();label(c,'LONDRES',120,170,92,u(12,'londres',.4,-.2));label(c,'2015',120,170 if RELOJ.t<at(12,'londres')-.25 else 330,110,u(12,'2015'),'red');label(c,'SU PROPIA VERSIÓN',120,470,74,v,'green')
def aprende(c,t):
    k=R(13,'cocina',-.2);c.save();cam(c,1.06+.014*t,1000,680);img(c,COC);horno(c,1480,1020,1.1,t,.9);cocinero(c,1130,1080,2.15,-1,0,.4+.3*math.sin(t*4))
    x=760-600*(1-seg(t,0,1));gente(c,x,1080,2.0,0,t*5*(t<1),1,None,.3+.2*math.sin(t*3+1));rrect(c,x-40,1080-2*296,84,52,10,P('paper'));oval(c,x-54,1080-2*296-48,112,78,P('paper'));tarta(c,330,652,.75,t,.4);c.restore()
    label(c,'UNA PASTELERA JAPONESA',120,170,80,u(13,'pastelera'));label(c,'APRENDE EN LA VIÑA',120,310,76,k,'green')
def gazta(c,t):
    q=u(15,'queso',.4,-.2);c.save();cam(c,1.02+.012*t,960,700);img(c,TOKB);tienda(c,t,R(14,'gazta',-.15,.4));gente(c,330,1060,1.7,0,0,1,None,.5*seg(t,1.5,2));[gente(c,1560+i*170,1060,1.6,i+2,0,-1) for i in range(2)];c.restore();label(c,'TOKIO',120,170,100,u(14,'tokio',.4,-.2))
    if q>0: vel(c,.88*q);lc(c,'GAZTA',560,610,190,q);lc(c,'QUESO',1370,610,190,q,'red');tx(c,'=',960,600,170,'amber');lc(c,'EN EUSKERA',960,800,76,u(15,'euskera',.3,-.2),'green')
def locura(c,t):
    z=3.4+.9*seg(t,0,2.2);x,y=mp('TOK');c.save();c.translate(960,600);c.scale(z,z);c.translate(-x,-y);img(c,MUNDO);[c.drawCircle(x,y,((t*70+i*55)%220),P('red',.55*(1-((t*70+i*55)%220)/220),5)) for i in range(4)];c.restore()
    r=random.Random(7)
    for i in range(16):
        a=seg(t,.5+i*.08,.8+i*.08);an=i*2.4;d=330+(i%4)*130
        if a>0: c.save();c.translate(960+d*1.35*math.cos(an),660+d*.6*math.sin(an));c.rotate(12*math.sin(t*6+i));trozo(c,0,0,.52*ease(a),t,.6);c.restore()
    lc(c,'JAPÓN SE VUELVE LOCO',960,210,130,u(16,'japón',.4,-.1),'red')
def lawson(c,t):
    k=R(18,'millón',-.25,.9);c.save();cam(c,1.02+.012*t,960,620);img(c,EST2);n=0
    for j,y in enumerate((398,648,898)):
        for i in range(9):
            o=(i*7+j*4)%27/27;f=seg(k,o*.8,o*.8+.2);a=seg(t,i*.05+j*.1,i*.05+j*.1+.3)
            if a>0 and f<1: mini(c,200+i*190,y-500*f*0-(1-a)*60,1.05*(1-f),i+j)
    [gente(c,260+i*460+30*math.sin(t+i),1140,1.6,i+1,t*5,[1,-1][i%2],None,.7+.2*math.sin(t*6+i)) for i in range(4)] if k>0 else None
    c.restore()
    if k>0: vel(c,.6*min(1,k*4));cuenta(c,1000000,k,'EN TRES DÍAS',y=430)
    else: lc(c,'TIENDAS LAWSON',610,180,84,u(17,'lawson',.4,-.2));lc(c,'VERSIÓN MINI',1330,180,84,u(17,'miniatura',.4,-.5),'red')
def millones(c,t):
    k=seg(RELOJ.t,at(19)+.2,at(19,'19')+.7);fondo(c);H_=[1,2,4,6,8]
    for i,n in enumerate(H_):
        for j in range(n):
            a=seg(k,(i+j*.1)/6,(i+j*.1)/6+.15)
            if a>0: mini(c,250+i*200,980-j*84-(1-a)*200,1.1,i+j)
    rect(c,120,980,1680,10,P('ink'));label(c,'AGOSTO DE 2019',120,170,86,u(19,'agosto'));g=R(19,'19',-.3)
    if g>0: lc(c,'MÁS DE',1500,430,84,g);tx(c,str(int(19*ease(seg(RELOJ.t,at(19,'19')-.3,at(19,'19')+.5)))),1500,740,320,'red');lc(c,'MILLONES',1500,880,100,g)
def revista(c,t):
    p=R(20,'publicó');c.save();cam(c,1.0+.016*t,960,600);img(c,DESK);c.save();c.translate(700,640);c.rotate(-5+2*(1-seg(t,0,.8)));k=seg(t,0,.7);c.translate(0,(1-k)*700)
    rect(c,-300,-380,640,800,P('ink',.35));rect(c,-320,-400,640,800,P('#C9604A'));tx(c,'BON APPÉTIT',0,-265,118,'paper');rect(c,-280,-235,560,5,P('paper'));c.drawCircle(0,60,235,P('#F3CE8C'));plato(c,0,180,1.0);tarta(c,0,176,.98,t,.3);tx(c,'LA RECETA',0,352,64,'paper');c.restore()
    if p>0:
        c.save();c.translate(1400,640+(1-ease(p))*700);c.rotate(4);rect(c,-270,-330,580,700,P('ink',.35));rect(c,-290,-350,580,700,P('paper'));tx(c,'INGREDIENTES',0,-240,74,'red')
        [(c.drawCircle(-220,-160+i*78,11,P('green')),rect(c,-190,-166+i*78,400*[1,.7,.85,.6,.75][i]*seg(RELOJ.t,at(20,'publicó')+.1+i*.2,at(20,'publicó')+.5+i*.2),13,P('grey',.8))) for i in range(5)];trozo(c,20,320,.5,t);c.restore()
    c.restore();label(c,'ESTADOS UNIDOS, 2019',120,150,78,u(20,'revista'))
def pandemia(c,t):
    h=R(21,'hornear',-.3,.5);c.save();cam(c,1.0+.02*t,960,560);grad(c,'#141b2b','#33364f');rect(c,140,60,1640,1100,P('#6b4f45'));rect(c,1660,60,120,1100,P('#553e37'))
    for i in range(12):
        x,y=215+(i%4)*370,250+(i//4)*285;a=seg(t,.1+(i*5%12)*.12,.3+(i*5%12)*.12);rect(c,x-14,y-14,308,228,P('#EFE3C4'));rect(c,x,y,280,200,P('#1b2130'));c.save();c.clipRect(skia.Rect.MakeXYWH(x,y,280,200));rect(c,x,y,280,200,P('#F4D98f',a))
        if a>0: c.saveLayerAlpha(None,int(255*a));gente(c,x+82,y+300,1.0,i%6,0,1,None,.5*h*(.7+.3*math.sin(t*5+i)));rect(c,x,y+172,280,28,P('#8a5d3b'));h>0 and (tarta(c,x+190,y+176,.36*ease(h),t,.4),smoke(c,x+190,y+110,t+i,.2,'paper',.4));c.restore()
        c.restore()
    c.restore();label(c,'LLEGA LA PANDEMIA',120,170,86,u(21,'pandemia',.4,-.3));label(c,'TODOS AL HORNO',1130,170,86,h,'red')
def perfecta(c,t):
    a,b,q=R(22,'pocos'),R(22,'tuesta'),R(22,'aposta',-.3);c.save();cam(c,1.05+.01*t,900,680);img(c,COC);horno(c,1560,1050,1.05,t,.6+.5*b);rect(c,-60,900,2100,300,P('#A47C55'));rect(c,-60,900,2100,16,P('#C09468'));plato(c,1000,1010,1.5);tarta(c,1000,1002,1.45,t,.3)
    if b>0: c.save();c.translate(1000,1002);c.scale(1.45,1.45);oval(c,-180,-166,360,72,P('#140a06',.8*b));c.restore();smoke(c,1000,780,t,1.0*b,'#3b332e',.5*b)
    c.restore();label(c,'LA TARTA PERFECTA',120,170,86,u(22,'perfecta'));label(c,'POCOS INGREDIENTES',120,310,72,a,'green');label(c,'¿TE HAS PASADO DE HORNO?',120,440,72,b,'red');label(c,'PARECE APOSTA',1180,170,86,q,'green')
def sabor(c,t):
    k=R(23,'sabor',-.3);c.save();cam(c,1.0+.016*t,960,600);img(c,DESK);z=seg(t,0,.8);c.save();c.translate(900,600);c.rotate(-3+360*(1-ease(z)));c.scale(max(.05,ease(z)),max(.05,ease(z)))
    rect(c,-560,-400,1160,860,P('ink',.4));rect(c,-580,-420,1160,860,P('#E9E2CF'));tx(c,'THE NEW YORK TIMES',0,-300,104);rect(c,-540,-275,1080,5,P('ink'));rect(c,-540,-262,1080,2,P('ink'));rect(c,-540,-230,600,420,P('#33525a'));plato(c,-240,130,1.0);trozo(c,-240,124,1.35,t,.4)
    [rect(c,95,-225+i*34,440*[1,.96,1,.7][i%4],9,P('grey',.6)) for i in range(13)];[rect(c,-540+j*370,230+i*34,335*[1,.95,.7][i%3],9,P('grey',.6)) for j in range(3) for i in range(5)];c.restore()
    c.restore()
    if k>0: s=1+.6*(1-ease(k));c.save();c.translate(1440,640);c.rotate(8);c.scale(s,s);[poly(c,[(q*30,120),(q*130,120),(q*150,330),(q*85,280),(q*20,330)],P('#8f1f1c')) for q in(-1,1)];[c.drawCircle(205*math.cos(i*math.pi/9),205*math.sin(i*math.pi/9),40,P('red')) for i in range(18)];c.drawCircle(0,0,212,P('red'));c.drawCircle(0,0,186,P('paper',1,6));tx(c,'SABOR',0,-50,104,'paper');tx(c,'DEL AÑO',0,40,84,'paper');tx(c,'2021',0,142,96,'amber') if RELOJ.t>at(23,'2021')-.2 else None;c.restore()
def internet(c,t):
    k=R(24,'roto',-.15,.35);grad(c,'#26424b','#101a20');sh=10*k*(1-seg(RELOJ.t,at(24,'roto')+.3,at(24,'roto')+.9))*math.sin(t*60);c.save();cam(c,1.0+.016*t,960,600,sh)
    def pant(): rrect(c,340,230,1240,720,26,P('paper'));rrect(c,340,230,1240,90,26,P('#C9CFC9'));rect(c,340,290,1240,30,P('#C9CFC9'));[c.drawCircle(392+i*44,275,14,P(q)) for i,q in enumerate(('red','amber','green'))];rrect(c,560,250,900,50,25,P('paper'));rect(c,340,320,1240,630,P('#F3E7C6'));rect(c,340,920,1240,30,P('#F3E7C6'));plato(c,960,850,1.75);tarta(c,960,840,1.7,t,.4)
    if k<=0: pant()
    else:
        Z=[(960,230),(900,400),(1000,540),(910,700),(985,820),(930,950)]
        for q in(-1,1): p=skia.Path();p.moveTo(960+q*900,100);[p.lineTo(*z) for z in [(960,100)]+Z+[(930,1080)]];p.lineTo(960+q*900,1080);p.close();c.save();c.translate(q*46*k,20*k*(q>0));c.rotate(q*2.6*k,960,950);c.clipPath(p,True);pant();c.restore()
        [flash(c,960,560,300*(1-seg(k,.3,1)))] if 0 else None
        r=random.Random(3);e=RELOJ.t-at(24,'roto')+.15;[poly(c,[(x,y),(x+26,y+8),(x+10,y+30)],P(r.choice(['paper','amber','red']))) for x,y in [(960+r.uniform(-1,1)*560*e,560+r.uniform(-500,100)*e+420*e*e) for _ in range(30)]]
    c.restore();label(c,'THE TIMES, LONDRES',120,150,80,u(24,'times'));label(c,'2023',1590,150,96,u(24,'2023'));lc(c,'«HA ROTO INTERNET»'.strip('«»'),960,1010,100,k,'red')
def sinnada(c,t):
    a,b=R(25,'campaña',-.4,0),R(25,'franquicias',-.4,0);fondo(c);c.save();cam(c,1.0+.014*t,960,600)
    c.save();c.translate(520,640);c.rotate(-10+3*math.sin(t*6));poly(c,[(-150,-50),(130,-170),(130,170),(-150,50)],P('red'));poly(c,[(-150,10),(130,40),(130,170),(-150,50)],P('#8f1f1c'));oval(c,96,-172,70,344,P('paper'));rrect(c,-220,-54,80,108,18,P('ink'));rrect(c,-110,40,46,150,14,P('ink'));[c.drawArc(skia.Rect.MakeXYWH(140-i*46,-60-i*46,120+i*92,120+i*92),-36,72,False,P('ink',.6,11)) for i in range(1,3)];c.restore()
    for i,(x,y) in enumerate(((1220,560),(1540,560),(1220,860),(1540,860))): rect(c,x-115,y-120,230,190,P('#E4DAC0'));rect(c,x-90,y-50,80,120,P('#3a2a20'));rect(c,x+10,y-50,85,70,P('#F4D98f'));[poly(c,[(x-130+j*52,y-160),(x-78+j*52,y-160),(x-76+j*52,y-90),(x-132+j*52,y-90)],P(['green','paper'][j%2])) for j in range(5)]
    c.restore();lc(c,'CAMPAÑA',520,300,86,u(25,'campaña',.3,-.6));lc(c,'FRANQUICIAS',1380,300,86,u(25,'franquicias',.3,-.6));aspa(c,520,640,230,seg(RELOJ.t,at(25,'campaña')+.05,at(25,'campaña')+.5),40);aspa(c,1380,680,250,seg(RELOJ.t,at(25,'franquicias')+.05,at(25,'franquicias')+.5),40)
def problema(c,t):
    grad(c,'#2b1b1e','#0d0a0c');glow(c,960,700,620,.35);c.save();cam(c,1.05+.14*t,960,760);plato(c,960,940,1.7);tarta(c,960,932,1.65,t,.9);c.restore();lc(c,'UN PROBLEMA',960,290,150,u(26,'problema',.35,-.25),'red')
def cadauno(c,t):
    k=R(27,'cada',-.2,1.6);fondo(c,'#2F5D45');[c.drawLine(960,1150,960+1900*math.cos(i*math.pi/9+t*.05),1150+1900*math.sin(i*math.pi/9+t*.05),P('paper',.05,90)) for i in range(18)];C=['#9BB85A','#E59AA8','#B98A5A','#A991C9','#F0A24A'];rect(c,0,900,W,180,P('#5f3e27'));rect(c,0,900,W,16,P('#8a5d3b'))
    for i in range(5):
        x=230+i*365;f=seg(k,i*.18,i*.18+.2);y=930-60*math.sin(f*math.pi);plato(c,x,950,.76);trozo(c,x,y,.88,t,.2+.6*(0<f<1),0,C[i] if f>.5 else '#F6E6B4');s=ease(f)
        if f>.5:
            q=y-138
            if i==0: [c.drawCircle(x-70+j*34,q-6-(j%2)*12,12,P('#5E7F2E')) for j in range(6)]
            if i==1: [(c.drawCircle(x-46+j*46,q-18,23,P('red')),poly(c,[(x-58+j*46,q-36),(x-34+j*46,q-36),(x-46+j*46,q-22)],P('green'))) for j in range(3)]
            if i==2: [c.drawLine(x-90+j*36,q+6,x-90+j*36,q+34+(j%3)*16,P('#6B351A',1,17)) for j in range(6)]
            if i==3: oval(c,x-60,q-54,120,70,P('paper'));oval(c,x-38,q-88,76,54,P('paper'));c.drawCircle(x,q-94,14,P('red'))
            if i==4: c.drawLine(x,q-100,x,q,P('ink',1,6));poly(c,[(x,q-100),(x+80+6*math.sin(t*6),q-76),(x,q-52)],P('red'))
    lc(c,'UNA RECETA DE TODOS',960,260,110,u(27,'todos',.4,-.4));lc(c,'...Y CADA UNO, LA SUYA',960,430,100,R(27,'quiere',-.6,-.1),'red')
SC=[(llegan,1),(descubren,2),(vuelo,3),(rumor,4),(australia,5),(guia,7),(ny08,8),(estambul,10),(londres,12),(aprende,13),(gazta,14),(locura,16),(lawson,17),(millones,19),(revista,20),(pandemia,21),(perfecta,22),(sabor,23),(internet,24),(sinnada,25),(problema,26),(cadauno,27)]
MUS=[(1,'alegre'),(4,'misterio'),(6,'alegre'),(8,'curioso'),(16,'alegre'),(25,'sereno'),(26,'misterio')]
SON=[('pasos',1,.1,.05),('ding',(2,'descubrieron')),('swish',3,-.1),('pop',(3,'cómo'),-.2),('wood',(4,'secreto')),('swish',(5,'decidió'),-.1),('ding',6,.1),('pop',(7,'impresa')),('bell',(8,'2008'),0,.05),('pop',(10,'2012')),('pop',(11,'san')),('swish',(12,'londres'),-.2),('pop',(13,'cocina')),('bell',(14,'gazta'),0,.05),('ding',(15,'queso')),('txala',16,-.2,.05),('pop',(17,'miniatura')),('ding',(18,'millón'),.6),('pop',(19,'19')),('swish',20,-.2),('pop',(21,'hornear')),('ding',(22,'aposta')),('ding',(23,'sabor')),('boom',(24,'roto'),0,.06),('wood',(25,'campaña'),.2),('wood',(25,'franquicias'),.2),('boom',(26,'problema'),0,.05),('pop',(27,'cada')),('pop',(27,'ella'))]

from jai import *
from p2 import pel,PLAZA,bola,bz,lz,nada,SAM,AFR,EUR
from p3 import NEGRO,moneda,GK,MK
from p4 import tx,boleto,excavadora,chapa,busto
HOND=(-1.79,43.365)
def punta(h,s,br,dirn=1):                                # hueco de la cesta, para que la pelota caiga dentro
    a=R(180-br);x,y=62*.72,-222*.72;return h[0]+dirn*s*(x*math.cos(a)-y*math.sin(a)),h[1]+s*(x*math.sin(a)+y*math.cos(a))
def _fa(c):                                              # fachada del Jai Alai de Gernika
    grad(c,'#8FB7C4','#F1E4C4',0,860);poly(c,[(0,860),(0,560),(420,470),(960,600),(1500,470),(1920,580),(1920,860)],P('hill2'));rect(c,0,880,1920,200,P('#B9B2A0'));rect(c,140,330,1240,560,P('#EDE3CC'));rect(c,140,330,260,560,P('ink',.07));rect(c,110,300,1300,44,P('#A8322A'));[rect(c,180+i*110,380,60,130,P('#4D6A73')) for i in range(11)]
    rrect(c,440,360,640,170,12,P('green'));text(c,'JAI ALAI',760,498,146,'paper',ANTON,align='c');rect(c,520,600,480,290,P('#6B3B24'));c.drawLine(760,600,760,890,P('ink',.5,6))
FACH=cache(_fa)
def ella(c,x,y,s,br,cl='red',dirn=1,ph=0,conc=True,pelo='#3A2A1E',pal=0):
    c.save();c.translate(x,y);c.scale(s*dirn,s);linea_(c,[(-16,-286),(-46,-268),(-62-6*math.sin(RELOJ.t*6),-214)],pelo,18);c.restore();return pelotari(c,x,y,s,br,cl,dirn,ph,None,0,conc)
def pancarta(c,x,y,s,g,l='NO',cl='red'):
    c.save();c.translate(x,y);c.rotate(g);c.scale(s,s);rect(c,-8,-230,16,260,P('wood'));rrect(c,-118,-372,250,180,8,P('ink',.3));rrect(c,-125,-380,250,180,8,P(cl));tx(c,l,0,-238,150,'paper',ANTON,align='c');c.restore()
def vecinosno(c,t):
    T=RELOJ.t;s=at(2,'salvó');k=seg(T,at(2,'movilizaron')-.1,s+.2);c.save();cam(c,1.02+.012*t,900,700);img(c,FACH);vel(c,.2*(1-k));excavadora(c,1650+900*k,1010,1.12,.5+.5*math.sin(T*2.2)*(1-k))
    e=seg(t,-.3,.5)
    for i in range(8):
        x=150+i*158;y=1000+(i%2)*46;b=abs(math.sin(T*5+i))*(22 if k>.8 else 7);i%2==0 and pancarta(c,x+34,y-250-b,.9,5*math.sin(T*3+i),'NO','red' if i%4 else 'green');gente(c,x-300*(1-e),y-b,1.35,i%6,T*7*(e<1),1,None,.9 if i%2==0 or k>.8 else .4)
    c.restore();label(c,'LOS VECINOS: NO',120,190,110,u(1,'vecinos',.3)*(T<at(2)-.05),'red');label(c,'EL FRONTÓN SE SALVÓ',120,190,110,u(2,'frontón',.3),'green')
def rehab(c,t):
    T=RELOJ.t;k=seg(T,at(3,'rehabilitaron')-.35,at(3,'entero')+.15);c.save();cam(c,1.05-.01*t,960,700);img(c,NEGRO);e=2000*k;c.save();c.clipRect(skia.Rect.MakeXYWH(e,0,2100,1080));rect(c,0,0,1920,1080,P('#4A443A',.62));r=random.Random(3)
    for i in range(16): x,y=r.uniform(0,1560),r.uniform(170,700);linea_(c,[(x,y),(x+30,y+50),(x+8,y+96),(x+46,y+150)],'#A79A80',5,.7)
    for i in range(40): x,y=r.uniform(0,1900),r.uniform(840,1060);c.save();c.translate(x,y);c.rotate(r.uniform(0,90));rect(c,-14,-9,r.uniform(20,46),18,P('#6E695F'));c.restore()
    c.restore()
    if 0<k<1: rect(c,e-7,0,14,1080,P('amber'));glow(c,e,560,320,.5)
    c.restore();[gente(c,e-150-i*170,1010+i*20,1.4,i+1,T*8,1,None,.7) for i in range(2) if 0<k<1];label(c,'2008',120,260,190,u(3,'2008',.3),'red');label(c,'REHABILITADO ENTERO',120,420,90,u(3,'rehabilitaron'))
def final26(c,t):
    T=RELOJ.t;c.save();cam(c,1.02+.012*t,960,640);img(c,NEGRO);p=t/1.3+.5;pelotari(c,640,880,1.25,bz(p),'red');pelotari(c,330,900,1.25,25,'red');pelotari(c,1080,870,1.2,bz(p+.5),'blue');pelotari(c,860,840,1.05,20,'blue');bola(c,p,790,590,1690,420,860,17);g=seg(T,at(4,'mil')-.4,at(4,'llenaron'))
    for q,(y,n,z,cl) in enumerate(((985,26,1,'#0B1712'),(1075,20,1.25,'#050B09'))): cabezas(c,y+260*(1-g),n,z,T+q,cl,2+q*2)
    c.restore();label(c,'FEBRERO DE 2026',120,190,84,u(4,'febrero'),'red');a=u(4,'mil',.3);n=int(1800*seg(T,at(4,'mil')-.1,at(4,'personas')+.3));label(c,f'{n:,}'.replace(',','.')+' PERSONAS',120,350,120,a);label(c,'LA FINAL',1330,350,120,u(4,'final',.3,-.1),'red')
def cenital(c,t):                                        # la cancha desde arriba
    T=RELOJ.t;fondo(c,'#22362E');X0,X1,Y0,Y1=230,1690,400,800;q=T-at(6);rect(c,X0-20,Y0-40,X1-X0+60,Y1-Y0+90,P('ink',.4));rect(c,X0,Y0,X1-X0,Y1-Y0,P('#C9A877'))
    for i in range(1,11): x=X1-i*132;c.drawLine(x,Y0,x,Y1,P('#A98654',1,5));tx(c,str(i),x+8,Y1-12,40,'#8E6330',ANTON)
    rect(c,X0,Y0-36,X1-X0+44,36,P('stone2'));rect(c,X1,Y0-36,44,Y1-Y0+72,P('stone'));rect(c,X1,Y0-36,12,Y1-Y0+72,P('red'))
    J=[('red',1290,500,'red'),('red',640,560,''),('blue',1160,690,''),('blue',470,700,'')];a=[seg(T,at(6,'dos')-.2,at(6,'dos')+.1)]*2+[seg(T,at(6,'contra'),at(6,'contra')+.35)]*2
    P_=[(cx+16*math.sin(T*2+i),cy+14*math.cos(T*1.7+i)) for i,(_,cx,cy,_) in enumerate(J)]
    for i,(cl,_,_,_) in enumerate(J):
        x,y=P_[i];k=a[i]
        if k>0: oval(c,x-46*k,y-34*k,100*k,84*k,P('ink',.25));cesta(c,x+26,y+18,.42*k,70);c.drawCircle(x,y,44*k,P(cl));c.drawCircle(x,y,25*k,P('#DDA57C'))
    if a[2]>=1:                                          # la pelota va de uno a otro pasando por la pared
        n=T/1.0;i=int(n)%4;o=[0,3,1,2];A,B=P_[o[i]],P_[o[(i+1)%4]];f=n%1;W=(X1-14,(A[1]+B[1])/2);x,y=(lz(A[0]+60,W[0],f/.4),lz(A[1],W[1],f/.4)) if f<.4 else (lz(W[0],B[0]+60,(f-.4)/.6),lz(W[1],B[1],(f-.4)/.6));pelota(c,x,y,17,T*500);.38<f<.52 and flash(c,W[0],W[1],(f-.38)/.14,60)
    label(c,'¿CÓMO FUNCIONA HOY?',120,200,120,u(5,'funciona',.3,-.35)*(T<at(6)-.05),'red');label(c,'2 CONTRA 2',120,200,120,u(6,'dos',.3),'red');tag(c,'DELANTERO',*P_[0],1290,290,u(6,'delantero'));tag(c,'ZAGUERO',*P_[1],640,290,u(6,'zaguero'));label(c,'LA PARED',1400,960,72,seg(t,.2,.6))
def tanteo(c,t):
    T=RELOJ.t;fondo(c,'#10231B');glow(c,960,560,1000,.3);rrect(c,180,300,1560,640,30,P('ink'));rrect(c,180,300,1560,640,30,P('amber',1,10));w=[(at(7,'primeros')-1.1,at(7,'primeros')+.1),(at(7,'primeros')+.1,at(7,'quince')+.4),(at(7,'desempate')-.1,at(7,'cinco')+.3)]
    for j,(cl,n) in enumerate((('red','ROJOS'),('blue','AZULES'))): rrect(c,220,470+j*225,330,190,18,P(cl));tx(c,n,385,600+j*225,96,'paper',ANTON,align='c')
    for i,(h,a,b,q) in enumerate((('JUEGO 1',15,11,'quince'),('JUEGO 2',9,15,'quince'),('DESEMPATE',5,3,'cinco'))):
        x=760+i*375;k=max(0,min(1,(T-w[i][0])/(w[i][1]-w[i][0])));z=seg(T,w[i][0]-.35,w[i][0]);tx(c,h,x,425,76,'amber',ANTON,max(.25,z),align='c')
        for j,v in enumerate((a,b)): g=k>=1 and v==max(a,b);rrect(c,x-150,470+j*225,300,190,18,P('green' if g else '#23302B'));tx(c,str(int(v*k)),x,630+j*225,170,'paper',ANTON,max(.2,z),align='c')
    label(c,'GANA QUIEN SE LLEVA 2 JUEGOS',120,190,92,u(7,'Gana',.3)*(T<at(7,'quince')-.3));label(c,'A 15 TANTOS',120,190,110,u(7,'quince',.3,-.1),'red');label(c,'DESEMPATE, A 5',1000,190,110,u(7,'cinco',.3,-.2),'red');T>w[2][1] and confeti(c,T-w[2][1],60)
def invierno(c,t):
    T=RELOJ.t;c.save();cam(c,1.12-.02*t,820,640);img(c,FACH);rect(c,0,0,1920,1080,P('#1B2A44',.5));[glow(c,210+i*110,445,80,.35) for i in range(11)];glow(c,760,740,330,.45);rect(c,0,884,1920,200,P('#DCE3E6'));rrect(c,100,282,1320,34,16,P('#F4F6F4'));[gente(c,(200+i*260+t*60),1010+(i%2)*30,1.25,i%6,T*6+i,1) for i in range(5)];r=random.Random(4)
    for i in range(150): v=r.uniform(90,190);x=(r.uniform(0,1960)+30*math.sin(T+i))%1960-20;c.drawCircle(x,(r.uniform(0,1100)+T*v)%1100-10,r.uniform(3,8),P('paper',.85))
    c.restore();label(c,'INVIERNO',1440,330,110,u(8,'invierno'),'blue');label(c,'EL GRAN TORNEO',120,190,100,u(8,'gran'));label(c,'GERNIKA',1440,480,110,u(8,'Gernika',.3,-.1),'red')
def verano(c,t):
    T=RELOJ.t;m=Map(-2.02,43.25,1130+14*t);m.draw(c);c.save();c.translate(1560,215);c.rotate(t*14);[(c.save(),c.rotate(i*30),poly(c,[(100,-13),(158,0),(100,13)],P('amber')),c.restore()) for i in range(12)];c.drawCircle(0,0,84,P('amber'));c.restore();A,B,D=m(MK),m(HOND),m((-1.56,43.482))
    k=seg(T,at(9,'Markina')+.2,at(9,'Hondarribia')+.1);k>0 and flecha(c,[A,((A[0]+B[0])/2,min(A[1],B[1])-110),B],k);k2=seg(T,at(9,'Hondarribia')+.5,at(9,'vascofrancesa')+.1);k2>0 and flecha(c,[B,((B[0]+D[0])/2-50,(B[1]+D[1])/2-50),D],k2)
    m.pin(c,MK,'MARKINA',u(9,'Markina',.3,-.1),'red',-1,70);m.pin(c,HOND,'HONDARRIBIA',u(9,'Hondarribia',.3,-.1),'red',1,70);m.pin(c,(-1.56,43.482),'COSTA VASCOFRANCESA',u(9,'costa',.3,-.1),'green',-1,60);label(c,'VERANO: DE GIRA',120,190,110,u(9,'verano'),'red')
def quiniela(c,t):
    T=RELOJ.t;c.save();cam(c,1.02+.008*t,960,560);img(c,NEGRO);vel(c,.55,'#140F2A');glow(c,860,400,900,.35,'#FF5A78');rrect(c,270,250,1180,330,30,P('#0B0914',.92));rrect(c,270,250,1180,330,30,P('#FFC24A',1,10));[c.drawCircle(270+i*59,250 if q==0 else 580,12,P('#FFF3C4' if (i+int(T*7))%2 else '#8E6330')) for i in range(21) for q in(0,1)];a=u(10,'quiniela',.3,-.35);neon(c,'QUINIELA',860,515,250,'#FF5A78',a*(1 if math.sin(T*21)>-.9 else .45))
    for i in range(8): z=seg(T,at(10,'guiño')+i*.12,at(10,'guiño')+.25+i*.12);x=250+i*200;z>0 and (pelotari(c,x,900,.85*z,30+60*math.sin(T*3+i)**2,['red','blue','amber','#8A5A8C','#46A5B8','#D98E6A','#7A6A4B','#F1E9D6'][i],1),chapa(c,x-62,690,i,.75))
    cabezas(c,1055,24,1.05,T,'#050308',5);c.restore();label(c,'2026: UN GUIÑO A AMÉRICA',120,170,88,u(10,'2026')*(T<at(10,'noches')-.1),'red');label(c,'NOCHES DE QUINIELA',120,170,88,u(10,'noches',.3),'red')
    k=seg(T,at(10,'apuestas')-.3,at(10,'apuestas')+.15);k>0 and boleto(c,1440,800+500*(1-k),1.35,-7,'2 €')
def mujeres(c,t):
    T=RELOJ.t;c.save();cam(c,1.02+.012*t,960,640);img(c,FRONTON);p=t/1.3+.55;ella(c,420,930,1.55,20,'red');ella(c,760,930,1.6,bz(p),'red');ella(c,1210,900,1.45,bz(p+.5),'green',pelo='#8A4B22');ella(c,980,850,1.2,15,'green',pelo='#17110D');bola(c,p,950,560,1690,410,890,19);cabezas(c,1060,24,1,T,'#0B1712',2);c.restore()
    label(c,'DESDE 2023',120,190,110,u(11,'2023'),'red');label(c,'TORNEO DE INVIERNO FEMENINO',120,335,80,u(11,'mujeres'));label(c,'DURANGO',1240,335,110,u(11,'Durango',.3,-.1),'green')
def copa(c,x,y,s):
    if s<=0: return
    c.save();c.translate(x,y);c.scale(s,s);[c.drawArc(skia.Rect.MakeXYWH(q,-240,110,120),0,360,False,P('#C98A2E',1,18)) for q in(-140,30)];q=skia.Path();q.moveTo(-100,-270);q.lineTo(100,-270);q.cubicTo(96,-150,60,-100,0,-96);q.cubicTo(-60,-100,-96,-150,-100,-270);q.close();c.drawPath(q,P('amber'));c.save();c.clipPath(q,True);rect(c,-110,-280,60,200,P('paper',.35));c.restore();rect(c,-16,-100,32,60,P('#C98A2E'));rrect(c,-70,-44,140,44,8,P('ink'));c.restore()
def erika(c,t):
    T=RELOJ.t;fondo(c,'#22362E');glow(c,560,560,760,.45);a=at(12,'tres')-.15;rect(c,0,950,1920,130,P('#1B2B25'));rrect(c,330,900,480,120,12,P('red'));b=abs(math.sin(T*5))*18*(T>a);ella(c,560,905-b,1.6,150+8*math.sin(T*3),'red',1,0,False)
    for i in range(3): k=seg(T,a+i*.22,a+.25+i*.22);copa(c,1060+i*300,850,.95*k*(1.25-.25*k));tx(c,str(i+1),1060+i*300,710,90,'ink',ANTON,k,align='c')
    T>a+.7 and confeti(c,T-a-.7,80);label(c,'ERIKA MUGARTEGI',900,200,104,u(12,'Erika',.3),'red');label(c,'DE MARKINA',900,340,76,u(12,'Markina'));label(c,'3 VECES CAMPEONA',1010,1010,96,u(12,'tres',.3))
def boom(c,t):
    T=RELOJ.t;b=at(13,'boom')-.1;k=seg(T,b,b+.2);c.save();cam(c,1.03+.02*t,960,640);img(c,PLAZA)
    for i in range(7): x=170+i*200;h=abs(math.sin(T*4.4+i*1.1))*26;(ella if i%2 else pelotari)(c,x,1000+(i%2)*30-h,1.0+.14*(i%3),150+20*math.sin(T*4+i),['red','green','blue','amber','#8A5A8C','red','green'][i],1,0,**({'conc':False}))
    c.restore()
    if k>0: c.save();c.translate(960,610);z=1.7-.7*k+.02*math.sin(T*20);c.scale(z,z);c.rotate(-5);[(c.save(),c.rotate(i*22.5),poly(c,[(0,-120),(560,0),(0,120)],P('amber')),c.restore()) for i in range(16)];c.drawCircle(0,0,330,P('red'));tx(c,'BOOM',0,95,270,'paper',ANTON,align='c');c.restore()
    label(c,'FEDERACIÓN DE BIZKAIA:',120,170,84,u(13,'Federación'))
def miami26(c,t):
    T=RELOJ.t;r0=at(14,'reabrió')-.1;on=0 if T<r0 else (1 if T>r0+.5 or int((T-r0)*14)%2 else 0);c.save();cam(c,1.02+.012*t,960,760);img(c,MIAMIN);edificio(c,960,960,1.4,on,'JAI ALAI' if T<r0 else '¡ABIERTO!');glow(c,960,720,900,.22*on,'#FF5A78');palmera(c,150,1010,2,t=t);palmera(c,1780,1010,2.1,t=t+2);on and [gente(c,(80+i*320+t*80)%2100-100,1060,.95,i,t*7+i,1) for i in range(6)];on or vel(c,.35);c.restore();label(c,'2026: MIAMI REABRE',120,190,110,u(14,'reabrió',.3,-.1),'red');label(c,'CON OTRO NOMBRE',120,340,84,u(14,'nombre',.3,-.2))
def pregunta(c,t):
    T=RELOJ.t;c.drawPaint(P('#7E241E'));z=1-.92*seg(T,at(15,'sigue')-.2,at(15,'rápida')+.3)
    for i in range(26): r=random.Random(i);y=r.uniform(0,1080);x=(r.uniform(0,2600)-t*2600)%2700-400;rect(c,x,y,r.uniform(160,420),6,P('paper',.2))
    x=760+30*math.sin(t*3);estela(c,x,520,150,900,'amber');pelota(c,x,520,150,t*700);a=u(15,'sigue',.5);c.drawCircle(1460,520,160*a,P('ink'));tx(c,'?',1460,618,260,'amber',ANTON,a,align='c');label(c,'LA PREGUNTA DEL PRINCIPIO',120,190,84,u(15,'pregunta'));label(c,'¿SIGUE SIENDO LA MÁS RÁPIDA?',420,940,96,u(15,'sigue'),'red')
def golfista(c,x,y,s,a,cl='blue',dirn=1):                # a: angulo del palo (0 en la bola, negativo atras)
    c.save();c.translate(x,y);c.scale(s*dirn,s);linea_(c,[(-10,-142),(-26,-74),(-34,-8)],'#5B5648',32);linea_(c,[(8,-142),(28,-74),(34,-8)],'#6E6A5A',34);rrect(c,-54,-16,50,17,8,P('paper'));rrect(c,16,-16,54,17,8,P('paper'));q=skia.Path();q.moveTo(-34,-236);q.cubicTo(-20,-250,24,-250,34,-234);q.lineTo(28,-136);q.lineTo(-28,-136);q.close();c.drawPath(q,P(cl));rect(c,-29,-148,58,14,P('#23231F'));rect(c,-9,-262,20,24,P('#C98F68'));c.drawCircle(3,-280,27,P('#DDA57C'));q=skia.Path();q.moveTo(-26,-284);q.cubicTo(-24,-322,30,-322,31,-286);q.lineTo(58,-282);q.lineTo(58,-276);q.lineTo(-26,-280);q.close();c.drawPath(q,P('paper'))
    b=R(a*.72);hx,hy=6+math.sin(b)*82,-220+math.cos(b)*82;d=R(a);ex,ey=hx+math.sin(d)*138+16*0,hy+math.cos(d)*132;linea_(c,[(hx,hy),(ex,ey)],'#C9C8BE',7);c.drawCircle(ex,ey,15,P('ink'));linea_(c,[(-16,-222),(hx,hy)],'#C98F68',17);linea_(c,[(16,-222),(hx,hy)],'#DDA57C',19);linea_(c,[(14,-226),(lz(16,hx,.4),lz(-222,hy,.4))],cl,26);c.restore()
def swing(d): return -165*seg(d,-1.1,-.3) if d<-.12 else lz(-165,190,seg(d,-.12,.22))
def _cg(c):
    grad(c,'#8FC0CC','#EAF0DC',0,760);poly(c,[(0,760),(0,560),(400,470),(900,610),(1400,480),(1920,600),(1920,800)],P('hill2'));rect(c,0,730,1920,350,P('#6FA05A'));poly(c,[(0,1080),(0,900),(1300,740),(1500,740),(1920,1000),(1920,1080)],P('#83B66B'));[(oval(c,x-70,700-h,140,h,P('#3F6B43')),rect(c,x-8,700,16,40,P('wood'))) for x,h in((120,190),(300,150),(1710,170),(1850,210))];oval(c,1120,775,240,40,P('#E9DFC3'))
CAMPO=cache(_cg)
def golf328(c,t):
    T=RELOJ.t;L=at(16,'lanzó');d=T-L;c.save();cam(c,1.02+.012*t,700,760);img(c,CAMPO);golfista(c,320,1000,1.9,swing(d));q=max(0,d-.02)
    if q<=0: rect(c,386,982,8,18,P('red'));golf(c,390,972,15)
    else: x,y=390+2300*q,972-1150*q+260*q*q;estela(c,x,y,20,420,ang=-24);golf(c,x,y,20)
    c.restore();label(c,'2007',120,260,190,u(16,'2007',.3)*(T<at(16,'328')-.1),'red');a=at(16,'328')-.1
    if T>a: vel(c,.45*seg(T,a,a+.3));cuenta(c,328,seg(T,a,a+.9),'KILÓMETROS POR HORA · GOLF')
def duelo(c,t):
    T=RELOJ.t;L=at(17,'cara');d=T-L-.5;c.save();q=skia.Path();q.addPoly([skia.Point(0,0),skia.Point(1040,0),skia.Point(880,1080),skia.Point(0,1080)],True);c.save();c.clipPath(q,True);img(c,CAMPO);golfista(c,430,960,2.0,swing(d));0<d<.6 and golf(c,505+1900*d,935-900*d,20);d<=0 and golf(c,505,938,16);c.restore()
    q=skia.Path();q.addPoly([skia.Point(1040,0),skia.Point(1920,0),skia.Point(1920,1080),skia.Point(880,1080)],True);c.save();c.clipPath(q,True);img(c,FRONTON);br=-30-70*seg(d,-1.3,-.2) if d<-.15 else lz(-100,120,seg(d,-.15,.15));pelotari(c,1230,960,2.0,br,'red',1,0,None,0,True,12);0<d<.4 and pelota(c,1420+1300*d,560-200*d,22);c.restore();c.drawLine(1045,-10,877,1090,P('paper',1,18));c.restore()
    a=u(17,'cara',.3,-.1);a>0 and (c.drawCircle(960,540,120*a,P('ink')),tx(c,'VS',960,592,140,'amber',ANTON,a,align='c'));label(c,'HONDARRIBIA, 2010',120,190,110,u(17,'Hondarribia',.3,-.1),'red');label(c,'GOLF',150,1010,104,u(17,'golf'));label(c,'CESTA',1500,1010,104,u(17,'cesta',.3,-.1))
def reloj_(c,x,y,r,v,cl):                                # velocimetro de 0 a 300
    c.drawCircle(x,y,r+22,P('ink'));c.drawCircle(x,y,r,P('paper'));c.drawArc(skia.Rect.MakeXYWH(x-r+28,y-r+28,2*r-56,2*r-56),150,240*v/300,False,P(cl,1,30))
    for i in range(7): a=R(150+i*40);c.drawLine(x+math.cos(a)*(r-58),y+math.sin(a)*(r-58),x+math.cos(a)*(r-86),y+math.sin(a)*(r-86),P('ink',1,8));tx(c,str(i*50),x+math.cos(a)*(r-124),y+math.sin(a)*(r-124)+14,40,'ink',ANTON,.7,align='c')
    a=R(150+240*v/300);linea_(c,[(x,y),(x+math.cos(a)*(r-70),y+math.sin(a)*(r-70))],'ink',13);c.drawCircle(x,y,26,P('ink'));tx(c,str(int(round(v))),x,y+r-34,130,cl,ANTON,align='c')
def cifras(c,t):
    T=RELOJ.t;fondo(c,'#E3D8BC');a,b=at(18,'244'),at(18,'243');v1=244*seg(T,a-.5,a+.7);v2=243*seg(T,b-.5,b+.7);tr=lambda v,q:v+(2.2*math.sin(T*23)*(1-seg(T,q,q+.9)) if v>5 else 0);k=seg(T,at(19)-.1,at(19,'solo'))
    reloj_(c,500,560,270,max(0,tr(v1,a+.7)) if T<a+1.6 else 244,'green');reloj_(c,1420,560,270,max(0,tr(v2,b+.7)) if T<b+1.6 else 243,'red');golf(c,500,190,58);pelota(c,1420,190,62,T*60);label(c,'TXEMA OLAZABAL',500-ancho('TXEMA OLAZABAL',84)/2,980,84,u(18,'Txema',.3),'green');label(c,'IMANOL LÓPEZ',1420-ancho('IMANOL LÓPEZ',84)/2,980,84,u(18,'Imanol',.3),'red')
    if k>0: z=1.5-.5*k;c.save();c.translate(960,560);c.scale(z,z);c.drawCircle(0,0,190,P('ink',k));tx(c,'1',0,55,240,'amber',ANTON,k,align='c');tx(c,'KM/H',0,130,76,'paper',ANTON,k,align='c');c.restore();label(c,'PERDIÓ POR',960-ancho('PERDIÓ POR',90)/2,320,90,k)
def retirada(c,t):
    T=RELOJ.t;g=at(20,'mismo')-.3;d=at(20,'debutado')-.2;k=seg(T,g,g+.5);c.save();cam(c,1.02+.01*t,960,700);img(c,NEGRO);vel(c,.5);poly(c,[(1170,-20),(1330,-20),(1610,960),(890,960)],P('#FFF3C4',.15));oval(c,890,870,720,130,P('#FFF3C4',.22));pel(c,1250,945,1.6,cesta,140+9*math.sin(T*4),'red',1,0,0)
    if k>0: x=lz(-150,480,k);oval(c,x-190,890,400,90,P('#FFF3C4',.16*k));c.saveLayerAlpha(None,int(255*(.35+.65*seg(T,d-.2,d+.2))));pel(c,x,945,1.45,cesta,70+20*math.sin(T*3),'#8D8D86',1,T*8 if k<1 else 0,0);c.restore()
    for q,(y,n,z,cl) in enumerate(((1010,26,1,'#0B1712'),(1090,20,1.25,'#050B09'))): cabezas(c,y,n,z,T+q,cl,2+q*2)
    c.restore();label(c,'FEBRERO DE 2026: SE RETIRA',120,190,96,u(20,'retiró'),'red');label(c,'AQUÍ DEBUTÓ',120,400,84,u(20,'debutado',.3,-.1));label(c,'GERNIKA',120,540,110,u(20,'Gernika',.3,-.1),'red')
def podio(c,t):
    T=RELOJ.t;fondo(c,'#22362E');glow(c,960,480,900,.4);n=u(21,'no',.25,-.05);rrect(c,520,560,440,520,14,P('amber'));rrect(c,960,690,440,390,14,P('stone'));rrect(c,520,560,440,40,14,P('paper',.35));rrect(c,960,690,440,40,14,P('paper',.35));tx(c,'1',740,860,260,'ink',ANTON,align='c');tx(c,'2',1180,950,220,'ink',ANTON,align='c');b=abs(math.sin(T*4))*26;golf(c,740,430-b,125);j=seg(t,0,.5);pelota(c,1180,lz(430,560,j),130,T*20);label(c,'NO',120,330,240,n,'red');label(c,'YA NO ES LA MÁS RÁPIDA',120,190+850-20,104,u(21,'más',.3,-.15))
def seva(c,t):
    T=RELOJ.t;g=at(22,'va');z=seg(T,g-.5,g+1.6);c.save();cam(c,1.02+.05*t,1100,520);img(c,CAMPO);golfista(c,420,1010,1.6,190);x=lz(560,1420,z);y=880-560*math.sin(z*1.9)+0;r=lz(28,5,z);[c.drawCircle(lz(560,1420,i/26*z),880-560*math.sin(i/26*z*1.9),5,P('paper',.7)) for i in range(26)];golf(c,x,y,r);c.restore();label(c,'LA DE GOLF SE VA',120,190,104,u(22,'va',.3,-.1));label(c,'NADIE LA ESPERA',1130,1010,92,u(22,'nadie',.3))
def vuelve(c,t):
    T=RELOJ.t;h=at(23,'golpea')+.05;v=at(23,'vuelve');e=at(23,'atraparla')+.1;c.save();cam(c,1.03+.012*t,1000,700);img(c,FRONTON);br=lz(130,118,seg(T,e-.1,e+.3)) if T>h else lz(-60,130,seg(t,0,.2));H=pelotari(c,560,950,1.8,br,'red',1,0,None,0,True,14);q=punta(H,1.8,br);W=(1700,430);B=(1180,900)
    if T<h: f=max(0,min(1,(T-at(23)+.2)/(h-at(23)+.2)));x,y=lz(q[0],W[0],f),lz(q[1],W[1],f)-60*math.sin(f*3.14);estela(c,x,y,26,240,ang=6)
    elif T<v+.35: f=(T-h)/(v+.35-h);x,y=lz(W[0],B[0],f),lz(W[1],B[1],f*f)
    elif T<e: f=(T-v-.35)/(e-v-.35);x,y=lz(B[0],q[0],f),lz(B[1],q[1],f)-330*math.sin(f*3.14)
    else: x,y=q
    pelota(c,x,y,27,T*420*(T<e));0<T-h<.4 and flash(c,*W,(T-h)/.4,130);T>e and T-e<.4 and flash(c,x,y,(T-e)/.4,90);c.restore();label(c,'GOLPEA…',1180,220,100,u(23,'golpea',.25)*(T<v-.05));label(c,'…Y VUELVE',1180,220,100,u(23,'vuelve',.25),'red');label(c,'ALGUIEN TIENE QUE ATRAPARLA',120,1010,88,u(23,'alguien'))
def tarde(c): img(c,PLAZA);rect(c,0,0,1920,1080,P('#E8803A',.22));glow(c,420,360,760,.5,'#FFD98A')
TARDE=cache(tarde)
def leccion(c,t):
    c.save();cam(c,1.25-.03*t,760,760);img(c,TARDE);k=seg(t,.5,1.5);pel(c,620,1000,1.75,nada,75,'#3C4A5A',1);pelotari(c,1010,1000,1.15,20,'red',-1,0,None,0,False) if 0 else pel(c,1010,1000,1.15,nada,lz(40,120,k),'red',-1,0,0);cesta(c,lz(775,925,k),lz(700,760,k),1.05,12);c.restore();label(c,'LA LECCIÓN DEL JAI ALAI',120,190,96,u(24,'lección',.3))
def lejos(c,t):
    T=RELOJ.t;S=15.5;p=lambda q:(1010+(q[0]+38)*S,470-(q[1]-34)*S);a,b,d=at(25,'lejos'),at(25,'brilló'),at(25,'apaga');k=seg(T,at(25)-.1,b-.1);o=1-.85*seg(T,d-.5,d+.4);c.drawPaint(P('sea'));[c.drawLine(0,60+i*95,1920,60+i*95,P('paper',.05,3)) for i in range(12)];c.save();cam(c,1.02+.02*t,800,520)
    for g in(SAM,AFR,EUR,USA): v=[p(q) for q in g];c.save();c.translate(7,12);poly(c,v,P('ink',.25));c.restore();poly(c,v,P('#D9CDAF'));poly(c,v,P('#8E7F5C',1,5))
    A,B=p(GK),p(MIAMI);Q=lambda f:(lz(A[0],B[0],f),lz(A[1],B[1],f)-230*math.sin(f*3.14));[c.drawCircle(*Q(i/40),6,P('red')) for i in range(41) if i/40<=k];c.drawCircle(*A,16,P('red'));vel(c,.62*(1-o));g=seg(T,b-.15,b+.25);x,y=Q(k)
    if g>0:
        glow(c,x,y,420*g,.85*o,'amber');c.save();c.translate(x,y);c.rotate(T*25);[(c.save(),c.rotate(i*36),poly(c,[(70,-12),(70+130*g*o,0),(70,12)],P('amber',o)),c.restore()) for i in range(10)];c.restore()
    pelota(c,x,y,lz(26,50,g),T*200*(k<1));c.drawCircle(x,y,lz(26,50,g),P('ink',.6*(1-o)));c.restore();label(c,'LEJOS',120,200,110,u(25,'lejos')*(T<b-.05));label(c,'BRILLÓ',120,200,110,u(25,'brilló',.25)*(T<d-.3),'amber','ink');label(c,'CASI SE APAGA',120,200,110,u(25,'casi',.25,-.05))
def casa_(c,t):
    T=RELOJ.t;v=at(26,'volvió')+.15;w=at(26)-.25;c.save();cam(c,1.02+.014*t,860,760);img(c,TARDE);C=[150,300,440];[gente(c,x,935+(i%2)*14,1.05,i+1,0,1,None,.8*seg(T,v,v+.3)) for i,x in enumerate(C)];br=128+5*math.sin(T*2)*(T<w);H=pel(c,800,1000,1.95,cesta,br,'red',1,0,1);q=punta(H,1.95,br);W=(1690,420)
    if T>w: f=min(1,(T-w)/(v-w));x,y=lz(W[0],q[0],f),lz(W[1],q[1],f)-150*math.sin(f*3.14);f<1 and estela(c,x,y,28,200,ang=180);pelota(c,x,y,30,T*400*(f<1));0<T-w<.35 and flash(c,*W,(T-w)/.35,130);0<T-v<.45 and flash(c,x,y,(T-v)/.45,110)
    c.restore();T>v and confeti(c,T-v,70);label(c,'EN CASA, SIEMPRE ALGUIEN',120,190,92,u(25,'casa',.3)*(T<w));label(c,'LA PELOTA SIEMPRE VUELVE',120,190,104,seg(T,w+.3,w+.6),'red')
def viaje(c,t): (lejos if RELOJ.t<at(25,'pero')-.05 else lambda c,t:casa_(c,RELOJ.t-at(25,'pero')))(c,t)
def fin(c,t): casa_(c,RELOJ.t-at(25,'pero'))
SC=[(vecinosno,1),(rehab,3),(final26,4),(cenital,5),(tanteo,7),(invierno,8),(verano,9),(quiniela,10),(mujeres,11),(erika,12),(boom,13),(miami26,14),(pregunta,15),(golf328,16),(duelo,17),(cifras,18),(retirada,20),(podio,21),(seva,22),(vuelve,23),(leccion,24),(viaje,25),(fin,26)]
MUS=[(1,'sereno'),(3,'alegre'),(5,'curioso'),(8,'alegre'),(15,'misterio'),(16,'curioso'),(20,'sereno'),(21,'curioso'),(24,'sereno')]
SON=[('wood',(1,'que no')),('ding',(2,'salvó')),('swish',(3,'rehabilitaron')),('bell',(4,'llenaron')),('pop',(6,'delantero')),('pop',(6,'zaguero')),('pop',(7,'quince')),('ding',(7,'cinco')),('bell',(8,'Gernika')),('pop',(9,'Markina')),('pop',(9,'Hondarribia')),('pop',(9,'costa')),('ding',(10,'quiniela')),('pop',(10,'apuestas')),('txala',11,-.2,.05),('ding',(12,'tres')),('boom',(13,'boom'),0,.2),('ding',(14,'reabrió')),('swish',(15,'sigue')),('swish',(16,'lanzó')),('wood',(17,'cara'),.5),('pop',(18,'244')),('pop',(18,'243')),('wood',(19,'solo')),('bell',(20,'retiró')),('wood',(21,'no')),('swish',(22,'va')),('wood',(23,'golpea')),('swish',(25,'lejos')),('ding',(25,'brilló')),('wood',26,-.25),('ding',(26,'volvió'),.15)]

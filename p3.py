from jai import *
from p2 import pel,PLAZA,cestaK,chica,bola,bz,mano,guante,nada,lz,SAM,AFR,EUR
MK=(-2.5,43.27);GK=(-2.68,43.315)
def no(c,x,y,r,a,cl='red'):                              # señal de prohibido
    if a<=0: return
    c.save();c.translate(x,y);z=1.6-.6*ease(a);c.scale(z,z);c.drawCircle(0,0,r,P(cl,min(1,a*2),r*.2));d=r*.7;c.drawLine(-d,-d,d,d,P(cl,min(1,a*2),r*.2));c.restore()
def _mu(c):                                              # muralla de Markina
    img(c,PRADO);rect(c,0,860,1920,220,P('#C9B48A'))
    for i in range(6): x=60+i*190;rect(c,x,430+(i%3)*24,150,200,P('wall'));poly(c,[(x-16,434+(i%3)*24),(x+75,360+(i%3)*24),(x+166,434+(i%3)*24)],P('roof' if i%2 else 'roof2'))
    rect(c,0,560,1290,310,P('stone2'));[rect(c,i*92,524,54,40,P('stone2')) for i in range(14)]
    for j in range(5): c.drawLine(0,610+j*56,1290,610+j*56,P('ink',.12,4));[c.drawLine(i*130+(j%2)*60,610+j*56-54,i*130+(j%2)*60,610+j*56,P('ink',.12,4)) for i in range(11)]
    q=[(1280,340),(1920,170),(1920,1030),(1280,870)];poly(c,q,P('stone'));T=lambda x:340-(x-1280)*.266
    for i in range(6): x=1290+i*112;poly(c,[(x,T(x)+4),(x,T(x)-58),(x+66,T(x+66)-62),(x+66,T(x+66)+4)],P('stone'))
    p=skia.Path();p.moveTo(*q[0]);[p.lineTo(*z) for z in q[1:]];p.close();c.save();c.clipPath(p,True)
    for j in range(1,9): c.drawLine(1280,340+j*59,1920,170+j*96,P('stone2',1,5));[c.drawLine(1290+n*108+(j%2)*50,337+j*59-n*20+n*j*6,1290+n*108+(j%2)*50,337+j*59-n*20+n*j*6-56-n*5,P('stone2',1,5)) for n in range(6)]
    c.restore();rect(c,1200,300,120,575,P('stone2'));rect(c,1186,280,148,40,P('stone'));[rect(c,1186+i*56,246,36,38,P('stone')) for i in range(3)];rect(c,1248,440,18,74,P('ink',.7));rect(c,0,860,1920,14,P('ink',.12))
MURA=cache(_mu)
def _ne(c):                                              # cancha de Gernika: marmol negro
    img(c,FRONTON);r=random.Random(4);rect(c,0,150,1610,640,P('#17191B'))
    for i in range(9): c.drawLine(i*190,150,i*190,790,P('#34383B',1,3))
    for i in range(3): c.drawLine(0,310+i*160,1610,310+i*160,P('#34383B',1,3))
    f=[(1610,130),(1920,40),(1920,960),(1610,790)];poly(c,f,P('#0F1112'))
    for i in range(46):
        x,y=r.uniform(0,1560),r.uniform(160,760);linea_(c,[(x,y),(x+r.uniform(10,40),y+r.uniform(-20,20)),(x+r.uniform(50,100),y+r.uniform(-30,30))],'#8C9296',2,.45)
    for i in range(10): x=1500-i*158;c.drawLine(x,150,x,790,P('#EFE7D2',.55,5));text(c,str(i+1),x-14,762,34,'#EFE7D2',ANTON,.8,align='r')
    for i in range(1,6): c.drawLine(1610,130+i*110,1920,40+i*153,P('#34383B',1,3))
    poly(c,[(1610,690),(1920,815),(1920,836),(1610,706)],P('red'));rect(c,0,146,1610,8,P('red'))
NEGRO=cache(_ne)
def muralla(c,t):
    T=RELOJ.t;d=at(1,'pelota')-.25
    if T<d:
        m=Map(-2.6,43.2,600+40*t);m.draw(c);m.pin(c,'BILBAO','BILBAO',.9,'green',-1,46);m.pin(c,MK,'MARKINA',u(1,'Markina',.35,-.15),'red',1,96)
    else:
        z=T-d;c.save();cam(c,1.02+.015*z,1200,700);img(c,MURA);p=z/1.35+.62;vecino(c,240,940,1.05,2,0,1);vecino(c,400,935,1.05,4,0,1,1);pel(c,800,985,1.7,mano,bz(p),'#3C4A5A');bola(c,p,980,600,1560,520,970,20);c.restore()
        label(c,'CONTRA LA MURALLA',120,190,96,u(1,'muralla',.3,-.25),'red')
def plano(c,t):
    T=RELOJ.t;img(c,DESK);c.save();cam(c,1.02+.012*t,960,560);carta(c,1180,560,1180,900,2)
    X,Y=590,450;oval(c,X-400,Y-300,800,600,P('#E3D5AE'));r=random.Random(8)
    for i in range(3): rect(c,X-310,Y-170+i*140,620,20,P('#C9B48A'))
    for j in range(4):
        for i in range(10): 
            x,y=X-300+i*62,Y-225+j*140
            if ((x+24-X)/360)**2+((y+22-Y)/265)**2<1: rect(c,x,y,46,42,P(['roof','roof2','wall'][r.randrange(3)]))
    c.drawOval(skia.Rect.MakeXYWH(X-400,Y-300,800,600),P('stone2',1,30));c.drawOval(skia.Rect.MakeXYWH(X-400,Y-300,800,600),P('stone',1,14))
    for i in range(10): a=R(i*36+10);c.drawCircle(X+400*math.cos(a),Y+300*math.sin(a),27,P('stone2'));c.drawCircle(X+400*math.cos(a),Y+300*math.sin(a),17,P('stone'))
    k=seg(T,at(2,'aprovechaba')-.2,at(2,'aprovechaba')+.6)
    if k>0: c.drawArc(skia.Rect.MakeXYWH(X-400,Y-300,800,600),148,64*k,False,P('red',1,34))
    b=abs(math.sin(t*3.2));k>.5 and pelota(c,X-520+95*b,Y+30*math.sin(t*1.6),19,t*200);c.restore()
    label(c,'EL PRIMER FRONTÓN',90,190,72,u(2,'primer'));label(c,'1702',90,440,220,u(2,'1702'),'red');label(c,'EL MURO DE LA VILLA',90,960,72,u(2,'muro'))
def mayor(c,t):
    T=RELOJ.t;h=at(3,'hoy')-.2;k=seg(T,h-.15,h+.2)
    if k<1:
        c.save();g=seg(T,at(3,'grande')-.5,at(3,'grande')+.3);cam(c,1.22-.2*g,1700,600);img(c,PLAZA);p=t/1.35+.5;[vecino(c,150+i*150,925,1,i,0,1,i%2) for i in range(4)];pel(c,1010,1000,1.55,guante,bz(p),'#7A6A4B');bola(c,p,1190,650,1660,480,980,20);c.restore();label(c,'1798',120,260,190,u(3,'1798'),'red');label(c,'OTRO, MÁS GRANDE',120,410,76,u(3,'grande'))
    if k>0:
        c.saveLayerAlpha(None,int(255*k));img(c,FRONTON);p=(T-h)/1.1+.45;cabezas(c,1010,22,1,T);pelotari(c,760,930,1.5,bz(p),'red');pelotari(c,1300,900,1.35,20,'blue');bola(c,p,930,590,1700,430,900,17);c.restore();label(c,'HOY, EN EL MISMO SITIO',120,240,96,u(3,'hoy',.5,.1),'red')
def piedra(c,t):
    T=RELOJ.t;d=at(4,'lanzar')-.25
    if T<d:
        c.save();cam(c,1.04+.02*t,960,560);img(c,PARED);rrect(c,474,236,1000,660,30,P('ink',.4));rrect(c,450,210,1000,660,30,P('#9A968A'));rrect(c,474,234,952,612,20,P('#B9B4A5'));r=random.Random(6)
        for j in range(5):                               # letras talladas, ilegibles a proposito
            x=540
            while x<1320: w=r.uniform(26,60);[c.drawLine(x+q,330+j*100,x+q+r.uniform(-12,12),385+j*100,P('#6F6B60',1,8)) for q in(0,w*.5)];c.drawLine(x,357+j*100,x+w*.5,357+j*100,P('#6F6B60',1,7));x+=w+r.choice((14,14,44))
        glow(c,500+500*seg(t,0,2.5),420,520,.22,'paper');c.restore();label(c,'UNA PIEDRA GRABADA',120,170,76,u(4,'piedra'));no(c,1500,790,150,u(4,'prohibía'));label(c,'PROHIBIDO',1180,1010,100,u(4,'prohibía'),'red')
    else:
        z=T-d;fondo(c);rect(c,0,860,1920,220,P('#B99F70'));rect(c,1560,240,150,620,P('stone2'));rect(c,1560,240,40,620,P('stone'))
        f=seg(T,at(4,'pelota')-.2,at(4,'contra')+.4);pel(c,430,900,2,mano,-60+170*seg(T,at(4,'pelota')-.4,at(4,'pelota')),'#3C4A5A');x=lz(640,1540,f);y=lambda q:lz(500,470,q)-110*math.sin(q*3.14)
        for i in range(24):
            if i/24<f: c.drawCircle(lz(640,1540,i/24),y(i/24),8,P('ink',.5))
        pelota(c,x,y(f),30,z*300);no(c,1100,480,190,u(4,'pared'));label(c,'CONTRA LA PARED DEL FONDO',120,180,84,u(4,'contra'));label(c,'LA PARED',1500,970,70,u(4,'pared'),'red')
def deporte(c,t):
    T=RELOJ.t;c.save();cam(c,1.05+.03*t,1500,600);img(c,FRONTON);p=t/1.2+.02;pelotari(c,620,940,1.7,bz(p),'red');bola(c,p,820,560,1690,400,900,20);f=(T-at(5,'justo'))/.7
    c.restore();r=random.Random(3)
    if f<0: no(c,960,520,230,1)
    elif f<1:
        for i in range(16): a=i/16*6.28;q=230+700*f;X,Y=960+math.cos(a)*q,520+math.sin(a)*q+300*f*f;c.save();c.translate(X,Y);c.rotate(i*23+f*300);rrect(c,-44,-18,88,36,6,P('red',1-f));c.restore()
    label(c,'JUSTO ESO',120,200,120,u(5,'justo'),'red');label(c,'SERÍA EL DEPORTE',120,360,84,u(5,'deporte',.3,-.3))
def estreno(c,t):
    p=t/1.45+.55;c.save();cam(c,1.1-.012*t,900,760);img(c,PLAZA);[vecino(c,70+i*118,905+(i%2)*14,.95,i,0,1,i%2) for i in range(6)];h=pel(c,960,1000,1.75,cesta,bz(p),'red',cang=0);pel(c,620,985,1.5,cesta,bz(p+.5),'#3C4A5A');bola(c,p,1190,600,1660,430,980,20);c.restore()
    label(c,'FINALES DEL SIGLO XIX',120,170,76,u(6,'finales'));label(c,'LLEGA LA CESTA GRANDE',120,320,92,u(6,'cesta'),'red')
def reparar(c,t):
    T=RELOJ.t;a0=at(7,'afición');k=seg(T,a0,a0+1.7);grad(c,mix('#4B4F55','#9CC3CC',k),mix('#8C857A','#F1E4C4',k),0,860);poly(c,[(0,860),(0,640),(420,540),(900,660),(1500,520),(1920,640),(1920,860)],P(mix('#45484A','#7F9466',k)));rect(c,0,850,1920,230,P(mix('#6E675A','#C9B48A',k)));r=random.Random(12);n=0
    for j in range(7):
        for i in range(12):
            x,y=510+i*78+(j%2)*0,300+j*79;miss=j<2+3.2*abs(math.sin(i*.75+.6)) and not(j>4);cl=['stone','#A7A294','#9A968A'][r.randrange(3)];w1=r.uniform(0,1);sx=r.uniform(300,1600)
            if miss:
                q=seg(k,.75*(6-j)/6+.1*w1,.75*(6-j)/6+.1*w1+.18);X=lz(sx,x,q);Y=lz(870+r.uniform(0,110),y,q)-160*math.sin(q*3.14);c.save();c.translate(X+38,Y+38);c.rotate((1-q)*(w1*80-40));rect(c,-37,-37,74,74,P(cl));rect(c,-37,24,74,13,P('ink',.15));c.restore()
            else: rect(c,x+1,y+1,74,74,P(cl));rect(c,x+1,y+62,74,13,P('ink',.15))
    if k<.6: smoke(c,1250,840,t,1.2,'#2b2b2e',.35*(1-k/.6))
    for i in range(5): e=seg(T,a0-.3,a0+.5);gente(c,[130,290,430,1540,1740][i]+(-500 if i<3 else 500)*(1-e),1000+(i%2)*24,1.35,(i+4)%6 if i%2 else 4-i,T*7*(e<1) or 0,1 if i<3 else -1,None,.6)
    label(c,'LA GUERRA CIVIL LO DAÑÓ',120,170,76,u(7,'Guerra')*(T<a0-.05));label(c,'LA AFICIÓN LO LEVANTÓ',120,170,84,u(7,'afición'),'red')
def cantera(c,t):
    T=RELOJ.t;c.save();cam(c,1.02+.012*t,960,600);img(c,PARED);vel(c,.2);rect(c,0,880,1920,200,P('#C9A877'));rrect(c,690,250,540,640,20,P('ink'));rrect(c,715,275,490,615,12,P('#F3DFA8'));glow(c,960,600,700,.55);C=['red','green','blue','#7A6A4B','#8A5A8C','#3C4A5A']
    for i in reversed(range(6)):                         # salen de la puerta, uno detras de otro
        q=seg(T,at(8,'aquella')-.6+i*.42,at(8,'aquella')+.6+i*.42)
        if q>0: X=[390,1540,560,1370,730,1200][i];pelotari(c,lz(960,X,q),lz(880,1010+(i%2)*20,q),lz(.9,1.5,q),165+8*math.sin(T*3+i) if q>=1 else 20,C[i],1 if X>960 else -1,T*8 if q<1 else 0,conc=False)
    c.restore();label(c,'DESDE 1955',120,190,110,u(8,'1955'),'red');a=u(8,'apodo',.3,-.35);label(c,'¿UN APODO?',700,190,110,a)
def uni(c,t):
    grad(c,'#8FB7C4','#F1E4C4',0,880);glow(c,960,420,900,.35);rect(c,0,900,1920,180,P('#C9B48A'));c.save();cam(c,1+.03*t,960,640)
    for i in range(4): rect(c,330-i*36,820+i*34,1260+i*72,36,P('stone' if i%2 else 'paper'))
    rect(c,390,430,1140,392,P('#CDBE9C'));rrect(c,860,560,200,262,10,P('#3B2A20'));poly(c,[(330,330),(960,110),(1590,330)],P('#E7D9BE'));poly(c,[(420,312),(960,128),(1500,312)],P('#B4503F'));cesta(c,900,300,.52,-34,-1);cesta(c,1020,300,.52,-34,1);pelota(c,960,238,46);rect(c,330,328,1260,106,P('#E7D9BE'));rect(c,330,424,1260,14,P('ink',.2))
    if RELOJ.texto: text(c,'UNIVERSIDAD DE LA PELOTA',960,410,78,'red',ANTON,seg(t,0,.25),align='c')
    for i in range(6): x=410+i*204;rect(c,x,438,78,382,P('paper'));rect(c,x+52,438,26,382,P('ink',.13));rect(c,x-12,438,102,22,P('stone'));rect(c,x-12,800,102,22,P('stone'))
    c.restore();[pelotari(c,x,1040,1.05,25,cl,d,t*7+i,conc=False) for i,(x,cl,d) in enumerate(((180+t*90,'red',1),(1740-t*90,'green',-1)))]
def titulos(c,t):
    fondo(c,'#22362E');T=RELOJ.t;d=at(10,'daba',) if 0 else at(10,'cestas')-.35;k=seg(T,d-.2,d+.2)
    if k<1: c.save();c.translate(-1500*k,0);carta(c,960,540,960,620,-3);rect(c,30,30,900,560,P('#B98A4B',1,10));escribe(c,150,250,660,4,1);c.drawCircle(760,480,62,P('red'));poly(c,[(730,520),(790,520),(806,610),(760,580),(714,610)],P('red'));RELOJ.texto and text(c,'TÍTULO',480,170,110,'ink',SERIF,align='c');c.restore();cruz(c,960,540,270,u(10,'títulos'));c.restore()
    if k>0: glow(c,960,560,850,.55*k);c.save();c.translate(1500*(1-k),0);[cesta(c,x,890,s,-6+5*math.sin(t*2+i)) for i,(x,s) in enumerate(((330,2),(1450,2),(850,2.9)))];poly(c,[(810,930),(900,930),(925,1060),(855,1010),(790,1060)],P('red'));c.restore();label(c,'DABA CESTAS',120,190,120,u(10,'cestas'),'red')
def camino(c,t):
    T=RELOJ.t;m=Map(-2.6,43.29,2300+90*t);m.draw(c);m.pin(c,MK,'MARKINA',1,'green',1,64);k=seg(T,at(11,'pocos')-.1,at(11,'Gernika')+.1);A,B=m(MK),m(GK);flecha(c,[A,((A[0]+B[0])/2,min(A[1],B[1])-130),B],k);m.pin(c,GK,'GERNIKA',u(11,'Gernika'),'red',-1,92);v=u(11,'dura',.7);vel(c,.35*v)
def asfalto(c,t):
    T=RELOJ.t;k=seg(T,at(12,'suelo')-.3,at(12,'asfalto')+.3);c.save();cam(c,1.08-.008*t,960,760);img(c,FRONTON)
    p=skia.Path();[(p.moveTo if i==0 else p.lineTo)(*q) for i,q in enumerate(((0,790),(1610,790),(1920,960),(1920,1080),(0,1080)))];p.close();c.save();c.clipPath(p,True);e=1980*k;rect(c,0,780,e,320,P('#3E4144'));r=random.Random(2)
    for i in range(420):
        x,y=r.uniform(0,1920),r.uniform(792,1078)
        if x<e: c.drawCircle(x,y,r.uniform(1,3),P('#777C80',.7))
    c.restore()
    if 0<k<1: c.drawCircle(e,880,86,P('#8A8F93'));c.drawCircle(e,880,60,P('#5D6266'));c.drawCircle(e,880,14,P('ink'));linea_(c,[(e,880),(e-150,740)],'ink',14);vecino(c,e-215,935,1.25,2,t*7,1)
    if k>=1: z=T-at(12,'asfalto');q=z/1.3+.5;pelotari(c,1290,930,1.45,bz(q),'red',conc=False);bola(c,q,1450,600,1720,430,920,18)
    c.restore();label(c,'1925',120,250,170,u(12,'1925'),'red');label(c,'SUELO DE ASFALTO',120,400,80,u(12,'asfalto'));label(c,'SEGÚN SE CUENTA, EL PRIMERO DEL MUNDO',120,1010,62,u(12,'según'))
def casa(c,x,y,w,h,cl,seed):                             # casa en ruinas
    r=random.Random(seed);n=7;top=[(x+w*i/n,y-h*r.uniform(.45,1)) for i in range(n+1)];poly(c,[(x,y)]+top+[(x+w,y)],P(cl))
    for a in range(int(w//85)):
        for b in range(2): rect(c,x+24+a*85,y-h*.42+b*90,38,56,P('#7d756d',.55))
def _ru(c):
    grad(c,'#2C2D32','#8A7D72',0,840);[casa(c,-40+i*250,800,230,330,'#4A4744',i+3) for i in range(8)];rect(c,0,790,1920,290,P('#3A3633'))
    poly(c,[(560,860),(560,470),(640,430),(700,520),(790,480),(850,610),(960,585),(1040,700),(1160,690),(1230,800),(1330,860)],P('#6E695F'))
    for i in range(5): c.drawLine(640+i*110,860,640+i*110,[540,560,640,720,760][i],P('#D9CDAF',.35,5))
    r=random.Random(9)
    for i in range(130): x=r.gauss(960,460);y=r.uniform(845,960);s=r.uniform(14,46);c.save();c.translate(x,y);c.rotate(r.uniform(0,90));rect(c,-s/2,-s/2,s,s*.7,P(['#57524B','#6E695F','#45413C'][i%3]));c.restore()
RUINA=cache(_ru)
def ruinas(c,t):
    c.save();cam(c,1.03+.012*t,960,640);img(c,RUINA);smoke(c,420,780,t+20,1.5,'#1d1d20',.32);smoke(c,1520,770,t+31,1.3,'#1d1d20',.28,seed=4);c.restore();label(c,'1937',120,250,170,u(13,'1937',.8))
def anos(c,t):
    T=RELOJ.t;grad(c,'#56646B','#A7AFA6',0,840);poly(c,[(0,840),(0,560),(500,470),(980,590),(1500,460),(1920,580),(1920,840)],P('#5E7060'));rect(c,0,830,1920,250,P('#7D8266'));poly(c,[(420,1000),(560,860),(1500,860),(1660,1000)],P('#948E78'));poly(c,[(420,1000),(560,860),(1500,860),(1660,1000)],P('paper',.5,5));p=t/1.3+.5;pel(c,330,1010,1.3,cesta,-20,'#3C4A5A');pel(c,1640,1010,1.3,cesta,-10,'#7A6A4B',-1);lluvia(c,t,.5);vel(c,.35);cuenta(c,25,seg(T,at(14,'veinticinco')-.3,at(14,'años')+.5),'AÑOS SIN FRONTÓN CUBIERTO',y=560,size=380)
def vecinos(c,t):
    T=RELOJ.t;c.save();cam(c,1.02+.02*t,960,640);img(c,SALA);vel(c,.18);c.drawLine(960,0,960,230,P('ink',1,6));poly(c,[(860,290),(920,220),(1000,220),(1060,290)],P('red'));glow(c,960,420,820,.6)
    for i in range(7): gente(c,250+i*236,960,1.6,i%6,0,1 if i<4 else -1,None,.2)
    rect(c,150,830,1620,34,P('#A97A4A'));rect(c,150,864,1620,260,P('#7A5434'));c.restore();a=u(15,'poco');label(c,'¿Y SI LO HACEMOS ENTRE TODOS?' if 0 else 'LOS VECINOS',120,190,110,u(15,'vecinos'),'red');label(c,'ALGO POCO COMÚN',120,340,76,a)
def accion(c,x,y,rot,s=1):
    c.save();c.translate(x,y);c.scale(s,s);carta(c,0,0,900,560,rot,'#F1E6C6');rect(c,26,26,848,508,P('green',1,10));rect(c,44,44,812,472,P('green',1,3));
    if RELOJ.texto: text(c,'UNA ACCIÓN',450,165,104,'ink',SERIF,align='c');text(c,'1.000 PESETAS',450,325,122,'red',ANTON,align='c')
    escribe(c,120,400,400,2,1);c.save();c.translate(740,420);c.scale(.36,.36);cesta(c,0,110,1);c.restore();c.restore();c.restore()
def acciones(c,t):
    T=RELOJ.t;img(c,DESK);S=at(16,'acciones')-.3
    for i,(x,y,r) in enumerate(((560,470,-9),(1370,440,7),(520,760,6),(1400,770,-7),(960,640,-2))):
        k=seg(T,at(16,'sociedad')+.1+i*.4,at(16,'sociedad')+.5+i*.4);k>0 and accion(c,x,y-900*(1-k),r+30*(1-k),.95 if i<4 else 1.22)
    label(c,'UNA SOCIEDAD',120,170,84,u(16,'sociedad'));label(c,'ACCIONES A LA VENTA',120,1010,84,u(16,'venta'),'red')
def trocito(c,t):
    fondo(c,'#22362E');T=RELOJ.t;c.save();c.translate(130,220);z=.62;NX,NY=10,6;r=random.Random(5);o=list(range(NX*NY));r.shuffle(o);k=seg(t,.1,1.9);on=set(o[:int(len(o)*k)]);W_,H_=1920*z,1080*z;rect(c,-14,-14,W_+28,H_+28,P('wood'));L=lambda:(c.save(),c.scale(z,z),img(c,NEGRO),c.restore());L();w,h=W_/NX,H_/NY
    for i in range(NX*NY):
        x,y=(i%NX)*w,(i//NX)*h
        if i not in on: rect(c,x,y,w+1,h+1,P('#56665E'))
        rect(c,x,y,w,h,P('paper',.6,3))
    a=u(17,'trocito',.4);x,y=4*w,4*h
    if a>0:
        rect(c,x,y,w,h,P('amber',a,10));c.restore();c.save();q=ease(a);X,Y=lz(130+x,1400,q),lz(220+y,330,q);g=lz(1,3,q);c.translate(X,Y);c.rotate(4*q);rect(c,12,14,w*g,h*g,P('ink',.4));c.save();c.scale(g,g);c.clipRect(skia.Rect.MakeXYWH(0,0,w,h));c.translate(-x,-y);L();c.restore();rect(c,0,0,w*g,h*g,P('amber',1,10))
    c.restore();gente(c,1580,1075,1.5,2,0,-1,None,.9);label(c,'UN TROCITO DE FRONTÓN',120,170,84,a,'red')
def apertura(c,t):
    T=RELOJ.t;o=seg(T,at(18,'abrió')-.1,at(18,'puertas')+.4);c.save();cam(c,1.02+.012*t,960,700);grad(c,'#6FA6B8','#F1E4C4',0,860);poly(c,[(0,860),(0,560),(420,470),(960,600),(1500,470),(1920,580),(1920,860)],P('hill2'));rect(c,0,880,1920,200,P('#B9B2A0'));rect(c,240,330,1440,560,P('#EDE3CC'));rect(c,240,330,300,560,P('ink',.07));rect(c,210,300,1500,44,P('#A8322A'))
    for i in range(12): rect(c,280+i*116,380,64,130,P('#4D6A73'))
    rrect(c,600,360,720,170,12,P('green'));RELOJ.texto and text(c,'JAI ALAI',960,498,146,'paper',ANTON,align='c');rect(c,690,600,540,290,P('#F9E2A0'));glow(c,960,750,520,.6*o,'amber')
    for s in(-1,1): w=270*(1-.82*o);rect(c,960-270 if s<0 else 960+270-w,600,w,290,P('#6B3B24'));w>90 and c.drawCircle(960+s*(270*o*.82+28),750,10,P('amber'))
    for i in range(9): f=seg(T,at(18,'puertas')-.1,at(18,'Gernika')+1.2);x=[180,330,480,620,1290,1420,1560,1700,1830][i];gente(c,lz(x,960+(x-960)*.42,f),1010-(i%2)*22-50*f,1.05-.12*f,i%6,T*7 if 0<f<1 else 0,1 if x<960 else -1)
    c.restore();o>.3 and confeti(c,T-at(18,'abrió')+.2);label(c,'29 DE JUNIO DE 1963',120,190,104,u(18,'29'),'red')
def cancha(c,t):
    T=RELOJ.t;c.save();cam(c,1.02+.006*t,960,560);img(c,NEGRO);b=at(19,'mármol');f=(T-b+.3)/1.3
    if 0<f<1: x=-300+2300*f;c.save();c.clipRect(skia.Rect.MakeXYWH(0,150,1610,640));poly(c,[(x,150),(x+150,150),(x-60,790),(x-210,790)],P('paper',.28));c.restore()
    k=seg(T,at(19)-.1,at(19,'cancha'));y=905;c.drawLine(60,y,60+1580*k,y,P('ink',1,12));[c.drawLine(x,y-36,x,y+36,P('ink',1,12)) for x in((60,60+1580*k))];pelotari(c,420,880,1.05,40,'red');pelotari(c,1180,880,1.05,120,'blue');c.restore()
    label(c,f'{int(round(57*k))} METROS',700,1050,120,min(1,k*5),'red');label(c,'MÁRMOL NEGRO DE MARKINA',120,300,88,u(19,'mármol'),'paper','ink')
def catedral(c,t):
    c.save();cam(c,1+.03*t,1100,560);img(c,NEGRO);c.save();c.translate(0,0)
    for i in range(5): x=200+i*330;poly(c,[(x,90),(x+80,90),(x+330+20*math.sin(t+i),1000),(x+30,1000)],P('#FFF3C4',.13))
    c.restore();pelotari(c,960,900,1.4,120+8*math.sin(t*2),'red');c.restore()
    p=skia.Path();p.setFillType(skia.PathFillType.kEvenOdd);p.addRect(skia.Rect.MakeXYWH(-10,-10,1940,1100))
    for x in(60,680,1300): p.moveTo(x,1090);p.lineTo(x,470);p.cubicTo(x,260,x+150,110,x+280,30);p.cubicTo(x+410,110,x+560,260,x+560,470);p.lineTo(x+560,1090);p.close()
    c.drawPath(p,P('#4B463D'));c.drawPath(p,P('#8C8573',1,12));a=u(20,'Catedral');label(c,'LA CATEDRAL',960-ancho('LA CATEDRAL',170)/2,290,170,a,'red');label(c,'DE LA CESTA PUNTA',960-ancho('DE LA CESTA PUNTA',96)/2,1020,96,u(20,'Cesta'))
def moneda(c,x,y,r,cl='amber',a=1):
    c.drawCircle(x+r*.06,y+r*.1,r,P('ink',.35*a));c.drawCircle(x,y,r,P(cl,a));c.drawCircle(x,y,r*.78,P('ink',.22*a,r*.09))
def coste(c,t):
    T=RELOJ.t;grad(c,'#22362E','#10201A',0,1080);k=seg(T,at(21,'costó')-.1,at(21,'pesetas')+.1)
    for i in range(15):
        n=int((4+9*abs(math.sin(i*1.9)))*k)
        for j in range(n): y=1060-j*26;oval(c,30+i*126,y-22,112,40,P('#A87A28'));oval(c,30+i*126,y-32,112,40,P('amber'));oval(c,48+i*126,y-26,76,27,P('ink',.18,4))
    s=seg(T,at(21,'vecinos')-.1,at(21,'solos')+.3);b=1-seg(T,at(21,'vecinos')-.5,at(21,'vecinos')-.1);cuenta(c,25000000,k,'PESETAS',y=480,size=270) if b>.99 else None
    if s>0:
        for i in range(4): gente(c,220+i*190,1060,1.6,i,0,1)
        x=lz(2300,1520,s);glow(c,x,560,640,.4*s,'red');gente(c,x,1120,3,4,0,-1,'#070B0A');oval(c,x-125,300,250,40,P('#070B0A'));rrect(c,x-72,212,144,112,24,P('#070B0A'));label(c,'NO ESTABAN SOLOS',120,200,110,u(21,'solos',.3,-.45),'red')
def cinco(c,t):
    T=RELOJ.t;fondo(c);a=at(22,'cinco')
    for i in range(25):
        x,y=1010+(i%5)*175,190+(i//5)*175;q=seg(t,i*.02,.25+i*.02);k=seg(T,a-.1+(i%5)*.09,a+.2+(i%5)*.09) if i>=20 else 0
        if q>0: moneda(c,x,y,72*q*(1+.12*math.sin(k*3.14)),mix('amber','red',k))
    label(c,'CADA MONEDA,',110,220,64,seg(t,.1,.4));label(c,'UN MILLÓN',110,330,64,seg(t,.3,.6));label(c,'5 DE 25',110,700,230,u(22,'cinco'),'red');label(c,'LOS PONE UNA EMPRESA',110,860,72,u(22,'puesto'))
def descarte(c,t):
    m=Map(-3.6,41.9,175+4*t);m.draw(c)
    for s,n,w,d in(('BILBAO','BILBAO','Bilbao',-1),('MADRID','MADRID','Madrid',-1)): m.pin(c,s,n,u(23,w,.25,-.1),'green',d,84);x,y=m(s);cruz(c,x,y,64,u(23,w,.3,.1))
def miami(c,t):
    T=RELOJ.t;c.save();cam(c,1.02+.03*t,960,600);img(c,MIAMIN);a=u(24,'Miami',.3,-.05);f=a*(.55 if .25<a<.6 else 1);edificio(c,960,960,1.32,.4+.6*a,'');neon(c,'MIAMI JAI-ALAI',960,738,104,'#FF5A78',f);glow(c,960,700,900,.25*f,'#FF5A78');palmera(c,180,1010,2,t=t);palmera(c,1690,1010,1.8,t=t+2);c.restore()
def pregunta(c,t):
    T=RELOJ.t;c.drawPaint(P('sea'));[c.drawLine(0,60+i*95,1920,60+i*95,P('paper',.05,3)) for i in range(12)];S=15.5;p=lambda q:(1010+(q[0]+38)*S,470-(q[1]-34)*S);c.save();cam(c,1.01+.012*t,960,560)
    for g in(SAM,AFR,EUR,[tuple(q[:2]) for q in USA]): v=[p(q) for q in g];c.save();c.translate(7,12);poly(c,v,P('ink',.25));c.restore();poly(c,v,P('#D9CDAF'));poly(c,v,P('#8E7F5C',1,5))
    A,B=p(MIAMI),p(GK);k=seg(T,at(25,'Miami')-.2,at(25,'Gernika'));flecha(c,[A,((A[0]+B[0])/2,130),B],k);a=u(25,'Miami');a>0 and tag(c,'MIAMI',*A,A[0]+90,A[1]+90,a);a=u(25,'Gernika',.3,-.4);a>0 and tag(c,'GERNIKA',*B,B[0]-10,B[1]+130,a);c.restore();a=u(25,'perdido')
    if a>0 and RELOJ.texto: c.drawCircle(960,650,170*ease(a)*(1+.03*math.sin(t*5)),P('red'));text(c,'?',960,752,280,'paper',ANTON,a,align='c')
SC=[(muralla,1),(plano,2),(mayor,3),(piedra,4),(deporte,5),(estreno,6),(reparar,7),(cantera,8),(uni,9),(titulos,10),(camino,11),(asfalto,12),(ruinas,13),(anos,14),(vecinos,15),(acciones,16),(trocito,17),(apertura,18),(cancha,19),(catedral,20),(coste,21),(cinco,22),(descarte,23),(miami,24),(pregunta,25)]
MUS=[(1,'curioso'),(6,'alegre'),(7,'serio'),(8,'alegre'),(11,'serio'),(15,'sereno'),(18,'alegre'),(21,'misterio')]
SON=[('ding',(1,'Markina')),('wood',(1,'muralla')),('pop',(2,'1702')),('pop',(3,'1798')),('swish',(3,'hoy')),('boom',(4,'prohibía'),0,.25),('swish',(5,'justo')),('txala',6,-.2,.05),('wood',(7,'levantó')),('pop',(8,'1955')),('bell',9,.1),('ding',(10,'cestas')),('swish',(11,'Gernika')),('pop',(12,'1925')),('pop',(16,'sociedad'),.4),('pop',(16,'acciones')),('ding',(17,'trocito')),('bell',(18,'abrió')),('swish',(19,'mármol')),('bell',(20,'Catedral')),('ding',(21,'pesetas')),('pop',(22,'cinco')),('wood',(23,'Bilbao'),.3),('wood',(23,'Madrid'),.3),('ding',(24,'Miami')),('swish',(25,'Gernika'))]

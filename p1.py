from tarta import *
import musica2
def tacha(c,x,y,w,k): k>0 and c.drawLine(x,y+8,x+w*k,y-10*k,P('red',1,18))
def fiesta(c,t):
    c.save();cam(c,1.02+.012*t,960,620);img(c,BAR);bandera(c,t,40);cocinero(c,960,1010,1.75,1,0,.6*abs(math.sin(t*1.5)))
    [gente(c,x,1100,1.5,k,0,d,None,.5+.4*math.sin(t*5+k)) for x,k,d in((250,0,1),(480,3,1),(1480,1,-1),(1710,5,-1))]
    if RELOJ.t>at(2)-.9: a=seg(RELOJ.t,at(2)-.9,at(2)-.3);tarta(c,1240,812+(1-a)*300,1.0*max(.01,a),t)
    c.restore();confeti(c,t,90) if RELOJ.t<at(2) else None
    label(c,'JUNIO DE 2026',120,170,76,u(1,'junio'));label(c,'SE JUBILA',120,340,120,u(1,'jubiló'),'red') if RELOJ.t<at(2) else None
    if RELOJ.t>=at(2): aspa(c,1240,745,150,u(2,'propia',.7),34);label(c,'ESTA NO',120,340,120,u(2,'propia'),'red')
def secreto(c,t):
    c.save();cam(c,1.0+.02*t,960,640);grad(c,'#2b1b1e','#120d0f');glow(c,960,520,820,.35);mesa(c,960,820,1200);plato(c,960,812,1.3)
    b=6*math.sin(t*3);q=skia.Path();q.moveTo(720,806+b*0);q.cubicTo(720,470,1200,470,1200,806);q.close();c.drawPath(q,P('#B9BFBE'));q=skia.Path();q.moveTo(1040,806);q.cubicTo(1110,700,1080,580,1010,560);q.cubicTo(1180,590,1200,720,1200,806);q.close();c.drawPath(q,P('#8d9594'));rrect(c,700,798,520,20,10,P('#D5DAD8'));c.drawCircle(960,540,24,P('#D5DAD8'));c.restore()
    text(c,'?',960,770,240,'ink',align='c',a=u(3,'otra'));tit(c,'SU FAVORITA ES OTRA',u(3,'favorita'));tit(c,'AL FINAL LO SABRÁS',u(4,'final',.4,-.5),1)
def retrato(c,t):
    f=u(6,'quemada');g=u(7,'tiembla');h=u(8,'galleta',.4,-.5);c.save();cam(c,1.0+.012*t,960,700);img(c,DESK);plato(c,960,800,2.1);tarta(c,960,800,1.95,t,g*(1-.6*h));smoke(c,960,520,t,.8,'paper',.25*f);c.restore()
    tag(c,'QUEMADA POR ARRIBA',1080,520,1290,330,f);tag(c,'BLANDA POR DENTRO',760,680,560,420,g);tag(c,'SIN GALLETA',1240,800,1400,950,h)
def errorr(c,t):
    c.save();cam(c,1.02+.03*t,1100,600);img(c,COC);horno(c,1290,1010,1.25,t,1,'!');smoke(c,1290,330,t+3,1.7,'#5b5148',.6,12,20);cocinero(c,640,1050,2.0,1,0,1,1);c.restore();bocadillo(c,'¡SE HA QUEMADO!',700,430,seg(t,.15,.5),70);label(c,'¿ERROR DE COCINA?',120,170,76,u(9,'error'),'red')
def nombre(c,t):
    fondo(c);[c.drawCircle(960,560,300+i*170,P('#CDBF9C',.5,26)) for i in range(5)];z=1+.01*t;c.save();cam(c,z,960,700);plato(c,960,850,1.9);tarta(c,960,850,1.7,t,.25);c.restore()
    label(c,'TARTA DE QUESO VASCA',960-ancho('TARTA DE QUESO VASCA',120)/2,220,120,u(10,'tarta'),'green');label(c,'ALIAS «LA TARTA QUEMADA»',960-ancho('ALIAS «LA TARTA QUEMADA»',76)/2,390,76,u(10,'quemada',.4,-.7),'red')
def mundo(c,t):
    c.save();cam(c,1.0+.012*t,960,540);img(c,MUNDO);O=[('TOK','TOKIO','tokio',0,-46),('EST','ESTAMBUL','estambul',60,-46),('NY','NUEVA YORK','nueva',-120,-46),('BA','BUENOS AIRES','buenos',160,20)]
    for q,s,w,dx,dy in O: ruta(c,'DON',q,u(11,w,.6,-.35))
    for q,s,w,dx,dy in O:
        ciudad(c,q,s,u(11,w),dx,dy,52)
    x,y=mp('DON');trozo(c,x-10,y-16,.32+.02*math.sin(t*4),t);c.restore()
def _super(c):
    grad(c,'#CDD8D6','#9FB0AE');[rect(c,60+i*460,60,430,560,P('#E9EFEC')) for i in range(4)];r=random.Random(3)
    for i in range(4):
        for y in(200,370,540):
            rect(c,70+i*460,y,410,14,P('#8fa19f'));[rrect(c,84+i*460+j*66,y-r.randint(70,110),54,110,6,P(r.choice(['#C4473A','#2E6F73','#D9A441','#3F5A45','#E4DAC0','#5a5f8a']))) if 0 else rect(c,84+i*460+j*66,y-96,54,96,P(r.choice(['#C98d84','#8fb0b0','#DDC78c','#97aa9b','#cfc7b0']))) for j in range(6)]
    rect(c,0,640,W,440,P('#7f918f'))
SUPER=cache(_super)
def congela(c,t):
    p=u(12,'turrón');q=u(12,'tarrina');c.save();cam(c,1.0+.018*t,1000,760);img(c,SUPER);rrect(c,160,650,1600,420,26,P('#F1F5F3'));rrect(c,200,690,1520,250,16,P('#BFE0E6'));glow(c,960,760,760,.5,'paper')
    for i in range(5): x=360+i*300;rrect(c,x-118,770-6*math.sin(i),236,150,20,P('#F3F0E6'));rect(c,x-118,840,236,46,P('green' if i%2 else 'red'));oval(c,x-118,748,236,56,P('#4E2614'));[rect(c,x-70+j*34,762+(j%2)*12,20,10,P('#F3DDA8')) for j in range(5)];text(c,'TURRÓN',x,876,34,'paper',align='c')
    rrect(c,160,930,1600,150,0,P('#D9E2DF'));[c.drawCircle((i*173+t*40)%W,700+((i*61)%200),4,P('paper',.9)) for i in range(26)];gente(c,1560,1130,2.1,1,0,-1,None,.7);c.restore()
    tit(c,'DICIEMBRE DE 2026',u(12,'diciembre'));tit(c,'MERCADONA: CONGELADA',u(12,'congelada'),1);tit(c,'CON TURRÓN Y EN TARRINA',p,2);precio(c,'5,70 €',1500,330,u(13),size=170)
def madrid(c,t):
    c.save();cam(c,1.02+.012*t,960,640);img(c,HOY);rect(c,520,330,880,700,P('#26352E'));rect(c,560,440,800,430,P('#F2E3B8'));glow(c,960,600,500,.5);rect(c,560,860,800,40,P('#8a5d3b'));[(plato(c,720+i*240,856,.5),trozo(c,720+i*240,850,.62,t,.4)) for i in range(3)]
    for i in range(9): poly(c,[(500+i*102,330),(602+i*102,330),(594+i*100,440),(508+i*100,440)],P('red' if i%2 else 'paper'))
    [gente(c,x+30*math.sin(t*.7+k)*0-46*t*(k==2),1070,1.35,k,(t*4 if k==2 else 0),d) for x,k,d in((1500,0,-1),(1610,3,-1),(1725,5,-1),(420,2,-1))];c.restore()
    tit(c,'MADRID, MAYO DE 2026',u(14,'madrid'));precio(c,'0,99 €',360,470,u(14,'99'),size=140)
def valencia(c,t):
    c.save();cam(c,1.0+.014*t,960,600);img(c,MERC);[puesto(c,330+i*420,900,1.35,('red','green','red','green')[i],i) for i in range(4)];[tarta(c,330+i*420,786,.42,t+i,.5) for i in range(4)];bandera(c,t,60);[gente(c,120+i*250+24*math.sin(t+i),1080,1.35,i,t*3+i,1 if i%2 else -1) for i in range(8)];c.restore();confeti(c,t,60)
    label(c,'VALENCIA, MAYO DE 2026',120,170,76,u(15,'valencia'));label(c,'UN FESTIVAL SOLO DE TARTAS DE QUESO',120,300,64,u(15,'festival'),'red')
def egipto(c,t):
    c.save();c.clipRect(skia.Rect.MakeXYWH(960,0,960,H));grad(c,'#E7B45C','#F1DDA8');c.drawCircle(1700,230,80,P('paper',.9));poly(c,[(1050,860),(1330,380),(1610,860)],P('#C99B4E'));poly(c,[(1330,380),(1610,860),(1420,860)],P('#A67C3A'));poly(c,[(1500,860),(1690,560),(1880,860)],P('#BD8F45'));poly(c,[(1690,560),(1880,860),(1760,860)],P('#9A7234'));rect(c,960,850,960,230,P('#DDB56A'));gente(c,1320,1040,1.9,2,0,-1,None,.75);c.restore()
    c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,952,H));c.translate(-420,0);img(c,BAR);cocinero(c,1080,1010,1.75,1,0,.8*u(16,'teléfono'));k=9*math.sin(t*46)*(math.sin(t*3)>0);c.save();c.translate(740,800);c.rotate(k);rrect(c,-90,-70,180,80,16,P('ink'));rrect(c,-110,-112,220,40,20,P('red'));c.drawCircle(0,-30,24,P('paper'));c.restore();c.restore()
    rect(c,950,0,12,H,P('paper'));bocadillo(c,['¿TENÉIS','TARTA?'],1380,470,u(16,'egipto',.4,-.9),76);label(c,'EL BAR',120,170,76,u(16,'bar'));label(c,'EGIPTO',1500,170,76,u(16,'egipto',.4,-.9),'red')
    [c.drawArc(skia.Rect.MakeXYWH(320-60-i*34,620-60-i*34,120+i*68,120+i*68),-130,80,False,P('red',1 if math.sin(t*3)>0 else .2,10)) for i in range(3)]
def plan(c,t):
    c.save();cam(c,1.0+.012*t,960,560);img(c,DESK);carta(c,960,570,900,800,-2);text(c,'EL PLAN',450,150,110,'ink',align='c') if RELOJ.texto else None;c.restore();pluma(c,1500,900);tarta(c,310,960,.8,t);c.restore()
    a=u(18,'marca');b=u(18,'laboratorio',.4,-.3);label(c,'EN BLANCO',960-ancho('EN BLANCO',90)/2,560,90,u(17,'nadie')*(1-seg(RELOJ.t,at(18)-.2,at(18))),'red')
    if a>0: label(c,'UNA GRAN MARCA',650,560,86,a);tacha(c,630,532,ancho('UNA GRAN MARCA',86)+40,u(18,'marca',.4,.4))
    if b>0: label(c,'UN LABORATORIO',650,760,86,b);tacha(c,630,732,ancho('UN LABORATORIO',86)+40,u(18,'laboratorio',.4,.3))
def cocina(c,t):
    k=seg(RELOJ.t,at(20)-.2,at(20)+.6);c.save();cam(c,1.0+.25*k+.008*t,960-200*k,640+110*k);img(c,COC);horno(c,1290,1010,1.0,t,.8);tarta(c,420,652,.7,t);cocinero(c,820,1050,1.95,-1 if k>.5 else 1);c.restore()
    tit(c,'LA COCINA DE UN BAR',u(19,'cocina'));bocadillo(c,'¿YO, AQUÍ?',830,425,u(20,'quería'),80)
def suenos(c,t):
    grad(c,'#33525a','#16262b');c.save();cam(c,1.0+.02*t,960,900);cocinero(c,960,1130,2.1,1);c.restore();a=u(21,'electricidad');b=u(21,'misionero')
    for x,k in((480,a),(1440,b)):
        if k>0: [c.drawCircle(960+(x-960)*f,740-200*f,14+16*f,P('paper',ease(k))) for f in(.3,.45,.58)];c.save();c.translate(x,430);c.scale(ease(k),ease(k));oval(c,-330,-240,660,480,P('paper'));c.restore()
    if a>=.98: glow(c,480,390,230,.5+.2*math.sin(t*9));c.drawCircle(480,390,92,P('amber'));rect(c,440,470,80,60,P('#7d8586'));[rect(c,436,486+i*18,88,7,P('#565e5f')) for i in range(3)];c.drawLine(450,400,470,360,P('red',1,8));c.drawLine(470,360,490,400,P('red',1,8));c.drawLine(490,400,510,360,P('red',1,8))
    if b>=.98: c.save();c.clipRect(skia.Rect.MakeXYWH(1150,240,580,330));ship(c,1440,540+5*math.sin(t*2),.6,t,0);c.restore();rrect(c,1200,536,480,26,13,P('sea2'))
    label(c,'ESTUDIÓ ELECTRICIDAD',480-ancho('ESTUDIÓ ELECTRICIDAD',60)/2,800,60,a);label(c,'QUERÍA SER MISIONERO',1440-ancho('QUERÍA SER MISIONERO',60)/2,800,60,b)
def vina(c,t):
    c.save();cam(c,1.02+.014*t,960,640);img(c,STREET,-190);rect(c,560,400,800,640,P('#EFE3C4'));rect(c,590,560,250,480,P('#3a2a20'));rect(c,880,560,450,330,P('#F4D98f'));glow(c,1100,720,360,.5);[tarta(c,985+i*220,880,.48,t+i,.2) for i in range(2)];rect(c,880,886,450,22,P('#7a5535'));rect(c,540,400,840,120,P('green'));RELOJ.texto and text(c,'LA VIÑA',960,494,96,'paper',align='c',track=6);cocinero(c,715,1050,1.55,1,0,.7*abs(math.sin(t*2)));[gente(c,1480+i*130,1070,1.4,i+1,0,-1) for i in range(3)];c.restore()
    tit(c,'SANTIAGO RIVERA',u(22,'santiago'))
def donosti(c,t):
    m=Map(-1.98,43.2,300+22*t);m.draw(c);m.pin(c,'DONOSTIA','SAN SEBASTIÁN',u(23,'san'),sz=76);tit(c,'BAR LA VIÑA',u(23,'bar'));tit(c,'PARTE VIEJA',u(23,'parte'),1)
def salto(c,t):
    k=u(24,'congeladores',.8,-.5);c.save();c.clipRect(skia.Rect.MakeXYWH(0,0,952,H));c.translate(-300,0);img(c,BAR);tarta(c,800,812,1.15,t,.4);c.restore()
    c.save();c.clipRect(skia.Rect.MakeXYWH(962,0,960,H));img(c,SUPER);rrect(c,1040,650,900,420,26,P('#F1F5F3'));rrect(c,1080,690,900,250,16,P('#BFE0E6'));[(rrect(c,1130+i*260,770,220,150,20,P('paper')),rect(c,1130+i*260,840,220,46,P('red')),oval(c,1130+i*260,748,220,56,P('#4E2614'))) for i in range(3)];rect(c,1040,930,900,150,P('#D9E2DF'));vel(c,.65*(1-k));c.restore();rect(c,950,0,12,H,P('paper'))
    flecha(c,[(640,560),(960,330),(1300,640)],k,'red',30);label(c,'DE ESTO...',120,170,86,u(24,'bar'));label(c,'...¿A ESTO?',1040,170,86,k,'red')
def quien(c,t):
    grad(c,'#2b1b1e','#120d0f');glow(c,960,620,760,.3);c.save();cam(c,1+.03*t,960,900);cocinero(c,960,1080,2.2,1);c.restore();[trozo(c,960+720*math.cos(t*.5+i*1.05),640+270*math.sin(t*.5+i*1.05),.5,t,.3) for i in range(6)];label(c,'¿Y QUÉ LE QUEDA A ÉL?',960-ancho('¿Y QUÉ LE QUEDA A ÉL?',100)/2,190,100,u(25,'queda'),'red')
def _ny(c):
    grad(c,'#33424f','#C58B62');r=random.Random(8)
    for l,cl in((0,'#4a4f58'),(1,'#2b3038')):
        for i in range(17): x=i*122-40+l*50;h=r.randint(260,620)-l*130;w=r.randint(80,118);rect(c,x,900-h,w,h+200,P(cl));[rect(c,x+14+a*24,920-h+b*42,11,20,P('amber',.75)) for a in range(3) for b in range(h//52) if r.random()<.5]
    poly(c,[(930,170),(950,170),(958,320),(922,320)],P('#2b3038'));rect(c,900,320,80,600,P('#2b3038'))
NYC=cache(_ny)
def nuevayork(c,t):
    k=u(26,'quitarle',1.0,.25);c.save();cam(c,1.0+.014*t,960,700);img(c,NYC);rect(c,0,900,W,180,P('#8a5d3b'));rect(c,0,900,W,14,P('#a47c55'));plato(c,960,960,1.9)
    x=960;gx=560*k;c.save();c.translate(x+gx,948);c.rotate(8*k);c.scale(1.9,1.9);poly(c,[(-150,-22),(140,-22),(140,8),(-150,8)],P('#A8743A'));[c.drawCircle(-130+i*28,-8+(i%2)*6,4,P('#7d5326')) for i in range(10)];c.restore();trozo(c,x,948-44*(1-k),1.9,t,.5*k,0,'#FBF3D8');c.restore()
    tit(c,'TARTA DE NUEVA YORK',u(26,'tarta'));tag(c,'¿Y SI ESTO SOBRA?',1470,930,1490,690,seg(RELOJ.t,at(26,'quitarle')+.7,at(26,'quitarle')+1.1))
SC=[(fiesta,1),(secreto,3),(retrato,5),(errorr,9),(nombre,10),(mundo,11),(congela,12),(madrid,14),(valencia,15),(egipto,16),(plan,17),(cocina,19),(suenos,21),(vina,22),(donosti,23),(salto,24),(quien,25),(nuevayork,26)]
MUS=[(1,'alegre'),(3,'curioso'),(10,'alegre'),(17,'curioso'),(24,'misterio')]
SON=[('ding',(1,'jubiló')),('pop',(2,'propia')),('txala',3,-.1,.05),('pop',(6,'quemada')),('pop',(8,'galleta')),('swish',11,-.2),('pop',(13,None),.1),('ding',(14,'99')),('swish',15,-.2),('bell',(16,'teléfono'),0,.05),('pop',(18,'marca'),.4),('pop',(18,'laboratorio'),.4),('pop',(21,'misionero')),('swish',(24,'congeladores'),-.4),('wood',(26,'quitarle'),.4)]

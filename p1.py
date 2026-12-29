from jai import *
def tiro(c,t):
    k1=at(1,'lanzó')-RELOJ.seg[0][0]*0
    T=RELOJ.t;L=at(1,'lanzó');z=seg(T,0,L)
    c.save();cam(c,1.05+.05*z,900,700);img(c,FRONTON)
    if T<L: br=-30-95*z
    else: br=-125+265*seg(T,L,L+.22)
    hx,hy=pelotari(c,520,985,1.75,br,'red',1,0,None,0,True,12+22*seg(T,L-.3,L+.2))
    if T<L: pelota(c,300+150*math.sin(T*2.2)*(1-z)+0*hx,930-abs(math.sin(T*4))*170*(1-z),20) if T<L*.55 else None
    d=T-L-.16
    if d>0:
        for n in range(5):
            f=(d-n*1.15)
            if 0<f<.42: x=800+f/.42*900;estela(c,x,560-f*160,24,430);pelota(c,x,560-f*160,24)
            elif .42<=f<1.05: g=(f-.42)/.63;flash(c,1705,500,min(1,g*4),110);x=1700-g*980;pelota(c,x,495+g*g*380,22)
    c.restore()
    a=u(1,'3');label(c,'3 DE AGOSTO DE 1979',120,170,66,a*(1-u(1,'302',.3)))
    if T>=at(1,'302')-.05: vel(c,.45*u(1,'302'));cuenta(c,302,seg(T,at(1,'302')-.05,at(1,'302')+1),'KILÓMETROS POR HORA')
def tren(c,t):
    grad(c,'#9CC3CC','#E9DFC3',0,760)
    for i in range(6): x=(i*520-t*180)%3100-500;poly(c,[(x,760),(x+260,470),(x+560,760)],P('hill2'))
    rect(c,0,750,1920,330,P('hill'))
    for i in range(16): x=(i*160-t*1900)%2560-300;rect(c,x,430,14,440,P('#5C6660'));rect(c,x,430,70,10,P('#5C6660'))
    c.drawLine(0,470,1920,470,P('#5C6660',1,4));rect(c,0,868,1920,20,P('#6E6A60'));rect(c,0,888,1920,192,P('#A79A80'))
    x=1500+22*math.sin(t*2)-900*(1-seg(t,-.6,.7));q=skia.Path();q.moveTo(-1700,620);q.lineTo(x-330,620);q.cubicTo(x-120,625,x+60,740,x+90,800);q.cubicTo(x+96,850,x+40,862,x,862);q.lineTo(-1700,862);q.close();c.drawPath(q,P('paper'));c.save();c.clipPath(q,True);rect(c,-1700,800,4000,24,P('red'));rect(c,-1700,824,4000,60,P('grey'))
    for i in range(14): rrect(c,x-470-i*150,672,108,62,14,P('#24333A'))
    c.restore();q=skia.Path();q.moveTo(x-250,672);q.cubicTo(x-130,676,x-60,706,x-30,744);q.lineTo(x-250,740);q.close();c.drawPath(q,P('#24333A'))
    px=1560-20*math.cos(t*3);estela(c,px,330,40,760,'red');pelota(c,px,330,40,t*900)
    label(c,'302 KM/H',120,170,96,u(2),'red');label(c,'COMO UN TREN DE ALTA VELOCIDAD',120,300,54,u(2,'tren'))
def brazo(c,t):
    img(c,PARED);vel(c,.35);c.save();cam(c,1+.012*t,960,560);s=2.75;y=905;x=1000
    linea_(c,[(150,1120),(560,960),(x-20,y)],'#DDA57C',112);linea_(c,[(-40,1200),(330,1050)],'red',190);cesta(c,x,y,s,14+5*math.sin(t*1.5));k=u(3,'cesta',.8)
    c.restore();a=u(3,'motor');label(c,'0 MOTORES',120,190,96,a,'red');tag(c,'UN BRAZO',560,930,430,730,u(3,'brazo'));tag(c,'UNA CESTA DE MIMBRE',1290,420,1400,640,k)
def segundo(c,t):
    fondo(c);T=RELOJ.t;k=seg(T,at(4,'segundo')-.3,at(4,'segundo')+1.3);x0,x1=180,1740;y=640
    rect(c,0,y+50,1920,390,P('#C9A877'));c.drawLine(x0,y+90,x1,y+90,P('ink',1,8))
    for i in range(9): x=x0+(x1-x0)*i*10/84;c.drawLine(x,y+90,x,y+(140 if i%2==0 else 118),P('ink',1,7));i%2==0 and text(c,f'{i*10} M',x,y+205,46,'ink',ANTON,align='c')
    for i in range(4): xx=x0+90+i*400
    x=x0+(x1-x0)*k;estela(c,x,y,44,min(620,(x-x0)*.8),'red');pelota(c,x,y,44,k*900)
    c.drawCircle(960,330,128,P('ink'));c.drawCircle(960,330,108,P('paper'));rrect(c,936,170,48,36,8,P('ink'))
    if k>0: c.drawArc(skia.Rect.MakeXYWH(852,222,216,216),-90,360*min(1,k),True,P('red'))
    c.drawCircle(960,330,14,P('ink'));text(c,'1 S',1130,362,92,'ink',ANTON,u(4,'segundo'))
    grande(c,'+80 METROS','EN UN SOLO SEGUNDO',u(4,'ochenta'),y=965,size=130,cl='ink',cs='red') if 0 else label(c,'MÁS DE 80 METROS',560,985,110,u(4,'ochenta'),'red')
def dentro(c,t):
    img(c,DESK);T=RELOJ.t;o=seg(T,at(6,'dentro')-.2,at(6,'dentro')+.6);p2=u(6,'piel',.6);b=0
    if o<=0: b=abs(math.cos(t*4.4))*max(0,1-t/1.5)*230
    r=265;cx=960-250*o;cy=590-b;oval(c,cx-r,860,2*r,60,P('ink',.35*(1-b/300)));pelota(c,cx,cy,r,t*8*(1-o))
    if o>0:
        x=960+290*o;oval(c,x-r,860,2*r,60,P('ink',.35));c.drawCircle(x,cy,r,P('#E9DFC6'));c.drawCircle(x,cy,r-20,P('#B9A67F'));c.drawCircle(x,cy,r-26,P('#DCCDA6'));c.drawCircle(x,cy,r-46,P('#2A2521'))
        rn=random.Random(4);q=skia.Path();q.addCircle(x,cy,r-50);c.save();c.clipPath(q,True)
        for i in range(int(70*seg(T,at(6,'goma')-.4,at(6,'goma')+1.3))): a=rn.uniform(0,360);d=rn.uniform(0,r*.75);c.save();c.translate(x,cy);c.rotate(a);oval(c,-r*.9,-d*.5-20,r*1.8,d+40,P(['#C46A3A','#A9552D','#D98B55'][i%3],1,8));c.restore()
        c.restore()
        if p2>0: c.drawCircle(x,cy,r-10,P('amber',p2,16))
    label(c,'NADA BLANDA',120,190,90,u(5,None,.4)*(1-o),'red');tag(c,'GOMA ENROLLADA A MANO',1240,520,960,240,u(6,'goma'));tag(c,'2 CAPAS DE PIEL DE CABRA',1330,832,1210,985,u(6,'dos'))
def balanza(c,t):
    fondo(c);k=seg(RELOJ.t,at(7,'triple')-.6,at(7,'triple')+.2);g=-13*k+1.5*math.sin(t*5)*(1-k)
    rect(c,0,930,1920,150,P('#B99B6B'));rect(c,944,360,32,540,P('wood'));poly(c,[(780,935),(1140,935),(1050,885),(870,885)],P('wood'))
    dx=math.cos(R(g))*470;dy=math.sin(R(g))*470;L=(960-dx,380-dy);Q=(960+dx,380+dy);c.drawLine(*L,*Q,P('ink',1,26));c.drawCircle(960,380,34,P('amber'))
    for (x,y) in(L,Q): c.drawLine(x,y,x-130,y+260,P('ink',1,6));c.drawLine(x,y,x+130,y+260,P('ink',1,6));q=skia.Path();q.moveTo(x-170,y+260);q.quadTo(x,y+350,x+170,y+260);q.close();c.drawPath(q,P('green'))
    pelota(c,L[0],L[1]+182,100);golf(c,Q[0],Q[1]+222,66);label(c,'125-140 G',300,L[1]+420,62,u(7,'pesa'),'ink');label(c,'46 G',1370,Q[1]+400,62,u(7,'triple'),'ink');label(c,'CASI EL TRIPLE',700,215,84,u(7,'triple'),'red')
def cascos(c,t):
    img(c,FRONTON);vel(c,.35);k=seg(t,.45,.8);g=max(0,t-.8);c.save();cam(c,1.02+.02*t,960,560);pelotari(c,840-10*math.sin(min(1,g*4)*3.14),1960,4.7,35,'red',1,0,None,0,True,10)
    if k>0: x=1900-880*k+g*620;y=300+190*k+g*g*900-g*180;g<=0 and estela(c,x,y,46,420,ang=180);pelota(c,x,y,46,t*600);g>0 and flash(c,985,490,seg(g,0,.4),130)
    c.restore();label(c,'CASCO',1240,830,130,u(8,'juega',.3),'red')
def quince(c,t):
    fondo(c,'#E3D8BC');T=RELOJ.t;k=seg(T,at(9,'quince')-.2,at(9,'minutos')+1);cx,cy=560,570
    c.drawCircle(cx,cy,300,P('ink'));c.drawCircle(cx,cy,268,P('paper'));k>0 and c.drawArc(skia.Rect.MakeXYWH(cx-250,cy-250,500,500),-90,90*k,True,P('red'))
    for i in range(12): a=R(i*30);c.drawLine(cx+math.sin(a)*222,cy-math.cos(a)*222,cx+math.sin(a)*256,cy-math.cos(a)*256,P('ink',1,12))
    a=R(90*k);c.drawLine(cx,cy,cx+math.sin(a)*205,cy-math.cos(a)*205,P('ink',1,16));c.drawCircle(cx,cy,20,P('ink'))
    x,y=1340,600;w=u(9,'piel',1.2);g=math.sin(t*30)*10*max(0,1-t/1.6);r=210
    c.save();c.translate(g,0);c.drawCircle(x,y,r-14,P('#A9552D'));[oval(c,x-190+i*8,y-60-i*14,380-i*16,120+i*28,P('#D98B55',1,7)) for i in range(9)]
    for sx in(-1,1): c.save();c.translate(sx*230*w,120*w*w);c.rotate(sx*28*w);q=skia.Path();q.addRect(skia.Rect.MakeXYWH(x if sx>0 else x-400,y-300,400,600));c.save();c.clipPath(q,True);pelota(c,x,y,r);c.restore();c.restore()
    if w<=0: [c.drawLine(x-90+i*44,y-70+i*30,x-60+i*44,y-30+i*30,P('#8E7F5C',u(9,'castigo'),8)) for i in range(5)]
    c.restore();label(c,'CAMBIO DE PIEL',1080,1000,66,u(9,'cambiarle'),'ink');label(c,'15 MINUTOS',330,1000,82,u(9,'quince'),'red');label(c,'SEGÚN GUINNESS',120,170,54,u(9,'según'))
def areitio(c,t):
    c.drawPaint(P('#0F1F19'));poly(c,[(1130,-20),(1330,-20),(1720,1000),(760,1000)],P('#FFF3C4',.13));oval(c,760,930,960,130,P('#FFF3C4',.22))
    c.save();cam(c,1+.012*t,1240,800);glow(c,1240,560,470,.3,'#FFF3C4');pelotari(c,1220,990,2.5,-95+6*math.sin(t*1.4),'red',1,0,'#050B09',0,True,16);c.restore()
    a=u(10,'josé');label(c,'JOSÉ RAMÓN AREITIO',110,400,82,a,'red');label(c,'VIZCAÍNO',110,520,54,a)
    v=u(11,'velocidad');label(c,'LO RARO: LA VELOCIDAD',110,690,64,u(11,'raro'));k=u(12,'raro',.4);k>0 and rect(c,100,672,560*k,14,P('red'));label(c,'LO RARO: EL SITIO',110,820,82,u(12,None,.5),'amber','ink')
def casa(c,t):
    m=Map(-2.42,43.2,1080+20*t);m.draw(c);S=[('BILBAO','BILBAO','bilbao'),('DONOSTIA','SAN SEBASTIÁN','san')];a=u(13,'pueblo');q=(-2.55,43.12)
    m.pin(c,q,'¿SU PUEBLO?',a,sz=60)
    for s,n,w in S: m.pin(c,s,n,u(13,w),side=1,sz=60)
    for s,w in((q,'pueblo'),('BILBAO','bilbao'),('DONOSTIA','san')): cruz(c,*m(s),36,u(13,w,.4,.45))
def costa(c,t):
    k=seg(RELOJ.t,at(14,'newport')-.7,at(14,'newport')+.5);m=Usa(-96+17*k,38+2.2*k,31+72*k);m.draw(c);a=u(14,'newport');m.bola(c,NEWPORT,a,30);x,y=m.p(NEWPORT)
    tag(c,'NEWPORT',x,y+10,x-70,y+190,a);label(c,'ESTADOS UNIDOS',120,170,76,max(u(14,'estados'),0));label(c,'COSTA ESTE',120,290,56,u(14,'costa'))
def taquilla(c,t):
    T=RELOJ.t;q=seg(T,at(15,'ventanillas')-.35,at(15,'ventanillas')+.1)
    if q<1:
        img(c,FRONTON);pelotari(c,560+60*math.sin(t*1.6),900,1,100+60*math.sin(t*3),'red',1,t*7);pelotari(c,1000,880,1,-40+30*math.sin(t*2.4),'blue',1,t*6+2);f=(t*.9)%1;x=1050+f*620;estela(c,x,520-90*f,15,240);pelota(c,x,520-90*f,15)
        cabezas(c,1030,24,1,t,'#0B1712',2);cabezas(c,1120,20,1.25,t+1,'#050B09',4);label(c,'MILES DE ASIENTOS',120,190,76,u(15,'miles'))
    if q>0:
        c.save();c.translate(1920*(1-q),0);c.drawPaint(P('#6B2B2B'));rect(c,0,900,1920,180,P('#2E2320'));rect(c,0,190,1920,150,P('#20182C'));neon(c,'APUESTAS',960,312,120,'#FFC24A')
        for i in range(4):
            x=170+i*420;rrect(c,x,420,320,400,20,P('#E7D9BE'));rrect(c,x+30,450,260,250,14,P('#FFE9A8'));gente(c,x+160,850,1.05,i,0,1);rect(c,x,700,320,130,P('#C9A877'));rect(c,x,700,320,20,P('wood'));text(c,str(i+1),x+160,800,66,'ink',ANTON,align='c')
        for i in range(4): gente(c,330+i*420+30*math.sin(t+i),1085,1.35,(i+2)%6,0,-1 if i%2 else 1,'#120C0C',.5+.5*math.sin(t*3+i))
        c.restore()
def dieciseis(c,t):
    T=RELOJ.t;m=Usa(-96,38,31,900,560);m.draw(c);a0=at(17,'llegó');n=0
    for i,q in enumerate(FRONTONES):
        a=1 if i==0 else seg(T,a0+i*.13,a0+i*.13+.3);n+=a>.3;m.bola(c,q,a,12)
    label(c,'NO ERA EL ÚNICO',120,170,76,u(16,None,.4));T>a0 and label(c,f'{n} FRONTONES',1330,900,96,1,'red')
def lleno(c,t):
    c.save();cam(c,1.1-.02*t,960,520);c.drawPaint(P('#0E1A15'));grada(c,-60,60,2040,13,1,t,3,62,21);c.restore();confeti(c,t)
    vel(c,.42*u(18,'juntaron'));label(c,'MIAMI, 27 DE DICIEMBRE DE 1975',120,170,58,u(18,'miami'));T=RELOJ.t;k=seg(T,at(18,'juntaron'),at(18,'quince')+.5);k>0 and cuenta(c,15502,k,'ESPECTADORES EN UN SOLO DÍA',y=640)
def vacio(c,t):
    c.drawPaint(P('#0E1A15'));c.save();cam(c,1+.02*t,960,520);grada(c,-60,60,2040,13,.012,0,8,62,21);c.restore();vel(c,.45,'#0E1A15');pelota(c,300+t*240,985,34,t*400);label(c,'¿Y HOY?',120,190,110,u(19))
def viaje(c,t):
    img(c,MIAMIN);palmera(c,1010,960,1.5,t=t);edificio(c,1440,940,.92);palmera(c,1850,980,1.7,t=t+1)
    c.save();q=skia.Path();q.addPoly([skia.Point(0,0),skia.Point(980,0),skia.Point(760,1080),skia.Point(0,1080)],True);c.clipPath(q,True);img(c,PRADO);caserio(c,300,900,1.25);arbol(c,640,900,1.1);vecino(c,520,1010,.95,1,t*4,1);c.restore();c.drawLine(985,-10,762,1090,P('paper',1,16))
    k=seg(RELOJ.t,at(20,'llenando')-.4,at(20,'miami')+.2);x=520+920*k;y=760-math.sin(k*3.14)*560;k>0 and k<1 and estela(c,x,y,28,190,ang=-50+100*k);k>0 and pelota(c,x,y,28,t*500)
    label(c,'¿CÓMO?',800,190,140,u(20),'red')
def apaga(c,t):
    img(c,MIAMIN);T=RELOJ.t;g=at(21,'desapareció');on=1 if T<g else (.0 if T>g+.7 or int((T-g)*14)%2 else 1);palmera(c,300,960,1.8,t=t);edificio(c,960,950,1.35,on);palmera(c,1660,970,2,t=t);on<1 and vel(c,.45);label(c,'¿POR QUÉ?',110,170,120,u(21),'red')
def rapida(c,t):
    c.drawPaint(P('#7E241E'))
    for i in range(26): r=random.Random(i);y=r.uniform(0,1080);x=(r.uniform(0,2600)-t*2600)%2700-400;rect(c,x,y,r.uniform(160,420),6,P('paper',.2))
    x=760+30*math.sin(t*3);estela(c,x,520,150,900,'amber');pelota(c,x,520,150,t*700);a=u(22,'pelota',.6);xx=2100-620*a;c.drawCircle(xx,520,150,P('ink',.9));text(c,'?',xx,612,240,'amber',ANTON,a,align='c');label(c,'¿SIGUE SIENDO LA MÁS RÁPIDA?',420,930,96,u(22,'sigue'))
def _in(c): img(c,PARED);vel(c,.5,'#2A1D14')
INT=cache(_in)
def ventana(c,t):
    img(c,INT);c.save();cam(c,1+.03*t,960,520);rect(c,560,130,800,640,P('#6F8790'));c.save();c.clipRect(skia.Rect.MakeXYWH(560,130,800,640));grad(c,'#55707B','#8FA39F',130,770);poly(c,[(560,770),(560,600),(800,520),(1080,610),(1360,540),(1360,770)],P('hill2'));lluvia(c,t,.75,190);c.restore()
    for r in((536,106,848,28),(536,766,848,28),(536,106,28,688),(1356,106,28,688),(948,130,24,640),(560,430,800,20)): rect(c,*r,P('wood'))
    rect(c,480,790,960,46,P('#8A5F36'));vecino(c,770,1180,2.1,2,0,1);
    x,y=1200,790;[c.drawCircle(x-80+i*40,y-92-(i%2)*24,30,P(['red','#A8322A','#7D9B3E'][i%3])) for i in range(5)];q=skia.Path();q.moveTo(x-150,y-92);q.quadTo(x,y-40,x+150,y-92);q.quadTo(x+120,y+4,x,y+4);q.quadTo(x-120,y+4,x-150,y-92);q.close();c.drawPath(q,P('#B98A4B'));c.save();c.clipPath(q,True);[c.drawLine(x-160+i*24,y-100,x-140+i*24,y+10,P('#8E6330',1,5)) for i in range(14)];c.restore();c.restore()
    label(c,'UN CHAVAL ABURRIDO',120,960,70,0)
SC=[(tiro,1),(tren,2),(brazo,3),(segundo,4),(dentro,5),(balanza,7),(cascos,8),(quince,9),(areitio,10),(casa,13),(costa,14),(taquilla,15),(dieciseis,16),(lleno,18),(vacio,19),(viaje,20),(apaga,21),(rapida,22),(ventana,23)]
MUS=[(1,'alegre'),(11,'misterio'),(15,'alegre'),(19,'misterio'),(20,'curioso'),(23,'sereno')]
SON=[('swish',(1,'lanzó'),.1),('ding',(1,'302')),('swish',2),('swish',(4,'segundo'),-.2),('pop',(6,'goma')),('wood',(7,'triple')),('wood',8,.6),('ding',(9,'quince')),('boom',(12,'sitio')),('pop',(14,'newport')),('pop',(17,'llegó')),('bell',(18,'juntaron')),('swish',(20,'llenando')),('boom',(21,'desapareció')),('swish',22)]

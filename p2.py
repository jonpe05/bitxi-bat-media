from tarta import *
import musica2
def lc(c,s,x,y,z,a,f='ink'): label(c,s,x-ancho(s,z)/2,y,z,a,f)
def tx(c,s,x,y,z,cl='ink',al='c'): RELOJ.texto and text(c,s,x,y,z,cl,align=al)
def pop_(c,x,y,a,f):
    if a>0: c.save();c.translate(x,y);c.scale(max(.01,ease(a)),max(.01,ease(a)));f();c.restore()
def antes(p,w=None,d=.4): return seg(RELOJ.t,at(p,w)-d,at(p,w)+.1) if w else seg(RELOJ.t,at(p)-d,at(p)+.1)
def _ny(c):
    grad(c,'#33424f','#C58B62');r=random.Random(8)
    for l,cl in((0,'#4a4f58'),(1,'#2b3038')):
        for i in range(17): x=i*122-40+l*50;h=r.randint(260,620)-l*130;w=r.randint(80,118);rect(c,x,900-h,w,h+200,P(cl));[rect(c,x+14+a*24,920-h+b*42,11,20,P('amber',.75)) for a in range(3) for b in range(h//52) if r.random()<.5]
    poly(c,[(930,170),(950,170),(958,320),(922,320)],P('#2b3038'));rect(c,900,320,80,600,P('#2b3038'))
NYC=cache(_ny)
def fachada(c,abierta=1):
    rect(c,560,400,800,640,P('#EFE3C4'));rect(c,590,560,250,480,P('#3a2a20'));rect(c,880,560,450,330,P('#F4D98f' if abierta else '#39434a'));rect(c,880,886,450,22,P('#7a5535'));[rect(c,880+i*148,560,8,330,P('#7a5535')) for i in range(4)];rect(c,540,400,840,120,P('green'));tx(c,'LA VIÑA',960,494,96,'paper')
def libreta(c,x,y,w,h,g,ti,n=5,cl='red'):
    c.save();c.translate(x,y);c.rotate(g);rect(c,-w/2+10,-h/2+12,w,h,P('ink',.28));rect(c,-w/2,-h/2,w,h,P('paper'));rect(c,-w/2,-h/2,w,h*.2,P(cl));tx(c,ti,0,-h/2+h*.15,h*.13,'paper');[rect(c,-w/2+30,-h/2+h*.3+i*h*.13,(w-60)*[1,.8,.93,.6,.86][i%5],8,P('grey',.7)) for i in range(n)];c.restore()
def nevera(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);oval(c,-150,-14,300,34,P('ink',.3));rrect(c,-130,-520,260,520,22,P('#E9EFEC'));rrect(c,60,-520,70,520,22,P('#C5D0CC'));rect(c,-130,-350,260,8,P('#93a19d'));rrect(c,-108,-470,14,90,6,P('#7d8b88'));rrect(c,-108,-320,14,140,6,P('#7d8b88'));c.restore()
def cafetera(c,x,y,s,t):
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-190,-230,380,70,14,P('#B9BFBE'));rect(c,-170,-165,340,120,P('#7d8586'));rrect(c,-200,-46,400,46,10,P('#B9BFBE'));rect(c,-190,-196,380,12,P('red'))
    for q in(-90,90): rrect(c,q-34,-160,68,26,6,P('#D5DAD8'));c.drawLine(q,-138,q,-112,P('ink',1,12));c.drawLine(q,-122,q+54,-116,P('ink',1,13));rrect(c,q-24,-82,48,36,8,P('paper'));c.drawLine(q,-112,q,-80,P('#4a2a18',.9,5))
    [rrect(c,-150+i*62,-262,48,32,6,P('paper')) for i in range(5)];c.restore();smoke(c,x-90*s,y-90*s,t,.35,'paper',.3)
def maleta(c,x,y,s,g=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(g);oval(c,-120,-10,250,30,P('ink',.3));c.drawLine(-40,-280,-40,-400,P('#8d9594',1,9));c.drawLine(40,-280,40,-400,P('#8d9594',1,9));rrect(c,-52,-416,104,22,9,P('ink'));rrect(c,-110,-290,220,270,24,P('red'));rrect(c,50,-290,60,270,24,P('#8f1f1c'));[rect(c,-84+i*46,-268,8,226,P('#7a1a18',.6)) for i in range(4)];rrect(c,-92,-240,66,44,6,P('amber'));c.drawCircle(-14,-118,34,P('paper'));c.drawCircle(-14,-118,20,P('green'));[c.drawCircle(q,-10,15,P('ink')) for q in(-76,76)];c.restore()
def dial(c,x,y,r,k):
    c.drawCircle(x+8,y+10,r,P('ink',.35));c.drawCircle(x,y,r,P('paper'));b=skia.Rect.MakeXYWH(x-r*.78,y-r*.78,r*1.56,r*1.56)
    for i,cl in enumerate(('#7FA37A','amber','flame','red')): c.drawArc(b,150+i*60,56,False,P(cl,1,r*.2))
    a=math.radians(165+k*205+3*math.sin(RELOJ.t*17)*k);c.drawLine(x,y,x+r*.7*math.cos(a),y+r*.7*math.sin(a),P('ink',1,r*.09));c.drawCircle(x,y,r*.15,P('ink'))
def persona59(c,x,y,s,k,ph,dirn,m=0):
    cl=('#7a3b35','#C9A24B','#33525a','#B5563F')[k%4];pe=('#2b211c','#5a3a22','#3a2a20','#8a5d3b')[k%4];w=math.sin(ph)*17;c.save();c.translate(x,y-abs(math.sin(ph))*4*s);c.scale(s*dirn,s);L='skin' if m else '#3d4247'
    for q in(-1,1): c.drawLine(q*6,-122,q*(w*.8+6),-64,P(L,1,13 if m else 23));c.drawLine(q*(w*.8+6),-64,q*(w*1.6+8),-8,P(L,1,11 if m else 19));c.drawLine(q*(w*1.6+8)-3,-4,q*(w*1.6+8)+13,-4,P('ink',1,11))
    if m: poly(c,[(-26,-140),(26,-140),(48,-52),(-46,-52)],P(cl));poly(c,[(8,-140),(26,-140),(48,-52),(18,-52)],P('ink',.15))
    rrect(c,-30,-218,57,104 if not m else 88,14,P(cl));rect(c,-30,-140,57,8,P('ink',.5))
    if not m: poly(c,[(-4,-218),(18,-218),(8,-180)],P('paper'))
    if m: oval(c,-28,-276,50,52,P(pe));c.drawCircle(-24,-268,17,P(pe))
    oval(c,-16,-264,37,44,P('skin'));c.drawCircle(1,-243,5,P('#d9a585'))
    if m: q=skia.Path();q.moveTo(-20,-240);q.cubicTo(-26,-284,16,-284,21,-258);q.cubicTo(8,-264,-6,-258,-10,-238);q.close();c.drawPath(q,P(pe))
    else: rect(c,-17,-252,12,18,P(pe));oval(c,-30,-277,58,24,P('ink'));rect(c,-3,-283,5,8,P('ink'))
    c.drawLine(0,-200,-2-w*.7,-160,P(cl,1,17));c.drawLine(0,-200,-2-w*.7,-160,P('ink',.12,17));c.drawLine(-2-w*.7,-160,12-w,-128,P(cl,1,15));c.drawCircle(13-w,-123,8,P('skin'));c.restore()
# ---- escenas
def abre(c,t):
    c.save();cam(c,1.02+.02*t,960,700);img(c,STREET,-190);fachada(c);glow(c,1100,720,360,.4);bandera(c,t,300,14)
    for i,(x,d) in enumerate(((120,1),(1500,-1),(1690,-1),(360,1))): persona59(c,x+d*48*t,1070,1.45,i,t*4,d,i%2)
    c.restore();rect(c,0,0,W,H,P('#A8743A',.16));label(c,'OCTUBRE DE 1959',120,170,86,u(1,'octubre'));label(c,'UN BAR DE BARRIO',120,310,72,u(2,'barrio'),'green')
def familia(c,t):
    c.save();cam(c,1.03+.012*t,960,700);img(c,BAR);h=u(3,'hermanos',.4,-.2);w=u(3,'mujeres',.4,-.2);k=u(4,'hijo',.4,-.3);X=((520,0,0,1),(740,2,1,-1),(1180,3,0,1),(1400,1,1,-1))
    for x,q,m,d in X:
        a=w if m else h
        if a>0: persona59(c,x,1060+(1-ease(a))*300,1.9,q,0,d,m)
    if k>0: c.save();c.translate(0,(1-ease(k))*300);gente(c,1290,1080,1.05,0,0,1,None,.6+.3*math.sin(t*6));c.restore()
    c.restore();label(c,'DOS HERMANOS Y SUS MUJERES',120,170,76,h) if RELOJ.t<at(4) else label(c,'EL HIJO: SANTIAGO',120,170,86,u(4,'santiago'),'green')
def barra87(c,t):
    e=seg(t,.1,1.7);b=u(5,'regañadientes',.4,-.3);c.save();cam(c,1.05+.02*t,960,640);img(c,BAR);c.save();c.clipRect(skia.Rect.MakeXYWH(-200,-200,2400,1012));cocinero(c,1560-560*e,1085,2.2,-1,t*7*(e<1));c.restore();rect(c,-100,810,2200,34,P('#8a5d3b'));plato(c,560,812,.5);[rrect(c,1290+i*74,756,50,56,8,P('#D7E2E0',.85)) for i in range(4)]
    gente(c,380,1100,1.7,3,0,1);gente(c,1560,1100,1.7,1,0,-1);c.restore();label(c,'1987',120,190,150,u(5,'1987'));label(c,'A REGAÑADIENTES',120,340,76,b,'red');bocadillo(c,'UF...',1010,420,b,84)
def sinsaber(c,t):
    s=u(6,'saber',.4,-.2);c.save();cam(c,1.02+.02*t,960,640);img(c,COC,0);nevera(c,1480,1030,1.2);cocinero(c,860,1070,2.25,1,0,.55,0);x,y=1010,690
    c.save();c.translate(x,y);c.rotate(4*math.sin(t*3));rrect(c,60,-10,170,18,8,P('ink'));oval(c,-110,-30,220,54,P('#2b2f31'));oval(c,-92,-26,184,38,P('#4a4f52'));oval(c,-50,-22,100,26,P('paper'));oval(c,-16,-20,36,18,P('amber'));c.restore()
    smoke(c,x,y-30,t+2,.9,'#5b5148',.45);tarta(c,420,652,.01,t);c.restore();label(c,'LLEVAR UN BAR...',120,170,80,u(6,'bar'));label(c,'...¿SIN SABER COCINAR?',120,310,80,s,'red')
def libros(c,t):
    d=u(7,'días',.5,-.3);p=u(7,'probaba',.4,-.2);c.save();cam(c,1.0+.014*t,900,600);img(c,DESK)
    for i,cl in enumerate(('red','green','#33525a','#C9A24B')): c.save();c.translate(330+i*16,760-i*34);c.rotate(-8+i*5);rrect(c,-210,-140,420,280,10,P('ink',.35));rrect(c,-216,-150,420,280,10,P(cl));rect(c,-216,-150,34,280,P('ink',.25));rect(c,-130,-80,250,40,P('paper',.8));c.restore()
    c.save();c.translate(940,600);c.rotate(-2);rect(c,-330,-240,680,500,P('ink',.35));rect(c,-340,-250,340,500,P('paper'));rect(c,0,-250,340,500,P('#E9DFC6'));rect(c,-6,-250,12,500,P('#CDBF9C'))
    [rect(c,40,-190+i*38,260*[1,.85,.95,.6][i%4],9,P('grey',.7)) for i in range(int(11*seg(t,.2,2.6)))];oval(c,-280,-170,220,220,P('#CDBF9C'));c.restore();tarta(c,768,600,.42,t);c.restore()
    if p>0: pluma(c,1230,820)
    if d>0:
        c.save();c.translate(1550,560+(1-ease(d))*700);c.rotate(4);rrect(c,-230,-270,480,560,16,P('ink',.35));rrect(c,-240,-280,480,560,16,P('paper'));rrect(c,-240,-280,480,110,16,P('red'));tx(c,'DÍAS LIBRES',0,-200,68,'paper')
        for i in range(28): x,y=-186+(i%7)*62,-110+(i//7)*92;o=i%7==1;rrect(c,x-24,y-28,48,66,8,P('amber' if o and d>=.9 else '#DDD3BB'))
        c.restore()
    label(c,'LIBROS DE COCINA',120,170,80,u(7,'libros'))
def pruebas(c,t):
    fondo(c);a=u(8,'mousse',.4,-.2);b=u(8,'albóndigas',.4,-.2);c.save();cam(c,1.0+.02*t,960,800);mesa(c,960,860,1700)
    def mo(): c.save();c.scale(1.7,1.7);oval(c,-90,-16,180,34,P('stone2'));rect(c,-8,-80,16,70,P('#BFD0CE'));poly(c,[(-100,-230),(100,-230),(50,-74),(-50,-74)],P('#D7E2E0'));poly(c,[(-90,-214),(90,-214),(46,-84),(-46,-84)],P('#5A2D17'));[c.drawCircle(-52+i*52,-226-(i==1)*26,40,P('#6B351A')) for i in range(3)];c.drawCircle(4,-282,14,P('red'));c.restore()
    def al(): c.save();c.scale(1.55,1.55);oval(c,-190,-46,380,84,P('stone2'));oval(c,-190,-56,380,82,P('paper'));oval(c,-150,-46,300,56,P('#B5402C'));[(c.drawCircle(x,y,38,P('#6f4428')),c.drawCircle(x-10,y-11,20,P('#8c5a36'))) for x,y in((-88,-44),(0,-36),(88,-44),(-44,-84),(46,-84),(0,-124))];c.restore()
    pop_(c,520,850,a,mo);pop_(c,1370,850,b,al);c.restore();lc(c,'MOUSSE DE CHOCOLATE',520,270,72,a);lc(c,'ALBÓNDIGAS',1370,270,72,b,'red')
def nueva(c,t):
    g=u(10,'galleta',.4,-.2);c.save();cam(c,1.0+.016*t,960,760);img(c,NYC);rect(c,0,900,W,180,P('#8a5d3b'));rect(c,0,900,W,14,P('#a47c55'));plato(c,960,960,1.9);k=antes(9,'tarta',.6);c.save();c.translate(0,-500*(1-k));c.translate(960,948);c.scale(1.9,1.9);poly(c,[(-150,-22),(140,-22),(140,8),(-150,8)],P('amber' if g and math.sin(t*9)>0 and RELOJ.t<at(10,'galleta')+1 else '#A8743A'));[c.drawCircle(-130+i*28,-8+(i%2)*6,4,P('#7d5326')) for i in range(10)];c.restore()
    trozo(c,960,948-44-500*(1-k),1.9,t,0,0,'#FBF3D8');c.restore();tit(c,'TARTA DE QUESO',u(9,'tarta'));tit(c,'AL ESTILO DE NUEVA YORK',u(9,'estilo'),1);tag(c,'BASE DE GALLETA',1200,945,1370,740,g)
def pequena(c,t):
    k=seg(RELOJ.t,at(11),at(11,'pequeña')+.5);T=u(11,'tiempo',.4,-.15);S=u(11,'espacio',.4,-.15);c.save();cam(c,1.04,960,600);img(c,COC);horno(c,1290,1010,.95,t,.6);cocinero(c,880,1060,1.95,-1,0,.4+.25*math.sin(t*7))
    r=random.Random(2);[poly(c,[(x,y),(x+26,y-14),(x+44,y+6),(x+14,y+16)],P(r.choice(['#A8743A','#8F5F2C','#C08a4c']))) for x,y in [(r.randint(200,640),632-r.randint(0,46)) for _ in range(44)]]
    c.save();c.translate(700+26*math.sin(t*7),622);rrect(c,-90,-22,180,44,18,P('#D8B07A'));rrect(c,-130,-9,42,18,8,P('#8a5d3b'));rrect(c,88,-9,42,18,8,P('#8a5d3b'));c.restore();c.restore()
    w=190*k;rect(c,0,0,w,H,P('#3a2a20'));rect(c,W-w,0,w,H,P('#3a2a20'));rect(c,w-14,0,14,H,P('#5f3e27'));rect(c,W-w,0,14,H,P('#5f3e27'));lc(c,'COCINA PEQUEÑA',960,150,84,u(11,'pequeña'))
    if T>0: c.drawCircle(1500,330,120*ease(T),P('ink'));c.drawCircle(1500,330,104*ease(T),P('paper'));[c.drawLine(1500,330,1500+l*math.cos(t*v),330+l*math.sin(t*v),P(q,1,9)) for l,v,q in((84,6,'red'),(54,.8,'ink'))];lc(c,'TIEMPO',1500,530,60,T,'red')
    lc(c,'ESPACIO',500,530,60,S,'red')
def fuera(c,t):
    k=seg(RELOJ.t,at(12,'quitó')-.25,at(12,'quitó')+.45);grad(c,'#7f1d1a','#4a1010');glow(c,960,640,800,.3);c.save();cam(c,1.05+.03*t,960,700);plato(c,960,900,2.1);c.save();c.translate(960+1500*k,890-200*math.sin(k*3));c.rotate(40*k);c.scale(2,2);rect(c,-186,-34,372,38,P('#A8743A'));oval(c,-186,-30,372,68,P('#A8743A'));oval(c,-186,-66,372,68,P('#8F5F2C'));c.restore();tarta(c,960,890-60*(1-seg(k,.4,1)),2.0,t,.5*k,0);c.restore()
    lc(c,'FUERA GALLETA',960,220,130,u(12,None,.3,.1),'ink')
def sube(c,t):
    k=seg(RELOJ.t,at(13,'subió')-.2,at(13,'normal'));c.save();cam(c,1.06+.05*t,1250,600);img(c,COC);horno(c,1330,1040,1.35,t,.35+.75*k);glow(c,1330,700,520,.35*k,'flame');c.restore();dial(c,560,600,270,.12+.8*k);label(c,'MÁS CALOR DE LO NORMAL',120,170,86,u(13,'horno'),'red')
def recetas(c,t):
    j=seg(RELOJ.t,at(14,'recetas')+.5,at(14,'recetas')+1.4);d=u(14,'dos',.4,-.2);c.save();cam(c,1.0+.014*t,960,600);img(c,DESK)
    for i in range(3):
        a=seg(RELOJ.t,at(14)+i*.25-.1,at(14)+i*.25+.3)
        if a>0 and j<1: x=420+i*540;c.save();c.translate(x+(960-x)*j,620);c.scale(1-.75*j,1-.75*j);libreta(c,0,(1-a)*-700,400,560,(-6,2,7)[i],'RECETA %d'%(i+1),5,('red','green','#33525a')[i]);c.restore()
    if j>.5: q=seg(j,.5,1);plato(c,700,800,1.5*q);tarta(c,700,795,1.45*q,t,.4)
    if d>0:
        n=int(24*seg(RELOJ.t,at(14,'dos'),at(14,'afinarla')+.4));c.save();c.translate(1420,620);c.scale(ease(d),ease(d));[rrect(c,-210+i*7,-230+i*7,420,460,14,P('#CDBF9C' if i<3 else 'paper')) for i in range(4)];rrect(c,-189,-209,420,100,14,P('red'));tx(c,'MES',21,-132,78,'paper');tx(c,str(max(1,n)),21,150,250,'ink');c.restore()
    c.restore();label(c,'TRES RECETAS',120,170,86,u(14,'tres'));label(c,'UNOS DOS AÑOS DE PRUEBAS',820,170,76,d,'red')
def fechas(c,t):
    c.save();cam(c,1.0+.01*t,960,560);img(c,PARED);c.restore();vel(c,.35);a=u(15,'1990',.4,-.6);b=u(15,'otras',.4,-.1)
    for x,a,y,s,cl,g in((530,a,'1990','LA VIÑA','green',-2),(1390,b,'1988','OTRAS FUENTES','red',2)):
        if a>0: c.save();c.translate(x,600+(1-ease(a))*600);c.rotate(g);rrect(c,-330,-290,680,600,20,P('ink',.4));rrect(c,-340,-300,680,600,20,P('paper'));rrect(c,-340,-300,680,130,20,P(cl));tx(c,s,0,-206,84,'paper');tx(c,y,0,90,270);c.restore();trozo(c,x,850+(1-ease(a))*600,.45,t,.4)
    lc(c,'¿EN QUÉ AÑO NACIÓ?',960,170,86,u(15,'fecha'))
def ingre(c,t):
    fondo(c,'#DCE0D2');[rect(c,i*120,0,3,700,P('#C2C9BA')) for i in range(17)];[rect(c,0,i*120,W,3,P('#C2C9BA')) for i in range(6)];c.save();cam(c,1.0+.008*t,960,700);rect(c,0,760,W,330,P('#A47C55'));rect(c,0,760,W,18,P('#C09468'))
    def q(): rrect(c,-120,-120,240,126,14,P('#DDE6E8'));rrect(c,-120,-120,240,40,14,P('#B9CDD2'));rrect(c,-100,-190,200,86,12,P('#FFFDF2'));rect(c,50,-190,50,86,P('#E8E2CC'))
    def hu(): [oval(c,x-46,y-120,92,120,P(k)) for x,y,k in((-70,0,'#D9A878'),(70,0,'#C98F5E'),(0,8,'#E6BC90'))];[oval(c,x-26,y-104,26,36,P('paper',.35)) for x,y in((-70,0),(70,0),(0,8))]
    def az(): poly(c,[(-110,0),(110,0),(96,-90),(-96,-90)],P('red'));oval(c,-98,-140,196,100,P('paper'));[rrect(c,-60+i*52,-168+(i%2)*18,42,42,6,P('#FFFDF2')) for i in range(3)]
    def na(): poly(c,[(-90,0),(90,0),(70,-190),(-70,-190)],P('#D7E2E0'));poly(c,[(-86,0),(86,0),(74,-140),(-74,-140)],P('#FFFDF2'));poly(c,[(-70,-190),(-104,-214),(-40,-190)],P('#D7E2E0'));c.drawArc(skia.Rect.MakeXYWH(50,-160,90,110),-90,180,False,P('#B9CDD2',1,16))
    def ha(): poly(c,[(-44,-4),(44,-4),(30,-26),(-30,-26)],P('#CDBF9C'));poly(c,[(-52,-26),(52,-26),(0,-74)],P('#FBF6E6'));[c.drawCircle(x,-2,5,P('paper')) for x in(-66,-54,60,72)]
    for i,(s,w,f) in enumerate((('QUESO CREMA','queso',q),('HUEVOS','huevos',hu),('AZÚCAR','azúcar',az),('NATA','nata',na),('POCA HARINA','harina',ha))):
        x=235+i*358;a=u(16,w,.35,-.1);oval(c,x-140,850,280,44,P('ink',.18)) if a>0 else None;pop_(c,x,870,a,lambda f=f:(c.scale(1.35,1.35),f()));lc(c,s,x,1000,52,a,'ink' if i<4 else 'red')
    c.restore();label(c,'CINCO INGREDIENTES',120,170,90,u(16,'cinco'))
def porque(c,t):
    a=u(17,'tostada',.4,-.2);b=u(17,'cremosa',.4,-.2);grad(c,'#2b1b1e','#120d0f');glow(c,960,640,800,.4);c.save();cam(c,1.02+.03*t,960,760);mesa(c,960,900,1300);plato(c,960,890,2.1);trozo(c,960,880,2.3,t,.7*b);c.restore();tit(c,'¿POR QUÉ?',u(17,'por'));tag(c,'TOSTADA POR FUERA',1010,520,1240,330,a);tag(c,'CREMOSA POR DENTRO',850,780,590,430,b)
def hornos(c,t):
    b=antes(19,'golpe',.7);a=u(18,'suave',.4,-.3)
    for x0,h,num,k,z in((0,.25,'',1,0),(968,1.25,'',b,1)):
        c.save();c.clipRect(skia.Rect.MakeXYWH(x0,0,952,H));c.save();cam(c,1.02+.008*t,x0+476,700);c.translate(x0-(300 if z else 0),0);img(c,COC);c.restore();x=x0+476;horno(c,x+(4*math.sin(t*31)*k if z else 0),1030,1.25,t,h if z==0 else .2+h*k)
        if z: glow(c,x,730,520,.6*k,'flame');vel(c,.7*(1-k)) if k<1 else None
        c.restore();dial(c,x0+476,250+40,1 if (z and k<=0) else 100,.16 if not z else .16+.78*k) if not z or k>.05 else None
    rect(c,952,0,16,H,P('paper'));lc(c,'LO NORMAL: SUAVE',476,1000,72,a,'green');lc(c,'ESTA: GOLPE DE CALOR',1444,1000,72,u(19,'golpe'),'red')
def corte(c,x,y,s,t,do,tb):
    """seccion de la tarta: do=dorado 0..1, tb=temblor del centro"""
    mz=lambda a,b,k:'#%02x%02x%02x'%tuple(int(a[i]+(b[i]-a[i])*k) for i in range(3));c.save();c.translate(x,y);c.scale(s,s);oval(c,-430,-20,860,70,P('ink',.4));rrect(c,-410,-330,820,340,34,P(mz((246,230,180),(78,38,20),do)));rrect(c,-392,-296,784,300,28,P(mz((246,230,180),(185,122,53),do)));rrect(c,-368,-272,736,268,30,P('#F6E6B4'));w=6*tb*math.sin(t*12)
    q=skia.Path();q.moveTo(-250,-20);q.cubicTo(-230+w*3,-250+w,230+w*3,-250-w,250,-20);q.close();c.drawPath(q,P('#FFF6D6'));q=skia.Path();q.moveTo(-160,-20);q.cubicTo(-140+w*5,-180+w*2,140+w*5,-180-w*2,160,-20);q.close();c.drawPath(q,P('#FFFCEB'));c.restore()
def seccion(c,t):
    f=u(20,'entra',.6,-.5);d=seg(RELOJ.t,at(21),at(21,'doran')+.4);e=u(22,'huevo',.5,-.2);z=seg(RELOJ.t,at(22)-.3,at(22)+.6);r=seg(RELOJ.t,at(21)-.2,at(21)+.5)*(1-z);grad(c,'#8a3320','#43160f');glow(c,960,600,1000,.35+.05*math.sin(t*6),'flame');c.save();cam(c,1.0+.14*r+.42*z+.006*t,960+120*r,560+230*z-60*r);corte(c,960,860,1.12,t,d,.3+.9*z)
    if f>0:
        o=26*math.sin(t*5)
        for x1,y1,x2,y2 in((960,230-0,960,440),(620,250,680,450),(1300,250,1240,450),(180,560,440,620),(180,760,440,740),(1740,560,1480,620),(1740,760,1480,740)):
            L=math.hypot(x2-x1,y2-y1);dx,dy=(x2-x1)/L*o,(y2-y1)/L*o;flecha(c,[(x1+dx,y1+dy),(x2+dx,y2+dy)],f,'flame',22)
    if z>0: [ (oval(c,960+x-34,700+y-22+3*math.sin(t*3+x),68,44,P('paper',.9*e)),c.drawCircle(960+x,700+y+3*math.sin(t*3+x),13,P('amber',e))) for x,y in((-90,60),(0,10),(95,62))]
    c.restore()
    if RELOJ.t<at(21)-.1: label(c,'EL CALOR ENTRA DESDE FUERA',120,170,80,u(20,'fuera',.4,-.4),'red')
    elif RELOJ.t<at(22)-.1: label(c,'ARRIBA Y EN LOS BORDES',120,150,76,u(21,'arriba'));label(c,'AZÚCAR + PROTEÍNAS: SE DORAN',120,1000,72,u(21,'azúcar'),'red')
    else: label(c,'EN EL CENTRO',120,150,76,u(22,'centro'));label(c,'EL HUEVO, CASI SIN CUAJAR',120,1000,72,u(22,'cuajar',.4,-.6),'green')
def tiembla(c,t):
    k=u(23,'tiembla',.4,-.1);c.save();cam(c,1.04+.04*t,960,640);img(c,COC);horno(c,1430,1010,1.1,t,.9);cocinero(c,480,1070,2.2,1,0,.3);mesa(c,840,840,600);plato(c,860,830,1.5);tarta(c,860,825,1.45,t,.4+1.3*k)
    if k>0: [c.drawArc(skia.Rect.MakeXYWH(860-330-i*34,560-i*10,120,240+i*20),120,120,False,P('red',.9-.25*i,10)) or c.drawArc(skia.Rect.MakeXYWH(860+210+i*34,560-i*10,120,240+i*20),-60,120,False,P('red',.9-.25*i,10)) for i in range(2)]
    c.restore();label(c,'SI TIEMBLA, ESTÁ EN SU PUNTO',120,170,80,u(23,'tiempo',.3,-.3),'green')
def noquemada(c,t):
    n=u(24,'quemada',.5,-.1);c.save();cam(c,1.0+.02*t,960,600);img(c,DESK);plato(c,1180,850,2.0);tarta(c,1180,850,1.85,t,.25);c.restore();c.save();cam(c,1.0,500,1080);cocinero(c,430,1190,2.7,1,0,.8+.15*math.sin(t*9));c.restore()
    w=ancho('QUEMADA',150);label(c,'QUEMADA',1180-w/2,330,150,seg(t,.1,.4),'ink')
    if n>0: c.drawLine(1180-w/2-40,300,1180-w/2-40+(w+80)*n,262,P('red',1,26))
def chef(c,t):
    n=u(26,'nevera',.4,-.1);c.save();cam(c,1.02+.012*t,960,640);img(c,COC,0);nevera(c,1420,1030,1.35);tarta(c,270,652,.6,t,.2);h=u(26,'chef',.5,-.5);cocinero(c,1010,1070,2.0,-1)
    if h>0: x=-200+760*ease(h);gente(c,x,1080,2.1,1,t*5*(h<1),1,None,.7);rrect(c,x-46,1080-2.1*300,96,80,12,P('paper'));oval(c,x-64,1080-2.1*300-62,132,96,P('paper'))
    c.restore();label(c,'1997',120,190,150,u(25,'1997'))
    if n>0: aspa(c,1430,660,210,n,38);label(c,'SIN NEVERA',1180,170,90,n,'red')
    bocadillo(c,['¿Y SI NO','LA ENFRÍAS?'],720,400,seg(RELOJ.t,at(26,'sugirió')-.1,at(26,'sugirió')+.3),66)
def cafe(c,t):
    b=u(27,'blanda',.4,-.2);k=u(27,'cafetera',.4,-.3);v=seg(RELOJ.t,at(27,'empezó'),at(27,'empezó')+1.6);c.save();cam(c,1.04+.014*t,960,700);img(c,BAR);c.save();c.clipRect(skia.Rect.MakeXYWH(-200,-200,2400,1012));cocinero(c,1000,1075,2.1,1,0,.4*v);c.restore();rect(c,-100,810,2200,34,P('#8a5d3b'));pop_(c,1420,812,k,lambda:cafetera(c,0,0,1.25,t));x=560+400*0;x=620+(420)*seg(RELOJ.t,at(27,'puso')-.2,at(27,'cafetera')+.2);plato(c,x,822,1.0);tarta(c,x,818,.95,t,.3+.7*b*(1-k))
    for i in range(4):
        a=seg(v,i*.22,i*.22+.3)
        if a>0: gente(c,(170,390,1650,1810)[i],1110+(1-a)*400,1.7,i,0,1 if i<2 else -1,None,.6+.3*math.sin(t*5+i))
    c.restore();label(c,'MÁS BLANDA',120,170,86,b);label(c,'JUNTO A LA CAFETERA',800,170,76,k,'green');label(c,'...Y SE VENDE MÁS',120,320,86,u(27,'venderse',.4,-.2),'red')
def desahucio(c,t):
    d=u(28,'desahucio',.35,-.15);c.save();cam(c,1.04+.02*t,960,700);img(c,STREET,-190);fachada(c,0);rect(c,-200,-200,2400,1500,P('night',.52));c.save();c.translate(0,0);rain=random.Random(5);[c.drawLine(x,(y+t*900)%1200-60,x-14,(y+t*900)%1200,P('paper',.22,3)) for x,y in [(rain.randint(0,1950),rain.randint(0,1200)) for _ in range(90)]];c.restore();cocinero(c,430,1070,1.9,1);c.restore()
    if d>0: s=1+.7*(1-ease(d));c.save();c.translate(1130,690);c.rotate(-5);c.scale(s,s);rect(c,-300,-190,620,400,P('ink',.45));rect(c,-310,-200,620,400,P('paper',min(1,d*2)));tx(c,'DESAHUCIO',0,0,128,'red');[rect(c,-250,60+i*34,500-i*90,9,P('grey',.8)) for i in range(3)];c.drawCircle(0,-172,14,P('red'));c.restore()
    label(c,'AÑOS DESPUÉS',120,170,86,u(28,'años'))
def llega(c,t):
    k=seg(RELOJ.t,at(29)-.2,at(29,'maleta')+.3);c.save();cam(c,1.05+.05*t,960,800);img(c,STREET,-190);fachada(c);rect(c,-200,-200,2400,1500,P('night',.35));glow(c,1100,720,520,.6);x=-250+1060*k;gente(c,x+230,1070,1.9,2,t*5*(k<1),1);maleta(c,x,1070,1.0,10*(k<1));c.restore();label(c,'¿QUIÉN LLEGA?',120,170,100,u(29,'maleta',.4,-.1),'red')
SC=[(abre,1),(familia,3),(barra87,5),(sinsaber,6),(libros,7),(pruebas,8),(nueva,9),(pequena,11),(fuera,12),(sube,13),(recetas,14),(fechas,15),(ingre,16),(porque,17),(hornos,18),(seccion,20),(tiembla,23),(noquemada,24),(chef,25),(cafe,27),(desahucio,28),(llega,29)]
MUS=[(1,'sereno'),(5,'curioso'),(12,'alegre'),(17,'curioso'),(25,'alegre'),(28,'misterio')]
SON=[('bell',(1,'octubre'),0,.05),('pop',(4,'santiago')),('wood',(5,'regañadientes')),('pop',(8,'mousse')),('pop',(8,'albóndigas')),('ding',(10,'galleta')),('swish',(12,'quitó'),-.2),('txala',13,-.2,.05),('pop',(14,'dos')),('pop',(15,'otras')),('pop',(16,'queso')),('pop',(16,'huevos')),('pop',(16,'azúcar')),('pop',(16,'nata')),('ding',(16,'harina')),('swish',(19,'golpe'),-.4),('pop',(23,'tiembla')),('swish',(24,'quemada')),('bell',(25,'1997'),0,.05),('pop',(26,'nevera')),('ding',(27,'venderse')),('boom',(28,'desahucio'),0,.06),('pasos',29,-.1,.05)]

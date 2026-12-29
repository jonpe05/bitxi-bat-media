# Dibujos propios del video 02. En cada parte: from tarta import *
from decor import *
def tarta(c,x,y,s=1,t=0,tb=0,papel=1,base=0,corte=0):
    """tarta entera; (x,y)=centro de la base. tb=temblor 0..1, papel=papel de horno, base=galleta 0..1"""
    c.save();c.translate(x,y);c.scale(s,s);oval(c,-215,-26,430,74,P('ink',.28))
    if base>0: rect(c,-186,-34,372,34*base+4,P('#A8743A'));oval(c,-186,-34,372,68,P('#8F5F2C'));c.translate(0,-30*base)
    c.skew(.05*tb*math.sin(t*13),0);k=1+.025*tb*math.sin(t*13+1);c.scale(1/k,k)
    if papel:
        r=random.Random(4);pts=[(-188,0)]+[(-196+i*28,-168-(i%2)*26-r.random()*22) for i in range(15)]+[(188,0)];poly(c,pts,P('#D9C9A2'))
    rect(c,-180,-130,360,130,P('#D9A052'));oval(c,-180,-34,360,68,P('#D9A052'));rect(c,60,-130,120,130,P('#B97A35',.55));oval(c,60,-32,120,60,P('#B97A35',.25))
    rect(c,-180,-130,360,26,P('#9A5A28'));oval(c,-180,-166,360,72,P('#7A3F1E'));oval(c,-164,-160,328,60,P('#4E2614'));oval(c,-120,-154,170,34,P('#6B351A'));oval(c,10,-142,110,24,P('#38190D'));oval(c,-70,-150,60,10,P('#A8693A',.7))
    if papel: poly(c,[(-188,0)]+[(-188+i*25,-62-(i%2)*24-(8 if i%3 else 0)) for i in range(16)]+[(188,0)],P('#EFE3C4'));[c.drawLine(-160+i*52,-4,-166+i*54,-60,P('#CDBB92',.8,3)) for i in range(7)];oval(c,-188,-26,376,52,P('#EFE3C4'))
    c.restore()
def trozo(c,x,y,s=1,t=0,tb=0,base=0,cl='#F6E6B4'):
    """porcion vista de lado; (x,y)=centro de la base"""
    c.save();c.translate(x,y);c.scale(s,s);oval(c,-170,-16,350,40,P('ink',.25))
    if base>0: poly(c,[(-150,-22),(140,-22),(140,8),(-150,8)],P('#A8743A',base));c.translate(0,-26*base)
    c.skew(.06*tb*math.sin(t*13),0);q=skia.Path();q.moveTo(-152,-4);q.lineTo(-146,-118);q.lineTo(140,-128);q.lineTo(140,0);q.cubicTo(60,8,-60,6,-152,-4);q.close();c.drawPath(q,P(cl))
    q=skia.Path();q.moveTo(-90,-6);q.cubicTo(-60,-92,70,-96,110,-8);q.close();c.drawPath(q,P('#FFF6D6',.7));rect(c,122,-128,18,128,P('#C98A45'))
    poly(c,[(-150,-114),(140,-124),(140,-146),(20,-176),(-146,-128)],P('#5A2D17'));poly(c,[(-100,-126),(60,-136),(20,-160)],P('#7A3F1E'));c.restore()
def plato(c,x,y,s=1): oval(c,x-215*s,y-30*s,430*s,64*s,P('stone2'));oval(c,x-215*s,y-38*s,430*s,60*s,P('paper'));oval(c,x-150*s,y-28*s,300*s,38*s,P('#DDD8C6'))
def _bar(c):
    rect(c,0,0,W,H,P('#D8C9A3'));rect(c,0,560,W,300,P('#B9A67C'))
    for y in(250,420):
        rect(c,150,y,1010,16,P('#6b4a30'));r=random.Random(y)
        for i in range(21): x=172+i*47;h=r.randint(74,112);k=r.choice(['#2F5D45','#7a2f28','#8a6a3e','#33525a','#C9A24B']);rrect(c,x,y-h+24,28,h-24,6,P(k));rect(c,x+9,y-h-4,10,32,P(k));rect(c,x+3,y-h*.55,22,20,P('paper',.75))
    rect(c,1260,180,470,330,P('#6b4a30'));rect(c,1276,196,438,298,P('#26352E'));[rrect(c,1310,240+i*50,[250,310,200,280,230][i],12,5,P('paper',.55)) for i in range(5)];[rect(c,1630,240+i*50,50,12,P('amber',.7)) for i in range(5)]
    for x in(430,960,1490): c.drawLine(x,0,x,86,P('ink',1,6));poly(c,[(x-58,130),(x+58,130),(x+22,84),(x-22,84)],P('green'));glow(c,x,150,260,.35)
    rect(c,0,810,W,34,P('#8a5d3b'));rect(c,0,844,W,236,P('#5f3e27'));[rect(c,30+i*240,874,200,170,P('#6f4a30')) for i in range(8)]
BAR=cache(_bar)
def _coc(c):
    rect(c,0,0,W,H,P('#DCE0D2'))
    for i in range(25): rect(c,i*80,0,3,760,P('#C2C9BA'))
    for i in range(10): rect(c,0,i*80,W,3,P('#C2C9BA'))
    rect(c,0,760,W,320,P('#8D8068'));rect(c,0,760,W,14,P('#6E634F'));rect(c,120,150,560,18,P('#7a5535'))
    for i in range(6): x=150+i*88;rrect(c,x,86,58,64,8,P(['#C4473A','#E4DAC0','#2F5D45','#D9A441','#E4DAC0','#7a5535'][i]));rect(c,x+6,76,46,12,P('#4b4238'))
    rect(c,120,650,820,30,P('#A47C55'));rect(c,140,680,780,320,P('#7a5535'));[rect(c,160+i*260,710,230,260,P('#8a6547')) for i in range(3)];[c.drawCircle(275+i*260,740,9,P('amber')) for i in range(3)]
COC=cache(_coc)
def horno(c,x,y,s,t,on=1,num=''):
    """horno de frente; (x,y)=centro abajo"""
    c.save();c.translate(x,y);c.scale(s,s);rrect(c,-250,-560,500,560,18,P('#3A3F42'));rect(c,-250,-470,500,8,P('#22272a'));[c.drawCircle(-190+i*62,-514,20,P('#9aa0a0')) for i in range(3)];[c.drawLine(-190+i*62,-514,-190+i*62+13*math.cos(-1+i*.9*on),-514+13*math.sin(-1+i*.9*on),P('ink',1,5)) for i in range(3)]
    rrect(c,40,-540,180,54,8,P('ink'));text(c,num,130,-496,44,'flame',align='c') if num else None
    rrect(c,-205,-430,410,330,14,P('#1b1512'));on and glow(c,0,-250,300,.55*on+.05*math.sin(t*7),'flame');rect(c,-190,-150,380,8,P('#8a8f90'));tarta(c,0,-150,.82,t,.3);on and [rrect(c,-170,-116,340,8,4,P('flame',.6+.3*math.sin(t*9)))]
    rrect(c,-205,-430,410,330,14,P('paper',.07));poly(c,[(-180,-430),(-90,-430),(-190,-230),(-205,-230),(-205,-390)],P('paper',.12));rrect(c,-170,-70,340,20,10,P('#c8cccc'));c.restore()
def cocinero(c,x,y,s,dirn=1,ph=0,brazo=0,gorro=0):
    """el hostelero, sin parecido con nadie: camisa blanca y delantal verde"""
    c.save();c.translate(x,y-abs(math.sin(ph))*4*s);c.scale(s*dirn,s);sw=math.sin(ph)*17
    for q in(-1,1): c.drawLine(0,-122,q*(sw*.8+5),-64,P('#2f3338',1,24));c.drawLine(q*(sw*.8+5),-64,q*(sw*1.6+7),-8,P('#2f3338',1,19));c.drawLine(q*(sw*1.6+7)-3,-4,q*(sw*1.6+7)+13,-4,P('ink',1,11))
    rrect(c,-31,-218,58,112,14,P('#EDE7D6'));rrect(c,-27,-168,52,106,8,P('green'));rect(c,-13,-208,26,44,P('green'));rect(c,-27,-160,52,5,P('#004D31'))
    oval(c,-16,-264,37,44,P('skin'));c.drawCircle(1,-243,5,P('#d9a585'));q=skia.Path();q.moveTo(-17,-236);q.cubicTo(-25,-272,2,-282,19,-262);q.lineTo(17,-254);q.cubicTo(6,-262,-4,-258,-8,-246);q.lineTo(-10,-234);q.close();c.drawPath(q,P('#A7A39A'));rect(c,12,-232,9,4,P('#A7A39A'))
    if brazo: c.drawLine(0,-200,28,-200-20*brazo,P('#D8D0BA',1,17));c.drawLine(28,-200-20*brazo,46,-200-70*brazo,P('#D8D0BA',1,15));c.drawCircle(48,-204-74*brazo,8,P('skin'))
    else: c.drawLine(0,-200,-2-sw*.7,-160,P('#D8D0BA',1,17));c.drawLine(-2-sw*.7,-160,12-sw,-128,P('#D8D0BA',1,15));c.drawCircle(13-sw,-123,8,P('skin'))
    if gorro: rrect(c,-20,-292,46,30,8,P('paper'));oval(c,-26,-314,58,36,P('paper'))
    c.restore()
def bandera(c,t,y=70,n=16):
    q=skia.Path();q.moveTo(0,y);q.quadTo(W/2,y+110,W,y);c.drawPath(q,P('ink',1,4))
    for i in range(n): k=(i+.5)/n;x=k*W;yy=y+220*k*(1-k)+4*math.sin(t*2+i);poly(c,[(x-30,yy),(x+30,yy),(x+3*math.sin(t*3+i),yy+62)],P(('red','green','amber')[i%3]))
def precio(c,s,x,y,a,rot=-7,size=110,cl='amber'):
    if a<=0 or not RELOJ.texto: return
    w=ancho(s,size)+110;c.save();c.translate(x,y);c.rotate(rot);c.scale(ease(a)*1.0,ease(a));rrect(c,-w/2+8,-size*.8+10,w,size*1.5,16,P('ink',.35));rrect(c,-w/2,-size*.8,w,size*1.5,16,P(cl));c.drawCircle(-w/2+32,-size*.05,11,P('ink',.8));text(c,s,18,size*.36,size,'ink',align='c');c.restore()
def aspa(c,x,y,r,k,w=26): c.drawLine(x-r,y-r,x-r+2*r*seg(k,0,.5),y-r+2*r*seg(k,0,.5),P('red',1,w)) if k>0 else None;c.drawLine(x+r,y-r,x+r-2*r*seg(k,.5,1),y-r+2*r*seg(k,.5,1),P('red',1,w)) if k>.5 else None
# mapamundi esquematico (continentes a grandes rasgos)
_T=[[(-168,66),(-140,70),(-95,72),(-80,64),(-94,58),(-82,54),(-78,62),(-64,59),(-56,52),(-66,45),(-75,38),(-81,31),(-80,25),(-84,30),(-97,27),(-97,20),(-88,21),(-88,16),(-83,10),(-78,8),(-86,12),(-105,20),(-114,31),(-124,41),(-125,49),(-140,59),(-160,57)],
[(-78,8),(-62,10),(-50,1),(-35,-7),(-40,-21),(-48,-27),(-57,-36),(-65,-42),(-69,-53),(-75,-50),(-71,-20),(-81,-5)],[(-52,60),(-22,70),(-20,81),(-55,82),(-70,77)],
[(-9,37),(-9,43),(-1,44),(-4,48),(8,54),(12,55),(20,54),(24,59),(30,60),(22,65),(16,57),(10,59),(5,60),(12,67),(26,71),(42,67),(70,70),(104,77),(140,73),(180,69),(163,61),(156,52),(142,59),(135,54),(140,46),(127,38),(126,34),(121,40),(117,38),(122,30),(110,20),(107,10),(100,13),(104,1),(98,9),(92,22),(80,14),(77,8),(72,20),(58,25),(50,30),(57,20),(45,13),(35,29),(36,36),(27,37),(29,41),(24,38),(20,42),(16,39),(12,44),(3,42),(-2,37)],
[(-17,15),(-10,31),(-5,36),(10,37),(20,32),(32,31),(43,12),(51,11),(40,-5),(40,-17),(33,-27),(20,-35),(12,-17),(9,4),(-8,5)],[(114,-22),(131,-12),(137,-16),(142,-11),(153,-26),(150,-37),(138,-34),(116,-34)],[(-5,50),(1,52),(-3,58),(-6,57)],[(131,32),(140,36),(142,43),(145,44),(141,35),(136,34)],[(44,-24),(50,-15),(47,-25)],[(96,5),(105,-5),(114,-8),(104,-6)],[(109,1),(118,6),(116,-4)],[(121,18),(126,7),(122,9)],[(132,-2),(150,-10),(140,-8)],[(173,-35),(178,-38),(167,-46)]]
CIU=dict(DON=(-2,43.3),TOK=(139.7,35.7),EST=(29,41),NY=(-74,40.7),BA=(-58.4,-34.6),LON=(0,51.5),HK=(114,22),MAN=(121,14.6),MEL=(145,-37.8),FLO=(-80.5,26),MAD=(-3.7,40.4),VAL=(-.4,39.5),EGI=(31,30))
def mp(q): lo,la=CIU.get(q,q) if isinstance(q,str) else q;return 960+(lo-15)*5.35,610-(la-12)*7.3
def _mundo(c):
    rect(c,0,0,W,H,P('sea'));[rect(c,0,i*90,W,2,P('sea2')) for i in range(12)]
    for q in _T: c.save();c.translate(6,9);poly(c,[mp(p) for p in q],P('ink',.25));c.restore();poly(c,[mp(p) for p in q],P('#D9CDAF'));poly(c,[mp(p) for p in q],P('#D9CDAF',1,7))
MUNDO=cache(_mundo)
def ciudad(c,q,s,a,dx=0,dy=-46,sz=46,k=1):
    if a<=0: return
    x,y=mp(q);c.drawCircle(x,y,26*ease(a),P('red',.3));c.drawCircle(x,y,12*ease(a),P('red'));label(c,s,x+dx-ancho(s,sz)/2,y+dy,sz,a) if s else None
def ruta(c,a,b,k,cl='red'): (x1,y1),(x2,y2)=mp(a),mp(b);flecha(c,[(x1,y1),((x1+x2)/2,min(y1,y2)-abs(x2-x1)*.22),(x2,y2)],k,cl,9)

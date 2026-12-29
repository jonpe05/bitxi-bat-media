from decor import *
from tarta import tarta,cocinero
from p5 import campana,estatua
def A(c):
    grad(c,'#C8402F','#6E1712');glow(c,360,470,520,.55)
    tarta(c,325,665,1.38)
    c.drawLine(110,405,550,670,P('paper',1,44));c.drawLine(550,405,110,670,P('paper',1,44))
    c.drawLine(110,405,550,670,P('red',1,28));c.drawLine(550,405,110,670,P('red',1,28))
    campana(c,905,625,1.0);titular(c,'?',905,592,220,'amber','c')
    titular(c,'NO ES SU',40,185,172);titular(c,'FAVORITA',650,185,172,'amber')
def B(c):
    grad(c,'#2F6B57','#123329');glow(c,960,330,520,.6)
    c.save();c.translate(930,700);c.scale(.92,.92);estatua(c,0,0,1,0);c.restore()
    sombra(c,0,0,760,0,.75)
    titular(c,'¿POR UNA',44,310,205);titular(c,'TARTA?',44,560,250,'amber')
def C(c):
    grad(c,'#2a1712','#0f0a0a');glow(c,800,430,640,.7,'flame')
    for i,(x,w,h) in enumerate(((480,220,430),(640,250,560),(820,270,620),(1000,250,560),(1150,220,430))): flame(c,x,740,w,h,1+i,i)
    tarta(c,820,690,1.6)
    titular(c,'¿QUEMADA?',44,235,215)
    titular(c,'NO',44,620,330,'amber')

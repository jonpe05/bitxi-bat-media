from decor import *
from jai import *
import p2
def rayos(c,x,y,cl,a=.12,n=18):
    for i in range(n):
        b=R(i*360/n);d=R(360/n/4);poly(c,[(x,y),(x+1500*math.cos(b-d),y+1500*math.sin(b-d)),(x+1500*math.cos(b+d),y+1500*math.sin(b+d))],P(cl,a))
def A(c):   # el cesto de fruta y la pelota disparada
    grad(c,'#C4372B','#7E1B17',0,720);rayos(c,900,420,'#F4C45A',.13)
    glow(c,900,430,430,.5,'#FFD98A')
    p2.cesto(c,905,690,2.45,-6,1,'manzanas')
    estela(c,1080,150,82,560,'amber',-24);pelota(c,1080,150,84,20)
    titular(c,'¿CON',48,290,250);titular(c,'ESTO?',48,540,250,'amber')
def B(c):   # el lanzador y la cifra
    grad(c,'#0E2A20','#1F5A41',0,720);rayos(c,300,420,'#EFE7D2',.07)
    pelotari(c,290,735,2.1,138,'red',1,0,None,0,True,20)
    estela(c,1150,110,62,470,'amber',-8);pelota(c,1150,110,64,30)
    titular(c,'302',640,520,330,'amber');titular(c,'KM/H',646,680,140)
def C(c):   # golf contra pelota vasca
    poly(c,[(0,0),(700,0),(580,720),(0,720)],P('#A92B22'));poly(c,[(700,0),(1280,0),(1280,720),(580,720)],P('#17513A'))
    glow(c,300,420,330,.35,'#FFD98A');glow(c,980,420,330,.35,'#FFD98A')
    pelota(c,300,450,205,25);golf(c,985,450,150)
    poly(c,[(690,0),(712,0),(592,720),(570,720)],P('paper'))
    titular(c,'¿CUÁL CORRE MÁS?',640,205,165,'paper','c',None,1200)

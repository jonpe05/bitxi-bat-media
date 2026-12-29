from peces import *
from p1 import mano
def E(c,f,*a):                                         # escenario 1920x1080 a 1280x720
    c.save();c.scale(2/3,2/3);f(c,*a);c.restore()
def _egg(c):
    hondo(c,2,1.2,'#0E6A48','#04160F');glow(c,1330,560,800,.55,'amber')
    c.drawCircle(1330,560,440,P('paper',.14));c.drawCircle(1330,560,440,P('paper',.95,16));c.drawCircle(1120,360,60,P('paper',.35));c.drawCircle(1215,290,26,P('paper',.35))
    [larva(c,1330,570,740,1,-8,-1) for _ in(0,1,2)];c.save();c.translate(1330,570);c.rotate(-8);c.drawCircle(-338,0,27,P('ink'));c.drawCircle(-346,-9,9,P('paper'));c.restore()
def A(c):
    E(c,_egg);sombra(c,0,0,560,0,.75)
    titular(c,'NADIE',44,250,215);titular(c,'LO HA',44,440,170);titular(c,'VISTO',44,650,215,'amber')
def _freud(c):
    fondo(c,'#D8223B');c.save();c.translate(640,-30);c.scale(1.08,1.08)
    q=skia.Path();q.moveTo(420,1100);q.cubicTo(450,960,440,900,380,800);q.cubicTo(250,560,330,190,680,180);q.cubicTo(960,180,1040,360,1010,480);q.lineTo(1080,610);q.quadTo(1080,645,1020,645);q.lineTo(1020,700);q.quadTo(1035,725,1005,745);q.quadTo(1030,770,1000,790);q.cubicTo(1000,880,930,890,850,870);q.cubicTo(820,930,850,1010,880,1100);q.close();c.drawPath(q,P('ink'))
    glow(c,670,450,330,.45,'amber')
    for i,(x,y,r,d) in enumerate(((660,300,-12,1),(690,420,10,-1),(650,540,-8,1),(640,660,12,-1))): anguila(c,x,y,500,i*2,r,d,1,'#8C9A52','#E6D68E')
    c.restore()
def B(c):
    E(c,_freud);titular(c,'PUDO',44,270,230);titular(c,'CON',44,470,190);titular(c,'FREUD',44,680,230,'amber')
def _mano(c):
    hondo(c,2,1,'#14785A','#05201A');mano(c,1130,815,1.45);[angula(c,1130+a,800+b,1080,1.2,-5,amp=34,cl=k) for a,b,k in((6,16,'#6b4028'),(6,16,'#6b4028'),(0,0,'paper'),(0,0,'paper'),(0,0,'paper'))]
def C(c):
    E(c,_mano);sombra(c,0,0,0,330,.7);titular(c,'¿1.000 € POR ESTO?',640,205,190,'amber',al='c',maxw=1200)

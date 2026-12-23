from corde import *
W,H=1000,1000;sc=scene(W,H,spp=48,tilt=0);sc.world.node_tree.nodes['Background'].inputs[1].default_value=.5
for o in sc.objects:
    if o.type=='LIGHT':o.data.energy=3.2;o.data.angle=math.radians(1.6);o.rotation_euler=(-Vector((-13,11,10))).to_track_quat('-Z','Y').to_euler()
plan(20,20,mat('E9E2D8',.95,.1,grain=1.,ech=11))
w=4.3;h=w*1444/760;piece('nuit.png',w,h,-.1,.35,.09,rot=-.6,courbe=.04,tors=.03,ep=.02)
sc_=mat('F3E9C8',.7,.2,grain=.2)
for x,y,r in((-2.0,4.25,44),(1.9,4.28,-42),(-2.12,-3.6,-40),(2.0,-3.62,47)):
    m=plan(1.05,.36,sc_,x-.1,y+.1,.16,rot=r)
# plinthe et ombre d'une fenêtre
b=mat('26201C',.6,.3,grain=0)
for i in range(3):
    o=plan(.5,40,b,-13+i*4.6,9,9,rot=18)
for i in range(3):
    o=plan(40,.45,b,-8,6+i*4.8,9,rot=18)
for o in sc.objects:
    if o.location.z>8 and o.type=="MESH":o.visible_camera=False
rendre(sc,'mur.exr')

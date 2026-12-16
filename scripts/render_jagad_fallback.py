"""Render an original static frame for the Jagad Raya scene when WebGL is unavailable.
Run from the repo root:
  blender -b --python scripts/render_jagad_fallback.py -- public/models/jagad-raya-figure.glb /tmp/jagad-fallback.png
The landscape approximates the realtime scene; no third-party imagery is used.
"""
import bpy, math, sys, random
from mathutils import Vector
from math import sin, cos, pi, exp
from pathlib import Path

args=sys.argv[sys.argv.index('--')+1:]
asset, output=map(Path,args[:2])
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
random.seed(126)

def mat(name,c,rough=.9, emission=0):
    m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True
    n=m.node_tree.nodes.get('Principled BSDF')
    n.inputs['Base Color'].default_value=(*c,1);n.inputs['Roughness'].default_value=rough
    if emission:
        n.inputs['Emission Color'].default_value=(*c,1);n.inputs['Emission Strength'].default_value=emission
    return m
wood=mat('Warm carved teak',(.073,.037,.017))
dark=mat('Charcoal wood',(.027,.015,.009))
roof=mat('Weathered roof tiles',(.040,.024,.015))
edge=mat('Roof edging',(.10,.055,.025))
stone=mat('Warm volcanic stone',(.069,.056,.044))
bronze=mat('Oxidized bronze',(.23,.13,.058),.5)
land=mat('Earth',(.049,.037,.024))
leaf=mat('Leaves',(.023,.044,.019))
lightmetal=mat('Lantern glow',(.94,.32,.07),.55,4.5)
def J(x,y,z): return (x,-z,y)
def cube(name,p,sz,m):
    bpy.ops.mesh.primitive_cube_add(size=1,location=J(*p));o=bpy.context.object;o.name=name;o.dimensions=(sz[0],sz[2],sz[1]);o.data.materials.append(m);return o
def cylinder(name,p,r1,r2,h,m,n=12):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r1,radius2=r2,depth=h,location=J(*p))
    o=bpy.context.object;o.name=name;o.data.materials.append(m);return o
def beam(name,a,b,r,m):
    a=Vector(J(*a));b=Vector(J(*b));d=b-a
    bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=r,depth=d.length,location=(a+b)*.5)
    o=bpy.context.object;o.name=name;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(m);return o
def mesh(name,verts,faces,m):
    me=bpy.data.meshes.new(name);me.from_pydata([J(*v) for v in verts],[],faces);me.update()
    ob=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(ob);ob.data.materials.append(m);return ob
def ball(name,p,scale,m,sub=2):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1,location=J(*p))
    o=bpy.context.object;o.name=name;o.scale=(scale[0],scale[2],scale[1]);o.data.materials.append(m);return o
def area(name,p,target,power,col,size):
    bpy.ops.object.light_add(type='AREA',location=J(*p));o=bpy.context.object;o.name=name
    o.data.energy=power;o.data.color=col;o.data.shape='DISK';o.data.size=size
    o.rotation_euler=(Vector(J(*target))-o.location).to_track_quat('-Z','Y').to_euler()
def point(name,p,power,color,r=.35):
    bpy.ops.object.light_add(type='POINT',location=J(*p));o=bpy.context.object;o.name=name;o.data.energy=power;o.data.color=color;o.data.shadow_soft_size=r

# Continuous visible foreground, matching the open Joglo and the volcanic ridgelines.
cube('Earth plane',(0,-.62,-12),(220,.13,200),land)
for i in range(13):
    p=cube('Stepping stone',(sin(i*.8)*.36,-.25,15-i*2.25),(1.5+(i%3)*.22,.13,1.05),stone)
    p.rotation_euler.z=sin(i*1.2)*.08
pz=-.8
for i, (w,h,d,y,m) in enumerate([(15.2,.45,10.2,.02,stone),(14.6,.13,9.6,.31,bronze),(14.1,.2,9.1,.48,dark)]):
    cube('Pavilion plinth',(0,y,pz),(w,h,d),m)
for x,z in [(-6.1,-3.8),(0,-3.8),(6.1,-3.8),(-6.1,0),(6.1,0),(-6.1,3.8),(0,3.8),(6.1,3.8),(-1.7,-1.5),(1.7,-1.5),(-1.7,1.5),(1.7,1.5)]:
    h=5.8 if abs(x)<2 and abs(z)<2 else 4.8;r=.31 if h>5 else .24
    cylinder('Column foot',(x,.65,z+pz),r*1.75,r*1.55,.28,bronze,10)
    cylinder('Teak soko guru',(x,.78+h/2,z+pz),r,r*.84,h,wood)
    cylinder('Carved capital',(x,.78+h+.13,z+pz),r*1.4,r*1.65,.28,edge,10)
for z in [-3.8,3.8]:
    cube('Crossbeam',(0,5.8,pz+z),(12.4,.42,.4),wood)
    for i in range(17):
        o=cube('Carved timber motif',(-5.35+i*.67,5.8,pz+z+(.23 if z>0 else -.23)),(.20,.20,.10),edge);o.rotation_euler.y=pi/4
for x in [-6.1,6.1]:
    cube('Side crossbeam',(x,5.8,pz),(.4,.42,7.6),wood)
for x,z in [(-6.1,-3.8),(-6.1,3.8),(6.1,-3.8),(6.1,3.8)]:
    beam('Knee brace',(x,4.8,z+pz),(x*.86,5.68,z+pz),.11,edge)

def roof_tier(w,d,apex,eave):
    for a,b in [((-w/2,d/2),(w/2,d/2)),((w/2,d/2),(w/2,-d/2)),((w/2,-d/2),(-w/2,-d/2)),((-w/2,-d/2),(-w/2,d/2))]:
        verts=[];faces=[];N=24;M=14
        for j in range(M+1):
            v=j/M
            for i in range(N+1):
                u=i/N
                x=(a[0]*(1-u)+b[0]*u)*v;z=(a[1]*(1-u)+b[1]*u)*v
                lift=abs(2*u-1)**3.2*.5*v
                verts.append((x,apex+(eave-apex)*v+lift,z+pz))
        for j in range(M):
            for i in range(N):
                k=j*(N+1)+i;faces.append((k,k+1,k+N+2,k+N+1))
        ob=mesh('Tumpang roof',verts,faces,roof);mod=ob.modifiers.new('Tile thickness','SOLIDIFY');mod.thickness=.10
        for i in range(1,14):
            t=i/14;xx=a[0]*(1-t)+b[0]*t;zz=a[1]*(1-t)+b[1]*t
            beam('Roof tile seam',(xx*.08,apex-.3,zz*.08+pz),(xx,eave+abs(2*t-1)**3.2*.5,zz+pz),.025,edge)
    for z in [-d/2,d/2]:cube('Eave',(0,eave+.17,pz+z),(w+.45,.25,.26),edge)
    for x in [-w/2,w/2]:cube('Eave',(x,eave+.17,pz),(.26,.25,d+.45),edge)
roof_tier(16.4,11.4,10.6,6.55);roof_tier(9.1,7.1,12.5,9.55)
cylinder('Roof finial',(0,13.1,pz),.16,.06,1.2,bronze,12)
ball('Finial crown',(0,13.8,pz),(.2,.2,.2),bronze)
for x,z in [(-4.9,-2.8),(-4.9,2.8),(4.9,-2.8),(4.9,2.8)]:
    cube('Lantern glass',(x,5.55,pz+z),(.32,.5,.32),lightmetal)
    for sx in [-1,1]:
        for sz in [-1,1]:cube('Lantern cage',(x+sx*.19,5.55,pz+z+sz*.19),(.04,.62,.04),bronze)
    point('Local lantern',(x,5.4,pz+z),90,(1,.42,.12))

# Painterly ridges, distant haze built into the progressively lighter materials.
for z,w,h,base,seed,col in [(-76,170,13,-1.4,1,(.15,.10,.079)),(-57,150,10.5,-1.7,3,(.094,.075,.065)),(-38,124,9,-2,5,(.055,.052,.042))]:
    m=mat('Hazy volcanic ridge',col,.95,.24 if z<-50 else .10)
    V=[];F=[];N=100
    for i in range(N+1):
        x=(i/N-.5)*w
        y=base+h*(.28+.50*exp(-((x-10*sin(seed))/19)**2)+.14*cos(x*.14+seed)+.07*sin(x*.39+seed))
        V.extend([(x,base-2,z+1),(x,y,z-2),(x,base-2,z-18)])
    for i in range(N):
        k=i*3;F.extend([(k,k+3,k+4,k+1),(k+1,k+4,k+5,k+2)])
    mesh('Mountain ridge',V,F,m)
for x,z,sc in [(-11.5,-1.5,1.25),(11.8,-5,1.32),(-15,-17,1.08),(15.5,-19,1.12),(-9.5,-29,.86),(9.5,-30,.9)]:
    beam('Tree trunk',(x,-.5,z),(x+.25,4.6*sc,z),.24*sc,wood)
    for i in range(8):
        a=i*2*pi/8;branch=(x+cos(a)*1.6*sc, (4.5+random.random()*1.4)*sc,z+sin(a)*1.5*sc)
        beam('Branch',(x,2.4*sc,z),branch,.065*sc,wood)
        ball('Canopy',branch,(1.8*sc,.9*sc,1.55*sc),leaf)
for i in range(18):
    side=-1 if i%2==0 else 1;row=i//2
    ball('Foreground volcanic rock',(side*(8.1+(row%3)*.62),-.26,1.5+row*2.65),(.9,.44,.74),stone,1)
# Add original character, exactly as in the live scene.
bpy.ops.import_scene.gltf(filepath=str(asset))
roots=[o for o in bpy.context.selected_objects if o.parent is None]
anchor=bpy.data.objects.new('Seated character anchor',None);bpy.context.collection.objects.link(anchor)
anchor.location=J(3.8,-.50,12.8)
for o in roots:o.parent=anchor
for m in bpy.data.materials:
    if not m.use_nodes:continue
    p=m.node_tree.nodes.get('Principled BSDF')
    if p and ('cotton' in m.name.lower() or 'hair' in m.name.lower()):
        v=p.inputs['Base Color'].default_value;p.inputs['Base Color'].default_value=(*[c*1.8 for c in v[:3]],1)
matcloth=mat('Woven sitting mat',(.14,.07,.028))
o=cylinder('Woven mat',(3.8,-.522,12.8),1.38,1.38,.046,matcloth,36);o.scale.y=.73
area('Warm character key',(1.4,2.9,15.3),(3.8,.85,12.8),360,(1,.62,.31),3)
area('Character soft fill',(6.1,1.6,14.25),(3.8,.8,12.8),200,(.74,.82,1),3)
area('Warm rim',(3,4.4,10),(3.8,1,12.8),270,(1,.48,.21),2.5)
bpy.ops.object.light_add(type='SUN',location=(-10,-30,20));o=bpy.context.object;o.rotation_euler=Vector((.7,.3,-.45)).to_track_quat('-Z','Y').to_euler();o.data.energy=1.4;o.data.color=(1,.57,.32);o.data.angle=.13
scene.world=bpy.data.worlds.new('Twilight sky');scene.world.use_nodes=True
nt=scene.world.node_tree;bg=nt.nodes.get('Background');bg.inputs['Strength'].default_value=.48
coord=nt.nodes.new('ShaderNodeTexCoord');sep=nt.nodes.new('ShaderNodeSeparateXYZ');ramp=nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(coord.outputs['Normal'],sep.inputs[0]);nt.links.new(sep.outputs['Z'],ramp.inputs[0]);nt.links.new(ramp.outputs[0],bg.inputs['Color'])
ramp.color_ramp.elements[0].position=0;ramp.color_ramp.elements[0].color=(.23,.115,.062,1)
ramp.color_ramp.elements[1].position=.55;ramp.color_ramp.elements[1].color=(.054,.067,.095,1)
# Match initial responsive desktop camera placement and character composition.
c=(-4.3,6.5,35);t=(-.5,1.7,-9);aspect=1.6;fov=37
yaw=math.atan2(3.8-c[0],c[2]-12.8)-math.atan(.50*math.tan(math.radians(fov/2))*aspect)
dist=math.hypot(t[0]-c[0],t[2]-c[2]);target=(c[0]+sin(yaw)*dist,t[1],c[2]-cos(yaw)*dist)
bpy.ops.object.camera_add(location=J(*c));cam=bpy.context.object;cam.rotation_euler=(Vector(J(*target))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.sensor_fit='VERTICAL';cam.data.lens=cam.data.sensor_height/(2*math.tan(math.radians(fov/2)));scene.camera=cam
scene.frame_set(1)
scene.render.engine='CYCLES';scene.cycles.samples=24;scene.cycles.use_denoising=False
scene.view_settings.view_transform='AgX';scene.view_settings.exposure=.5
scene.render.resolution_x=1440;scene.render.resolution_y=900;scene.render.resolution_percentage=100
scene.render.filepath=str(output);bpy.ops.render.render(write_still=True)

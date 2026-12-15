"""Original Hakooi seated character. Run: blender -b -t 2 --python create_figure.py -- /path/figure.glb
All geometry and the batik-inspired pattern are generated here; no external models or textures."""
import bpy, math, sys, os
from mathutils import Vector
from math import sin, cos, pi, exp
from pathlib import Path

bpy.ops.wm.read_factory_settings(use_empty=True)
OUT = Path(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else Path('/tmp/jagad-figure.glb')

def material(name, color, roughness=.92):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color,1)
    m.use_nodes = True
    p = m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value = (*color,1)
    p.inputs['Roughness'].default_value = roughness
    return m

shirt=material('Charcoal lurik cotton',(.029,.024,.018))
seam=material('Dark cotton seam',(.041,.033,.024))
skin=material('Warm umber skin',(.105,.052,.024),.79)
hair=material('Dark hair',(.013,.01,.008))
batik=material('Sogan batik-inspired cloth',(.115,.057,.023))
# Original stylized diagonal repeating motif, not a reproduction of ceremonial textile.
N=128
im=bpy.data.images.new('Sogan woven motif',width=N,height=N,alpha=False)
pix=[]
for y in range(N):
    for x in range(N):
        u=x/N*4; v=y/N*4
        a=(u+v)%1; b=(v-u)%1
        wave=abs(a-.5-.17*sin(2*pi*b))
        leaf=((a-.50)/.23)**2+((b-.5)/.33)**2
        fine=((x*17+y*13)%19)/19
        if wave<.047 or abs(leaf-1)<.105:
            col=(.36,.20,.095)
        elif wave<.09 or leaf<.20:
            col=(.20,.098,.039)
        else:
            col=(.095,.044,.020)
        pix.extend((*[min(1,max(0,c*(.9+.18*fine))) for c in col],1))
im.pixels.foreach_set(pix); im.pack()
n=batik.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; n.interpolation='Linear'
batik.node_tree.links.new(n.outputs['Color'],batik.node_tree.nodes.get('Principled BSDF').inputs['Base Color'])

parts=[]
def mesh(name, verts, faces, mat, uv=None, mode='body'):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    ob=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(ob)
    ob.data.materials.append(mat)
    for p in me.polygons:p.use_smooth=True
    if uv:
        layer=me.uv_layers.new(name='Cloth UV')
        for p in me.polygons:
            vals=[uv[me.loops[i].vertex_index] for i in p.loop_indices]
            wrap=max(v[0] for v in vals)-min(v[0] for v in vals)>.5
            for i, (u,v) in zip(p.loop_indices,vals):
                uu=(u+1 if wrap and u<.5 else u)
                scale=2.8 if 'sarong' in name.lower() else 1.5
                layer.data[i].uv=(uu*scale,v*1.6)
    parts.append((ob,mode))
    return ob

def rings(name, specs, mat, seg=24, wrinkle=0, mode='body'):
    # z, cx, cy, horizontal radius, depth radius
    verts=[]; uv=[]
    for i,(z,cx,cy,rx,ry) in enumerate(specs):
        for j in range(seg):
            a=j/seg*2*pi
            r=1+wrinkle*(sin(5*a+z*4)+.55*sin(9*a-z*7))
            verts.append((cx+rx*cos(a)*r,cy+ry*sin(a)*r,z))
            uv.append((j/seg,i/(len(specs)-1)))
    fs=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(len(specs)-1) for j in range(seg)]
    fs.extend([tuple(reversed(range(seg))),tuple(range((len(specs)-1)*seg,len(specs)*seg))])
    return mesh(name,verts,fs,mat,uv if mat==batik else None,mode)

def sweep(name, specs, mat, seg=14, wrinkle=0, mode='body'):
    verts=[]; uv=[]
    for i,(x,y,z,rx,ry) in enumerate(specs):
        p=Vector((x,y,z))
        d=Vector(specs[min(i+1,len(specs)-1)][:3])-Vector(specs[max(0,i-1)][:3]);d.normalize()
        u=d.cross(Vector((0,1,0)))
        if u.length<.1:u=d.cross(Vector((1,0,0)))
        u.normalize();v=d.cross(u).normalized()
        for j in range(seg):
            a=j*2*pi/seg;r=1+wrinkle*(sin(5*a+i*.7)+.4*sin(8*a-i*.9))
            q=p+(u*rx*cos(a)+v*ry*sin(a))*r
            verts.append(tuple(q));uv.append((j/seg,i/(len(specs)-1)))
    fs=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(len(specs)-1) for j in range(seg)]
    fs+=[tuple(reversed(range(seg))),tuple(range((len(specs)-1)*seg,len(specs)*seg))]
    return mesh(name,verts,fs,mat,uv if mat==batik else None,mode)

# A single broad folded sarong volume rather than separate intersecting leg primitives.
rings('Seated draped sarong',[
(.014,0,.05,.68,.43),(.074,0,.09,.85,.53),(.19,0,.12,1.02,.63),
(.33,0,.17,1.08,.65),(.47,0,.18,1.02,.62),(.59,0,.13,.84,.56),
(.66,0,.03,.65,.43),(.75,0,-.03,.47,.32),(.79,0,-.04,.43,.30)
],batik,32,.043,'pelvis')
# Folded knees rising to either side, merged visually into the lap.
for side in [-1,1]:
    sweep('Sarong knee '+str(side),[(side*.33,-.04,.48,.23,.25),(side*.57,.08,.47,.26,.25),(side*.80,.25,.43,.24,.22),(side*.93,.38,.37,.17,.17),(side*.88,.52,.32,.10,.12)],batik,16,.052,'pelvis')
# Tailored, loose long-sleeved black top. Broad shoulder, narrow neck, softly wrinkled hem.
rings('Beskap-inspired shirt',[
(.65,0,-.025,.43,.27),(.71,0,-.03,.51,.32),(.83,0,-.045,.47,.32),
(.97,0,-.045,.44,.31),(1.13,0,-.025,.43,.30),(1.30,0,-.005,.455,.30),
(1.48,0,.005,.49,.295),(1.62,0,.015,.54,.28),(1.75,0,.035,.54,.25),
(1.83,0,.045,.47,.22),(1.91,0,.06,.31,.18),(1.96,0,.07,.19,.15),
],shirt,28,.033,'body')
for side in [-1,1]:
    sweep('Relaxed sleeve '+str(side),[
      (side*.32,.035,1.75,.145,.145),(side*.45,.055,1.73,.183,.179),
      (side*.56,.105,1.55,.177,.169),(side*.65,.145,1.34,.151,.15),
      (side*.70,.22,1.12,.142,.145),(side*.75,.35,.91,.137,.13),
      (side*.79,.49,.74,.123,.118),(side*.80,.62,.60,.106,.103),(side*.80,.68,.58,.101,.094)
    ],shirt,18,.042,'arm')
    sweep('Sleeve cuff '+str(side),[(side*.80,.59,.62,.11,.108),(side*.80,.65,.59,.105,.101),(side*.80,.70,.575,.101,.098)],seam,14,.008,'arm')
    sweep('Hand '+str(side),[(side*.80,.66,.58,.084,.079),(side*.80,.73,.54,.102,.059),(side*.81,.82,.49,.082,.044),(side*.81,.86,.47,.05,.025)],skin,12,0,'pelvis')
# Neck and shaped head, rear profile and slightly lifted chin.
rings('Neck',[(1.86,0,.05,.12,.125),(1.96,0,.07,.136,.117),(2.06,0,.07,.147,.135),(2.15,0,.08,.155,.14)],skin,20,0,'head')
rings('High shirt collar',[(1.87,0,.05,.20,.17),(1.91,0,.06,.18,.15),(1.99,0,.07,.158,.145),(2.02,0,.07,.154,.14)],shirt,22,.012,'body')
rings('Head',[
(2.05,0,.115,.093,.11),(2.09,0,.13,.149,.17),(2.17,0,.115,.204,.205),
(2.26,0,.082,.248,.235),(2.38,0,.064,.258,.249),(2.48,0,.044,.251,.235),
(2.58,0,.022,.217,.199),(2.66,0,.012,.145,.145),(2.69,0,.015,.045,.05)
],skin,26,0,'head')
for side in [-1,1]:
    rings('Ear '+str(side),[(2.23,side*.24,.055,.04,.045),(2.27,side*.252,.06,.066,.047),(2.34,side*.255,.055,.065,.051),(2.38,side*.248,.055,.039,.035)],skin,12,0,'head')
# Natural face profile at a distance; no detailed facial features required from behind.
rings('Nose profile',[(2.22,0,.274,.038,.024),(2.26,0,.309,.065,.053),(2.30,0,.305,.05,.059),(2.37,0,.287,.03,.028)],skin,12,0,'head')
rings('Hairline at nape',[(2.19,0,-.038,.188,.119),(2.26,0,-.064,.226,.154),(2.34,0,-.035,.257,.208),(2.43,0,.013,.26,.248)],hair,22,0,'head')
# Blangkon-inspired folded headwear; original Sogan motif.
rings('Blangkon folded crown',[
(2.40,0,.028,.263,.252),(2.44,0,.023,.27,.262),(2.49,0,.012,.266,.255),
(2.55,0,-.006,.262,.242),(2.62,0,-.025,.235,.214),(2.68,0,-.04,.19,.166),
(2.72,0,-.05,.109,.095),(2.735,0,-.05,.025,.027)
],batik,28,.032,'head')
rings('Blangkon rear fold',[(2.35,0,-.224,.083,.049),(2.39,0,-.256,.137,.075),(2.46,0,-.261,.142,.072),(2.51,0,-.235,.10,.047),(2.54,0,-.215,.025,.025)],batik,16,.035,'head')
# Soft shadow fold at the small of the back.
sweep('Shirt back hem seam',[(-.40,-.25,.77,.012,.012),(-.22,-.34,.75,.012,.012),(0,-.36,.74,.012,.012),(.22,-.34,.75,.012,.012),(.40,-.25,.77,.012,.012)],seam,8,0,'body')

# Blend sleeves into the torso using a low-resolution voxel union and smooth cloth surface.
# The shirt is a continuous garment rather than visibly intersecting shoulder pieces.
shirt_parts=[ob for ob,_ in parts if ob.data.materials[0]==shirt]
parts=[(ob,mode) for ob,mode in parts if ob.data.materials[0]!=shirt]
bpy.ops.object.select_all(action='DESELECT')
for ob in shirt_parts:ob.select_set(True)
bpy.context.view_layer.objects.active=shirt_parts[0];bpy.ops.object.join()
garment=bpy.context.view_layer.objects.active
remesh=garment.modifiers.new('Continuous cloth surface','REMESH');remesh.mode='VOXEL';remesh.voxel_size=.035;remesh.use_smooth_shade=True
bpy.ops.object.modifier_apply(modifier=remesh.name)
sm=garment.modifiers.new('Soft cloth folds','SMOOTH');sm.factor=.7;sm.iterations=4
bpy.ops.object.modifier_apply(modifier=sm.name)
dec=garment.modifiers.new('Web mesh reduction','DECIMATE');dec.ratio=.45
bpy.ops.object.modifier_apply(modifier=dec.name)
for poly in garment.data.polygons:poly.use_smooth=True
parts.append((garment,'garment'))

# Rig and deterministic vertex weights: pelvis is grounded, spine breathes, head pivots at neck.
arm=bpy.data.armatures.new('Seated character rig'); rig=bpy.data.objects.new('JagadRayaRig',arm); bpy.context.collection.objects.link(rig)
bpy.context.view_layer.objects.active=rig; rig.select_set(True); bpy.ops.object.mode_set(mode='EDIT')
for name,head,tail,parent in [('Pelvis',(0,0,0),(0,0,.72),None),('Spine',(0,0,.72),(0,.04,1.93),'Pelvis'),('Head',(0,.07,1.93),(0,.07,2.72),'Spine')]:
    b=arm.edit_bones.new(name); b.head=head;b.tail=tail
    if parent:b.parent=arm.edit_bones[parent]
bpy.ops.object.mode_set(mode='OBJECT')
def clamp(x):return max(0,min(1,x))
for ob,mode in parts:
    ob.parent=rig
    mod=ob.modifiers.new('Seated posture skin','ARMATURE');mod.object=rig
    groups={n:ob.vertex_groups.new(name=n) for n in ('Pelvis','Spine','Head')}
    for vert in ob.data.vertices:
        z=vert.co.z
        h=clamp((z-1.92)/.24) if mode=='head' else 0
        s=clamp((z-.70)/.48) if mode in ('body','arm','head','garment') else 0
        if mode=='arm' or (mode=='garment' and abs(vert.co.x)>.57):s*=clamp((z-.73)/.43)
        weights={'Pelvis':(1-s)*(1-h),'Spine':s*(1-h),'Head':h}
        for k,w in weights.items():
            if w>0:groups[k].add([vert.index],w,'REPLACE')
# Loop with near-imperceptible breathing and head movement; hands / hip stay grounded.
scene=bpy.context.scene;scene.render.fps=24;scene.frame_start=1;scene.frame_end=121
sp=rig.pose.bones['Spine'];hd=rig.pose.bones['Head']
sp.rotation_mode=hd.rotation_mode='XYZ'
for frame,t in [(1,0),(31,1),(61,0),(91,-1),(121,0)]:
    sp.rotation_euler=(.008*t,0,0);sp.scale=(1+.009*t,1+.004*t,1+.009*t)
    hd.rotation_euler=(-.009*t,0,.006*t)
    for b in (sp,hd):
        b.keyframe_insert('rotation_euler',frame=frame)
    sp.keyframe_insert('scale',frame=frame)
if rig.animation_data and rig.animation_data.action:rig.animation_data.action.name='QuietBreathing'
scene.frame_set(1)
# Merge authored clothing surfaces by material while retaining skin weights and UVs.
by_material = [[ob for ob,_ in parts if ob.data.materials[0]==mat] for mat in (shirt,seam,skin,hair,batik)]
for obs in by_material:
    if len(obs)<2:continue
    bpy.ops.object.select_all(action='DESELECT')
    for ob in obs:ob.select_set(True)
    bpy.context.view_layer.objects.active=obs[0];bpy.ops.object.join()
# Rotate slight angle toward the landscape, aligned with reference.
rig.rotation_euler.z=-.27
# Export only rig and character. glTF standard Y-up (-Y Blender is +Z in Three.js).
bpy.ops.object.select_all(action='DESELECT')
rig.select_set(True)
for ob in rig.children:ob.select_set(True)
bpy.context.view_layer.objects.active=rig
bpy.ops.export_scene.gltf(filepath=str(OUT),export_format='GLB',use_selection=True,export_animations=True,export_animation_mode='ACTIONS',export_force_sampling=False,export_yup=True,export_apply=False)
print('EXPORTED',OUT,OUT.stat().st_size)
if os.environ.get('HAKOOI_PREVIEW')=='1':
    scene.render.engine='CYCLES';scene.cycles.samples=24;scene.cycles.use_denoising=False
    scene.world=bpy.data.worlds.new('World');scene.world.color=(.09,.09,.09)
    def lamp(name,loc,energy,color,size):
        bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name;o.data.energy=energy;o.data.color=color;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(Vector((0,0,1.3))-o.location).to_track_quat('-Z','Y').to_euler()
    lamp('Sunset edge',(3,2,4),600,(1,.55,.24),3);lamp('Soft fill',(-2,-4,3),210,(.78,.82,1),5)
    bpy.ops.mesh.primitive_plane_add(size=200);bpy.context.object.data.materials.append(material('Ground',(.045,.031,.022)))
    bpy.ops.object.camera_add(location=(3,-7,3.1));cam=bpy.context.object;cam.rotation_euler=(Vector((0,0,1.32))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=3.7;scene.camera=cam
    scene.render.resolution_x=720;scene.render.resolution_y=720;scene.render.resolution_percentage=100
    scene.render.filepath=str(OUT.with_suffix('.png'));bpy.ops.render.render(write_still=True)

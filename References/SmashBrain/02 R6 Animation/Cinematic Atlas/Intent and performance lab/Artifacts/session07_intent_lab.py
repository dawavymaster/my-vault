"""Original analytical two-segment performer. No game, downloaded rig or ML model."""
from pathlib import Path
import bpy, math, json, hashlib
from mathutils import Vector, Quaternion, Matrix
OUT=Path(__file__).parent/'session07-intent'; OUT.mkdir(exist_ok=True)
bpy.context.preferences.filepaths.save_version=0
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=8; s.cycles.use_denoising=False
s.render.resolution_x=640;s.render.resolution_y=360;s.render.resolution_percentage=100;s.render.fps=24
s.render.image_settings.file_format='PNG';s.frame_start=1;s.frame_end=96
s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.16,.19,.23,1)
s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.8;s.view_settings.view_transform='Standard'
def mat(n,c):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=.8;return m
cyan=mat('performer',(.035,.48,.59));dark=mat('eyes',(.008,.015,.02));white=mat('eye whites',(.7,.8,.82));gray=mat('floor',(.095,.115,.15));grid=mat('grid',(.22,.25,.29));orange=mat('passive prop',(.75,.22,.045))
def cube(n,loc,scale,m):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.scale=scale;o.data.materials.append(m);return o
def ball(n,loc,r,m):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=r,location=loc);o=bpy.context.object;o.name=n;o.data.materials.append(m);return o
def rod(n):
 bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.063,depth=1);o=bpy.context.object;o.name=n;o.data.materials.append(cyan);o.rotation_mode='QUATERNION';return o
cube('floor',(0,0,-.08),(8,6,.16),gray)
for x in range(-3,4):cube('grid x '+str(x),(x,0,.001),(.012,5,.002),grid)
for y in range(-2,3):cube('grid y '+str(y),(0,y,.001),(7,.012,.002),grid)
prop=cube('receiving surface',(1.19,-.24,1.5),(.34,.43,.55),orange)
torso=cube('torso',(0,0,1.33),(.36,.40,.57),cyan);torso.rotation_mode='QUATERNION'
pelvis=cube('pelvis',(0,0,1.04),(.32,.39,.18),cyan)
head=ball('head',(0,0,1.85),.20,cyan)
nose=ball('nose',(0,0,0),.045,orange)
eyes=[ball('eye '+str(i),(0,0,0),.042,white) for i in range(2)]
pupils=[ball('pupil '+str(i),(0,0,0),.023,dark) for i in range(2)]
hands={n:ball(n+' hand',(0,0,0),.09,cyan) for n in ['reach','off']}
feet={n:cube(n+' foot',(0,0,0),(.34,.21,.16),cyan) for n in ['near','far']}
rods={n+'_'+p:rod(n+'_'+p) for n in ['near','far','reach','off'] for p in ['upper','lower']}
joints={n:ball(n+' joint',(0,0,0),.069,cyan) for n in ['near','far','reach','off']}
moving=[torso,pelvis,head,nose,*eyes,*pupils,*hands.values(),*feet.values(),*rods.values(),*joints.values()]
cd=bpy.data.cameras.new('Fixed diagnostic camera');cam=bpy.data.objects.new(cd.name,cd);s.collection.objects.link(cam)
cam.location=(2.8,-6,2.7);cam.rotation_euler=(Vector((.45,0,1.05))-cam.location).to_track_quat('-Z','Y').to_euler();cd.lens=48;s.camera=cam
ld=bpy.data.lights.new('Key','AREA');lo=bpy.data.objects.new('Key',ld);s.collection.objects.link(lo);lo.location=(-2,-3,6);lo.rotation_euler=(Vector((.3,0,1))-lo.location).to_track_quat('-Z','Y').to_euler();ld.energy=600;ld.size=5
def curve(f,keys):
 if f<=keys[0][0]:return keys[0][1]
 for (a,x),(b,y) in zip(keys,keys[1:]):
  if f<=b:
   t=(f-a)/(b-a);t=t*t*(3-2*t);return x+(y-x)*t
 return keys[-1][1]
# A/B/C are review labels, not statistically blinded human trials.
specs={
 'A':{'intent':'cautious testing','reach':[(1,0),(16,0),(32,.64),(42,.52),(52,.52),(64,1),(70,1),(88,0),(96,0)],'lean':[(1,0),(12,0),(28,4),(42,1),(54,1),(64,8),(70,8),(92,0)],'shift':[(1,0),(18,0),(32,.04),(42,.015),(54,.015),(64,.12),(70,.12),(92,0)],'yaw':[(1,-30),(8,0),(33,0),(42,-14),(50,-14),(58,0),(80,0),(96,-30)],'pitch':[(1,0),(9,7),(28,7),(42,-3),(52,-3),(64,4),(80,4),(96,0)],'off':[(1,0),(28,.12),(42,.38),(54,.38),(66,.22),(88,0),(96,0)]},
 'B':{'intent':'confident activation','reach':[(1,0),(8,0),(22,1),(38,1),(58,0),(96,0)],'lean':[(1,0),(5,0),(18,8),(38,8),(62,0),(96,0)],'shift':[(1,0),(5,0),(18,.12),(38,.12),(62,0),(96,0)],'yaw':[(1,-30),(6,0),(40,0),(56,-30),(96,-30)],'pitch':[(1,0),(8,-4),(22,0),(38,0),(58,0),(96,0)],'off':[(1,0),(16,-.14),(38,-.14),(62,0),(96,0)]},
 'C':{'intent':'abort before touch','reach':[(1,0),(12,0),(32,.82),(36,.82),(46,.23),(64,0),(96,0)],'lean':[(1,0),(10,0),(28,7),(35,7),(43,-8),(58,-8),(78,0),(96,0)],'shift':[(1,0),(10,0),(28,.10),(35,.10),(45,-.10),(60,-.10),(80,0),(96,0)],'yaw':[(1,-30),(8,0),(30,0),(36,-48),(56,-48),(80,-30),(96,-30)],'pitch':[(1,0),(20,0),(30,0),(36,-12),(50,-12),(78,0),(96,0)],'off':[(1,0),(26,0),(36,.12),(44,.65),(58,.65),(80,0),(96,0)]}}
def solve(a,b,l,bias):
 d=b-a;r=d.length
 if r>=2*l or r<1e-7:raise ValueError('unreachable or degenerate chain')
 u=d.normalized();v=Vector(bias)-u*Vector(bias).dot(u)
 if v.length<1e-7:raise ValueError('degenerate bend plane')
 return (a+b)/2+v.normalized()*math.sqrt(l*l-r*r/4)
def pose(f,label,key=False):
 st={k:curve(f,ks) for k,ks in specs[label].items() if k!='intent'}
 hip=Vector((st['shift'],0,1.04));rot=Matrix.Rotation(math.radians(st['lean']),3,'Y')
 shoulder=hip+rot@Vector((0,0,.52));neck=hip+rot@Vector((0,0,.73));hc=neck+Vector((0,0,.08))
 torso.location=hip+rot@Vector((0,0,.31));torso.rotation_quaternion=rot.to_quaternion();pelvis.location=hip;head.location=hc
 hr=Matrix.Rotation(math.radians(st['yaw']),3,'Z')@Matrix.Rotation(math.radians(st['pitch']),3,'Y')
 nose.location=hc+hr@Vector((.22,0,.005))
 for i,yy in enumerate([-.078,.078]):
  eyes[i].location=hc+hr@Vector((.166,yy,.067));pupils[i].location=hc+hr@Vector((.196,yy,.067))
 reach=Vector((.32+.61*st['reach'],-.24,1.18+.32*st['reach']))
 off=hip+Vector((.16-.12*st['off'],.24,.19+.35*st['off']))
 chains={'near':(hip+Vector((0,-.18,0)),Vector((-.20,-.18,.12)),.59,(1,0,0)),
 'far':(hip+Vector((0,.18,0)),Vector((.23,.18,.12)),.59,(1,0,0)),
 'reach':(shoulder+Vector((0,-.24,0)),reach,.48,(0,0,-1)),
 'off':(shoulder+Vector((0,.24,0)),off,.48,(0,0,-1))}
 lengths={};segments={}
 for n,(a,b,l,bias) in chains.items():
  mid=solve(a,b,l,bias);joints[n].location=mid
  for part,u,v in [('upper',a,mid),('lower',mid,b)]:
   o=rods[n+'_'+part];o.location=(u+v)/2;o.scale.z=l;o.rotation_quaternion=(v-u).to_track_quat('Z','Y')
   lengths[n+'_'+part]=(v-u).length;segments[n+'_'+part]={'head':list(u),'tail':list(v)}
  if n in feet:feet[n].location=b-Vector((0,0,.04))
  if n in hands:hands[n].location=b
 if key:
  for o in moving:
   for path in ['location','rotation_quaternion','scale']:o.keyframe_insert(data_path=path,frame=f)
 return {'frame':f,'state':st,'hand':list(reach),'offhand':list(off),'segments':segments,'lengths':lengths,'frontSurfaceGap':1.02-reach.x-.09,'footCenters':{n:list(o.location) for n,o in feet.items()},'headCenter':list(hc),'headDirection':list(hr@Vector((1,0,0)))}
states={};renders=[];scenes=[]
for label in specs:
 for o in moving:o.animation_data_clear()
 rows=[]
 for f in range(1,97):
  s.frame_set(f);rows.append(pose(f,label,True))
 states[label]=rows
 for o in moving:
  if o.animation_data and o.animation_data.action:
   for fc in o.animation_data.action.fcurves:
    for k in fc.keyframe_points:k.interpolation='LINEAR'
 s.frame_set(1);path=OUT/(label+'.blend');bpy.ops.wm.save_as_mainfile(filepath=str(path));scenes.append({'label':label,'file':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
 for f in [1,8,16,22,28,32,36,42,46,52,58,64,70,80,88,96]:
  s.frame_set(f);path=OUT/f'{label}-{f:03}.png';s.render.filepath=str(path);bpy.ops.render.render(write_still=True);renders.append({'label':label,'frame':f,'file':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
err=max(abs(v-(.59 if n.startswith(('near','far')) else .48)) for rows in states.values() for r in rows for n,v in r['lengths'].items())
checks=[{'name':'analytical segment lengths within 1e-6','passed':err<1e-6,'value':err},
{'name':'identical initial pose state','passed':all(states[x][0]['state']==states['A'][0]['state'] for x in specs)},
{'name':'fixed foot centers all authored frames','passed':all(r['footCenters']==states['A'][0]['footCenters'] for rows in states.values() for r in rows)},
{'name':'hand never passes prop front plane at authored frames','passed':all(r['frontSurfaceGap']>=-1e-6 for rows in states.values() for r in rows)},
{'name':'A contact from frame64 to70','passed':all(abs(states['A'][i-1]['frontSurfaceGap'])<1e-6 for i in range(64,71))},
{'name':'B contact from frame22 to38','passed':all(abs(states['B'][i-1]['frontSurfaceGap'])<1e-6 for i in range(22,39))},
{'name':'C never touches and minimum surface gap above0.10','passed':min(r['frontSurfaceGap'] for r in states['C'])>.1,'value':min(r['frontSurfaceGap'] for r in states['C'])},
{'name':'all final states return to initial state','passed':all(rows[0]['state']==rows[-1]['state'] for rows in states.values())}]
result={'blender':bpy.app.version_string,'fps':24,'nativePixels':[640,360],'authoredFramesPerVariant':96,'variants':specs,'states':states,'scenes':scenes,'renders':renders,'checks':checks,'visualReview':'pending','limits':['Analytical independent two-segment chains represented by mesh proxies, not an armature, weighted skin or complete production rig.','Authored joint lengths and support positions are geometric constraints, not dynamics, ground forces or a believable balance proof.','Three variants change several performance channels together; not a single-variable experiment or proof of emotional recognition.','No continuous viewing, audio, Roblox export, model training or live game modification.','48 selected rendered stills, not every frame rendered; dense authored transforms have not yet been independently probed between keys.']}
(OUT/'experiment.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print('RESULT',json.dumps(checks));assert all(c['passed'] for c in checks)

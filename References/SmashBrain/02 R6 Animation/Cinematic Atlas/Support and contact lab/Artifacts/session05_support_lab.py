"""Original fixed-length IK support diagnostic; factory-startup Blender only."""
from pathlib import Path
import bpy,math,json,hashlib
from mathutils import Vector
OUT=Path(__file__).parent/'session05-support';OUT.mkdir(exist_ok=True)
scene=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
for o in list(bpy.data.objects):bpy.data.objects.remove(o,do_unlink=True)
scene.render.engine='CYCLES';scene.cycles.samples=8;scene.cycles.use_denoising=False
scene.render.resolution_x=640;scene.render.resolution_y=360;scene.render.resolution_percentage=100;scene.render.fps=24
scene.render.image_settings.file_format='PNG';scene.frame_start=1;scene.frame_end=72
scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.15,.18,.23,1);scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.8
scene.view_settings.view_transform='Standard'
def mat(n,c):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=.8;return m
cyan=mat('Performer',(.025,.5,.65));gold=mat('Witness',(.9,.6,.12));gray=mat('Floor',(.10,.12,.16));white=mat('Grid',(.25,.28,.32));orange=mat('Target proxy',(.75,.22,.04))
def cube(n,loc,scale,m):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.scale=scale;o.data.materials.append(m);return o
def sphere(n,loc,r,m):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=r,location=loc);o=bpy.context.object;o.name=n;o.data.materials.append(m);return o
def rod(n,length,m):
 bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.075,depth=length);o=bpy.context.object;o.name=n;o.data.materials.append(m);return o
def empty(n,loc):
 o=bpy.data.objects.new(n,None);scene.collection.objects.link(o);o.location=loc;o.empty_display_size=.07;return o
def twojoint(a,b,l,bias=(1,0,0)):
 a,b=Vector(a),Vector(b);d=b-a;r=d.length;u=d.normalized();pole=Vector(bias);v=(pole-u*pole.dot(u)).normalized();return (a+b)*.5+v*math.sqrt(l*l-r*r/4)
cube('Ground',(0,0,-.08),(8,6,.16),gray)
for x in range(-3,4):cube('X grid '+str(x),(x,0,.001),(.012,5,.002),white)
for y in range(-2,3):cube('Y grid '+str(y),(0,y,.002),(7,.012,.002),white)
torso=cube('Torso',(0,0,1.4),(.43,.42,.6),cyan);head=sphere('Head',(0,0,1.94),.21,cyan)
dummy=cube('Static receiving surface',(1.22,-.27,1.56),(.44,.45,.65),orange);witness=sphere('Contact witness',(1.0,-.27,1.56),.04,gold)
arm=bpy.data.armatures.new('Fixed chains');rig=bpy.data.objects.new('Original support rig',arm);scene.collection.objects.link(rig);bpy.context.view_layer.objects.active=rig;rig.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
chains={}
for name,start,end,length in [('rear',(0,-.18,1.1),(-.22,-.18,.12),.6),('front',(0,.18,1.1),(.22,.18,.12),.6),('arm',(0,-.27,1.72),(.35,-.27,1.35),.55)]:
 mid=twojoint(start,end,length,(0,0,-1) if name=='arm' else (1,0,0));b1=arm.edit_bones.new(name+'_upper');b1.head=start;b1.tail=mid;b2=arm.edit_bones.new(name+'_lower');b2.head=mid;b2.tail=end;b2.parent=b1;b2.use_connect=True
 chains[name]={'start':list(start),'end':list(end),'length':length}
bpy.ops.object.mode_set(mode='OBJECT');rig.select_set(False)
targets={};proxies={};feet={}
for name,data in chains.items():
 target=empty(name+' target',data['end']);targets[name]=target
 ik=rig.pose.bones[name+'_lower'].constraints.new('IK');ik.target=target;ik.chain_count=2;ik.use_stretch=False;ik.iterations=100
 for part in ['upper','lower']:
  pb=rig.pose.bones[name+'_'+part];pb.ik_stretch=0;proxies[pb.name]=rod(pb.name+' render proxy',data['length'],cyan)
 if name!='arm':feet[name]=cube(name+' foot',data['end'],(.34,.22,.16),cyan)
hand=sphere('Hand',chains['arm']['end'],.10,cyan)
camdata=bpy.data.cameras.new('Diagnostic camera');cam=bpy.data.objects.new('Diagnostic camera',camdata);scene.collection.objects.link(cam);cam.location=(.45,-6,2.6);cam.rotation_euler=(Vector((.45,0,1))-cam.location).to_track_quat('-Z','Y').to_euler();camdata.lens=43;scene.camera=cam
ld=bpy.data.lights.new('Key','AREA');lo=bpy.data.objects.new('Key',ld);scene.collection.objects.link(lo);lo.location=(-2,-3,6);lo.rotation_euler=(Vector((0,0,1))-lo.location).to_track_quat('-Z','Y').to_euler();ld.energy=550;ld.size=5
def smooth(x):x=max(0,min(1,x));return x*x*(3-2*x)
def state(f):
 r=smooth((f-12)/18) if f<=30 else 1-smooth((f-36)/24)
 return {'rootX':.35*r,'rootZ':-.04*r,'reach':r,'hand':[.35+.55*r,-.27,1.35+.21*r]}
def setstate(f,variant,key=False):
 scene.frame_set(f);st=state(f);rig.location=(st['rootX'],0,st['rootZ']);torso.location=(st['rootX'],0,1.4+st['rootZ']);head.location=(st['rootX'],0,1.94+st['rootZ'])
 targets['arm'].location=st['hand']
 for name in ['rear','front']:
  foot=Vector(chains[name]['end']);foot.x+=st['rootX'] if variant=='following' else 0;targets[name].location=foot
 bpy.context.view_layer.update();ev=rig.evaluated_get(bpy.context.evaluated_depsgraph_get());bones={};errors={}
 for name,data in chains.items():
  for part in ['upper','lower']:
   n=name+'_'+part;pb=ev.pose.bones[n];a=ev.matrix_world@pb.head;b=ev.matrix_world@pb.tail;o=proxies[n];o.location=(a+b)*.5;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();bones[n]={'head':list(a),'tail':list(b),'length':(b-a).length}
  endpoint=Vector(bones[name+'_lower']['tail']);errors[name]=(endpoint-targets[name].location).length
  if name!='arm':feet[name].location=endpoint-Vector((0,0,.04))
  else:hand.location=endpoint
 if key:
  for o in [rig,torso,head,hand,*targets.values(),*proxies.values(),*feet.values()]:
   for path in ['location','rotation_euler']:o.keyframe_insert(data_path=path,frame=f)
 return {'frame':f,'variant':variant,**st,'targets':{n:list(t.location) for n,t in targets.items()},'bones':bones,'endpointErrors':errors,'handContactGap':(hand.location+Vector((.1,0,0))-witness.location).length,'handCenterGap':(hand.location-witness.location).length}
allstates={};renders=[]
for variant in ['planted','following']:
 for o in [rig,torso,head,hand,*targets.values(),*proxies.values(),*feet.values()]:o.animation_data_clear()
 states=[setstate(f,variant,True) for f in range(1,73)];allstates[variant]=states
 for o in [rig,torso,head,hand,*targets.values(),*proxies.values(),*feet.values()]:
  if o.animation_data and o.animation_data.action:
   for fc in o.animation_data.action.fcurves:
    for k in fc.keyframe_points:k.interpolation='LINEAR'
 scene.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath=str(OUT/(variant+'.blend')))
 for f in [1,12,24,30,36,48,60,72]:
  scene.frame_set(f);bpy.context.view_layer.update();path=OUT/f'{variant}-{f:03d}.png';scene.render.filepath=str(path);bpy.ops.render.render(write_still=True);renders.append({'variant':variant,'frame':f,'path':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
lengthError=max(abs(b['length']-chains[n.split('_')[0]]['length']) for states in allstates.values() for s in states for n,b in s['bones'].items())
endpointError=max(e for states in allstates.values() for s in states for e in s['endpointErrors'].values())
plantedDrift=max((Vector(s['bones'][n+'_lower']['tail'])-Vector(allstates['planted'][0]['bones'][n+'_lower']['tail'])).length for s in allstates['planted'] for n in ['rear','front'])
followingDrift=max((Vector(s['bones'][n+'_lower']['tail'])-Vector(allstates['following'][0]['bones'][n+'_lower']['tail'])).length for s in allstates['following'] for n in ['rear','front'])
checks=[{'name':'fixed bone lengths within 1e-5','pass':lengthError<1e-5,'measured':lengthError},{'name':'target solve error within 0.002','pass':endpointError<.002,'measured':endpointError},{'name':'planted endpoint drift within 0.002','pass':plantedDrift<.002,'measured':plantedDrift},{'name':'following negative control drifts at least 0.34','pass':followingDrift>.34,'measured':followingDrift},{'name':'contact witness within 0.002 both variants','pass':all(allstates[v][29]['handContactGap']<.002 for v in allstates)},{'name':'upper action targets identical across variants','pass':all(a['hand']==b['hand'] and a['rootX']==b['rootX'] and a['rootZ']==b['rootZ'] for a,b in zip(*allstates.values()))},{'name':'foot target height fixed','pass':all(abs(s['targets'][n][2]-.12)<1e-5 for states in allstates.values() for s in states for n in ['rear','front'])}]
checks.append({'name':'foot render soles at floor at final evaluated pose','pass':all(abs((o.matrix_world@Vector(c)).z)<1e-5 for o in feet.values() for c in list(o.bound_box)[:1])})
result={'revision':'v3','repairedFromInitialStage':['Arm rest-bend bias now points down instead of forward/up; initial elbow obscured the face.','Foot render proxy center offset -0.04 from ankle target; initial box soles hovered 0.04 above floor.','Contact now uses rightmost surface of radius-0.1 hand; center stays 0.1 from target surface. v2 center coincidence penetrated the target by the hand radius.','Diagnostic camera moved to x=0.45 to expose hand/target relation. Both variants use this same camera.'],'blender':bpy.app.version_string,'fps':24,'nativePixels':[640,360],'frameCountPerVariant':72,'variants':['planted','following'],'changedVariable':'Foot target x follows rootX versus fixed world x; arm/root trajectories and all other declared settings fixed','states':allstates,'checks':checks,'renders':renders,'visualReview':'pending','limits':['Three independent two-bone IK chains, no weighted skin or complete production rig. Render proxies baked from evaluated bone positions.','Feet retain fixed orientation and no toe articulation; no force/pressure or center-of-mass simulation.','No Roblox export, live scene modification, model installation, sound or continuous review.']}
(OUT/'experiment.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print('RESULT',json.dumps(checks))
assert all(x['pass'] for x in checks),'Checks failed; retained evidence for diagnosis.'

"""Geometry-only v2 probe from the saved v1 scene; never overwrites v1 artifacts."""
from pathlib import Path
import sys,json,datetime,hashlib
import bpy
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from motion_spec import SPEC,state,digest
import math,copy
scene=bpy.context.scene
OFFSET={'arc-primary':0.0,'arc-satellite-a':.30,'arc-satellite-b':-.30}
def revised(st):
    out=copy.deepcopy(st)
    amplitude=OFFSET[st['identity']]
    for i in range(SPEC['sampleCount']):
        v=i/(SPEC['sampleCount']-1)
        u=st['startNormalized']+(st['endNormalized']-st['startNormalized'])*v
        dz=amplitude*math.sin(math.pi*u) if 0<u<1 else 0.0
        x,y,z=out['points'][i];out['points'][i]=(x,y,z+dz)
        for j in [i*2,i*2+1]:
            x,y,z=out['vertices'][j];out['vertices'][j]=(x,y,z+dz)
    return out

rows=[]
checks=[]
for i,t in [(6,.5),(9,.75)]:
    scene.frame_set(i+1)
    before=[];after=[]
    for identity in SPEC['ribbonIds']:
        old=state(t,'ease-in-out',identity);st=revised(old);before.append(old);after.append(st)
        ribbon=bpy.data.objects['LAB_'+identity];spine=bpy.data.objects['LAB_'+identity+'_Core']
        for vertex,co in zip(ribbon.data.vertices,st['vertices']):vertex.co=co
        ribbon.data.update()
        for point,co in zip(spine.data.splines[0].points,st['points']):point.co=(*co,1)
        spine.data.bevel_depth=(.012 if identity=='arc-primary' else .006)*st['envelope']
        ribbon.hide_render=spine.hide_render=not st['visible'];ribbon.hide_viewport=spine.hide_viewport=not st['visible']
        checks.append({'timeSeconds':t,'identity':identity,'timingPreserved':all(st[k]==old[k] for k in ['timeSeconds','progress','envelope','startNormalized','endNormalized']),
                       'widthsPreserved':st['widths']==old['widths'],'primaryGeometryPreserved':st==old if identity=='arc-primary' else None,
                       'seed':SPEC['seed']})
    bpy.context.view_layer.update();path=ROOT/f'v2-ease-in-out-{i:03d}.png';scene.render.filepath=str(path);bpy.ops.render.render(write_still=True)
    rows.append({'timeSeconds':t,'path':path.name,'v1StateHash':digest(before),'v2StateHash':digest(after),'fileSha256':hashlib.sha256(path.read_bytes()).hexdigest()})
report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'two-frame geometry-only comparison; v1 source and render frames preserved',
        'variant':'ease-in-out','seed':SPEC['seed'],'parameterChange':{'name':'secondaryCenterlineZOffset','before':{'arc-primary':0,'arc-satellite-a':0,'arc-satellite-b':0},'afterAmplitudes':OFFSET,'function':'amplitude * sin(pi * global path parameter); exact zero at full-path endpoints','units':'Blender study units'},
        'preserved':['timing','fixed camera','seed','colors','ribbon widths','core radii','renderer settings','primary geometry','source and target full-path endpoints'],
        'checks':checks,'renders':rows,'visualOutcome':'pending direct contact-sheet inspection'}
(ROOT/'v2-comparison-results.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print('V2_COMPLETE')

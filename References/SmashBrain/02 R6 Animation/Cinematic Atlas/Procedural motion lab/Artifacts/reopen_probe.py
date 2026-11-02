"""Verify one frame after loading only the isolated study blend in a fresh process."""
from pathlib import Path
import sys,json,datetime
import bpy
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from motion_spec import SPEC,state,digest
scene=bpy.context.scene
scene.frame_set(7)
states=[]
for identity in SPEC['ribbonIds']:
    st=state(.5,'ease-in-out',identity);states.append(st)
    ribbon=bpy.data.objects['LAB_'+identity]
    spine=bpy.data.objects['LAB_'+identity+'_Core']
    for vertex,co in zip(ribbon.data.vertices,st['vertices']):vertex.co=co
    ribbon.data.update()
    for point,co in zip(spine.data.splines[0].points,st['points']):point.co=(*co,1)
    spine.data.bevel_depth=(.012 if identity=='arc-primary' else .006)*st['envelope']
    ribbon.hide_render=spine.hide_render=not st['visible']
    ribbon.hide_viewport=spine.hide_viewport=not st['visible']
bpy.context.view_layer.update()
scene.render.filepath=str(ROOT/'reopened-ease-in-out-006.png')
bpy.ops.render.render(write_still=True)
result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'blenderVersion':bpy.app.version_string,
        'sourceBlend':bpy.data.filepath,'numericStateHash':digest(states),'renderPath':scene.render.filepath,
        'scope':'one representative frame reconstructed and rendered from isolated saved file in a new process; not cross-device determinism'}
(ROOT/'reopen-probe.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print('REOPEN_PROBE_COMPLETE',digest(states))

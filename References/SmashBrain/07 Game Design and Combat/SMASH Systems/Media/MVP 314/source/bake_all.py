import mvp314_anim as M, specs as S, json
EV={'Flier':{'impact':.55,'plant':1.53,'coil':1.66,'victory':1.94,'hold':3.4},
    'Heavy':{'impact':.55,'coil':1.70,'victory':1.96,'hold':3.45},
    'Agile':{'impact':.55,'coil':1.72,'victory':1.93,'hold':3.4}}
clips={};checks={}
for fam,spec in (('Flier',S.FLIER),('Heavy',S.HEAVY),('Agile',S.AGILE)):
    fr=M.build(spec);r=M.report(fr,skip=[(0,.5)] if fam=='Agile' else [])
    checks[fam]={'maxJointStepDegPerFrame':round(r['step'],1),'at':r['stepAt'],'below':len(r['below']),'drift':r['drift']}
    clips[fam]=M.bake(fr,spec['events']['impact'])
hdr=r'''-- 314: MVP celebrations re-authored (R6), one per archetype, 4.6 s each, played by MVPStage310 with a 0.1 s hit-stop on
--   the landing (the pose holds, VFX and camera keep running). Previous version: ServerStorage.UltimateBackups.MVPClips310_pre314.
--   Flier  drops from the sky -> three-point landing (left fist + right foot planted, left knee down) -> head lifts to the lens
--          -> push-off and a real step -> coil -> one fist to the sky (overshoot, settle) -> fists-on-hips hold
--   Heavy  falls with a double-fist hammer -> two-fist ground smash in a deep wide crouch (no splits) -> rises hunched -> arms
--          gather low -> roar with the arms flung wide -> arms-crossed hold
--   Agile  front flip in from behind the podium -> low perch with the right hand planted -> rises -> points at the lens with
--          the right fist chambered -> right fist up hold
-- Authored as key poses in a Python R6 solver (C:\Users\hayks\AppData\Local\Temp\su310\mvp314tools\specs.py +
-- mvp314_anim.py): after the landing the soles are pinned (single-leg pin through the root offset, two-leg IK when both feet
-- are down), the kneeling leg and planted fists are solved onto the floor, head/arms trail the root by 1-2 frames.
-- Baked at 30 fps into RosterMotion's keyframe format ({t, rx, ry, rz, "l"} = linear between baked frames; Pos = root offset).
-- Checked at 30 fps: no joint turns more than 30.1 deg per frame (the Agile flip spin excepted), no limb below the floor by more
-- than 0.05 studs, planted soles drift <= 0.05 studs per frame and <= 0.06 studs in total. Not a Moon/Eclipse export: the poses
-- are authored directly in the same per-joint keyframe format those editors produce.
-- events (s): impact = landing contact, plant = Flier's stepping foot down, coil = anticipation start, victory = the release
-- pose, hold = the settle.'''
open('MVPClips310_314.lua','w',encoding='utf-8').write(M.lua(clips,EV,4.6,hdr))
json.dump(checks,open('checks.json','w'),indent=1,default=str)
print(json.dumps(checks,indent=1,default=str))
import os;print(os.path.getsize('MVPClips310_314.lua'))

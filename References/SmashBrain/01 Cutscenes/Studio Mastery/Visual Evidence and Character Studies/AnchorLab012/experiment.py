"""Original isolated contract model; does not emulate Roblox particles or Forge."""
from pathlib import Path
from dataclasses import dataclass,field
from datetime import datetime,timezone
import unittest, json, io
OUT=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Visual Evidence and Character Studies/AnchorLab012')
OUT.mkdir(exist_ok=True)
DURATION=.4;DISTANCE=16.
def position(t):
    u=max(0.,min(1.,t/DURATION));return DISTANCE*(3*u*u-2*u*u*u)
def velocity(t):
    if t<=0 or t>=DURATION:return 0.
    u=t/DURATION;return DISTANCE*6*u*(1-u)/DURATION
def particle(mode,t,born=.1,lifetime=1.):
    if t<born or t-born>=lifetime:return None
    if mode=='follow':return position(t)
    if mode=='world':return position(born)
    if mode=='inherited':return position(born)+velocity(born)*(t-born)
    raise ValueError(mode)
@dataclass
class TrailLedger:
    enabled:bool=True
    lifetime:float=.5
    segments:list=field(default_factory=list)
    def update(self,t,location):
        self.segments=[s for s in self.segments if t-s[0]<self.lifetime]
        if self.enabled:self.segments.append((t,location))
    def clear(self):self.segments.clear()
    def hard_reset(self):self.enabled=False;self.clear()
@dataclass
class Activation:
    generation:int=0
    active:bool=False
    emissions:list=field(default_factory=list)
    def start(self):self.generation+=1;self.active=True;return self.generation
    def cancel(self):self.active=False;self.generation+=1
    def delayed_emit(self,token,value):
        if self.active and token==self.generation:self.emissions.append(value)
class ContractTests(unittest.TestCase):
    def test_01_shared_path_endpoints_and_zero_endpoint_speed(self):
        self.assertEqual((position(0),position(.4),velocity(0),velocity(.4)),(0,16,0,0))
        self.assertTrue(all(position(i/1000)<=position((i+1)/1000) for i in range(400)))
    def test_02_modes_coincide_at_birth(self):
        self.assertTrue(all(abs(particle(m,.1)-2.5)<1e-10 for m in ['follow','world','inherited']))
    def test_03_follow_stops_with_carrier(self):self.assertEqual(particle('follow',.5),16)
    def test_04_world_residue_stays_at_birth_location(self):self.assertAlmostEqual(particle('world',.5),2.5)
    def test_05_inheritance_continues_after_carrier_stops(self):
        self.assertAlmostEqual(particle('inherited',.5),20.5);self.assertGreater(particle('inherited',.5),position(.5))
    def test_06_birth_after_stop_has_no_inherited_speed(self):self.assertEqual(particle('inherited',.8,born=.5),16)
    def test_07_not_born_and_expired_are_absent(self):
        self.assertIsNone(particle('follow',.05));self.assertIsNone(particle('follow',1.1))
    def test_08_disable_allows_tail_to_expire(self):
        x=TrailLedger();x.update(0,0);x.enabled=False;x.update(.1,4);self.assertEqual(len(x.segments),1);x.update(.5,16);self.assertEqual(x.segments,[])
    def test_09_clear_alone_does_not_stop_future_segments(self):
        x=TrailLedger();x.update(0,0);x.clear();x.update(.1,4);self.assertEqual(x.segments,[(.1,4)])
    def test_10_hard_reset_prevents_tail_and_new_segment(self):
        x=TrailLedger();x.update(0,0);x.hard_reset();x.update(.1,100);self.assertEqual(x.segments,[])
    def test_11_cancelled_generation_cannot_emit(self):
        a=Activation();old=a.start();a.cancel();a.delayed_emit(old,'old');self.assertEqual(a.emissions,[])
    def test_12_new_activation_rejects_old_callback(self):
        a=Activation();old=a.start();a.cancel();new=a.start();a.delayed_emit(old,'stale');a.delayed_emit(new,'current');self.assertEqual(a.emissions,['current'])
if __name__=='__main__':
    stream=io.StringIO();r=unittest.TextTestRunner(stream=stream,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ContractTests))
    (OUT/'test-output.txt').write_text(stream.getvalue(),encoding='utf-8')
    result=dict(executed_utc=datetime.now(timezone.utc).isoformat(),test_methods_run=r.testsRun,failed=len(r.failures),errors=len(r.errors),passed=r.wasSuccessful(),scope='Original scalar smoothstep carrier and abstract state ledgers. No engine renderer, Forge execution, collision, networking, production dash or timing measurement.',assumptions=dict(distance=16,duration_seconds=.4,birth_seconds=.1,curve='3u^2-2u^3, original illustrative choice; not verified current game curve',particle_speed_relative_to_carrier=0,drag=0,acceleration=0,rotation='excluded',clock='single absolute analytic time',units='illustrative distance units matching the owner distance only'),samples=[dict(time_seconds=t,carrier=position(t),follow=particle('follow',t),world=particle('world',t),inherited=particle('inherited',t)) for t in [.1,.2,.3,.4,.5]],known_bad_policies_detected=['Treat inherited velocity as permanent attachment','Use Clear without disabling future emission','Let a callback from cancelled generation mutate a later activation'],limits=['Tests implement explicit contracts, not private engine internals.','CFrame-driven parent velocity used by Roblox VelocityInheritance remains unverified here.','No performance or animation-quality result.'])
    (OUT/'results.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result))
    raise SystemExit(not r.wasSuccessful())

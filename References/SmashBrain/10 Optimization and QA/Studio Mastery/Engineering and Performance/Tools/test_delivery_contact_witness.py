import math
import random
import unittest
from delivery_contact_witness import CosmeticReceiver, CostBucket, sphere_sweep, impulse_change, StepLedger, candidate_selection

class Delivery(unittest.TestCase):
    def test_reordered_and_duplicate_cannot_regress_visual(self):
        r=CosmeticReceiver(1)
        self.assertEqual(r.accept(1,3,1,1,30),'accepted')
        for seq in (2,3): self.assertEqual(r.accept(1,seq,1,1,99),'stale-sequence')
        self.assertEqual(r.value,30)
    def test_expired_high_sequence_does_not_poison_next_valid(self):
        r=CosmeticReceiver(1)
        self.assertEqual(r.accept(1,100,0,1,99),'expired')
        self.assertEqual(r.accept(1,1,1,1,10),'accepted')
    def test_packet_cannot_authorize_next_generation(self):
        r=CosmeticReceiver(1)
        self.assertEqual(r.accept(2,0,1,1,90),'wrong-generation')
        self.assertIsNone(r.value)
    def test_close_is_terminal_even_for_later_sequence(self):
        r=CosmeticReceiver(1); r.close()
        self.assertEqual(r.accept(1,100,1,1,90),'closed')
    def test_future_and_bad_numeric_do_not_mutate(self):
        r=CosmeticReceiver(1)
        self.assertEqual(r.accept(1,0,2,1,90),'future')
        for value in (math.nan,math.inf,True):
            with self.assertRaises(ValueError):r.accept(1,0,1,1,value)
        self.assertEqual(r.last_sequence,-1)
    def test_exact_age_boundary_and_loss_gap(self):
        r=CosmeticReceiver(1)
        self.assertEqual(r.accept(1,0,0,.25,0),'accepted')
        self.assertEqual(r.accept(1,50,1,1,50),'accepted')

class Admission(unittest.TestCase):
    def test_burst_then_refill_at_abstract_cost(self):
        b=CostBucket(6,2)
        self.assertTrue(b.admit(6,0)); self.assertFalse(b.admit(1,0))
        self.assertFalse(b.admit(2,.5)); self.assertTrue(b.admit(2,1))
        self.assertEqual(b.tokens,0)
    def test_oversized_work_does_not_get_unbounded_credit(self):
        b=CostBucket(6,2); self.assertFalse(b.admit(7,1000))
        self.assertEqual(b.tokens,6)
    def test_regressed_clock_and_nonpositive_cost_rejected_before_mutation(self):
        b=CostBucket(6,2,10)
        for cost,now in [(1,9),(0,10),(-1,10),(math.nan,10),(1,math.inf)]:
            with self.assertRaises(ValueError):b.admit(cost,now)
        self.assertEqual((b.tokens,b.last),(6,10))
    def test_independent_players_do_not_share_accidental_budget(self):
        a,b=CostBucket(2,1),CostBucket(2,1)
        self.assertTrue(a.admit(2,0)); self.assertFalse(a.admit(1,0)); self.assertTrue(b.admit(2,0))

class Contact(unittest.TestCase):
    def test_endpoint_only_negative_control_misses_crossing(self):
        self.assertGreater(abs(-5),1); self.assertGreater(abs(5),1)
        r=sphere_sweep((-5,0,0),(5,0,0),.5,(0,0,0),(0,0,0),.5)
        self.assertEqual(r['kind'],'swept-contact'); self.assertAlmostEqual(r['t'],.4)
    def test_relative_motion_changes_contact_time(self):
        r=sphere_sweep((-5,0,0),(5,0,0),.5,(5,0,0),(-5,0,0),.5)
        self.assertAlmostEqual(r['t'],.45)
    def test_initial_overlap_is_explicit_not_missing_contact(self):
        r=sphere_sweep((0,0,0),(3,0,0),.5,(0,0,0),(0,0,0),.5)
        self.assertEqual(r,{'kind':'initial-overlap-or-touch','t':0.0})
    def test_tangency_and_nearby_miss(self):
        tangent=sphere_sweep((-5,1,0),(5,1,0),.5,(0,0,0),(0,0,0),.5)
        miss=sphere_sweep((-5,1.01,0),(5,1.01,0),.5,(0,0,0),(0,0,0),.5)
        self.assertAlmostEqual(tangent['t'],.5); self.assertEqual(miss['kind'],'miss')
    def test_equal_velocity_no_false_sweep(self):
        self.assertEqual(sphere_sweep((0,0,0),(5,0,0),.5,(3,0,0),(8,0,0),.5)['kind'],'miss')
    def test_common_translation_preserves_time(self):
        a=sphere_sweep((-5,0,0),(5,0,0),.5,(0,0,0),(0,0,0),.5)
        b=sphere_sweep((95,2,3),(105,2,3),.5,(100,2,3),(100,2,3),.5)
        self.assertEqual(a,b)
    def test_invalid_geometry_fails_closed(self):
        for radius in (-1,math.nan,math.inf):
            with self.assertRaises(ValueError):sphere_sweep((0,0,0),(1,0,0),radius,(2,0,0),(2,0,0),.5)
    def test_seeded_cases_match_independent_closest_approach_oracle(self):
        rng=random.Random(20261025)
        hits=misses=0
        for case in range(500):
            sa,ea,sb,eb=[tuple(rng.uniform(-5,5) for _ in range(3)) for _ in range(4)]
            ra,rb=rng.uniform(.1,2),rng.uniform(.1,2)
            p=tuple(a-b for a,b in zip(sa,sb))
            v=tuple((a-b)-(c-d) for a,b,c,d in zip(ea,sa,eb,sb))
            vv=sum(x*x for x in v)
            closest=max(0,min(1,-sum(a*b for a,b in zip(p,v))/vv)) if vv else 0
            distance2=sum((a+closest*b)**2 for a,b in zip(p,v))
            expected=distance2 <= (ra+rb)**2
            result=sphere_sweep(sa,ea,ra,sb,eb,rb)
            with self.subTest(case=case):
                self.assertEqual(result['kind']!='miss',expected)
                if result['kind']=='swept-contact':
                    t=result['t']; surface=sum((a+t*b)**2 for a,b in zip(p,v))
                    self.assertAlmostEqual(surface,(ra+rb)**2,places=8)
                    hits+=1
                elif result['kind']=='miss':misses+=1
        self.assertGreater(hits,20); self.assertGreater(misses,20)

class CandidateCompleteness(unittest.TestCase):
    def test_decoration_cap_negative_control_drops_legal_target(self):
        target={'actor':'target','eligible':True,'distance':2}
        sparse=[target]
        dense=[{'actor':None,'eligible':False,'distance':1} for _ in range(4)]+[target]
        self.assertEqual(candidate_selection(sparse,1,4),['target'])
        self.assertEqual(candidate_selection(dense,1,4),[])
        self.assertEqual(candidate_selection(dense,1),['target'])
    def test_actor_limit_deduplicates_then_uses_declared_distance_and_tie(self):
        rows=[{'actor':name,'eligible':True,'distance':distance} for name,distance in [('far',8),('far',8),('b',2),('a',2)]]
        self.assertEqual(candidate_selection(rows,2),['a','b'])
        self.assertEqual(candidate_selection(rows,2,2),['far'])
    def test_inconsistent_actor_distance_and_nonfinite_input_fail_closed(self):
        for rows in [[{'actor':'a','eligible':True,'distance':1},{'actor':'a','eligible':True,'distance':2}],[{'actor':'a','eligible':True,'distance':math.nan}]]:
            with self.assertRaises(ValueError):candidate_selection(rows,1)

class Impulse(unittest.TestCase):
    def test_double_mass_halves_linear_delta(self):
        a=impulse_change(2,(0,10,0),(0,0,0),(0,0,0))
        b=impulse_change(4,(0,10,0),(0,0,0),(0,0,0))
        self.assertEqual(a['delta_velocity'],(0,5,0)); self.assertEqual(b['delta_velocity'],(0,2.5,0))
    def test_offset_changes_angular_momentum_not_linear_delta(self):
        a=impulse_change(2,(0,10,0),(0,0,0),(0,0,0))
        b=impulse_change(2,(0,10,0),(1,0,0),(0,0,0))
        self.assertEqual(a['delta_angular_momentum'],(0,0,0)); self.assertEqual(b['delta_angular_momentum'],(0,0,10))
        self.assertEqual(a['delta_velocity'],b['delta_velocity'])
    def test_torque_origin_translation_and_invalid_mass(self):
        self.assertEqual(impulse_change(2,(0,10,0),(101,0,0),(100,0,0))['delta_angular_momentum'],(0,0,10))
        for mass in (0,-1,math.inf,5e-324):
            with self.assertRaises(ValueError):impulse_change(mass,(0,10,0),(0,0,0),(0,0,0))

class TimeDebt(unittest.TestCase):
    def test_cap_bounds_work_but_does_not_erase_time(self):
        s=StepLedger(.01,4); self.assertEqual(s.advance(.25),4)
        self.assertAlmostEqual(s.debt,.21); self.assertAlmostEqual(s.balance_error(),0)
        self.assertNotAlmostEqual(.25-min(.25,.04),0) # negative control: clamping loses .21s
    def test_zero_elapsed_can_drain_existing_debt(self):
        s=StepLedger(.01,4); s.advance(.25)
        counts=[s.advance(0) for _ in range(6)]
        self.assertEqual(counts,[4,4,4,4,4,1]); self.assertAlmostEqual(s.balance_error(),0)
    def test_explicit_discard_remains_in_accounting(self):
        s=StepLedger(.01,4); s.advance(.25)
        self.assertAlmostEqual(s.discard_debt(),.21)
        self.assertEqual(s.debt,0); self.assertAlmostEqual(s.balance_error(),0)
    def test_invalid_elapsed_does_not_change_ledger(self):
        s=StepLedger(.01,4)
        for elapsed in (-1,math.inf,math.nan,3601):
            with self.assertRaises(ValueError):s.advance(elapsed)
        self.assertEqual(s.received,0)

if __name__=='__main__':unittest.main()

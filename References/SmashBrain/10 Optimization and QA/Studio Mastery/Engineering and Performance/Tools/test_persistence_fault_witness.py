import copy
import math
import unittest
from persistence_fault_witness import profile,operation,award_transform,Cell,schedules,interleaving,atomic_attempt,verify_operation,TemporaryQueueItem,recovery_plan,apply_recovery,digest

class ConcurrentTransform(unittest.TestCase):
    def test_all_twenty_schedules_conserve_two_distinct_awards(self):
        seen=list(schedules());self.assertEqual(len(seen),20)
        for schedule in seen:
            with self.subTest(schedule=schedule):
                result=interleaving(schedule,{'A':operation('a',10),'B':operation('b',20)})
                self.assertEqual(result['value']['balance'],30)
                self.assertEqual(result['value']['applied'],{'a':10,'b':20})
                self.assertIn(result['callbacks'],(2,3))
    def test_all_twenty_schedules_deduplicate_same_identity(self):
        for schedule in schedules():
            result=interleaving(schedule,{'A':operation('a',10),'B':operation('a',10)})
            self.assertEqual(result['value']['balance'],10)
            self.assertEqual(result['value']['applied'],{'a':10})
    def test_external_side_effect_negative_control_escapes_discarded_proposal(self):
        results=[interleaving(s,{'A':operation('a',10),'B':operation('a',10)}) for s in schedules()]
        self.assertTrue(any(r['unsafe_external_notices']>len(r['value']['applied']) for r in results))
    def test_pure_transform_preserves_source_and_unknown_data(self):
        old=profile();saved=copy.deepcopy(old);new=award_transform(old,operation('a',10))
        self.assertEqual(old,saved);self.assertEqual(new['unknown_future_field'],saved['unknown_future_field'])
        new['metadata']['schema']=99;self.assertEqual(old['metadata']['schema'],2)
    def test_identity_payload_conflict_refuses_instead_of_ignoring(self):
        current=award_transform(profile(),operation('a',10))
        with self.assertRaises(ValueError):award_transform(current,operation('a',11))
        self.assertEqual(current['balance'],10)
        for malformed in (None,True,'10'):
            current['applied']['a']=malformed
            with self.assertRaises(ValueError):award_transform(current,operation('a',10))
    def test_repeated_transform_is_value_idempotent(self):
        first=award_transform(profile(),operation('a',10));second=award_transform(first,operation('a',10))
        self.assertEqual(first,second)
    def test_invalid_synthetic_awards_do_not_enter_cell(self):
        for amount in (0,-1,True,math.nan,1000001):
            with self.assertRaises(ValueError):operation('a',amount)

class AmbiguousWrite(unittest.TestCase):
    def test_identical_error_response_can_hide_opposite_commit_outcomes(self):
        a,b=Cell(),Cell();op=operation('x',10)
        ra,rb=atomic_attempt(a,op,'before-commit'),atomic_attempt(b,op,'after-commit')
        self.assertEqual(ra['response'],rb['response']);self.assertNotEqual(a.value,b.value)
    def test_retry_after_committed_error_does_not_double_award(self):
        c=Cell();op=operation('x',10);atomic_attempt(c,op,'after-commit');atomic_attempt(c,op)
        self.assertEqual(c.value['balance'],10)
    def test_cache_absence_is_not_noncommit_evidence(self):
        c=Cell();cache=c.read()[1];op=operation('x',10);atomic_attempt(c,op)
        self.assertEqual(verify_operation(True,cache,False,op),'unknown-cached-read')
        self.assertEqual(verify_operation(True,c.read()[1],True,op),'committed')
    def test_read_failure_not_absent_profile(self):
        self.assertEqual(verify_operation(False,None,True,operation('x',10)),'unknown-read-failed')
        self.assertEqual(verify_operation(True,None,True,operation('x',10)),'not-observed-in-fresh-read')
    def test_verification_checks_payload_identity(self):
        c=Cell();atomic_attempt(c,operation('x',10))
        self.assertEqual(verify_operation(True,c.value,True,operation('x',11)),'identity-conflict')
        for malformed in (None,True,'1'):
            c.value['applied']['x']=malformed
            self.assertEqual(verify_operation(True,c.value,True,operation('x',1)),'identity-conflict')

class Redelivery(unittest.TestCase):
    def test_crash_after_durable_work_before_ack_replays_once(self):
        q=TemporaryQueueItem(operation('q',10),100,10);c=Cell()
        first=q.claim(0);atomic_attempt(c,first[1])
        self.assertIsNone(q.claim(9))
        second=q.claim(11);atomic_attempt(c,second[1]);self.assertTrue(q.remove(second[0],12))
        self.assertEqual(c.value['balance'],10);self.assertIsNone(q.claim(20))
    def test_expired_receipt_cannot_remove_new_claim(self):
        q=TemporaryQueueItem(operation('q',10),100,10)
        old=q.claim(0);new=q.claim(11)
        self.assertFalse(q.remove(old[0],11));self.assertTrue(q.remove(new[0],12))
    def test_item_expiration_can_erase_unprocessed_temporary_work(self):
        q=TemporaryQueueItem(operation('q',10),5,2)
        self.assertIsNone(q.claim(6));self.assertFalse(q.removed)
    def test_ack_before_work_negative_control_loses_its_only_queue_copy(self):
        q=TemporaryQueueItem(operation('q',10),100,10);c=Cell();claim=q.claim(0)
        self.assertTrue(q.remove(claim[0],1))
        self.assertIsNone(q.claim(20));self.assertEqual(c.value['balance'],0)
    def test_exact_visibility_boundary_and_payload_copy(self):
        q=TemporaryQueueItem(operation('q',10),100,10);first=q.claim(0);first[1]['amount']=99
        self.assertFalse(q.remove(first[0],10));self.assertEqual(q.claim(10)[1]['amount'],10)

class SelectiveRecovery(unittest.TestCase):
    def test_repairs_only_known_bad_field_preserving_later_progress(self):
        before={'coins':50,'wins':3};bad={'coins':0,'wins':3};current={'coins':0,'wins':4,'new':'keep'}
        result=apply_recovery(current,recovery_plan(before,bad,current,['coins'],{'coins':(1,1)}))
        self.assertEqual(result,{'coins':50,'wins':4,'new':'keep'})
        self.assertNotEqual(result,before) # whole-snapshot overwrite would destroy valid progress
    def test_legitimate_same_field_change_is_conflict_not_auto_rewind(self):
        plan=recovery_plan({'coins':50},{'coins':0},{'coins':7},['coins'])
        self.assertEqual(plan['conflicts'],['coins'])
        with self.assertRaises(ValueError):apply_recovery({'coins':7},plan)
    def test_stale_current_fingerprint_blocks_late_repair(self):
        current={'coins':0};plan=recovery_plan({'coins':50},current,current,['coins'],{'coins':(1,1)})
        with self.assertRaises(ValueError):apply_recovery({'coins':0,'new':'unlock'},plan)
    def test_absent_and_null_are_distinct(self):
        current={'field':None};plan=recovery_plan({},current,current,['field'],{'field':(1,1)})
        self.assertEqual(apply_recovery(current,plan),{})
        plan=recovery_plan({'field':None},{},{},['field'],{'field':(1,1)})
        self.assertEqual(apply_recovery({},plan),{'field':None})
    def test_boolean_and_integer_are_not_accidentally_equal(self):
        plan=recovery_plan({'flag':False},{'flag':True},{'flag':1},['flag'])
        self.assertEqual(plan['conflicts'],['flag'])
    def test_same_value_after_aba_or_missing_history_is_not_repair_proof(self):
        for evidence in (None,{'coins':(1,3)}):
            plan=recovery_plan({'coins':50},{'coins':0},{'coins':0},['coins'],evidence)
            self.assertEqual(plan['conflicts'],['coins'])
            with self.assertRaises(ValueError):apply_recovery({'coins':0},plan)
    def test_already_restored_has_no_change_and_sources_not_mutated(self):
        before={'coins':50};bad={'coins':0};current={'coins':50};saved=copy.deepcopy((before,bad,current))
        plan=recovery_plan(before,bad,current,['coins']);self.assertEqual(plan['changes'],{})
        apply_recovery(current,plan);self.assertEqual((before,bad,current),saved)
    def test_nonfinite_or_unsupported_fixture_data_rejected(self):
        for item in ({'x':math.nan},{1:'key'},{'x':object()}):
            with self.assertRaises(ValueError):digest(item)

if __name__=='__main__':unittest.main()

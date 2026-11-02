import copy, itertools, math, unittest
from lifecycle_span_witness import CameraOwner,Pool,Scope,DeferredSignal,span_report,union_length

class CameraOwnership(unittest.TestCase):
    def test_older_release_cannot_restore_over_newer_shot(self):
        c=CameraOwner('game');a=c.begin('A');b=c.begin('B');self.assertTrue(c.release(a))
        self.assertEqual(c.visible,'B');c.release(b);self.assertEqual(c.visible,'game')
    def test_newer_release_returns_to_live_older_owner(self):
        c=CameraOwner('game');a=c.begin('A');b=c.begin('B');c.release(b)
        self.assertEqual(c.visible,'A');c.release(a);self.assertEqual(c.visible,'game')
    def test_external_replacement_invalidates_old_restore_and_sample(self):
        c=CameraOwner('game');a=c.begin('A');c.external_replace('respawn')
        self.assertFalse(c.release(a));self.assertFalse(c.sample(a,'stale'))
        self.assertEqual(c.visible,'respawn')
    def test_only_top_ticket_can_publish(self):
        c=CameraOwner('game');a=c.begin('A');b=c.begin('B')
        self.assertFalse(c.sample(a,'late-A'));self.assertTrue(c.sample(b,'B-now'))
        self.assertEqual(c.visible,'B-now')
    def test_duplicate_release_and_identity_reuse_do_not_affect_new_shot(self):
        c=CameraOwner('game');a=c.begin('same-name');c.release(a);b=c.begin('same-name')
        self.assertNotEqual(a,b);self.assertFalse(c.release(a));self.assertEqual(c.visible,'same-name')
    def test_snapshot_aliases_cannot_mutate_owned_state(self):
        base={'subject':'first'};state={'shot':['A']};c=CameraOwner(base);t=c.begin(state)
        base['subject']='outside';state['shot'].append('outside')
        self.assertEqual(c.visible,{'shot':['A']});c.release(t);self.assertEqual(c.visible,{'subject':'first'})
    def test_three_owner_schedules_with_external_replacement_against_history_oracle(self):
        events=[(owner,kind) for owner in ('A','B','C') for kind in ('begin','release')]
        schedules=[order for order in itertools.permutations(events) if all(order.index((owner,'begin'))<order.index((owner,'release')) for owner in ('A','B','C'))]
        self.assertEqual(len(schedules),90)
        for order in schedules:
            for replacement_slot in range(7):
                camera=CameraOwner('baseline');tickets={};history=[];epoch_start=-1
                for step in range(7):
                    if step==replacement_slot:
                        camera.external_replace('replacement');epoch_start=len(history)
                    if step<6:
                        owner,kind=order[step]
                        if kind=='begin':tickets[owner]=camera.begin(owner)
                        else:camera.release(tickets[owner])
                        history.append((owner,kind))
                    # Independent event-history oracle: only unmatched begins
                    # since external replacement are eligible to control view.
                    eligible=[]
                    for owner,kind in history[max(0,epoch_start):]:
                        if kind=='begin':eligible.append(owner)
                        elif owner in eligible:eligible.remove(owner)
                    expected=eligible[-1] if eligible else ('replacement' if epoch_start>=0 else 'baseline')
                    self.assertEqual(camera.visible,expected,(order,replacement_slot,step))

class CleanupOwnership(unittest.TestCase):
    def test_invalidation_precedes_reverse_disposal(self):
        s=Scope();seen=[]
        for i in range(3):s.adopt(str(i),lambda i=i:seen.append((i,s.active)))
        s.close();self.assertEqual(seen,[(2,False),(1,False),(0,False)])
    def test_one_disposer_failure_does_not_skip_remaining_resources(self):
        s=Scope();seen=[]
        def fail():seen.append('fail');raise RuntimeError('synthetic')
        s.adopt('old',lambda:seen.append('old'));s.adopt('fault',fail);s.adopt('new',lambda:seen.append('new'))
        s.close();self.assertEqual(seen,['new','fail','old']);self.assertEqual(s.errors[0]['label'],'fault')
    def test_repeated_close_does_not_dispose_twice(self):
        s=Scope();seen=[];s.adopt('x',lambda:seen.append('x'))
        self.assertTrue(s.close());self.assertFalse(s.close());self.assertEqual(seen,['x'])
    def test_closed_scope_does_not_claim_failed_resource_was_released(self):
        p=Pool();ticket=p.acquire('retained');s=Scope()
        def fail():raise RuntimeError('release unavailable')
        s.adopt('retained resource',fail);s.close()
        self.assertFalse(s.active);self.assertEqual(p.active['retained'],ticket[1])
        self.assertEqual(s.errors[0]['label'],'retained resource')
    def test_late_preparation_is_disposed_instead_of_adopted(self):
        s=Scope();s.close();seen=[]
        self.assertFalse(s.adopt('late',lambda:seen.append('released')));self.assertEqual(seen,['released'])
    def test_stale_pool_cleanup_cannot_release_reacquired_slot(self):
        p=Pool();s=Scope();old=p.acquire('particle');s.adopt('old lease',lambda:p.release(old))
        p.release(old);new=p.acquire('particle');s.close()
        self.assertEqual(p.active['particle'],new[1]);self.assertFalse(p.release(old))
    def test_cleanup_reentrancy_cannot_add_unowned_resource(self):
        s=Scope();seen=[]
        s.adopt('reentrant',lambda:s.adopt('late',lambda:seen.append('late disposed')))
        s.close();self.assertEqual(seen,['late disposed']);self.assertEqual(s.cleanups,[])

class DeferredLifetime(unittest.TestCase):
    def test_explicit_disconnect_drops_queued_invocations(self):
        s=DeferredSignal();seen=[];key=s.connect(seen.append);s.fire(1);s.fire(2);s.disconnect(key);s.drain()
        self.assertEqual(seen,[])
    def test_destroy_negative_control_retains_previously_queued_callback(self):
        s=DeferredSignal();seen=[];s.connect(seen.append);s.fire('old');s.destroy();s.drain()
        self.assertEqual(seen,['old'])
    def test_inactive_scope_guard_blocks_retained_callback_effect(self):
        signal=DeferredSignal();scope=Scope();seen=[]
        signal.connect(lambda value:seen.append(value) if scope.active else None)
        signal.fire('old');scope.close();signal.destroy();signal.drain();self.assertEqual(seen,[])
    def test_disconnect_one_owner_preserves_other_listener(self):
        s=DeferredSignal();a=[];b=[];key=s.connect(a.append);s.connect(b.append)
        s.fire(1);s.disconnect(key);s.drain();self.assertEqual(a,[]);self.assertEqual(b,[1])

class SpanAccounting(unittest.TestCase):
    def test_nested_work_is_not_added_twice_to_elapsed_time(self):
        spans=[{'id':'parent','thread':'main','start':0,'end':10},{'id':'child','parent':'parent','thread':'main','start':2,'end':6},{'id':'grandchild','parent':'child','thread':'main','start':3,'end':4}]
        r=span_report(spans);self.assertEqual(r['inclusive_sum_ms'],15)
        self.assertEqual(r['exclusive_ms'],{'parent':6,'child':3,'grandchild':1});self.assertEqual(r['wall_union_ms'],10)
    def test_parallel_thread_work_is_not_frame_duration(self):
        r=span_report([{'id':'a','thread':'main','start':0,'end':10},{'id':'b','thread':'worker','start':1,'end':8}])
        self.assertEqual(r['aggregate_thread_busy_ms'],17);self.assertEqual(r['wall_union_ms'],10)
    def test_disjoint_spans_leave_unobserved_gaps(self):
        r=span_report([{'id':'a','thread':'main','start':0,'end':2},{'id':'b','thread':'main','start':8,'end':10}])
        self.assertEqual(r['wall_union_ms'],4);self.assertNotEqual(r['wall_union_ms'],10)
    def test_crossing_or_undeclared_overlaps_rejected(self):
        for start,end in [(3,12),(3,7),(0,10)]:
            with self.assertRaises(ValueError):span_report([{'id':'a','thread':'main','start':0,'end':10},{'id':'b','thread':'main','start':start,'end':end}])
    def test_missing_cross_thread_outside_or_cyclic_parents_rejected(self):
        parent={'id':'a','thread':'main','start':0,'end':10}
        for child in [{'id':'b','parent':'missing','thread':'main','start':1,'end':2},{'id':'b','parent':'a','thread':'worker','start':1,'end':2},{'id':'b','parent':'a','thread':'main','start':1,'end':12}]:
            with self.assertRaises(ValueError):span_report([parent,child])
        with self.assertRaises(ValueError):span_report([{'id':'a','parent':'b','thread':'main','start':0,'end':1},{'id':'b','parent':'a','thread':'main','start':0,'end':1}])
    def test_nonfinite_bool_reversed_and_duplicate_spans_rejected(self):
        for start,end in [(math.nan,1),(0,math.inf),(True,1),(3,1)]:
            with self.assertRaises(ValueError):span_report([{'id':'a','thread':'main','start':start,'end':end}])
        with self.assertRaises(ValueError):span_report([{'id':'a','thread':'main','start':0,'end':1}]*2)
    def test_input_unchanged_and_touching_intervals_conserve_union(self):
        spans=[{'id':'a','thread':'main','start':0,'end':2},{'id':'b','thread':'main','start':2,'end':4}]
        saved=copy.deepcopy(spans);self.assertEqual(span_report(spans)['wall_union_ms'],4);self.assertEqual(spans,saved)
        self.assertEqual(union_length([]),0)

if __name__=='__main__':unittest.main()


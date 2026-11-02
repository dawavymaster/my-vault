import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from authority_trace_audit import audit, TraceError, no_duplicate_keys

def fixture():
    base={'clock_id':'server-session-1','actor':'alice','generation':1}
    rows=[{'kind':'spawn'},{'kind':'decision','activation':'a','ability':'ordinary','accepted':True},{'kind':'control_begin','activation':'a'},{'kind':'control_end','activation':'a'},{'kind':'damage','activation':'a','damage_id':'hit-1','target':'bob','amount':10},{'kind':'cleanup','activation':'a'}]
    return {'schema_version':1,'run_id':'synthetic-valid','origin':'synthetic','candidate_sha256':'a'*64,'clock':{'id':'server-session-1','unit':'seconds','domain':'single-server-authority'},'coverage':{'state':'complete','expected_events':6,'closed_activations':True},'policies':{'ordinary':{'max_control_s':0.35,'max_total_control_s':0.35,'source':'synthetic fixture only, not live gameplay policy'}},'events':[base|{'seq':i+1,'t':i*0.1}|e for i,e in enumerate(rows)]}

def add(data, **values):
    n=len(data['events'])+1
    data['events'].append({'seq':n,'t':n*0.1,'clock_id':'server-session-1','actor':'alice','generation':1}|values)
    data['coverage']['expected_events']=n

class TraceAuditTests(unittest.TestCase):
    def codes(self,d):return {x['code'] for x in audit(d)['violations']}
    def test_valid(self):self.assertEqual(audit(fixture())['status'],'consistent_with_declared_contract')
    def test_in_memory_input_is_not_mutated(self):
        d=fixture();d['events'].reverse();before=copy.deepcopy(d);audit(d);self.assertEqual(d,before)
    def test_collection_order_is_not_causal_order(self):
        d=fixture();d['events'].reverse();self.assertEqual(audit(d)['status'],'consistent_with_declared_contract')
    def test_duplicate_decision(self):
        d=fixture();add(d,kind='decision',activation='a',ability='ordinary',accepted=True);self.assertIn('duplicate_decision',self.codes(d))
    def test_duplicate_damage(self):
        d=fixture();d['events'][-1]|={'kind':'damage','damage_id':'hit-1','target':'bob','amount':10};add(d,kind='cleanup',activation='a');self.assertIn('duplicate_damage',self.codes(d))
    def test_damage_after_cleanup(self):
        d=fixture();add(d,kind='damage',activation='a',damage_id='late',target='bob',amount=10);self.assertIn('after_cleanup',self.codes(d))
    def test_rejected_work(self):
        d=fixture();d['events'][1]['accepted']=False;self.assertIn('rejected_activation_work',self.codes(d))
    def test_unknown_activation(self):
        d=fixture();d['events'][4]['activation']='missing';self.assertIn('unknown_activation',self.codes(d))
    def test_stale_generation(self):
        d=fixture();d['events'][4]['generation']=2;self.assertIn('stale_generation',self.codes(d))
    def test_retire_wrong_generation(self):
        d=fixture();add(d,kind='retire',generation=2);self.assertIn('retire_wrong_generation',self.codes(d))
    def test_generation_reuse(self):
        d=fixture();add(d,kind='retire');add(d,kind='spawn');self.assertIn('generation_reuse',self.codes(d))
    def test_generation_scopes_activation_identity(self):
        d=fixture();add(d,kind='retire');add(d,kind='spawn',generation=2);add(d,kind='decision',generation=2,activation='a',ability='ordinary',accepted=True);add(d,kind='cleanup',generation=2,activation='a');self.assertFalse(self.codes(d))
    def test_old_cleanup_after_new_spawn(self):
        d=fixture();d['events']=d['events'][:-1];d['coverage']['expected_events']=5;add(d,kind='retire');add(d,kind='spawn',generation=2);add(d,kind='cleanup',activation='a');self.assertFalse(self.codes(d))
    def test_hold_limit(self):
        d=fixture();d['policies']['ordinary']['max_control_s']=0.05;self.assertIn('control_window_limit',self.codes(d))
    def test_cumulative_control_limit(self):
        d=fixture();d['policies']['ordinary']['max_total_control_s']=0.05;self.assertIn('control_total_limit',self.codes(d))
    def test_two_legal_windows_exceed_cumulative_limit(self):
        d=fixture();d['events']=d['events'][:2];d['coverage']['expected_events']=2
        add(d,kind='control_begin',activation='a',t=0.2)
        add(d,kind='control_end',activation='a',t=0.4)
        add(d,kind='control_begin',activation='a',t=0.5)
        add(d,kind='control_end',activation='a',t=0.7)
        add(d,kind='cleanup',activation='a',t=0.8)
        codes=self.codes(d);self.assertIn('control_total_limit',codes);self.assertNotIn('control_window_limit',codes)
    def test_accepted_requires_boolean_not_truthy_value(self):
        for value in (1,'true',[],None):
            d=fixture();d['events'][1]['accepted']=value
            with self.assertRaises(TraceError):audit(d)
    def test_cleanup_with_open_control(self):
        d=fixture();d['events'][3]['kind']='cleanup';self.assertIn('cleanup_with_control',self.codes(d))
    def test_missing_cleanup(self):
        d=fixture();d['events'].pop();d['coverage']['expected_events']=5;self.assertIn('missing_cleanup',self.codes(d))
    def test_partial_never_becomes_consistent(self):
        d=fixture();d['coverage']['state']='partial';self.assertEqual(audit(d)['status'],'insufficient_coverage')
    def test_open_coverage_never_becomes_consistent(self):
        d=fixture();d['coverage']['closed_activations']=False;self.assertEqual(audit(d)['status'],'insufficient_coverage')
    def test_missing_sequence(self):
        d=fixture();d['events'].pop(3)
        with self.assertRaisesRegex(TraceError,'missing events'):audit(d)
    def test_duplicate_sequence(self):
        d=fixture();d['events'][2]['seq']=2
        with self.assertRaisesRegex(TraceError,'duplicate authority'):audit(d)
    def test_clock_domain_mismatch(self):
        d=fixture();d['events'][2]['clock_id']='client-clock'
        with self.assertRaisesRegex(TraceError,'clock_id differs'):audit(d)
    def test_clock_regression(self):
        d=fixture();d['events'][3]['t']=0
        with self.assertRaisesRegex(TraceError,'timestamps regress'):audit(d)
    def test_nonfinite_time(self):
        for val in (float('nan'),float('inf'),float('-inf')):
            d=fixture();d['events'][2]['t']=val
            with self.assertRaises(TraceError):audit(d)
    def test_bool_is_not_number_or_sequence(self):
        for field in ('t','seq','generation'):
            d=fixture();d['events'][2][field]=True
            with self.assertRaises(TraceError):audit(d)
    def test_policy_boolean_rejected(self):
        d=fixture();d['policies']['ordinary']['max_control_s']=False
        with self.assertRaises(TraceError):audit(d)
    def test_missing_provenance(self):
        d=fixture();del d['candidate_sha256']
        with self.assertRaises(TraceError):audit(d)
    def test_empty_trace(self):
        d=fixture();d['events']=[]
        with self.assertRaises(TraceError):audit(d)
    def test_duplicate_json_key(self):
        with self.assertRaises(TraceError):json.loads('{"x":1,"x":2}',object_pairs_hook=no_duplicate_keys)
    def test_unknown_policy(self):
        d=fixture();d['events'][1]['ability']='unapproved'
        with self.assertRaisesRegex(TraceError,'unknown declared'):audit(d)
    def test_unhashable_labels_are_validation_errors(self):
        for field, value, index in [('kind',[],2),('kind',{},2),('ability',[],1),('ability',{},1)]:
            d=fixture();d['events'][index][field]=value
            with self.assertRaises(TraceError):audit(d)
    def test_huge_number_is_validation_error(self):
        d=fixture();d['events'][2]['t']=10**1000
        with self.assertRaises(TraceError):audit(d)
    def test_numeric_limit_is_explicit(self):
        d=fixture();d['policies']['ordinary']['max_control_s']=1e16
        with self.assertRaises(TraceError):audit(d)
    def test_generation_must_fit_exact_luau_integer_range(self):
        d=fixture();d['events'][0]['generation']=2**53
        with self.assertRaises(TraceError):audit(d)
    def test_duplicate_terminal_cleanup(self):
        d=fixture();add(d,kind='cleanup',activation='a');self.assertIn('after_cleanup',self.codes(d))
    def test_overlapping_control(self):
        d=fixture();d['events'][3]['kind']='control_begin';self.assertIn('overlapping_control',self.codes(d))
    def test_unmatched_control_end(self):
        d=fixture();d['events'][2]['kind']='control_end';self.assertIn('unmatched_control_end',self.codes(d))
    def test_spawn_without_retirement(self):
        d=fixture();add(d,kind='spawn',generation=2);self.assertIn('spawn_without_retire',self.codes(d))
    def test_damage_identity_scoped_to_activation(self):
        d=fixture();add(d,kind='decision',activation='b',ability='ordinary',accepted=True);add(d,kind='damage',activation='b',damage_id='hit-1',target='bob',amount=10);add(d,kind='cleanup',activation='b');self.assertFalse(self.codes(d))
    def test_rejected_cleanup_is_legal(self):
        d=fixture();d['events']=d['events'][:2];d['events'][1]['accepted']=False;d['coverage']['expected_events']=2;add(d,kind='cleanup',activation='a');self.assertFalse(self.codes(d))
    def test_boundary_control_duration(self):
        d=fixture();d['policies']['ordinary']['max_control_s']=0.1;d['policies']['ordinary']['max_total_control_s']=0.1;self.assertFalse(self.codes(d))
    def test_over_limit_event_count(self):
        d=fixture();d['coverage']['expected_events']=50_001
        with self.assertRaises(TraceError):audit(d)
    def test_cli_malformed_json_no_traceback(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'broken.json';p.write_text('{"events": [}',encoding='utf-8')
            r=subprocess.run([sys.executable,str(Path(__file__).with_name('authority_trace_audit.py')),str(p)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2);self.assertEqual(json.loads(r.stdout)['status'],'invalid_input');self.assertNotIn('Traceback',r.stderr)
    def test_cli_size_bound(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'oversize.json'
            with p.open('wb') as stream:stream.seek(10_000_000);stream.write(b' ')
            r=subprocess.run([sys.executable,str(Path(__file__).with_name('authority_trace_audit.py')),str(p)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2);self.assertIn('size limit',json.loads(r.stdout)['error'])
    def test_cli_deeply_nested_input_no_traceback(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'deep.json';p.write_text('['*2000+'0'+']'*2000,encoding='utf-8')
            r=subprocess.run([sys.executable,str(Path(__file__).with_name('authority_trace_audit.py')),str(p)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2);self.assertEqual(json.loads(r.stdout)['status'],'invalid_input');self.assertNotIn('Traceback',r.stderr)
    def test_cli_exit_codes_and_no_input_mutation(self):
        cases=[(fixture(),0), (fixture(),1), (fixture(),2)]
        cases[1][0]['events'][1]['accepted']=False;cases[2][0]['coverage']['state']='partial'
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'trace with spaces.json'
            for data, expected in cases:
                p.write_text(json.dumps(data),encoding='utf-8');before=p.read_bytes()
                r=subprocess.run([sys.executable,str(Path(__file__).with_name('authority_trace_audit.py')),str(p)],capture_output=True,text=True)
                self.assertEqual(r.returncode,expected,r.stderr);self.assertEqual(p.read_bytes(),before);self.assertIn('status',json.loads(r.stdout))

if __name__=='__main__':unittest.main(verbosity=2)

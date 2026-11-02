import copy
import hashlib
import json
import math
from pathlib import Path
import tempfile
import subprocess
import sys
import unittest
from presentation_evidence import frame_fixture,frame_summary,contact_fixture,contact_summary,compare_frames,load_document,load_document_with_receipt,witness,MAX_BYTES

class PresentationTests(unittest.TestCase):
    def test_frame_schema_version_required(self):
        for value in (None,True,2,'1'):
            d=frame_fixture([10,10]);d['schema_version']=value
            with self.assertRaises(ValueError):frame_summary(d)
    def test_contact_schema_version_required(self):
        for value in (None,True,2,'1'):
            d=contact_fixture();d['schema_version']=value
            with self.assertRaises(ValueError):contact_summary(d)
    def test_throughput_uses_total_time(self):
        s=frame_summary(frame_fixture([10,100]));self.assertAlmostEqual(s['throughput_fps'],2000/110);self.assertEqual(s['mean_instantaneous_rate_hz_for_bias_demonstration_only'],55)
    def test_cpu_work_cannot_be_relabeled_frame_spacing(self):
        d=frame_fixture([10,20]);d['context']['interval_basis']='CPU-render-work'
        with self.assertRaises(ValueError):frame_summary(d)
    def test_callback_spacing_is_not_displayed_fps(self):
        d=frame_fixture([10,20]);d['context']['interval_basis']='render-callback-spacing';r=frame_summary(d);self.assertIsNone(r['throughput_fps']);self.assertAlmostEqual(r['interval_rate_hz'],2000/30)
    def test_callback_comparison_has_valid_rate_delta(self):
        a=frame_fixture([20,20]);b=frame_fixture([10,10]);a['context']['interval_basis']=b['context']['interval_basis']='render-callback-spacing';self.assertEqual(compare_frames(a,b)['delta_candidate_minus_baseline']['interval_rate_hz'],50)
    def test_interval_assignment_required(self):
        d=frame_fixture([10,20]);d['context']['interval_assignment']='unclear'
        with self.assertRaises(ValueError):frame_summary(d)
    def test_synthetic_basis_cannot_claim_imported_evidence(self):
        d=frame_fixture([10,20]);d['evidence_state']='unverified-import'
        with self.assertRaises(ValueError):frame_summary(d)
    def test_p99_can_miss_rare_hitch(self):
        s=frame_summary(frame_fixture([10]*99+[100]));self.assertEqual(s['p99_ms'],10);self.assertEqual(s['maximum_ms'],100)
    def test_budget_time_and_excess_are_distinct(self):
        d=frame_fixture([10,20,30]);d['budget_ms']=15;s=frame_summary(d);self.assertEqual(s['time_in_above_budget_intervals_ms'],50);self.assertEqual(s['excess_above_budget_ms'],20)
    def test_equal_budget_is_not_above(self):
        d=frame_fixture([10,10]);d['budget_ms']=10;self.assertEqual(frame_summary(d)['intervals_above_budget'],0)
    def test_phase_maximum_preserved(self):self.assertEqual(frame_summary(frame_fixture([10,80]))['phase_maximum_ms']['contact'],80)
    def test_nonfinite_zero_negative_and_bool_durations(self):
        for value in (0,-1,True,float('nan'),float('inf'),10001):
            d=frame_fixture([10,10]);d['samples'][0]['duration_ms']=value
            with self.assertRaises(ValueError):frame_summary(d)
    def test_gap_reorder_duplicate_rejected(self):
        for value in (0,2,-1,True):
            d=frame_fixture([10,10]);d['samples'][1]['sequence']=value
            with self.assertRaises(ValueError):frame_summary(d)
    def test_missing_context_rejected(self):
        d=frame_fixture([10,10]);del d['context']['camera']
        with self.assertRaises(ValueError):frame_summary(d)
    def test_cannot_claim_verified_engine_capture(self):
        d=frame_fixture([10,10]);d['evidence_state']='verified-engine'
        with self.assertRaises(ValueError):frame_summary(d)
    def test_sample_bounds(self):
        for count in (0,1,20001):
            with self.assertRaises(ValueError):frame_summary(frame_fixture([10]*count))
    def test_compare_mismatched_camera_rejected(self):
        a=frame_fixture([10,10]);b=copy.deepcopy(a);b['context']['camera']='different'
        with self.assertRaises(ValueError):compare_frames(a,b)
    def test_compare_mismatched_budget_rejected(self):
        a=frame_fixture([10,10]);b=copy.deepcopy(a);b['budget_ms']=30
        with self.assertRaises(ValueError):compare_frames(a,b)
    def test_compare_no_quality_pass(self):
        result=compare_frames(frame_fixture([20,20]),frame_fixture([10,10]));self.assertEqual(result['quality_verdict'],'not evaluated');self.assertEqual(result['statistical_significance'],'not evaluated')
    def test_different_capture_windows_reported_not_normalized_away(self):
        result=compare_frames(frame_fixture([10,10]),frame_fixture([10,10,10]));self.assertNotEqual(result['baseline']['duration_ms'],result['candidate']['duration_ms'])
    def test_moving_surface_has_no_false_slide(self):
        d=contact_fixture();s=contact_summary(d);self.assertEqual(s['maximum_tangential_excursion_studs'],0);self.assertEqual(s['maximum_absolute_height_error_studs'],0)
        for key in ('capture_id','subject_identity','subject_generation','proxy_identity','surface_identity','units','surface_frame','expected_local_height'):self.assertEqual(s[key],d[key])
    def test_matching_endpoints_hide_interior_slide(self):
        s=contact_summary(contact_fixture(True));self.assertEqual(s['endpoint_tangential_displacement_studs'],0);self.assertEqual(s['maximum_tangential_excursion_studs'],1);self.assertEqual(s['sampled_tangential_path_studs'],2);self.assertEqual(s['peak_sampled_tangential_speed_studs_s'],2)
    def test_height_error_is_not_only_delta(self):
        d=contact_fixture();d['expected_local_height']=.25;self.assertEqual(contact_summary(d)['maximum_absolute_height_error_studs'],.25)
    def test_time_gaps_are_reported(self):self.assertEqual(contact_summary(contact_fixture())['max_sample_gap_s'],.5)
    def test_repeated_or_backward_sample_time_rejected(self):
        for time in (0,-1,True,float('nan'),5e-324):
            d=contact_fixture();d['samples'][1]['time_s']=time
            with self.assertRaises(ValueError):contact_summary(d)
    def test_surface_identity_change_rejected(self):
        d=contact_fixture();d['samples'][1]['surface_identity']='different'
        with self.assertRaises(ValueError):contact_summary(d)
    def test_proxy_identity_change_rejected(self):
        d=contact_fixture();d['samples'][1]['proxy_identity']='different'
        with self.assertRaises(ValueError):contact_summary(d)
    def test_subject_identity_change_rejected(self):
        d=contact_fixture();d['samples'][1]['subject_identity']='another-actor'
        with self.assertRaises(ValueError):contact_summary(d)
    def test_subject_generation_change_or_bool_rejected(self):
        for value in (2,True,None):
            d=contact_fixture();d['samples'][1]['subject_generation']=value
            with self.assertRaises(ValueError):contact_summary(d)
    def test_bad_coordinate_contract_rejected(self):
        d=contact_fixture();d['surface_frame']='world'
        with self.assertRaises(ValueError):contact_summary(d)
    def test_meters_not_silently_treated_as_studs(self):
        d=contact_fixture();d['units']='meters'
        with self.assertRaises(ValueError):contact_summary(d)
    def test_scaled_surface_rejected(self):
        d=contact_fixture();d['samples'][1]['surface']['orientation']=((2,0,0),(0,1,0),(0,0,1))
        with self.assertRaises(ValueError):contact_summary(d)
    def test_missing_point_rejected(self):
        d=contact_fixture();del d['samples'][1]['world_point']
        with self.assertRaises(ValueError):contact_summary(d)
    def test_inputs_not_mutated(self):
        a=frame_fixture([10,20]);b=contact_fixture();original=copy.deepcopy((a,b));frame_summary(a);contact_summary(b);self.assertEqual((a,b),original)
    def test_json_duplicate_keys_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'x.json';p.write_text('{"kind":1,"kind":2}')
            with self.assertRaises(ValueError):load_document(p)
    def test_input_receipt_hashes_exact_parsed_bytes(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'x.json';raw=b'{"x":1}\n';p.write_bytes(raw);document,receipt=load_document_with_receipt(p);self.assertEqual(document,{'x':1});self.assertEqual(receipt['sha256'],hashlib.sha256(raw).hexdigest());self.assertEqual(receipt['bytes'],len(raw))
    def test_cli_keeps_input_identity_and_unverified_scope(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'x.json';d=frame_fixture([10,20]);d['evidence_state']='unverified-import';d['context']['interval_basis']='presented-frame-spacing';p.write_text(json.dumps(d),encoding='utf-8')
            run=subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('presentation_evidence.py')),'--input',str(p)],capture_output=True,text=True)
            self.assertEqual(run.returncode,0,run.stderr);r=json.loads(run.stdout);self.assertEqual(r['evidence_state'],'unverified-import');self.assertFalse(r['execution_receipt']['engine_connected']);self.assertEqual(r['execution_receipt']['input_files'][0]['sha256'],hashlib.sha256(p.read_bytes()).hexdigest())
    def test_cli_comparison_preserves_both_inputs(self):
        with tempfile.TemporaryDirectory() as td:
            a=Path(td)/'baseline.json';b=Path(td)/'candidate.json';a.write_text(json.dumps(frame_fixture([10,100])),encoding='utf-8');b.write_text(json.dumps(frame_fixture([20,20])),encoding='utf-8')
            run=subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('presentation_evidence.py')),'--input',str(a),'--compare',str(b)],capture_output=True,text=True)
            self.assertEqual(run.returncode,0,run.stderr);r=json.loads(run.stdout);self.assertEqual(r['delta_candidate_minus_baseline']['maximum_ms'],-80);self.assertEqual(len(r['execution_receipt']['input_files']),2);self.assertEqual(r['quality_verdict'],'not evaluated');self.assertEqual([x['sha256'] for x in r['execution_receipt']['input_files']],[hashlib.sha256(p.read_bytes()).hexdigest() for p in (a,b)])
    def test_json_nonfinite_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'x.json';p.write_text('{"x":NaN}')
            with self.assertRaises(ValueError):load_document(p)
    def test_large_input_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'x.json';p.write_bytes(b' '*(MAX_BYTES+1))
            with self.assertRaises(ValueError):load_document(p)
    def test_witness_is_json_serializable(self):self.assertTrue(json.dumps(witness(),allow_nan=False))

if __name__=='__main__':unittest.main(verbosity=2)

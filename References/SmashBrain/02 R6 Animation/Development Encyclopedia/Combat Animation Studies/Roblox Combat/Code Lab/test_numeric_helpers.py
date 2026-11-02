"""Synthetic numeric contract tests; no animation or engine acceptance."""
import copy
import io
import json
import unittest
from pathlib import Path
from datetime import datetime, timezone
from phase_ledger import validate_ledger
from support_witness import evaluate_drift

IDENTITY = [[1,0,0],[0,1,0],[0,0,1]]

def ledger():
    return {"source_id":"synthetic-three-phase-example", "source_duration_s":1,
            "review_window_s":[0,1], "max_sample_gap_s":0.11,
            "phases":[{"id":"prepare","start_s":0,"end_s":0.3},
                      {"id":"strike","start_s":0.3,"end_s":0.7},
                      {"id":"recover","start_s":0.7,"end_s":1}],
            "samples":[{"t_s":i/10} for i in range(11)]}

def supported(t, world, origin=None, axes=None, contact="plant-a", support="platform"):
    return {"t_s":t,"state":"supported","contact_id":contact,"support_id":support,
            "witness_world":world,"support_origin_world":origin or [0,0,0],
            "support_axes_world":copy.deepcopy(axes or IDENTITY)}

def trace():
    return {"units":"synthetic_studs", "drift_tolerance":0.02,"max_sample_gap_s":0.11,
            "samples":[supported(0,[1,0,0]),supported(0.1,[1,0,0])]}

class PhaseLedgerTests(unittest.TestCase):
    def test_valid_source_seconds_and_phase_counts(self):
        result=validate_ledger(ledger())
        self.assertTrue(result["numeric_coverage_sufficient"])
        self.assertEqual([r["sample_count"] for r in result["phase_coverage"]],[3,4,4])
        self.assertFalse(result["visual_acceptance"])

    def test_missing_timestamp_rejected(self):
        data=ledger();del data["samples"][2]["t_s"]
        with self.assertRaisesRegex(ValueError,"finite"):validate_ledger(data)

    def test_nonfinite_boolean_and_string_timestamps_rejected(self):
        for invalid in [float("nan"),float("inf"),-float("inf"),True,"0.2"]:
            with self.subTest(value=repr(invalid)):
                data=ledger();data["samples"][2]["t_s"]=invalid
                with self.assertRaisesRegex(ValueError,"finite"):validate_ledger(data)

    def test_duplicate_timestamp_rejected(self):
        data=ledger();data["samples"][3]["t_s"]=0.2
        with self.assertRaisesRegex(ValueError,"strictly increasing"):validate_ledger(data)

    def test_reverse_timestamp_rejected_without_sorting(self):
        data=ledger();data["samples"][3]["t_s"]=0.15
        with self.assertRaisesRegex(ValueError,"strictly increasing"):validate_ledger(data)

    def test_large_gap_makes_coverage_insufficient(self):
        data=ledger();del data["samples"][4:6]
        result=validate_ledger(data)
        self.assertFalse(result["numeric_coverage_sufficient"])
        self.assertAlmostEqual(result["sample_gaps"][0]["gap_s"],0.3)

    def test_unobserved_edges_are_coverage_gaps(self):
        data=ledger();data["samples"]=data["samples"][2:-2]
        result=validate_ledger(data)
        self.assertEqual(len(result["sample_gaps"]),2)
        self.assertFalse(result["numeric_coverage_sufficient"])

    def test_unobserved_phase_not_rescued_by_large_gap_allowance(self):
        data=ledger();data["max_sample_gap_s"]=2;data["samples"]=[{"t_s":0},{"t_s":1}]
        self.assertFalse(validate_ledger(data)["numeric_coverage_sufficient"])

    def test_phase_gap_overlap_and_duplicate_name_rejected(self):
        for mode in ["gap","overlap","id"]:
            with self.subTest(mode=mode):
                data=ledger()
                if mode=="id":data["phases"][1]["id"]="prepare"
                else:data["phases"][1]["start_s"]=0.4 if mode=="gap" else 0.2
                with self.assertRaises(ValueError):validate_ledger(data)

    def test_invalid_window_or_sample_outside_source_rejected(self):
        data=ledger();data["review_window_s"]=[0,2]
        with self.assertRaises(ValueError):validate_ledger(data)
        data=ledger();data["samples"][-1]["t_s"]=1.1
        with self.assertRaises(ValueError):validate_ledger(data)

    def test_final_endpoint_belongs_to_final_phase(self):
        result=validate_ledger(ledger())
        self.assertEqual(sum(p["sample_count"] for p in result["phase_coverage"]),11)

class SupportWitnessTests(unittest.TestCase):
    def test_static_contact_is_numerically_quiet(self):
        result=evaluate_drift(trace())
        self.assertTrue(result["numeric_pass"])
        self.assertEqual(result["intervals"][0]["max_displacement"],0)
        self.assertFalse(result["visual_acceptance"])

    def test_moving_and_rotating_platform_uses_local_coordinates(self):
        data=trace()
        data["samples"] += [
            supported(0.2,[2,1,0],[2,0,0],[[0,1,0],[-1,0,0],[0,0,1]]),
            supported(0.3,[2,0,0],[3,0,0],[[-1,0,0],[0,-1,0],[0,0,1]])]
        result=evaluate_drift(data)
        self.assertTrue(result["numeric_pass"])
        self.assertEqual(result["intervals"][0]["max_displacement"],0)

    def test_world_fixed_foot_on_moving_platform_is_local_drift(self):
        data=trace();data["samples"][1]["support_origin_world"]=[0.2,0,0]
        result=evaluate_drift(data)
        self.assertFalse(result["numeric_pass"])
        self.assertAlmostEqual(result["intervals"][0]["max_displacement"],0.2)

    def test_airborne_release_and_replant_excluded_and_reanchored(self):
        data=trace()
        data["samples"] += [{"t_s":0.2,"state":"airborne","witness_world":[10,5,0]},
                            {"t_s":0.3,"state":"released"},
                            supported(0.4,[3,0,0],contact="plant-b"),
                            supported(0.5,[3,0,0],contact="plant-b")]
        result=evaluate_drift(data)
        self.assertTrue(result["numeric_pass"])
        self.assertEqual(result["excluded_non_support_samples"],2)
        self.assertEqual(len(result["intervals"]),2)

    def test_sliding_and_transfer_not_misclassified_as_plants(self):
        data=trace()
        data["samples"] += [{"t_s":0.2,"state":"sliding","witness_world":[5,0,0]},
                            {"t_s":0.3,"state":"transfer","witness_world":[6,0,0]}]
        result=evaluate_drift(data)
        self.assertTrue(result["numeric_pass"])
        self.assertEqual(result["excluded_non_support_samples"],2)

    def test_contact_id_cannot_hide_replant(self):
        data=trace();data["samples"] += [{"t_s":0.2,"state":"released"},supported(0.3,[2,0,0])]
        with self.assertRaisesRegex(ValueError,"contact_id reused"):evaluate_drift(data)

    def test_support_switch_requires_new_epoch(self):
        data=trace();data["samples"][1]["support_id"]="different-platform"
        with self.assertRaisesRegex(ValueError,"support_id changed"):evaluate_drift(data)

    def test_missing_supported_witness_or_transform_rejected(self):
        for key in ["witness_world","support_origin_world","support_axes_world","contact_id","support_id"]:
            with self.subTest(key=key):
                data=trace();del data["samples"][1][key]
                with self.assertRaises(ValueError):evaluate_drift(data)

    def test_missing_timestamp_rejected_even_when_released(self):
        data=trace();data["samples"].append({"state":"released"})
        with self.assertRaisesRegex(ValueError,"finite"):evaluate_drift(data)

    def test_nonfinite_timestamp_or_coordinate_rejected(self):
        for invalid in [float("nan"),float("inf"),True]:
            with self.subTest(value=repr(invalid)):
                data=trace();data["samples"][1]["t_s"]=invalid
                with self.assertRaisesRegex(ValueError,"finite"):evaluate_drift(data)
                data=trace();data["samples"][1]["witness_world"][0]=invalid
                with self.assertRaisesRegex(ValueError,"finite"):evaluate_drift(data)

    def test_duplicate_and_reverse_timestamps_rejected(self):
        for invalid in [0,-0.1]:
            with self.subTest(t=invalid):
                data=trace();data["samples"][1]["t_s"]=invalid
                with self.assertRaisesRegex(ValueError,"strictly increasing"):evaluate_drift(data)

    def test_discontinuous_time_is_inconclusive_not_pass(self):
        data=trace();data["samples"][1]["t_s"]=1
        result=evaluate_drift(data)
        self.assertIsNone(result["numeric_pass"])
        self.assertEqual(result["status"],"inconclusive")
        self.assertEqual(len(result["sample_gaps"]),1)

    def test_single_sample_contact_is_inconclusive(self):
        data=trace();data["samples"]=data["samples"][:1]
        self.assertIsNone(evaluate_drift(data)["numeric_pass"])

    def test_no_supported_interval_is_inconclusive(self):
        data=trace();data["samples"]=[{"t_s":0,"state":"airborne"},{"t_s":0.1,"state":"released"}]
        self.assertIsNone(evaluate_drift(data)["numeric_pass"])

    def test_nonrigid_scaled_and_reflected_basis_rejected(self):
        for axes in [[[2,0,0],[0,1,0],[0,0,1]],[[1,0,0],[0,1,0],[0,0,-1]]]:
            with self.subTest(axes=axes):
                data=trace();data["samples"][1]["support_axes_world"]=axes
                with self.assertRaises(ValueError):evaluate_drift(data)

    def test_tolerance_is_supplied_not_a_universal_quality_score(self):
        data=trace();data["samples"][1]["witness_world"]=[1.05,0,0]
        self.assertFalse(evaluate_drift(data)["numeric_pass"])
        data["drift_tolerance"]=0.06
        self.assertTrue(evaluate_drift(data)["numeric_pass"])

    def test_overshoot_between_samples_is_explicitly_unobserved(self):
        result=evaluate_drift(trace())
        self.assertIn("between-sample",result["limits"])
        self.assertFalse(result["visual_acceptance"])

    def test_invalid_state_shape_rejected_cleanly(self):
        data=trace();data["samples"][1]["state"]=[]
        with self.assertRaisesRegex(ValueError,"unknown support state"):evaluate_drift(data)

    def test_finite_inputs_with_overflow_rejected(self):
        data=trace();data["samples"][1]["witness_world"]=[1e308,0,0]
        data["samples"][1]["support_origin_world"]=[-1e308,0,0]
        with self.assertRaisesRegex(ValueError,"overflow"):evaluate_drift(data)

if __name__=="__main__":
    stream=io.StringIO()
    suite=unittest.defaultTestLoader.loadTestsFromModule(__import__(__name__))
    result=unittest.TextTestRunner(stream=stream,verbosity=2).run(suite)
    receipt={"utc":datetime.now(timezone.utc).isoformat(),"testsRun":result.testsRun,
             "failures":len(result.failures),"errors":len(result.errors),"successful":result.wasSuccessful(),
             "evidence":"Python standard-library tests on synthetic numeric fixtures; no Blender/Roblox execution or visual acceptance.",
             "log":stream.getvalue()}
    (Path(__file__).parent/"test-results.json").write_text(json.dumps(receipt,indent=2),encoding="utf-8")
    print(stream.getvalue())
    raise SystemExit(0 if result.wasSuccessful() else 1)


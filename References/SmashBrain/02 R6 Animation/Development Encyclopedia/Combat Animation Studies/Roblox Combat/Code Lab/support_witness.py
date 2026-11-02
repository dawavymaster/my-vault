"""Evaluate supplied witness traces in rigid support-local space; no visual acceptance."""
import argparse
import json
import math
from pathlib import Path

STATES = {"supported", "transfer", "airborne", "sliding", "released"}
EPS = 1e-9

def number(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{label} must be a finite number")
    return float(value)

def vector(value, label):
    if not isinstance(value, list) or len(value) != 3:
        raise ValueError(f"{label} must contain three numbers")
    return tuple(number(v, label) for v in value)

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def local_point(sample):
    point = vector(sample.get("witness_world"), "witness_world")
    origin = vector(sample.get("support_origin_world"), "support_origin_world")
    axes = sample.get("support_axes_world")
    if not isinstance(axes, list) or len(axes) != 3:
        raise ValueError("support_axes_world needs X, Y, Z axes expressed in world space")
    axes = [vector(v, "support axis") for v in axes]
    for i in range(3):
        for j in range(3):
            if abs(dot(axes[i], axes[j]) - (1 if i == j else 0)) > 1e-6:
                raise ValueError("support axes must be orthonormal; scale is unsupported")
    x, y, z = axes
    cross = (x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0])
    if dot(cross, z) < 1-1e-6:
        raise ValueError("support axes must be right-handed; reflection is unsupported")
    delta = tuple(a-b for a,b in zip(point, origin))
    result = tuple(dot(delta, axis) for axis in axes)
    if not all(math.isfinite(v) for v in result):
        raise ValueError("support-local arithmetic overflow")
    return result

def evaluate_drift(data):
    if not isinstance(data, dict):
        raise ValueError("trace must be an object")
    if not isinstance(data.get("units"), str) or not data["units"].strip():
        raise ValueError("units must be nonempty")
    limit = number(data.get("drift_tolerance"), "drift_tolerance")
    gap_limit = number(data.get("max_sample_gap_s"), "max_sample_gap_s")
    if limit < 0 or gap_limit <= 0:
        raise ValueError("tolerance must be nonnegative; max_sample_gap_s must be positive")
    samples = data.get("samples")
    if not isinstance(samples, list) or not samples:
        raise ValueError("samples must be a nonempty list")
    groups, used, current, previous_t, gaps, excluded = [], set(), None, None, [], 0
    for i, row in enumerate(samples):
        if not isinstance(row, dict):
            raise ValueError(f"sample {i} must be an object")
        t = number(row.get("t_s"), f"sample {i}.t_s")
        if t < 0 or (previous_t is not None and t <= previous_t):
            raise ValueError("timestamps must be nonnegative and strictly increasing")
        if previous_t is not None and t - previous_t > gap_limit + EPS:
            gaps.append({"from_s": previous_t, "to_s": t, "gap_s": t-previous_t})
        previous_t = t
        state = row.get("state")
        if not isinstance(state, str) or state not in STATES:
            raise ValueError(f"sample {i} has unknown support state")
        if state != "supported":
            if "witness_world" in row:
                vector(row["witness_world"], "witness_world")
            excluded += 1
            current = None
            continue
        contact, support = row.get("contact_id"), row.get("support_id")
        if any(not isinstance(v,str) or not v.strip() for v in (contact, support)):
            raise ValueError("supported samples need nonempty contact_id and support_id")
        point = local_point(row)
        if current is None or current["contact_id"] != contact:
            if contact in used:
                raise ValueError("contact_id reused after release/transition; declare a new contact epoch")
            used.add(contact)
            current = {"contact_id": contact, "support_id": support, "times": [], "points": []}
            groups.append(current)
        elif current["support_id"] != support:
            raise ValueError("support_id changed within one contact epoch")
        current["times"].append(t)
        current["points"].append(point)
    intervals = []
    for group in groups:
        anchor = group["points"][0]
        distances = [math.dist(p, anchor) for p in group["points"]]
        if not all(math.isfinite(d) for d in distances):
            raise ValueError("displacement arithmetic overflow")
        sufficient = len(distances) >= 2
        intervals.append({"contact_id": group["contact_id"], "support_id": group["support_id"],
                          "first_s": group["times"][0], "last_s": group["times"][-1],
                          "samples": len(distances), "anchor_local": anchor,
                          "max_displacement": max(distances),
                          "rms_displacement": math.hypot(*distances)/math.sqrt(len(distances)),
                          "within_proposed_tolerance": max(distances) <= limit if sufficient else None})
    if gaps or not intervals or any(i["samples"] < 2 for i in intervals):
        verdict, status = None, "inconclusive"
    else:
        verdict = all(i["within_proposed_tolerance"] for i in intervals)
        status = "within_proposed_tolerance" if verdict else "exceeds_proposed_tolerance"
    return {"input_valid": True, "status": status, "numeric_pass": verdict,
            "units": data["units"], "proposed_tolerance": limit, "sample_gaps": gaps,
            "excluded_non_support_samples": excluded, "intervals": intervals,
            "visual_acceptance": False,
            "limits": "Sampled point drift only. No pose, ground normal, sole penetration, orientation, reachability, or between-sample behavior is evaluated."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = evaluate_drift(json.loads(args.input.read_text(encoding="utf-8-sig")))
    except (ValueError, OSError) as exc:
        print(json.dumps({"input_valid": False, "error": str(exc), "visual_acceptance": False}))
        return 2
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0 if result["numeric_pass"] is True else 1

if __name__ == "__main__":
    raise SystemExit(main())


"""Validate supplied SOURCE-second phase labels; numeric coverage, not visual truth."""
import argparse
import json
import math
from pathlib import Path

EPS = 1e-9

def number(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{label} must be a finite number")
    return float(value)

def validate_ledger(data):
    if not isinstance(data, dict):
        raise ValueError("ledger must be an object")
    if not isinstance(data.get("source_id"), str) or not data["source_id"].strip():
        raise ValueError("source_id must be nonempty")
    duration = number(data.get("source_duration_s"), "source_duration_s")
    gap_limit = number(data.get("max_sample_gap_s"), "max_sample_gap_s")
    if duration <= 0 or gap_limit <= 0:
        raise ValueError("duration and max_sample_gap_s must be positive")
    window = data.get("review_window_s")
    if not isinstance(window, list) or len(window) != 2:
        raise ValueError("review_window_s needs two source-second endpoints")
    start, end = [number(v, "window endpoint") for v in window]
    if not 0 <= start < end <= duration:
        raise ValueError("window must be increasing and inside source duration")
    phases = data.get("phases")
    if not isinstance(phases, list) or not phases:
        raise ValueError("phases must be a nonempty list")
    previous, identifiers, parsed = start, set(), []
    for i, phase in enumerate(phases):
        if not isinstance(phase, dict):
            raise ValueError(f"phase {i} must be an object")
        identifier = phase.get("id")
        if not isinstance(identifier, str) or not identifier.strip() or identifier in identifiers:
            raise ValueError("phase id must be nonempty and unique")
        a = number(phase.get("start_s"), f"{identifier}.start_s")
        b = number(phase.get("end_s"), f"{identifier}.end_s")
        if not start <= a < b <= end:
            raise ValueError(f"{identifier} must be increasing inside review window")
        if not math.isclose(a, previous, rel_tol=0, abs_tol=EPS):
            raise ValueError(f"{identifier} creates a phase gap, overlap, or order reversal")
        identifiers.add(identifier)
        parsed.append((identifier, a, b))
        previous = b
    if not math.isclose(previous, end, rel_tol=0, abs_tol=EPS):
        raise ValueError("phases must cover the complete review window")
    samples = data.get("samples")
    if not isinstance(samples, list) or not samples:
        raise ValueError("samples must be a nonempty list")
    times = []
    for i, sample in enumerate(samples):
        if not isinstance(sample, dict):
            raise ValueError(f"sample {i} must be an object")
        t = number(sample.get("t_s"), f"sample {i}.t_s")
        if not start <= t <= end:
            raise ValueError(f"sample {i} is outside review window")
        if times and t <= times[-1]:
            raise ValueError("sample timestamps must be strictly increasing; no sorting performed")
        times.append(t)
    gaps = []
    sequence = [start] + times + [end]
    for a, b in zip(sequence, sequence[1:]):
        if b - a > gap_limit + EPS:
            gaps.append({"from_s": a, "to_s": b, "gap_s": b-a})
    coverage = []
    for i, (identifier, a, b) in enumerate(parsed):
        hits = [t for t in times if a <= t < b or (i == len(parsed)-1 and t == b)]
        coverage.append({"phase_id": identifier, "sample_count": len(hits),
                         "at_least_two_samples": len(hits) >= 2})
    enough = not gaps and all(row["at_least_two_samples"] for row in coverage)
    return {"source_id": data["source_id"], "clock": "supplied source seconds",
            "input_valid": True, "numeric_coverage_sufficient": enough,
            "gap_limit_s": gap_limit, "sample_gaps": gaps, "phase_coverage": coverage,
            "visual_acceptance": False,
            "limits": "Labels and source identity are supplied, not verified. Two samples and a gap threshold do not prove continuity, contact, or rhythm."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = validate_ledger(json.loads(args.input.read_text(encoding="utf-8-sig")))
    except (ValueError, OSError) as exc:
        print(json.dumps({"input_valid": False, "error": str(exc), "visual_acceptance": False}))
        return 2
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0 if result["numeric_coverage_sufficient"] else 1

if __name__ == "__main__":
    raise SystemExit(main())


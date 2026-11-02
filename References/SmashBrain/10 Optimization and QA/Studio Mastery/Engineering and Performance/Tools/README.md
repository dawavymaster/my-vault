---
title: "Offline authority ledger audit guide"
date: 2026-10-25
tags: [smashbrain, engineering, tools, synthetic-testing]
review_state: isolated-synthetic-tests
---

# Offline authority ledger audit guide

This original Python utility checks a declared event contract. It has no Roblox connection and is not a runtime adapter. It does not install anything, execute input code, or modify the input ledger. JSON reports are written to standard output; the caller chooses whether to save them.

## Run locally

From this directory, use an existing Python 3.12 interpreter:

```text
python -B -m unittest discover -s . -p "test_*.py" -v
python -B authority_trace_audit.py synthetic_valid.json
```

The final validation record names the actual interpreter/version used. No compatibility with another Python version has been claimed. A path containing spaces must be quoted in a shell. The tool has no third-party dependencies.

## Schema and meaning

The included [synthetic fixture](synthetic_valid.json) shows the complete schema. Its candidate hash is a supplied synthetic identifier, not proof of a running artifact. Its policy source is explicitly a fixture contract, not current SMASH approval. Only one `single-server-authority` clock is supported. Timestamps are nonnegative seconds and must not regress in authority sequence order. Collection array order may vary.

Sequence numbers belong to the declared captured event stream, beginning at 1. If a collector selects event types, it must define that selection before assigning the stream sequence and disclose the selection. It must not renumber after records are lost or removed merely to make a partial capture appear complete. A selected frame window or arbitrary filtered log cannot be relabeled a complete session without a justified coverage contract.

An activation key is actor, generation and activation string. Each damage application needs a distinct `damage_id` within that activation; a multi-target strike must not reuse one identifier for every target. `control_begin`/`control_end` describe one control window owned by the activation. The schema does not encode which target was controlled, target lifetime or combined control from other actions. Therefore its duration result is not a proof of player fairness or complete control-rule compliance.

Integer fields are bounded to exact IEEE-754 integer range, relevant to future Luau collectors. Numeric fields must be finite and no greater than 1e15. Event count is capped at 50,000 and input read at 10,000,001 bytes to reject input exceeding 10 MB. Labels are nonempty strings of at most 256 characters. JSON duplicate fields are rejected. Unknown extra fields are ignored; they do not add validated semantics.

## Result states

| Exit | State | Meaning |
|---|---|---|
| 0 | `consistent_with_declared_contract` | Supplied complete, closed ledger satisfies the implemented checks under the supplied policy. |
| 1 | `violations_found` | One or more declared-contract checks failed; inspect coverage before treating this as a live bug. |
| 2 | `insufficient_coverage` | No listed violation found, but coverage cannot support consistency. |
| 2 | `invalid_input` | Schema, size, clock or coverage integrity is invalid. |

A partial ledger can report an unknown activation because its beginning is missing. That is evidence insufficiency or a declared-contract issue, not automatic proof the game skipped authorization. The checker cannot authenticate input, candidate hashes, policy approval or collector completeness. It checks neither physics nor visual quality, and does not measure network latency.

## Included executable files

- [Auditor](authority_trace_audit.py)
- [Adversarial tests](test_authority_trace_audit.py)
- [Final test log](../Records/test-output.txt)
- [Final validation record](../Records/validation.json)

Related: [EP12 Auditing a synthetic authority ledger](../EP12%20Auditing%20a%20synthetic%20authority%20ledger.md), [EP11 Diagnostic traces with honest coverage](../EP11%20Diagnostic%20traces%20with%20honest%20coverage.md), [INDEX](../INDEX.md)

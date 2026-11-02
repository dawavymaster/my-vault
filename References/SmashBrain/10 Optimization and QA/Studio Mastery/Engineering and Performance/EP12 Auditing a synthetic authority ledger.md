---
title: "Auditing a synthetic authority ledger"
date: 2026-10-25
tags: [smashbrain, research, engineering, testing, executable-evidence]
review_state: original-code-and-isolated-synthetic-tests
runtime_tested: false
---

# Auditing a synthetic authority ledger

## Purpose and evidence boundary

This batch includes an original executable research utility, [authority_trace_audit.py](Tools/authority_trace_audit.py), and its adversarial tests. It reads a bounded JSON ledger and checks a deliberately narrow contract. It never connects to Roblox, changes the input file, downloads assets or installs dependencies. The utility is a specification aid and evidence validator, not a combat simulator, anti-cheat system or proof of animation quality.

The motivating primary-source boundary is Roblox's requirement to validate client-server interactions and its warning that client-owned physics is not trustworthy proof of contact. Sources: [Client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) and [Network ownership](https://create.roblox.com/docs/physics/network-ownership), accessed 2026-10-25. The schema, checks, examples and code are original work; the tool is not supplied or endorsed by Roblox.

## Original contract

The input declares a single server-authority clock, a candidate hash supplied by the caller, explicit policies, coverage and sequenced events. Character generations distinguish different bodies for the same actor. Activation identity is scoped to actor and generation. An accepted activation can produce defined work until terminal cleanup. A rejected activation cannot apply damage or control. Old-generation cleanup may finish its own lifecycle, but old-generation work cannot act as if the new body were its owner.

The checker rejects malformed types, nonfinite numbers, duplicate JSON fields, duplicate authority sequence numbers, inconsistent clock identities and impossible claims of complete sequence coverage. It checks duplicate decisions, stale generations, duplicate damage application identities, work after cleanup, overlapping control windows, unmatched control ends and missing cleanup when coverage claims the activation set is closed. Individual and cumulative control limits come from the declared policy; the utility does not decide which game policy is approved.

Damage identity is per application within an activation. If one strike can hit three targets, the collector must identify those three applications distinctly. Target validity, target generations, range, line of sight, damage magnitude policy, resource spending and cross-activation control fairness are outside this schema. A clean result cannot be stretched into claims about those omitted dimensions.

## Real isolated execution

The implementation was run under the existing local Python 3.12.10 installation. Forty-eight adversarial tests passed in the final expanded run, including valid generation reuse of activation text, legitimate old cleanup, incomplete capture, malformed labels, oversized input, duplicate damage, clock mismatch, policy boundaries and command-line exit behavior. Separate tests check multiple individually legal control windows exceeding a cumulative limit, deeply nested input, and preservation of both in-memory input and input-file bytes. The exact run output, count and hashes are saved in the local validation records.

The command-line tests compare input bytes before and after execution. They also confirm separate exit outcomes for consistency, violations and insufficient or invalid evidence. A temporary oversized fixture checks the input bound. These are genuine executions of the Python artifact, not executions of Roblox abilities. No Studio runtime, network transport or visual capture was tested.

## How to use the result honestly

Start with the included synthetic fixture and inspect its declared policy source. It intentionally says that its values are a fixture contract, not current gameplay approval. Then introduce one failure and verify that the result identifies the relevant event. Only after designing and reviewing a real collector should captured data use this schema. A collector must establish sequence semantics and coverage; simply relabeling an arbitrary log as complete defeats the purpose.

`consistent_with_declared_contract` means only that the supplied events satisfy the implemented checks under the supplied policy and coverage assertion. It does not authenticate the candidate hash or prove that the collector recorded every side effect. `insufficient_coverage` is an expected, useful outcome. Do not rewrite it as a pass because no listed violation was found.

## Acceptance and next extension

Retain the small contract until a concrete investigation justifies expansion. A target-generation check would require target lifecycle events; a resource check would require reservation and commit semantics. Adding fields without defining their authority and coverage would produce decorative complexity. Any extension should add a meaningful counterexample and an explicit limitation before it adds a reassuring status.

For SMASH, use current owner control exceptions as separately reviewed policy inputs. Do not load an old blanket G-only rule into the fixture or infer a new move timing from a test constant. Keep live-game implementation, deployment and visual acceptance outside this artifact's authority.

## Claude task prompt

“Run the isolated authority-ledger tests, report the exact result and artifact hash, then explain what the checker cannot prove. For a proposed real collector, specify authority sequence, generations, coverage and policy provenance first. Add only checks supported by actual evidence needs; never describe a synthetic ledger as a live-game replay.”

Related: [EP11 Diagnostic traces with honest coverage](EP11%20Diagnostic%20traces%20with%20honest%20coverage.md), [EP01 Authority epochs after a predicted impact](EP01%20Authority%20epochs%20after%20a%20predicted%20impact.md), [EP08 Pooled effects and delayed expiry races](EP08%20Pooled%20effects%20and%20delayed%20expiry%20races.md), [Batch index](INDEX.md)

---
title: "EP56 Validation commands may execute callback setup"
date: 2026-10-25
tags: [smashbrain, engineering, toolchain, session007]
review_state: primary-source-inspection-without-upstream-execution
---

# EP56 Validation commands may execute callback setup

## Inspected execution boundary

At commit `135f57923b9e82c1841d35ca24582121c3aa4ca5`, the official data-store batch processor's validateCallbackWithSessionTask function reads callback text, wraps it in a builder, creates a cloud Session Task, and starts that task. Its generated function calls the builder and returns zero. The returned per-item function is not invoked by this validation wrapper. These statements come from the complete function body, not a command-name assumption. [Pinned validator source](https://github.com/Roblox/data-stores-batch-processor-cli/blob/135f57923b9e82c1841d35ca24582121c3aa4ca5/src/config/validators.luau).

This session read the source without executing the upstream CLI, creating tasks, installing dependencies or accessing credentials. It does not claim that any real callback produced a side effect.

## Original failure scenario

Claude is asked to check a migration callback. It sees a command described as validation and assumes that command only parses text locally. The callback file contains setup statements before returning its per-record processor. If the validation path evaluates that setup, a successful validation can already have crossed an external execution boundary even though no selected records were processed.

There is a second, independent correctness gap. A builder can construct a function successfully while that function later fails for a particular record shape. The setup passing says little about behavior on missing fields, future schemas, concurrent changes or duplicate attempts. Therefore this command cannot substitute for a transformation test suite, and the transformation suite cannot substitute for the platform's integration check. Each supplies different evidence.

## Classify operations by the path they execute

For a proposed tool action, identify what it reads, what it executes, which process or service executes it, and what it can write. Read the relevant implementation when the command's effect is unclear. A filename containing test, dry-run or validate is not a semantic contract. Likewise, a documented supported command is not necessarily appropriate for a read-only research task.

Use a progression with explicit evidence boundaries. Start with text inspection and dependency identification. Parse syntax using an already available local mechanism where appropriate. Execute pure transformation functions against invented records in an isolated harness. Only then consider the supported external validation or integration path under the actual task's authorization and environment. Do not quietly replace one level with another because a tool makes it convenient.

This is an original workflow recommendation. It does not establish that local tests can emulate service scheduling, identity, capacity or callback delivery. A local harness should describe its omissions in its output, especially when the result will be reused by another agent.

## Separate construction from processing

Design reusable callback modules so construction establishes immutable configuration and returns a processor with clear dependencies. Treat external state changes during construction as a deliberate part of the contract, never an accidental initialization convenience. Moving a write into a constructor does not make it harmless merely because it happens once in one tested process.

For a synthetic review exercise, describe a builder that records a setup event and returns a function that records a process event. Reason through construction-only execution and full invocation separately. Then inspect the real adapter path to determine which phase it invokes. This paragraph defines a future exercise; no new upstream builder execution was performed here.

For transformations that need randomness, operation identity or external data, define how those inputs are stabilized across retries. A validation call with one set of inputs cannot prove that a later worker will use the same ones. Keep the callback file hash, dependency revisions and intended transformation identity in the evidence record.

## Worker generations and reproducibility

The inspected stage-two utility caches callback text within its process before composing worker scripts. A local file edit does not rewrite code already submitted to an existing task. [Pinned worker construction](https://github.com/Roblox/data-stores-batch-processor-cli/blob/135f57923b9e82c1841d35ca24582121c3aa4ca5/src/util/stage2-util.luau).

Record the difference between a source file currently on disk and a worker's submitted source. If semantics change, decide how old and new workers coexist before resuming work. Pinning only the tool revision is insufficient when the tool reads a mutable callback file. Pinning only the callback is insufficient when the surrounding wrapper changes its invocation contract.

## Acceptance and Claude task prompt

Given a tool's validation command and a callback module, produce a phase diagram of parse, construct, process, external request and acknowledgement. Cite the exact inspected revision and implementation sections. Identify which phases actually run and which remain untested. Show a failing record that could escape construction-only validation. Propose the smallest isolated evidence step without silently creating external tasks or touching live data. Report a successful validation as evidence for its tested phase, never as blanket approval of the migration.

Related: [EP49 Retried transforms must not perform irreversible side effects](EP49%20Retried%20transforms%20must%20not%20perform%20irreversible%20side%20effects.md), [EP55 Backfill checkpoints must share capacity with live saves](EP55%20Backfill%20checkpoints%20must%20share%20capacity%20with%20live%20saves.md), [EP39 Cache signatures need dependency-specific negative controls](EP39%20Cache%20signatures%20need%20dependency-specific%20negative%20controls.md), [INDEX](INDEX.md)


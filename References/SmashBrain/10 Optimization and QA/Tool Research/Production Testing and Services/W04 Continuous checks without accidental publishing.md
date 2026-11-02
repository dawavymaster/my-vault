---
title: "Continuous checks without accidental publishing"
date: 2026-10-24
tags: [tool-research, production, workflow]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# Continuous checks without accidental publishing

## Purpose and boundaries

This original workflow separates repeatable source checks from delivery authority. GitHub Actions can orchestrate commands; Selene and StyLua can inspect source; unit frameworks can evaluate selected contracts. None automatically establishes that a live Roblox experience is safe, visually correct or ready to publish. The project’s standing save/publish constraints remain in force.

Begin by identifying the current source and its relationship to Studio. A repository snapshot might be older than the open place. Testing that snapshot is still useful if labeled, but it cannot certify the current live source. Record the export or synchronization process without introducing a new tool merely to satisfy the pipeline. The user’s earlier exclusion of Rojo installation must not be bypassed through an analytics or CI recipe.

## Construct a small trustworthy check chain

Choose checks tied to real risks. Formatting check mode can reveal inconsistent presentation without rewriting files. Static diagnostics can catch selected source mistakes when configured for Roblox. Focused unit tests can protect a gameplay decision. A manifest validator can detect missing evidence links. Keep each job’s purpose and failure condition explicit so an agent can explain why a red result matters.

Prove the chain with a seeded defect. A job that executes the wrong path or ignores exit status can appear healthy indefinitely. Record tool versions and relevant definition snapshots. Do not copy floating installation snippets from documentation into a production pipeline without evaluating reproducibility. Dependency updates deserve their own reviewed change, especially when their diagnostics or output formats affect acceptance.

## Evidence packaging and delivery review

Attach concise outputs to the exact source revision: failure summaries, relevant logs and artifact hashes. Avoid uploading the entire research vault or private media merely because CI supports artifacts. Reviewers need the smallest packet that establishes the result. Keep credentials out of logs, fixtures and Markdown; documentation examples containing placeholder keys are not an invitation to paste real keys into a shared file.

Publishing is a separate decision. If a future authorized workflow uses Open Cloud, verify universe and place IDs, artifact provenance and documented content limitations first. Material and editable-content changes may require a supported Studio route. An HTTP success does not prove the intended visible content arrived. A test-universe result also does not authorize a production publication.

## Acceptance and recovery

Pass when a deliberate failure is caught, results map to the intended revision and no write-capable delivery step runs unintentionally. Fail when a green badge hides skipped tests, stale exports or a publishing action bundled into ordinary review. Keep a recovery plan for failed checks: reproduce locally, isolate whether the code or environment changed, then repair the demonstrated cause.

For another genre, replace the tested contracts while keeping this discipline. Racing steering, horror interactions and tycoon transactions need different fixtures; they share the need for trustworthy source identity and explicit delivery boundaries.

**Claude review prompt:** Design the smallest non-publishing check chain for this actual repository. Show how a seeded defect fails, identify native checks still missing and prepare artifacts for review. Treat publication as a separate authorized action with explicit target and content verification.



Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [GitHub Actions for scoped repeatable checks](C08%20GitHub%20Actions%20for%20scoped%20repeatable%20checks.md), [Roblox Open Cloud publishing as a gated delivery boundary](C09%20Roblox%20Open%20Cloud%20publishing%20as%20a%20gated%20delivery%20boundary.md), [Vitest for JavaScript support-tool logic](C14%20Vitest%20for%20JavaScript%20support-tool%20logic.md), [TestEZ for focused Roblox logic contracts](C15%20TestEZ%20for%20focused%20Roblox%20logic%20contracts.md), [Selene for Roblox-aware static diagnostics](C16%20Selene%20for%20Roblox-aware%20static%20diagnostics.md), [StyLua for controlled formatting and review clarity](C17%20StyLua%20for%20controlled%20formatting%20and%20review%20clarity.md)

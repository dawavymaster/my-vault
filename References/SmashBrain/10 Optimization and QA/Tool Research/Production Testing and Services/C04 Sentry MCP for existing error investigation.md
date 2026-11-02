---
title: "Sentry MCP for existing error investigation"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# Sentry MCP for existing error investigation

## Evidence and fit

The official [Sentry MCP page](https://mcp.sentry.dev/) describes searching errors, investigating performance and managing project information through OAuth. It offers organization and project scoping, recommending narrower project scopes. These capabilities operate on Sentry data; they do not establish that this Roblox game currently sends errors there or that a native Luau SDK is supported. No account or connection was inspected.

## Proposed adoption trial

Consider Sentry only if an owned web companion or backend already has useful instrumentation, or a specific ingestion proposal has been reviewed separately. Pick a known non-sensitive failure in a staging service, such as a missing reference-manifest response. Ask the agent to retrieve the error, identify affected release and environment, and produce a reproduction hypothesis linked to the relevant source revision.

The investigation should preserve uncertainty. An exception count can rise because more users arrived, not because the defect became more frequent per attempt. A grouped issue may contain several paths. Require the agent to inspect the representative event and compare its assumptions with the code before suggesting a patch. Keep player identifiers, request payloads and authorization details out of general vault notes.

## Acceptance and limits

Pass when the agent can locate the correct staging issue, explain the error path and propose a test that fails before the fix. Fail when it closes an issue without validating the repair, treats an absent event as proof of no bug, or labels every stack frame as the root cause. Project management actions are distinct from reading an issue; the pilot should stay read-only unless a concrete mutation is requested.

For a native Roblox defect, start with actual Studio/client evidence and supported diagnostics. Do not create an improvised HTTP bridge merely to satisfy a tool checklist. Such a bridge has failure, volume and privacy costs that require their own design. This dossier has no verified price, service plan or current installation claim.

**Pilot prompt:** Investigate the named staging error using existing data only. Return the release, observable failure, strongest competing explanation and minimal reproduction. Mark missing telemetry as unknown, and draft rather than perform issue-state changes.





Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [Linear MCP for evidence-based issue triage](C07%20Linear%20MCP%20for%20evidence-based%20issue%20triage.md), [Roblox MicroProfiler for native performance evidence](C10%20Roblox%20MicroProfiler%20for%20native%20performance%20evidence.md), [Native combat QA from contract to player evidence](W01%20Native%20combat%20QA%20from%20contract%20to%20player%20evidence.md)

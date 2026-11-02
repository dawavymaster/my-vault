---
title: "Linear MCP for evidence-based issue triage"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# Linear MCP for evidence-based issue triage

## Evidence and fit

[Linear’s official MCP documentation](https://linear.app/docs/mcp) describes reading and changing issues, projects and comments. It offers a read-only endpoint at `https://mcp.linear.app/mcp/readonly`, separate from its standard endpoint. This can organize evidence but cannot independently verify an animation, code patch or player complaint. Parent directory research found Linear discoverable but uninstalled; no account was connected here.

## Proposed adoption trial

Use one existing project and a small read-only issue sample if access is later selected. Ask the agent to group reports by demonstrated failure, not shared vocabulary. “Twitch,” for example, may describe animation priority conflict, camera jitter or low frame consistency. Merging those reports prematurely can hide distinct causes. Each proposed issue should retain build, reproduction, affected rig or device, evidence path and actual versus expected behavior.

Design the review handoff around a decision. A useful ticket tells the implementer what result must change and tells the reviewer which evidence would establish success. It should not prescribe “add smoothing” before the cause is known. Keep separate fields for observed defect, hypothesis and candidate repair. When no reproducible case exists, the next task is evidence collection rather than an invented fix estimate.

## Acceptance and limits

The pilot passes if another person can choose the next action without reopening the entire conversation. It fails if the agent creates duplicate tickets, treats status labels as proof of completion or posts comments that the user did not authorize. Read-only triage should produce a local proposed change list. Actual issue writes and messages require the relevant explicit task authorization.

For solo development, compare Linear’s benefit with the existing vault and repository issue workflow. A third task ledger can create contradictory priorities. Prefer one decision owner and links back to durable evidence rather than copying every note into another service. No plan price or organization permissions were audited.

**Pilot prompt:** Read the selected issue sample, identify duplicates only when the evidence matches, and draft a prioritized repair queue. Include uncertainty and acceptance evidence. Do not create issues, change status or send comments during this review.





Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [Sentry MCP for existing error investigation](C04%20Sentry%20MCP%20for%20existing%20error%20investigation.md), [GitHub Actions for scoped repeatable checks](C08%20GitHub%20Actions%20for%20scoped%20repeatable%20checks.md), [Native combat QA from contract to player evidence](W01%20Native%20combat%20QA%20from%20contract%20to%20player%20evidence.md)

---
title: "Web design handoff with behavior and accessibility gates"
date: 2026-10-24
tags: [tool-research, production, workflow]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# Web design handoff with behavior and accessibility gates

## Purpose and scope

This original workflow applies to a real website or internal web tool supporting game development. It does not turn browser evidence into native Roblox UI evidence. The candidate dossiers document the tools’ capabilities; this note describes a proposed sequence for using them without duplicating work or confusing a design file with a functioning interface.

Choose a concrete task, such as finding a reviewed cutscene reference and opening the exact excerpt. Before choosing tools, define what the user must know: which character the reference concerns, what was actually inspected, whether local media exists and how to recover when it does not. Those facts drive the interface. Decoration should not hide uncertainty or turn a metadata discovery into a verified recommendation.

## Handoff and component review

Use one bounded Figma selection to identify visual intent and component states. Preserve project design constraints where the website intentionally shares them; do not assume every external interface must copy the in-game HUD. Document text behavior, long labels, empty results and loading state. If the implementation uses a web framework, map the design to its actual components. If the target is Roblox, exit this browser workflow and prepare a native handoff instead.

A Storybook trial can expose state coverage before full-page testing. Review the same reference card as unreviewed, sampled, continuously viewed, unavailable and stale. The important question is whether the status remains honest and understandable. A component may be visually consistent while communicating a false claim. Capture those semantics in the test assertions and reviewer checklist.

## Application and accessibility review

Use Playwright for the user journey across components: apply a filter, open a result, view an error, return and retain context. Prefer visible outcomes over internal implementation hooks. Use fixtures that make failure states reproducible. Record the application revision and browser configuration so a changed result is interpretable.

Run accessibility checks in meaningful states, not just the initial page. Pair automated findings with keyboard navigation and a manual task review. Check that focus enters and exits the dialog sensibly, labels explain actions and errors suggest recovery. A zero-violation scan does not establish complete accessibility. For a native game menu, repeat analogous questions through the actual client rather than importing HTML-specific conclusions.

## Diagnostic escalation and completion

If the journey stalls, use the narrowest available diagnostics. A Playwright trace may already show the failing step and request. Chrome DevTools MCP becomes useful when a deeper browser timing or console question remains; it should not be installed merely because another tool can also click buttons. Keep browser sessions and account exposure limited to the task.

Pass this workflow when the named task succeeds in relevant states, known failures are detected and a reviewer can reproduce remaining issues from the evidence. Fail when screenshots replace interaction checks, hidden broad exclusions silence accessibility findings or web results are advertised as proof of Roblox performance. Retain a short completion statement listing checked states and untested environments.

**Claude review prompt:** Trace one user task from design intent through component states to actual browser behavior. Reuse existing evidence, add only the missing checks and report native Roblox coverage as absent unless separately demonstrated.



Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [Playwright for browser acceptance and trace evidence](C01%20Playwright%20for%20browser%20acceptance%20and%20trace%20evidence.md), [axe for automated web accessibility checks](C02%20axe%20for%20automated%20web%20accessibility%20checks.md), [Chrome DevTools MCP for targeted browser diagnosis](C03%20Chrome%20DevTools%20MCP%20for%20targeted%20browser%20diagnosis.md), [Figma MCP for bounded design handoff](C12%20Figma%20MCP%20for%20bounded%20design%20handoff.md), [Storybook for a web component state laboratory](C13%20Storybook%20for%20a%20web%20component%20state%20laboratory.md)

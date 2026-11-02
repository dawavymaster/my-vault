---
title: "Chrome DevTools MCP for targeted browser diagnosis"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# Chrome DevTools MCP for targeted browser diagnosis

## Evidence and fit

The official [Chrome DevTools MCP README](https://github.com/ChromeDevTools/chrome-devtools-mcp) describes browser inspection, performance traces, console and network diagnostics. It supports Chrome, requires a compatible local runtime, and exposes browser contents to the connected client. The README also describes default usage statistics and optional CrUX queries. Its MCP compatibility is separate from any ChatGPT directory listing or an installed connection.

## Proposed adoption trial

Use it for a question that requires live browser diagnosis rather than another general automation layer: why does opening a reference gallery stall after twenty thumbnails? Define the repeatable action and initial state, then inspect the relevant request and performance interval. A useful result distinguishes downloading large images from repeated layout work or a JavaScript exception. A screenshot alone cannot establish which explanation is correct.

Keep the browser session confined to the approved web application and test account. Inspect existing browser-control capabilities first; adding a second controller can create competing sessions and ambiguous evidence. If the current tool already exposes sufficient console and network data, there may be no benefit from a new MCP server. Do not attach to unrelated logged-in tabs merely because the server can see them.

## Acceptance and limits

Require an evidence packet with the target URL, build, action, trace interval, suspected cause and a proposed discriminating experiment. The pilot passes when a second measurement can challenge the hypothesis. It fails if the agent declares “optimized” after identifying a slow request without measuring a changed build, or attributes Roblox frame time to a browser trace.

Installation and connection were not attempted. Before a later setup, inspect the exact version’s data settings, runtime requirements and client instructions; this note is not a command to enable statistics or share traces. Pinning and updating should be deliberate, with a small connection test after changes. Browser performance and in-game performance require separate reports.

**Pilot prompt:** Diagnose this named web interaction using the narrowest available browser evidence. List observed facts separately from causal hypotheses. Do not mutate accounts, publish content or infer native Roblox performance from Chrome data.





Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [Playwright for browser acceptance and trace evidence](C01%20Playwright%20for%20browser%20acceptance%20and%20trace%20evidence.md), [Roblox MicroProfiler for native performance evidence](C10%20Roblox%20MicroProfiler%20for%20native%20performance%20evidence.md), [Web design handoff with behavior and accessibility gates](W02%20Web%20design%20handoff%20with%20behavior%20and%20accessibility%20gates.md)

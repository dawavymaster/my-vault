---
title: Severity — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/Severity.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/Severity.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Severity

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/Severity.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Classifies the severity level of a Luau LSP diagnostic reported by a Script
Analysis callback.


`Severity` is used in the diagnostics table returned by Script Analysis
callbacks registered with
[ScriptEditorService:RegisterScriptAnalysisCallback()](../classes/ScriptEditorService.md). Each diagnostic
entry can include a `severity` field set to one of these values to control how
the diagnostic is categorized in the **Script Analysis** tool and how the
corresponding source range is highlighted in the Script Editor.

The enum maps directly to the
[Language Server Protocol `DiagnosticSeverity` specification](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/#diagnosticSeverity).


## Items

### Error

Reports a critical error that indicates a definite problem in the script.


**Value:** 1

### Warning

Reports a potential problem that can cause incorrect behavior but does not
prevent the script from running.


**Value:** 2

### Information

Conveys informational context about the script without indicating a
problem.


**Value:** 3

### Hint

Provides a subtle suggestion, such as a style improvement or an
unused-variable notice.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

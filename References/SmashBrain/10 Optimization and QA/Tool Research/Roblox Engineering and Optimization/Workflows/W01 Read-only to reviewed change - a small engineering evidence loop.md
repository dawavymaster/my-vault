---
title: "Read-only to reviewed change - a small engineering evidence loop"
tags: [research, roblox, engineering, tools, integration, workflow]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Read-only to reviewed change - a small engineering evidence loop

**Type:** Original integration and optimization workflow. **Disposition:** Proposed; not executed.

## Why this workflow exists
The recurring failure is not lack of tools. It is a tool operating on the wrong representation: a stale export, an unsaved Studio buffer, an outdated source map or a generated file that will be overwritten. This original workflow uses the assessed tools to make one small change attributable. It is a proposed process, not an executed project modification.

The source evidence establishes distinct capabilities: MCP inspects the active session; Rojo maps source ownership; LSP assists navigation; analyzers and linters find selected static problems; a formatter stabilizes review. None supplies a universal correctness certificate. Read the corresponding candidate notes before choosing installed tools and versions.

## Scope and baseline
Choose a narrow problem such as an ability request accepted twice after rapid input. Write the expected behavior, current approved gameplay limits and exact files/objects believed responsible. Retrieve only relevant vault rules and the current implementation. Preserve approved BZ1 movement and fliers; the fix is not permission to rewrite combat or animation.

Record a baseline identity tuple: Studio/place identifier, play data model, source revision, current script content hash, source-map revision and configuration hashes. If the script is Studio-owned, do not overwrite it with a disk file until the comparison explains every difference. If it is generated, identify the real authoring source and modify that source only in the approved implementation stage.

## Tool sequence
First perform a read-only MCP inspection and compare one known path against the source map. Then reproduce the duplicate request in an authorized isolated test and retain request IDs and server decisions. Separate a genuine double execution from duplicate console printing. The code change should address the authority/identity boundary, not merely hide the second visual effect.

Preview the patch. Run configured static analysis and linting only over the appropriate source scope, ensuring the changed file is actually included. Run formatting in check mode to see whether style churn would obscure the fix. If a formatter change is useful, keep it limited and inspect initialization order. The smallest useful suite should cover the defect, a legitimate repeated action after cooldown, a stale request and a player removal during processing.

## Deliberate failure probes
Seed a temporary wrong field type in a copied fixture to prove that analysis is active. Give the test runner one known failing assertion to prove that a wrapper does not swallow failures. Supply a nonexistent Studio path to confirm the inspection surface reports a real error. These probes validate the evidence chain; they are not tests that mirror the final implementation's constants.

A successful process must distinguish not run, skipped, failed and passed. A disconnected Studio session is not a passing runtime test. A parser failure is not a clean lint result. A known old source map must invalidate path-sensitive diagnostics until refreshed.

## Acceptance and rollback
Accept only when the original failure is prevented, legitimate actions still work and the patch affects the intended owner. Inspect any visible feedback in motion if the change touches animation or VFX timing. Keep the before/after script record and test receipt tied to the same candidate hash. Revert the narrow patch if the second scenario regresses; do not compensate with unrelated changes that make attribution harder.

The final handoff should say what was inspected, what commands/checks actually ran, what result belongs to which artifact and what remains unverified. This avoids asking Claude to “be expert” without giving it an operational way to detect its own mistakes.

## Reusable Claude prompt
“Fix the named defect using the current source owner. Establish a baseline identity receipt, demonstrate the defect, propose the smallest patch, and prove that the checks can detect a seeded failure. Preserve current project rules. Return exact artifacts and actual results; do not save or publish.”

## Source, maintenance and cost receipt

- [Roblox primary documentation](https://create.roblox.com/docs/studio/mcp); checked 2026-10-24. Creator-docs path history aa6c8e1829792bd78b94a961d7f70fcfd4519b8a, 2026-08-21; live page checked 2026-10-24, not asserted byte-identical.
- [rojo-rbx/rojo pinned README](https://github.com/rojo-rbx/rojo/blob/7e60406373faf82887353164543540d054d84d92/README.md); revision `7e60406373faf82887353164543540d054d84d92`, 2026-10-06T01:02:34Z; archived: false; repository-reported license: **MPL-2.0**. Default-branch activity is not a release-compatibility test.
- [JohnnyMorganz/luau-lsp pinned README](https://github.com/JohnnyMorganz/luau-lsp/blob/7a10f6d2dc6067934c66f9e3ad6cb4095594ac62/README.md); revision `7a10f6d2dc6067934c66f9e3ad6cb4095594ac62`, 2026-10-21T04:53:13Z; archived: false; repository-reported license: **MIT**. Default-branch activity is not a release-compatibility test.
- [luau-lang/luau pinned README](https://github.com/luau-lang/luau/blob/32c28089305f488f901aaf1dbf3fd1cb65fa3d11/README.md); revision `32c28089305f488f901aaf1dbf3fd1cb65fa3d11`, 2026-10-23T21:02:05Z; archived: false; repository-reported license: **MIT**. Default-branch activity is not a release-compatibility test.
- [JohnnyMorganz/StyLua pinned README](https://github.com/JohnnyMorganz/StyLua/blob/d6562caedd4a45c2bd0e734574dd8ff200a44d63/README.md); revision `d6562caedd4a45c2bd0e734574dd8ff200a44d63`, 2026-10-11T13:07:23Z; archived: false; repository-reported license: **MPL-2.0**. Default-branch activity is not a release-compatibility test.
- [Kampfkarren/selene pinned README](https://github.com/Kampfkarren/selene/blob/77986ebb6bd5ef9406b5dc5b6fb13cb972550833/README.md); revision `77986ebb6bd5ef9406b5dc5b6fb13cb972550833`, 2026-10-01T22:43:45Z; archived: false; repository-reported license: **MPL-2.0**. Default-branch activity is not a release-compatibility test.

This is a proposed workflow; no tools were installed, commands executed against the game, CI configured or content published.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Official Studio MCP - verify the actual session](../Candidates/01%20Official%20Studio%20MCP%20-%20verify%20the%20actual%20session.md) · [Rojo - preserve ownership before synchronizing](../Candidates/06%20Rojo%20-%20preserve%20ownership%20before%20synchronizing.md) · [Luau analyzer - catch type contracts before runtime](../Candidates/11%20Luau%20analyzer%20-%20catch%20type%20contracts%20before%20runtime.md) · [StyLua - stable review diffs without semantic promises](../Candidates/12%20StyLua%20-%20stable%20review%20diffs%20without%20semantic%20promises.md) · [Selene - reproducible linting with pinned Roblox definitions](../Candidates/13%20Selene%20-%20reproducible%20linting%20with%20pinned%20Roblox%20definitions.md) · [Luau Language Server - editor intelligence tied to the real tree](../Candidates/18%20Luau%20Language%20Server%20-%20editor%20intelligence%20tied%20to%20the%20real%20tree.md) · [Research index](../INDEX.md)

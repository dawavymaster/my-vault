---
title: "roblox-ts - compiler choice with a migration cost"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# roblox-ts - compiler choice with a migration cost

**Type:** TypeScript-to-Luau compiler toolchain. **Disposition:** Evaluate only for a justified new subsystem; no game-wide rewrite.

## Source-backed capability
roblox-ts compiles TypeScript structures into Luau for Roblox. Its primary repository describes this translation and points to its documentation. A list of successful games using it is adoption evidence, not proof that changing this project's language would improve its animation, security or player retention.

## Original SMASH fit assessment
The important question is whether TypeScript tooling solves a concrete maintenance problem that existing typed Luau cannot solve adequately. A codebase already written in Luau incurs interoperation, generated-code debugging and package-chain costs. Keep source code and generated output clearly separated so a Studio hotfix does not disappear on the next compilation.

For a greenfield tooling component, the ecosystem may be useful. For a tightly coupled combat runtime, translating syntax before understanding state ownership risks preserving every bug while adding another layer. The proposed decision record should include editor experience, emitted-code readability, stack-trace mapping, package surface and team familiarity, not just the number of available libraries.

## Exact proposed pilot
Choose one side-effect-free calculation with a small, explicit Luau interface. Implement it in a disposable TypeScript module, compile with a pinned compiler/dependency set and inspect the emitted Luau. Compare valid, boundary and invalid inputs with the existing implementation in the intended runtime. Trigger a deliberate error and verify that the developer can find the responsible source quickly. Measure build latency and output size without claiming these represent game performance.

## Failure and acceptance
Fail if generated output becomes a second editable source, if a helper library leaks unexpected runtime dependencies or if a target language/runtime behavior differs in an important edge case. Accept only when the benefits exceed the operational cost for the chosen boundary. No installation or compiler execution occurred here, and no current SMASH subsystem is being migrated.

## Claude task prompt
“Evaluate a small interop boundary with emitted-code review and debugging evidence. Do not justify a rewrite by popularity or assume TypeScript makes server trust correct.”

## Source, maintenance and cost receipt

- [roblox-ts/roblox-ts pinned README](https://github.com/roblox-ts/roblox-ts/blob/68648b0c633ef1016009aec7521b528f648ba656/README.md); revision `68648b0c633ef1016009aec7521b528f648ba656`, 2026-10-01T13:48:56Z; archived: false; repository-reported license: **MIT**. Default-branch activity is not a release-compatibility test.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Rojo - preserve ownership before synchronizing](06%20Rojo%20-%20preserve%20ownership%20before%20synchronizing.md) · [Rokit - pin tools before measuring reproducibility](09%20Rokit%20-%20pin%20tools%20before%20measuring%20reproducibility.md) · [Luau analyzer - catch type contracts before runtime](11%20Luau%20analyzer%20-%20catch%20type%20contracts%20before%20runtime.md) · [Reproducible authoring build and a release that stays gated](../Workflows/W05%20Reproducible%20authoring%20build%20and%20a%20release%20that%20stays%20gated.md) · [Research index](../INDEX.md)

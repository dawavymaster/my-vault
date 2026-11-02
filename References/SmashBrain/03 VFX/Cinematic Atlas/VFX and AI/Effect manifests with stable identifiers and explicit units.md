---
title: "Effect manifests with stable identifiers and explicit units"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Effect manifests with stable identifiers and explicit units

**Source basis:** Roblox exposes typed properties and methods for emitters. The manifest described below is a proposed project format, not an official engine schema. [Roblox ParticleEmitter reference](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)

An AI-authored effect becomes easier to inspect when its design is represented as a small manifest before code generation. The manifest is a proposed project format, not a Roblox or VFXForge standard. Give the effect a stable identity and revision, then name each layer by responsibility. Store timing units, spatial units, anchor references, resource dependencies and cancellation behavior explicitly. A manifest should explain what will be built without depending on the order in which an assistant happens to write commands.

Separate authored constants from runtime state. A layer definition can contain its intended phase interval and color palette; an active instance needs an actor generation, action identity and current ownership. Do not serialize live object references as if they were portable asset identifiers. Keep external asset IDs distinct from local filenames, and preserve the mapping through export and import. Required resources should have a readiness policy and a fallback that retains essential information. Decorative randomness may have a documented seed, while server outcomes remain outside the visual manifest.

The failure case is a numeric field called duration whose consumer interprets frames while the author meant seconds. Another is a manifest that names a source attachment which does not exist on a selected rig. Reject ambiguity before creating scene objects. Version the schema when meanings change, and provide a clear migration or unsupported-version result. A strict parser should reject unknown executable fields instead of treating arbitrary text as code. This keeps the manifest a bounded data artifact rather than an indirect command channel.

Proposed validation includes an offline schema check, dependency resolution, duplicate identifier detection and a normalized timeline listing. Review the generated plan before any authorized tool execution. Record the compiler version and source manifest hash with exported artifacts so a later assistant can reproduce the same inputs. Deterministic inputs improve traceability, but they do not prove identical engine simulation or pixels on every device. The useful outcome is a clear chain from intent to artifact, with precise places where visual review and runtime evidence are still required.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Constraint briefs an effect generator can execute](Constraint%20briefs%20an%20effect%20generator%20can%20execute.md) · [ParticleEmitter compilers with bounded property contracts](ParticleEmitter%20compilers%20with%20bounded%20property%20contracts.md) · [Offline lints for effect artifact readiness](Offline%20lints%20for%20effect%20artifact%20readiness.md) · [Existing study: Reusable effect objects need a complete reset contract](../../Development%20Studies/VFX%20production/Reusable%20effect%20objects%20need%20a%20complete%20reset%20contract.md)

<!-- atlas:lab -->
## Executed companion experiment

[Offline VFX brief validator](../../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/Research%20lab/AI%20VFX%20briefs%20-%20an%20offline%20validation%20experiment.md) demonstrates declaration checks and deliberate failures. It does not render or export an engine effect.
<!-- /atlas:lab -->

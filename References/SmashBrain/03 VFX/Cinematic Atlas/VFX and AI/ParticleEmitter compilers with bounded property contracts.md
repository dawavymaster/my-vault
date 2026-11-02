---
title: "ParticleEmitter compilers with bounded property contracts"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# ParticleEmitter compilers with bounded property contracts

**Source basis:** Roblox documents Rate with Enabled for continuous emission, Emit for bursts and Clear for existing particles. The bounded compiler below remains a proposal. [Roblox ParticleEmitter reference](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)

An AI can turn a structured layer description into proposed Roblox configuration code, but it should not translate arbitrary prose directly into unrestricted instance mutations. Define an allowlist for the ParticleEmitter properties used by the project, their types and their intended meanings. Validate ranges, sequence ordering, asset references and emission mode before generating code. The compiler described here is an offline design proposal; it has not been installed or run against Studio.

Separate a continuous emitter from a timed burst in the manifest. A continuous layer needs a start, stop and particle-tail policy. A burst needs an explicit count and event identity so repeated confirmation does not emit twice. Keep size, transparency and color sequences readable as data rather than burying them in a long script. Record whether motion is intended to follow the source or remain in world space, then map that intent to verified API properties. Do not invent a seed property merely because deterministic variation would be convenient.

The failure case is a generated emitter that looks correct once but continues emitting after cancellation because Enabled and Rate were left in a conflicting state. Another is a compiler that accepts a valid-looking texture identifier without confirming asset readiness or permission. A static configuration check cannot establish that an asset loads in the target experience. The output should therefore include unresolved dependencies and a proposed runtime fixture, not a blanket ready-to-ship label. Deprecated properties should be rejected or explicitly migrated after current documentation review.

For offline validation, compile a tiny valid burst, a valid continuous layer, an invalid sequence and a missing-resource case. Compare the normalized output with the manifest and ensure unknown fields produce a clear error. A later authorized runtime check must inspect actual appearance, cancellation, respawn and repeated reuse. Preserve essential threat timing even when optional particles are reduced. The compiler's value is consistency and traceability: it makes the AI's parameter choices inspectable while leaving artistic quality, performance and game integration as separate evidence requirements.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Effect manifests with stable identifiers and explicit units](Effect%20manifests%20with%20stable%20identifiers%20and%20explicit%20units.md) · [Flipbook temporal sampling and atlas assembly](Flipbook%20temporal%20sampling%20and%20atlas%20assembly.md) · [Offline lints for effect artifact readiness](Offline%20lints%20for%20effect%20artifact%20readiness.md) · [Existing study: Asset readiness and honest visual fallbacks](../../Development%20Studies/VFX%20production/Asset%20readiness%20and%20honest%20visual%20fallbacks.md)

<!-- atlas:lab -->
## Executed companion experiment

[Offline VFX brief validator](../../../90%20Research%20Archive/Campaigns/Cinematic%20VFX%20Atlas%202026-10-15/Research%20lab/AI%20VFX%20briefs%20-%20an%20offline%20validation%20experiment.md) demonstrates declaration checks and deliberate failures. It does not render or export an engine effect.
<!-- /atlas:lab -->

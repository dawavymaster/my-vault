---
title: "VFXForge capability verification without invented commands"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# VFXForge capability verification without invented commands

**Source basis:** The identified publisher advertises shared.vfx Studio automation and an Emit module. This feature description does not establish installed signatures or version compatibility. [VFXForge publisher page](https://zili.dev/forge)

The [publisher distribution listing](https://zilibobi.itch.io/vfx-forge) is additional identity evidence. Package listings and historical local filenames do not establish the currently active Studio plugin or runtime module version.

VFXForge should be researched as the specific Roblox plugin by its publisher, not as any unrelated project with the same name. The current publisher pages identify a Studio API and a runtime Emit module, but a feature list does not establish exact callable signatures for the installed package. Keep publisher capability, local package identity, active plugin version and runtime module revision as separate records. An older tutorial or filename cannot resolve all four.

For a future authorized capability audit, collect the publisher link, installed version evidence and a read-only inventory of the relevant module surface. Compare any proposed method with the corresponding documented or inspected implementation. Build a compatibility table that marks confirmed, absent, renamed and unknown features. Do not execute a module merely to discover whether it is safe, and do not patch or downgrade the existing installation to satisfy an outdated bootstrap prompt. The current research makes no plugin change and supplies no guessed invocation.

The failure case is borrowing commands from a different VFXForge repository aimed at another engine. Another is treating a publisher's claim of custom tween support as permission to animate every property without considering class restrictions or runtime preprocessing. The correct response to incomplete documentation is a bounded uncertainty entry and a native Roblox alternative where appropriate. It is not an invented API that looks plausible. The owner's previous local audit is useful historical evidence but must remain dated until the current environment is inspected again.

Validate a future minimal example in an isolated authorized test copy using a documented operation and a disposable effect. Record input, observed output, cleanup and version evidence. Then test only the specific failure boundaries needed by the intended workflow, such as cancellation or missing assets. Keep the art brief independent of Forge so the visual design survives a tool limitation. The deliverable should tell an assistant what it can responsibly automate, what requires a version probe and what remains unknown, rather than claiming that familiarity with the plugin name amounts to operational mastery.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Constraint briefs an effect generator can execute](Constraint%20briefs%20an%20effect%20generator%20can%20execute.md) · [Effect manifests with stable identifiers and explicit units](Effect%20manifests%20with%20stable%20identifiers%20and%20explicit%20units.md) · [ParticleEmitter compilers with bounded property contracts](ParticleEmitter%20compilers%20with%20bounded%20property%20contracts.md) · [Existing study: Asset readiness and honest visual fallbacks](../../Development%20Studies/VFX%20production/Asset%20readiness%20and%20honest%20visual%20fallbacks.md) · [Historical bootstrap compatibility audit](../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Tools/VFX%20bootstrap%20compatibility.md)

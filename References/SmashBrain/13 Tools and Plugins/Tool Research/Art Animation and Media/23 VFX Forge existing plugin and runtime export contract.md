---
title: "VFX Forge existing plugin and runtime export contract"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# VFX Forge existing plugin and runtime export contract

Related: [Art animation and media index](INDEX.md) · [Eclipse Video for synchronized reference review](13%20Eclipse%20Video%20for%20synchronized%20reference%20review.md) · [Eclipse Blender bridge with explicit direction and outputs](14%20Eclipse%20Blender%20bridge%20with%20explicit%20direction%20and%20outputs.md) · [Krita for authored flipbooks and image automation](15%20Krita%20for%20authored%20flipbooks%20and%20image%20automation.md) · [Material Maker for reproducible procedural textures](16%20Material%20Maker%20for%20reproducible%20procedural%20textures.md) · [OBS native WebSocket for repeatable capture](20%20OBS%20native%20WebSocket%20for%20repeatable%20capture.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Existing Roblox Studio plugin plus separately versioned runtime |
| Version | Known local forge-v2.4.0-rc1.rbxm present; public runtime2.4.0 at f3faf4f |
| Blender 4.4.3 | Not a Blender addon; active Studio plugin and place runtime versions unknown |
| License | Runtime custom VFX-DL1.1 restricts use to Roblox runtime; editor separately licensed |
| Cost | Already-present project tool; no purchase or replacement recommended |
| Maintenance | Public main verified unchanged at pinned commit; editor active build unverified |
| Recommendation | Preserve primary Forge workflow; audit existing contract |

The known plugin file was rechecked read-only: 1,309,462 bytes, SHA-256 6787E3DB20E6ACD64447B1AC0566B9F3592DD5EA489F98348C34D5B7F2D2BA17. Its presence does not establish that Studio loaded it. The creator runtime remains version 2.4.0 at the pinned commit. Keep editor package, active editor, exported effect data and required runtime as four separate identities. The custom runtime license is not the MIT footer displayed by the documentation site.

This dossier strengthens the existing Forge workflow; it is not another installation recommendation. Before a later implementation, identify the place's actual module and initialization owner read-only. Compare the proposed feature against that source rather than copying the public runtime into the game. The public declaration advertises a scale overload, but the inspected fullEmit function accepts scale without forwarding it to effects.emit. Do not promise scaled emission from that overload without a local witness.

Adoption plan: preserve the current plugin and runtime. For one effect export, record class hierarchy, attachment references, texture identifiers, property values, attributes, tags, curve data and required feature version. Compare the authored and delivered copies. Attribute caching in the inspected runtime removes stored attributes into memory and leaves a cache identifier; therefore do not serialize a transient cached instance as an authoritative authoring asset or strip every attribute as cleanup.

Use an Eclipse event sheet with named cues, seconds, frame-rate basis, target attachment and cancellation behavior. Forge timing should support the approved pose and contact beat. It must not change combat windows to fit a spectacle. Check duration and retiming against the runtime implementation; an editor preview can succeed while a missing texture, unsupported attribute or older copied module fails in play.

Acceptance experiment: in a later authorized isolated Roblox playtest copy, emit a small particle/beam/trail witness from one cue, cancel it, repeat it and destroy its owner mid-effect. Confirm texture readiness, correct attachment space, expected completion and no lingering connections, sounds or visible effects. Use per-effect cleanup when supported; do not globally deinitialize a shared runtime to cancel one move. Inspect visible mesh effect descendants against the non-mesh rule, distinguishing invisible attachment helpers and physical props from energy geometry; retain the Green Lantern exception explicitly.

Pass only after exported properties survive the handoff and repeated playback cleans up without affecting another actor. Record source hashes and actual active versions at that time. This pass only read metadata, creator source and the known local file hash; it did not initialize Forge, operate Studio, copy a module or test an effect.

## Primary evidence

- [VFX Forge publisher](https://zili.dev/forge)
- [Forge official Emit module](https://github.com/zilibobi/forge-vfx/tree/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512)
- [Forge runtime implementation](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/init.luau)
- [Forge runtime declarations](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/index.d.ts)
- [Forge attribute cache implementation](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/src/mod/attributes.luau)
- [Forge runtime license](https://github.com/zilibobi/forge-vfx/blob/f3faf4f42ce4e87d9748c3ac4763e2cc039a0512/LICENSE)
- [Forge runtime usage documentation](https://docs.zilibobi.dev/vfx-forge/module/usage/)

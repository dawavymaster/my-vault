---
title: Plugin capability demonstrations
date: 2026-10-24
tags: [smash, professional-library, plugins, eclipse, vfx-forge, evidence]
type: applied-study
implementation: false
---

# Plugin capability demonstrations

Evidence context: [Reddit Eclipse learning discussion](https://www.reddit.com/r/Robloxanimation/comments/1x73zpw/how_do_you_feel_about_eclipse_animator/) (selected community thread text; embedded media unviewed); [Roblox AnimationPriority documentation](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/AnimationPriority.yaml) (primary technical text); [Roblox particle emitter documentation](https://create.roblox.com/docs/effects/particle-emitters) (primary technical text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A plugin feature list does not establish that a particular project can use the feature successfully. Capability should be demonstrated with a small representative task, a saved editable source, and a verified result. This matters for Eclipse, Blender exchange, and VFX Forge because the production workflow can fail at boundaries even when each individual tool appears capable. The demonstration should be narrow enough to diagnose and representative enough to matter.

Define the required operation in plain terms: author an R6 action, animate a camera, preserve an attachment relationship, export a sequence, or synchronize an effect with an event. Avoid vague tests such as see whether the plugin works. Record version, starting state, input asset, operation, output, and evidence. A discovered tutorial chapter is a useful lead but remains discovery until the operation is performed or otherwise verified.

For an Eclipse-to-Blender exchange question, choose an asymmetric calibration action with a prop and a known duration. Check transforms, timing, naming, and editable structure after the round trip. Do not begin with a forty-second cinematic containing many actors. If the simple test fails, isolate the boundary. If it passes, document exactly which features were included; success does not imply unsupported layers or constraints will also survive.

For VFX Forge, distinguish authoring convenience from runtime behavior. A preview can show a useful shape while leaving cleanup, target attachment, replication, and performance unresolved. Demonstrate one effect's normal activation and cancellation in an authorized test context. Do not assume the plugin automatically enforces the project's non-mesh preferences or current gameplay rules. The author must inspect the generated structure and integration requirements.

Community reports can identify worthwhile test cases, such as a copied animation pausing or a camera control behaving unexpectedly. They do not establish the installed version's behavior. Independent fan sites may also disagree about controls or availability. Keep those claims in the evidence ledger and use the actual publisher, installed interface, or repeatable test for operational instructions. Do not install optional companions just because a tutorial mentions them.

Pass when the exact required operation has a reproducible result, editable source, and stated limitations. Fail when the workflow relies on an untested feature name, when export existence is called runtime success, or when a tool switch is proposed before the current failure is understood. The result is a capability receipt, not a promise that the plugin will produce good art automatically.

**Prompt:** Design the smallest representative capability demonstration for the requested workflow. Record version, input, output, and failure boundary. Separate preview, export, and runtime evidence. Verify controls before using them, and preserve unsupported cases instead of hiding them.

Related:
- [[03 Stale forum advice and version receipts]]
- [[04 Rig provenance before animation comparison]]
- [[36 Content acceptance by evidence type]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)

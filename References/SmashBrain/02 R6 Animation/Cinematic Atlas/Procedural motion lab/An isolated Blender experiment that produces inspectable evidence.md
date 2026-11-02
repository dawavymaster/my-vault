---
title: "An isolated Blender experiment that produces inspectable evidence"
tags: [research, vfx, procedural-motion, offline-experiment]
date: 2026-10-16
status: executed-offline-study
implementation: false
offline_executed: true
---

# An isolated Blender experiment that produces inspectable evidence

Blender documents background execution and explicit Python scripts in its [4.4 command-line manual](https://docs.blender.org/manual/es/4.4/advanced/command_line/arguments.html). Actual capability here is established by the recorded4.4.3 run.

This experiment moved one small AI-authored VFX idea beyond a written proposal: three timing versions of an original green energy ribbon were constructed and rendered in an independent Blender process. The installed executable identified itself as Blender 4.4.3, build 802179c51ccc. The launch used background mode, factory startup and disabled automatic script execution, then explicitly ran the authored build script. It did not connect to the user's open Blender window, load a game scene, install an extension or request a paid service. Its output belongs to this research fixture only.

The scene contains a dark grid, two upright endpoint markers, three procedural ribbon surfaces and matching thin cores. Each ribbon has 98 vertices and 48 quad faces before any renderer-generated curve geometry. The cores use three-dimensional poly curves with a small bevel. A fixed orthographic camera views the four-unit source-to-target span obliquely. The grid and posts provide spatial context without pretending to be a finished arena or character rig. The units are Blender study units; this run establishes no conversion to Roblox studs or avatar proportions.

The build script evaluates geometry directly at sixteen absolute times from zero through 1.25 seconds. It repeats that sample schedule for linear, ease-in-out and snap-release progression, keeping the camera, materials, seed and path construction unchanged. Forty-eight original PNGs were produced at 480 by 300 pixels using CPU Cycles with eight samples and no denoising. The render log reports about 3.55 seconds inside the build process. That short duration belongs to this tiny scene and machine; it is not a general estimate for production rendering, simulations or game performance.

A successful process exit was not treated as the final evidence. The output inventory was checked for all expected images and dimensions. A separate process reopened only the saved study file, reconstructed the ease-in-out state at 0.5 seconds and rendered it again. Its numeric state hash matched the original, and the decoded RGB pixels were identical on this machine. That establishes a useful local recovery result. It does not establish cross-device equality, future-version compatibility or complete animation baking.

The saved blend contains an editable representative still and embedded source text. Its timeline is not a baked animation: the frame sequence is produced by the external script's explicit evaluations. A future assistant should keep that distinction visible when handing the file to an artist. Opening it and pressing play will not reproduce the sequence automatically. The appropriate next decision is whether to retain this procedural evaluation workflow, bake supported animation data or choose another export representation. None of those choices has been made for the live game. This fixture demonstrates an inspectable path from a small specification to original rendered evidence, while keeping the tested boundary narrow enough to explain.

Evidence: [Executed build script](Artifacts/build_and_render.py) · [Render inventory and timing](Artifacts/render-results.json) · [Isolated editable blend](Artifacts/energy_arc_study.blend)

Related: [Lab index](INDEX.md) · [Timing variants reveal the difference between parameter speed and spatial speed](Timing%20variants%20reveal%20the%20difference%20between%20parameter%20speed%20and%20spatial%20speed.md) · [Stable ribbon identities survive insertion and fresh-process reconstruction](Stable%20ribbon%20identities%20survive%20insertion%20and%20fresh-process%20reconstruction.md) · [A rendered ribbon is evidence of construction rather than production readiness](A%20rendered%20ribbon%20is%20evidence%20of%20construction%20rather%20than%20production%20readiness.md) · [Earlier design study: Geometry Nodes graph contracts and version probes](../../../03%20VFX/Cinematic%20Atlas/VFX%20and%20AI/Geometry%20Nodes%20graph%20contracts%20and%20version%20probes.md)

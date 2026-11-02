---
title: "Blender operator reference — installed 4.4.3"
date: 2026-10-17
tags: [index, blender-operators, official-reference]
evidence: imported-unreviewed
implementation: false
license: GPL-3.0-or-later
---

# Blender operator reference — installed 4.4.3

Related: [Method](METHOD.md) · [License and provenance](LICENSE-AND-PROVENANCE.md) · [Conversion review](CONVERSION-REVIEW.md)

This archive contains **2,153 distinct documented operator cards**, drawn from **2,345 registered callnames** across **76 namespaces** in a separate Blender 4.4.3 factory-startup background process. The snapshot preserves 5,787 parameter records. No operator, poll function, import, export, file load/save or live Blender scene operation was invoked.

Another **192 sparse or explicitly undocumented operations** are retained in namespace tables and the exclusion record, not inflated into individual notes. 125 metadata warnings remain explicit. These are imported reference records, not individually studied techniques or runtime-certified recipes.

## Namespace routes

| Namespace | Cards |
| --- | --- |
| [action](Namespaces/action.md) | 37 |
| [anim](Namespaces/anim.md) | 60 |
| [armature](Namespaces/armature.md) | 48 |
| [asset](Namespaces/asset.md) | 16 |
| [boid](Namespaces/boid.md) | 8 |
| [brush](Namespaces/brush.md) | 12 |
| [buttons](Namespaces/buttons.md) | 6 |
| [cachefile](Namespaces/cachefile.md) | 5 |
| [camera](Namespaces/camera.md) | 2 |
| [clip](Namespaces/clip.md) | 86 |
| [cloth](Namespaces/cloth.md) | 1 |
| [collection](Namespaces/collection.md) | 7 |
| [console](Namespaces/console.md) | 20 |
| [constraint](Namespaces/constraint.md) | 18 |
| [curve](Namespaces/curve.md) | 49 |
| [curves](Namespaces/curves.md) | 28 |
| [cycles](Namespaces/cycles.md) | 3 |
| [dpaint](Namespaces/dpaint.md) | 5 |
| [ed](Namespaces/ed.md) | 11 |
| [export_anim](Namespaces/export_anim.md) | 1 |
| [export_scene](Namespaces/export_scene.md) | 2 |
| [extensions](Namespaces/extensions.md) | 18 |
| [file](Namespaces/file.md) | 35 |
| [fluid](Namespaces/fluid.md) | 3 |
| [font](Namespaces/font.md) | 19 |
| [geometry](Namespaces/geometry.md) | 9 |
| [gizmogroup](Namespaces/gizmogroup.md) | 2 |
| [gpencil](Namespaces/gpencil.md) | 7 |
| [graph](Namespaces/graph.md) | 65 |
| [grease_pencil](Namespaces/grease_pencil.md) | 107 |
| [image](Namespaces/image.md) | 48 |
| [import_anim](Namespaces/import_anim.md) | 1 |
| [import_curve](Namespaces/import_curve.md) | 1 |
| [import_scene](Namespaces/import_scene.md) | 2 |
| [info](Namespaces/info.md) | 4 |
| [lattice](Namespaces/lattice.md) | 8 |
| [marker](Namespaces/marker.md) | 11 |
| [mask](Namespaces/mask.md) | 38 |
| [material](Namespaces/material.md) | 3 |
| [mball](Namespaces/mball.md) | 8 |
| [mesh](Namespaces/mesh.md) | 149 |
| [nla](Namespaces/nla.md) | 38 |
| [node](Namespaces/node.md) | 95 |
| [object](Namespaces/object.md) | 231 |
| [outliner](Namespaces/outliner.md) | 63 |
| [paint](Namespaces/paint.md) | 51 |
| [paintcurve](Namespaces/paintcurve.md) | 6 |
| [palette](Namespaces/palette.md) | 5 |
| [particle](Namespaces/particle.md) | 35 |
| [pose](Namespaces/pose.md) | 50 |
| [poselib](Namespaces/poselib.md) | 11 |
| [preferences](Namespaces/preferences.md) | 30 |
| [ptcache](Namespaces/ptcache.md) | 1 |
| [render](Namespaces/render.md) | 12 |
| [rigidbody](Namespaces/rigidbody.md) | 13 |
| [scene](Namespaces/scene.md) | 34 |
| [screen](Namespaces/screen.md) | 35 |
| [script](Namespaces/script.md) | 1 |
| [sculpt](Namespaces/sculpt.md) | 37 |
| [sculpt_curves](Namespaces/sculpt_curves.md) | 4 |
| [sequencer](Namespaces/sequencer.md) | 92 |
| [sound](Namespaces/sound.md) | 6 |
| [spreadsheet](Namespaces/spreadsheet.md) | 4 |
| [surface](Namespaces/surface.md) | 6 |
| [text](Namespaces/text.md) | 31 |
| [text_editor](Namespaces/text_editor.md) | 1 |
| [texture](Namespaces/texture.md) | 4 |
| [transform](Namespaces/transform.md) | 25 |
| [ui](Namespaces/ui.md) | 32 |
| [uilist](Namespaces/uilist.md) | 3 |
| [uv](Namespaces/uv.md) | 48 |
| [view2d](Namespaces/view2d.md) | 11 |
| [view3d](Namespaces/view3d.md) | 60 |
| [wm](Namespaces/wm.md) | 106 |
| [workspace](Namespaces/workspace.md) | 7 |
| [world](Namespaces/world.md) | 2 |

## Read before using

Read [method and constraints](METHOD.md), [provenance](LICENSE-AND-PROVENANCE.md), the [snapshot](Records/operator-snapshot.json), [warnings](Records/warnings.json), [exclusions](Records/excluded-operators.json) and [manifest](Records/manifest.json). For each actual task, verify context and test only within its authorized scope. Do not use this catalog as permission to invoke destructive operators.

[Existing type archive](../../Motion%20Atlas/Blender%20Python%20API%20Reference/INDEX.md) · [Existing member archive](../Blender%20Members/INDEX.md) · [Visual acceptance workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

Current SMASH constraints remain authoritative: approved locomotion/UI, rigid R6 and its owner overlap standard, G-only opponent control denial with the specific approved punch-slowdown exception, and non-mesh VFX except Green Lantern constructs. Physical props remain meshes. This catalog changes no game or authoring scene.

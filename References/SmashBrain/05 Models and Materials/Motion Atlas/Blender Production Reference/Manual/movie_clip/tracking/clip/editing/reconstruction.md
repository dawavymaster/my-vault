---
title: "Reconstruction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/tracking/clip/editing/reconstruction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/editing/reconstruction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/editing/reconstruction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Reconstruction

Section anchor. ^rst-db2d064c0df494fd

Scene orientation tools can be used for orienting object to bundles.

Reference anchor: `bpy.ops.clip.set_origin`. ^rst-8a21ed7a19ac657f

## Set Origin

Section anchor. ^rst-c1b17b0a79fd680e

**UI reference**
:Mode:      Tracking
:Menu:      **Reconstruction → Set Origin**
Transform camera in a way which makes active track to be moved to a scene origin.
Only translation is applied to the camera.

Reference anchor: `bpy.ops.clip.set_plane`. ^rst-b9348bd8e41c84c1

## Set Floor

Section anchor. ^rst-0380cb90b37ea6cd

**UI reference**
:Mode:      Tracking
:Menu:      **Reconstruction → Set Floor**
Use selected three markers to define a floor.
Camera will be transformed in a way which makes the selected markers to be flat (have Z = 0).

## Set Wall

Section anchor. ^rst-2fff748867ce2a36

**UI reference**
:Mode:      Tracking
:Menu:      **Reconstruction → Set Wall**
Similar to the floor orientation, but defines a wall (selected tracks are placed onto the XZ plane).

Reference anchor: `bpy.ops.clip.set_axis`. ^rst-6fcb1a7764995583

## Set X/Y Axis

Section anchor. ^rst-c80002ce5993aa11

**UI reference**
:Mode:      Tracking
:Menu:      **Reconstruction → Set X/Y Axis**
Transform camera in a way which makes active track to become on X or Y axis.
No translation is applied, meaning scene origin which was specified before will be preserved.

Reference anchor: `bpy.ops.clip.set_scale`. ^rst-0b359406cffa7cf2

## Set Scale

Section anchor. ^rst-6dcdc2fe963ecab4

**UI reference**
:Mode:      Tracking
:Menu:      **Reconstruction → Set Scale**
Scale camera or tracking object in a way which makes distance
between two selected tracks match the given value in *Distance*.

Reference anchor: `bpy.ops.clip.apply_solution_scale`. ^rst-98655bfa224d7aca

## Apply Solution Scale

Section anchor. ^rst-8855a88941029f60

**UI reference**
:Mode:      Tracking
:Menu:      **Reconstruction → Apply Solution Scale**
Similar to [bpy.ops.clip.set_scale](reconstruction.md#^rst-0b359406cffa7cf2), but actually modifies the tracking data.

Reference anchor: `bpy.ops.clip.track_to_empty`. ^rst-0b66a607cd545290

## Link Empty to Track

Section anchor. ^rst-703a5d225a008631

**UI reference**
:Mode:      Tracking
:Menu:      **Reconstruction → Link Empty to Track**
Creates new empty in 3D Viewport and appends constraint which parts it to the active track.

Reference anchor: `bpy.ops.clip.bundles_to_mesh`. ^rst-98cc8c18244d4ae3

## 3D Markers to Mesh

Section anchor. ^rst-8aee0830d6cc375f

**UI reference**
:Mode:      Tracking
:Menu:      **Reconstruction → 3D Markers to Mesh**
Creates a mesh which vertices matches positions of reconstructed tracks.
It is required to have motion solved first before using this operator.
Only tracks from the current tracking object will be used.
The intention of this operator is to give a nice starting point for a manual mesh reconstruction.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/editing/reconstruction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/tracking/clip/editing/reconstruction.html)

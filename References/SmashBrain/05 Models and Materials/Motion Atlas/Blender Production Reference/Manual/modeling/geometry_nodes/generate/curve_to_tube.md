---
title: "Curve to Tube Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/generate/curve_to_tube.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/generate/curve_to_tube.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/generate/curve_to_tube.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curve to Tube
# Curve to Tube Node

Section anchor. ^rst-d57bd1e5c0022b34

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurveToTube.webp).
> Figure option: :align: right
> Figure option: :alt: Curve to Tube node.
The *Curve to Tube* node generates a mesh tube along an input curve.
It creates cylindrical or custom-profiled geometry that follows the curve shape,
with flexible control over radius, resampling, capping, and UV generation.
This node is useful for modeling cables, pipes, wires, or other tubular structures.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Curve**
The input curve to generate the tube along.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/generate/curve_to_tube.rst#L23).

**Scale**
Distance factor multiplied by the curve's radius attribute to define the resulting tube radius.

### Profile

Section anchor. ^rst-9943e28daea4ad62

**Profile Mode**
Method used to define the profile shape of the tube.

- :Round: Uses a circular profile to define the tube cross-section.
- :Custom: Uses a custom object or geometry as the profile shape.

**Resolution **Round****
The number of points around the circular profile.
Also defines the resolution of the *Round* cap type.

**Profile Input **Custom****
Defines how the custom profile is provided.

- :Object: Uses a single object as the custom profile.
- :Geometry: Uses input geometry directly as the profile.

**Object / Geometry **Custom****
The specific object or geometry to use as the profile when *Custom* mode is active.

**Shade Smooth**
Enables smooth shading for the generated mesh.

### Resample

Section anchor. ^rst-76141553bf2f7915

Resamples the input curve before generating the mesh.
This helps achieve evenly distributed geometry and consistent resolution along the tube.

**Resample Mode**
Determines how the curve is resampled.

- :Evaluated: Uses the existing evaluated curve points.
- :Auto: Automatically determines an appropriate sample length based on curve details.
- :Count: Uses a fixed number of sample points.
- :Length: Uses a fixed distance between sample points.

**Scale **Auto****
Scale factor applied to the automatically derived resample length when using *Auto* mode.

**Count **Count****
Number of sample points along the curve when using *Count* mode.

**Length **Length****
Distance between sample points when using *Length* mode.

### Caps

Section anchor. ^rst-69c731a19782fc40

Fills the open ends of the tube with cap geometry.

**Caps Type**
Method used to fill the tube ends.

- :Flat: Uses a single n-gon to cap each end.
- :Round: Uses a half-circle shape for rounded caps.
- :Custom: Uses user-provided geometry or an object as the cap.

**Smooth **Flat** **Round****
Smooths the transition between the tube body and the caps instead of creating a sharp edge.

**Caps Input **Custom****
Defines how custom caps are provided.

- :Object: Uses a single object as the custom cap.
- :Geometry: Uses input geometry as the custom cap.

**Start / End **Custom****
Specifies the objects or geometry to use for the start and end caps when *Custom* mode is active.

### UV Map

Section anchor. ^rst-dce2881f73a96a03

**Name**
The name of the UV map to create or modify on the output mesh.

**Parameter U/V**
Defines how the UVs are generated along the tube.

- :Factor: Uses a normalized 0-1 factor along the curve and profile.
- :Length: Maps UVs based on the real length of the curve and circumference.
- :Index: Uses the point indices along the curve and profile.

**Consider Curve Radius**
When enabled, the UV generation takes into account variations in the curve's radius.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/generate/curve_to_tube.rst#L121).

## Outputs

Section anchor. ^rst-cc0c23dacbd8f90f

**Mesh**
The generated mesh tube following the input curve, including optional caps and UV mapping.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/generate/curve_to_tube.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/generate/curve_to_tube.html)

---
title: "Light Probe Volume"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/light_probes/volume.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/light_probes/volume.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/light_probes/volume.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.LightProbeVolume`. ^rst-6f173b8a1670cb6a

# Light Probe Volume

Section anchor. ^rst-31212039eea71633

A volume probe records the light incoming from all directions at many locations inside a volume.

The light is then filtered and only the diffuse light is recorded.
The capture point positions are visible as an overlay when the Irradiance Volume object is selected.

If an object is not inside any Irradiance Volume, or if the indirect lighting has not been baked,
the world's diffuse lighting will be used to shade it.

**Tip**
- When lighting indoor environments, try to align grids with the room shape.
- Try not to put too much resolution in empty areas or areas with a low amount of lighting variation.
- Bad samples can be fixed by adding a smaller grid near the problematic area.
- Large scenes may require using many volumes with different level of details.

## Properties

Section anchor. ^rst-1dd00a087c43e303

**UI reference**
:Panel:     **Object Data → Probe**
Reference anchor: `bpy.types.LightProbeVolume.intensity`. ^rst-32c3e45ab5a727d5

**Intensity**
Intensity factor of the recorded lighting.
Making this parameter anything other than 1.0 is not physically correct.
To be used for tweaking, animating or artistic purposes.

### Sampling Bias
Reference anchor: `bpy.types.LightProbeVolume.normal_bias`. ^rst-976df04c21d7fdba

**Normal Bias**
Offset sampling of the irradiance grid in the surface normal direction to reduce light bleeding.
Can lead to specular appearance of diffuse surface if set too high.

Reference anchor: `bpy.types.LightProbeVolume.view_bias`. ^rst-d1e2402d43ea9031

**View Bias**
Offset sampling of the irradiance grid in the viewing direction to reduce light bleeding.
Can lead to view dependent result if set too high. Prefer this if camera is static.

Reference anchor: `bpy.types.LightProbeVolume.facing_bias`. ^rst-7f10d09452311319

**Facing Bias**
When set to zero, avoids capturing points behind the shaded surface to bleed light onto
the shaded surface. This produces non-smooth interpolation when the capture resolution is high.
Increasing this bias will make the interpolation smoother but also introduce some light bleeding.

### Validity & Dilation
During the baking process, a validity score is assigned to each capture point.
This score is based on the number of back-faces hit when capturing the incoming lighting.
Only materials with *Single Sided* turned on for Light Probe Volumes will reduce the validity score.

Reference anchor: `bpy.types.LightProbeVolume.validity_threshold`. ^rst-9fe1e04f1253485a

**Validity Threshold**
Capture points with validity below this threshold will be ignored during lighting interpolation.
This removes the influence of capture points trapped inside closed geometry, reducing the artifacts they produced.

Reference anchor: `bpy.types.LightProbeVolume.dilation_threshold`. ^rst-59d24fe8d359e38e

**Dilation Threshold**
Capture points with validity below this threshold will have their data replaced using valid neighbors.

Reference anchor: `bpy.types.LightProbeVolume.dilation_radius`. ^rst-842d04d214bd479c

**Radius**
Radius in capture points in which to search for a valid neighbor.

Reference anchor: `eevee-lightprobe-volume-bake`. ^rst-209dc11916ccb457

### Bake

Section anchor. ^rst-560ec8a7a0002a65

Light probe volume light data is static and needs to be manually baked.
Once baked, the data is stored inside the object data-block and can be moved, animated and linked
between blender files.

**Note**
Baking uses the render visibility of the objects in the scene.

During baking, the scene is converted into a different representation to accelerate light transport.
This representation can be very memory intensive and prevents baking if it cannot fit inside the GPU memory.
There are a few way to deal with this issue:

- Larger scenes should be divided into smaller sections or use different level of details.
- Reduce *Surfel Resolution*.
- Turn off the light probe volume visibility option on objects that have little to no effect in the bake.

**Tip**
The internal scene representation can be inspected using the `Debug Value` 3, 4 and 5.

### Resolution

Section anchor. ^rst-84b16c0dd713120d

Reference anchor: `bpy.types.LightProbeVolume.resolution`. ^rst-5aae1bae4b458636

**Resolution X, Y, Z**
Spatial resolution for volumetric light probes is determined per probe.
The local volume is divided into a regular grid of the specified dimensions.
The lighting will be captured for each cell in this grid.

Reference anchor: `bpy.types.LightProbeVolume.bake_samples`. ^rst-15407edf840c9fa5

**Bake Samples**
Number of ray directions to evaluate when baking.
This increases the baking time proportionally to the size of the scene representation.

Reference anchor: `bpy.types.LightProbeVolume.surfel_density`. ^rst-ad4bccbfe0b2526d

**Surfel Resolution**
Number of surfels to spawn in one local unit distance.
Higher values increase quality, but have a huge impact on memory usage.

**Tip**
A good value is twice the maximum *Resolution*.

### Capture

Section anchor. ^rst-9acd9564c7ffda31

Reference anchor: `bpy.types.LightProbeVolume.capture_distance`. ^rst-9ed3d1631fe12093

**Capture Distance**
Distance around the light probe volume that will be captured during the bake.
A distance of 0 will only considered the inside of the volume.

Reference anchor: `bpy.types.LightProbeVolume.capture_world`. ^rst-1262103e9d18dd44

**Contributions -- World**
Bake incoming light from the world instead of just visibility for more accurate lighting,
but lose correct blending to surrounding irradiance volumes.

Reference anchor: `bpy.types.LightProbeVolume.capture_indirect`. ^rst-4d36310d75265679

**Contributions -- Indirect Light**
Capture light bounces from light source.

Reference anchor: `bpy.types.LightProbeVolume.capture_emission`. ^rst-5b9c3e80a8d8b658

**Contributions -- Emission**
Capture emissive surfaces when baking.

#### Clamping

Section anchor. ^rst-df0fc28d73b1cc08

Reference anchor: `bpy.types.LightProbeVolume.clamp_direct`. ^rst-aeb249b55e4cbb5d

**Direct Light**
Clamp incoming direct light. 0.0 disables direct light clamping.
Here direct light refers to the light that bounces only once (from the light object)
or light coming from emissive materials.

Reference anchor: `bpy.types.LightProbeVolume.clamp_indirect`. ^rst-846557e1e0a618f8

**Indirect Light**
Clamp incoming indirect light. 0.0 disables indirect light clamping.
Here indirect light refers to the light that bounces off a surface after the first bounce (from the light object)
or during the first bounce if the light comes from emissive materials.

**Tip**
Setting *Clamp Indirect* to a very small non-zero value will effectively only record the first light bounce
leading.

#### Offset

Section anchor. ^rst-a441d7b1fc8ff123

In order to reduce artifacts caused by bad capture point positioning,
the bake process adjusts their location before capturing light.
It moves the capture points slightly away from surrounding surfaces and tries to move them out of objects
if they are not too far bellow the surface.

Reference anchor: `bpy.types.LightProbeVolume.surface_bias`. ^rst-44125425757a95c8

**Surface Offset**
Distance to move the capture points away from surfaces.

Reference anchor: `bpy.types.LightProbeVolume.escape_bias`. ^rst-99cbe053815d13f2

**Search Distance**
Distance to search for valid capture positions if the capture point is near the back-face of a single-sided object.

**Note**
Only materials with *Single Sided* turned on for Light Probe Volumes will move capture point position.

### Viewport Display

Section anchor. ^rst-1b6100db49fabdc4

**Data**
Show the captured light using small diffuse spheres of the given size.

**Clipping**
Show the clipping distance in the 3D Viewport.

**Influence**
Show the influence bounds in the 3D Viewport. The inner sphere is where the falloff starts.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/light_probes/volume.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/light_probes/volume.html)

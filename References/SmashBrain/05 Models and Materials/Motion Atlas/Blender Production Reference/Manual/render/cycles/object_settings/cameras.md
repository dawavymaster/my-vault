---
title: "Cameras"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/object_settings/cameras.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/object_settings/cameras.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/object_settings/cameras.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Cameras

Section anchor. ^rst-0644fb8c78eec40c

Reference anchor: `bpy.types.Camera.panorama_type`. ^rst-b0bf927b1f939328

## Panoramic Cameras

Section anchor. ^rst-4717c916f6f5fbf5

Cycles supports several types of panoramic cameras which are described in detail below.
Note that these cannot be displayed in non-rendered modes in the viewport,
i.e. *Solid* mode; they will only work for the final render.

### Equirectangular

Section anchor. ^rst-6871ebc74f8c4285

Render a panoramic view of the scenes from the camera location and use an equirectangular projection,
always rendering the full 360° over the X axis and 180° over the Y axis.

This projection is compatible with the environment texture as used for world shaders,
so it can be used to render an environment map. To match the default mapping,
set the camera object rotation to (90, 0, -90) or pointing along the positive X axis.
This corresponds to looking at the center of the image using the default environment texture mapping.

Reference anchor: `bpy.types.Camera.latitude`. ^rst-ecb4d910816fc7f6

**Latitude Min, Max**
Limits of the vertical field of view angles.

Reference anchor: `bpy.types.Camera.longitude`. ^rst-830c88624223f079

**Longitude Min, Max**
Limits of the horizontal field of view angles.

Reference anchor: `cycles-camera-central-cylindrical`. ^rst-76c965e1589c25c2

### Central Cylindrical

Section anchor. ^rst-c18fb699ea382154

Projects the scene onto a virtual cylinder surrounding the camera, then unwraps it into a flat image. Useful
for panoramas displayed on curved screens. Unlike equirectangular projection, vertical positions correspond to
heights on the cylinder rather than latitude angles. Lines parallel to the cylinder axis remain straight and
vertical in the image.

Reference anchor: `bpy.types.Camera.central_cylindrical_range_v_min`. ^rst-e2504a35b573640f

Reference anchor: `bpy.types.Camera.central_cylindrical_range_v_max`. ^rst-007a398d8f2ef1e7

**Height Min, Max**
Vertical limits on the cylinder, measured relative to the camera's height. Negative values extend below the
camera; positive values extend above it.

Reference anchor: `bpy.types.Camera.central_cylindrical_range_u_min`. ^rst-d9cb41237fc9c64d

Reference anchor: `bpy.types.Camera.central_cylindrical_range_u_max`. ^rst-5e70772f999e2b0f

**Longitude Min, Max**
Limits of the horizontal field of view. A range from -180° to 180° covers a full panorama.

Reference anchor: `bpy.types.Camera.central_cylindrical_radius`. ^rst-e283de909934a52c

**Cylinder Radius**
Radius of the cylinder, which determines the vertical field of view together with the height limits. A
radius of 1 with heights from -1 to 1 gives a vertical field of view of 90°.

The poles cannot be included at a finite cylinder height.

### Equiangular Cubemap Face

Section anchor. ^rst-55cfe996f90b8953

Improves on *Equirectangular* by providing a more uniform distribution of rendered pixel of the spherical environment.
This results in an image that has little variation in visual resolution for the entire spherical projection.
This is in contrast to *Equirectangular* which can lose detail in the poles of the image.
This is also in contrast to cube map projections which lose detail near the edges of each face.

This panorama type is great for virtual reality use cases
where providing as much visual detail for a limited resolution is important.

A limitation over *Equirectangular* is that this method does not have longitude or latitude limits.

### Fisheye

Section anchor. ^rst-223c645419c10329

Fisheye lenses are typically wide angle lenses with strong distortion,
useful for creating panoramic images for e.g. dome projection, or as an artistic effect.

The *Fisheye Equisolid* lens will best match real cameras.
It provides a lens focal length and field of view angle,
and will also take the sensor dimensions into account.

The *Fisheye Equidistant* lens does not correspond to any real lens model;
it will give a circular fisheye that does not take any sensor information into account
but rather uses the whole sensor. This is a good lens for full-dome projections.

Reference anchor: `bpy.types.Camera.fisheye_lens`. ^rst-5742b3f550f5fb4b

**Lens**
Lens focal length in millimeters.

Reference anchor: `bpy.types.Camera.fisheye_fov`. ^rst-a6b9d96fec736a20

**Field of View**
Field of view angle, going to 360 and more to capture the whole environment.

### Fisheye Lens Polynomial

Section anchor. ^rst-1a2f4227c1a14640

Match a real world camera by specifying the coordinates of a 4th degree polynomial.

The projection works as follows.
Pixels in the image are mapped to positions $(x, y)$ on the camera sensor in mm.
A position on the sensor is mapped to a direction with spherical coordinates
$(1, \theta, \phi)$ in radians as follows:

$$

& r = \sqrt{x^2 + y^2}\\
& \theta = k_0 + k_1 r + k_2 r^2 + k_3 r^3 + k_4 r^4\\
& \phi = acos(x/r)

$$
Incoming light from this direction is then projected onto the corresponding pixel.

This can be used to model both fisheye and perspective cameras.

### Mirror Ball

Section anchor. ^rst-f41e8401468251ae

Render as if taking a photo of a reflective mirror ball.
This can be useful in rare cases to compare with a similar photo taken to capture an environment.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/object_settings/cameras.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/object_settings/cameras.html)

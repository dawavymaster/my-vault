---
title: "Principled BSDF"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/principled.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/principled.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/principled.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeBsdfPrincipled`. ^rst-4b3a0d2154a85dd4

# Principled BSDF

Section anchor. ^rst-d4f4576cb27b10e8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeBsdfPrincipled.webp).
> Figure option: :align: right
> Figure option: :alt: Principled BSDF node.
The *Principled* BSDF (Bidirectional Scattering Distribution Function)
that combines multiple layers into a single easy to use node.
It can model a wide variety of materials.

It is based on the OpenPBR Surface shading model, and provides parameters
compatible with similar PBR shaders found in other software,
such as the Disney and Standard Surface models.
Image textures painted or baked from software like Substance Painter
may be directly linked to the corresponding input in this shader.

## Layers

Section anchor. ^rst-a52dd6a0f3bef604

The base layer is a mix between metal, diffuse, subsurface, and transmission components.
Most materials will use one of these components, though it is possible to smoothly mix
between them.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_principled_layers.svg).
The metal component is opaque and only reflect lights. Diffuse is fully opaque, while
subsurface also involves light scattering just below the surface. Both diffuse and
subsurface sit below a specular layer. The transmission component includes both
specular reflection and refraction.

An optional thin film layer sits on top of metal, transmission and specular component,
to create iridescent effect.

On top of all base layers there is an optional glossy coat. And finally the sheen layer
sits on top of all other layers, to add fuzz or dust.

Light emission can also be added. Light emits from below the coat and sheen layers,
to model for example emissive displays with a coat or dust.

### Thin Wall Mode

Section anchor. ^rst-ae54ca08baa24b45

When the [Thin Wall](principled.md#^rst-0790a58f23abde03) Boolean is enabled,
the surface is switched to thin-walled mode.
In this mode the surface is a slab with its layers mirrored around the base,
and the thickness is assumed to be zero.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_principled_thin_layers.svg).
**Note**
- The [Subsurface Radius](principled.md#^rst-661b8be32653aacc),
[Subsurface Scale](principled.md#^rst-b671e3dd7a1f2087)
and [Subsurface Method](principled.md#^rst-5cd732b8d99e7adb)
inputs are irrelevant in thin-walled mode.
- When using thin-walled mode in EEVEE, the [Thickness](../../eevee/material_settings.md#^rst-3e908b3e0a68a5de)
should be set to 0, and the [Thickness Mode](../../eevee/material_settings.md#^rst-9c31faf67dd0f90c) should be set to Slab.

## Inputs

Section anchor. ^rst-01b54016806ac1b9

**Base Color**
Overall color of the material used for diffuse, subsurface, metal and transmission.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-base-color.webp).
> Figure option: :align: center
Same base color for multiple materials types

**Roughness**
Specifies microfacet roughness of the surface for specular reflection and transmission.
A value of 0.0 gives a perfectly sharp reflection, while 1.0 gives a diffuse reflection.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-roughness.webp).
> Figure option: :align: center
Roughness from 0.0 to 1.0

**Metallic**
Blends between a dielectric and metallic material model.
At 0.0 the material consists of a diffuse or transmissive base layer, with a specular reflection layer on top.
A value of 1.0 gives a fully specular reflection tinted with the base color,
without diffuse reflection or transmission.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-metallic.webp).
> Figure option: :align: center
Metallic from 0.0 to 1.0

**IOR**
Index of refraction ([IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91)) for specular reflection and transmission.
For most materials, the IOR is between 1.0 (vacuum and air) and 4.0 (germanium).
The default value of 1.5 is a good approximation for glass.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-ior.webp).
> Figure option: :align: center
IOR from 1.0 to 2.0

**Alpha**
Controls the transparency of the surface, with 1.0 fully opaque.
Usually linked to the Alpha output of an Image Texture node.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-alpha.webp).
> Figure option: :align: center
Alpha from 0.0 to 1.0

Reference anchor: `bpy.types.ShaderNodePrincipled.thinWall`. ^rst-0790a58f23abde03

**Thin Wall**
Switch the surface to thin-walled mode. Useful for modeling thin structures,
such as papers, leaves, and window sheets.

**Table — structured rows**
Table option: :widths: auto
Table option: :align: center
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled_thin_subsurface.webp).
> Figure option: :width: 768px
Subsurface Weight = 1, Anisotropy from -0.7 to 0.7

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled_thin_glass.webp).
> Figure option: :width: 512px
Transmission = 1, Thin Wall off and on

**Normal**
Controls the normals of the base layers.

### Diffuse

Section anchor. ^rst-ea6f9b38b293ae91

**Roughness **Cycles Only****
Surface roughness; 0.0 gives standard Lambertian reflection, higher values activate the Oren-Nayar BSDF.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-diffuse-roughness.webp).
> Figure option: :align: center
Roughness from 0.0 to 1.0

### Subsurface

Section anchor. ^rst-ce36431d762f7850

[Subsurface Scattering](../../../glossary/index.md#^rst-cf30243e6a824ea6) is used to render materials such as skin, milk and wax.
Light scatters below the surface to create a soft appearance.

Reference anchor: `bpy.types.ShaderNodePrincipled.Subsurface.Method`. ^rst-5cd732b8d99e7adb

**Method**
Rendering method to simulate [Subsurface Scattering](../../../glossary/index.md#^rst-cf30243e6a824ea6).

**:Christensen-Burley:**
An approximation to physically-based volume scattering.
This method is less accurate than *Random Walk* however,
in some situations this method will resolve noise faster.
- :Random Walk: **Cycles Only**
Provides accurate results for thin and curved objects.
Random Walk uses true volumetric scattering inside the mesh,
which means that it works best for closed meshes.
Overlapping faces and holes in the mesh can cause problems.
- :Random Walk (Skin): **Cycles Only**
Random walk method optimized for skin rendering. The radius
is automatically adjusted based on the color texture, and
the subsurface entry direction uses a mix of diffuse and
specular transmission with custom [IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91). This tends to retain
greater surface detail and color and matches measured skin
more closely.
- :Random Walk (Legacy): **Cycles Only**
The same as Random Walk, but uses a different mapping from albedo to
scattering parameters. Will be deleted in the future.

**Weight**
Blend between diffuse surface and subsurface scattering.
Typically should be zero or one (either fully diffuse or subsurface).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-subsurface-weight.webp).
> Figure option: :align: center
Weight from 0.0 to 1.0

Reference anchor: `bpy.types.ShaderNodePrincipled.Subsurface.Radius`. ^rst-661b8be32653aacc

**Radius**
Average distance that light scatters below the surface.
Higher radius gives a softer appearance, as light bleeds into shadows and through the object.
The scattering distance is specified separately for the RGB channels,
to render materials such as skin where red light scatters deeper.
The X, Y and Z values are mapped to the R, G and B values, respectively.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-subsurface-radius.webp).
> Figure option: :align: center
Radius from white to red

Reference anchor: `bpy.types.ShaderNodePrincipled.Subsurface.Scale`. ^rst-b671e3dd7a1f2087

**Scale**
Scale applied to the radius.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-subsurface-scale.webp).
> Figure option: :align: center
Scale from 0 cm to 50 cm

**IOR **Cycles Only****
Index of refraction ([IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91)) used for rays that enter the subsurface component. This may be set to
a different value than the global IOR to simulate different layers of skin.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-subsurface-ior.webp).
> Figure option: :align: center
IOR from 1.0 to 2.0

**Anisotropy **Cycles Only****
Directionality of volume scattering within the subsurface medium. Zero scatters uniformly
in all directions, positive values scatter more in the forward direction, and negative
values scatter more backwards.
For example, skin has been measured to have an anisotropy of 0.8.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-subsurface-anisotropy.webp).
> Figure option: :align: center
Anisotropy from -0.9 to 0.9

### Specular

Section anchor. ^rst-5eec430a616f7e4b

Controls for both the metallic component and specular layer on top of diffuse and subsurface.

**Distribution**
Microfacet distribution to use.

**:GGX:**
A method that is faster than *Multiple-scattering GGX* but is less physically accurate.
**:Multiscatter GGX:**
Takes multiple scattering events between microfacets into account.
This gives more energy conserving results,
which would otherwise be visible as excessive darkening.

**IOR Level**
Adjustment to the [IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91) to increase or decrease intensity of the specular layer.
0.5 means no adjustment, 0 removes all reflections, 1 doubles them at normal incidence.

This input is designed for conveniently texturing the IOR and amount of specular
reflection.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-specular-ior-level.webp).
> Figure option: :align: center
IOR level from 0.0 to 1.0

**Tint**
Color tint for specular and metallic reflection.

For non-metallic tints provides artistic control over the color specular reflections at normal incidence,
while grazing reflections remain white. In reality non-metallic specular reflection is fully white.

For metallic materials tints the edges to simulate complex IOR as found in materials such as gold or copper.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-specular-tint.webp).
> Figure option: :align: center
Tint from white to orange

**Anisotropy **Cycles Only****
Amount of anisotropy for specular reflection and transmission.
Higher values give elongated highlights along the tangent direction;
negative values give highlights shaped perpendicular to the tangent direction.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-specular-anisotropic.webp).
> Figure option: :align: center
Anisotropy from 0.0 to 1.0 (Opaque)
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-transmission-anisotropic.webp).
> Figure option: :align: center
Anisotropy from 0.0 to 1.0 (Transmissive)

**Anisotropic Rotation **Cycles Only****
Rotates the direction of anisotropy, with 1.0 going full circle.

Compared to the *Glossy BSDF* node, the direction of highlight elongation
is rotated by 90°. Add 0.25 to the value to correct.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-specular-anisotropic-rotation.webp).
> Figure option: :align: center
Anisotropic rotation from 0.0 to 1.0

**Tangent**
Controls the tangent direction for anisotropy.

### Transmission

Section anchor. ^rst-ba0c980cf05b8daf

Transmission is used to render materials like glass and liquids, where the surface both
reflects light and transmits it into the interior of the object.

**Weight**
Mix between fully opaque surface at zero and fully transmissive at one.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-transmission-weight.webp).
> Figure option: :align: center
Weight from 0.0 to 1.0

**Dispersion Scale **Cycles Only****
Linearly scales the amount of dispersion, causing the light to be split in rainbow colors.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-transmission-dispersion.webp).
> Figure option: :align: center
IOR = 2.4, Dispersion Abbe Number = 20, Dispersion Scale from 0.0 to 1.0

**Dispersion Abbe Number **Cycles Only****
[Abbe number ](https://web.archive.org/web/20260825151347/https://www.rp-photonics.com/abbe_number.html)
of the material.
The amount of dispersion is roughly proportional to
$\frac{\mathrm{Dispersion\ Scale}}{\mathrm{Dispersion\ Abbe\ Number}}$,
so lower Abbe number (together with higher refractive index) gives stronger dispersion.

**Note**
Dispersion works via randomly sampling from visible wavelengths. To reduce the color noise,
higher amount of [Samples](../../cycles/render_settings/sampling.md#^rst-b48873def57e747e)
and higher value of [Indirect Light Clamping](../../cycles/render_settings/light_paths.md#^rst-bdd107e48adb0391)
are needed.

### Coat

Section anchor. ^rst-c6519914bfd1838c

Coat on top of the materials, to simulate for example a clearcoat, lacquer or car paint.

**Weight**
Controls the intensity of the coat layer, both the reflection and the tinting.
Typically should be zero or one for physically-based materials, but may be textured
to vary the amount of coating across the surface.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-coat-weight.webp).
> Figure option: :align: center
Weight from 0.0 to 1.0

**Roughness**
Roughness of the coat layer.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-coat-roughness.webp).
> Figure option: :align: center
Roughness from 0.0 to 1.0

**IOR**
Index of refraction ([IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91)) of the coat layer.
Affects its reflectivity as well as the falloff of coat tinting.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-coat-ior.webp).
> Figure option: :align: center
IOR from 1.0 to 2.0

**Tint**
Adds a colored tint to the coat layer by modeling absorption in the layer.
Saturation increases at shallower angles, as the light travels farther
through the medium, depending on the IOR.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-coat-tint.webp).
> Figure option: :align: center
Tint from white to blue

**Normal**
Controls the normals of the *Coat* layer, for example to add a smooth coating on a rough surface.

### Sheen

Section anchor. ^rst-4cbaf8af2d73c2b5

Sheen simulates very small fibers on the surface.
For cloth this adds a soft velvet like reflection near edges.
It can also be used to simulate dust on arbitrary materials.

**Weight**
Controls the intensity of the sheen layer.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-sheen-weight.webp).
> Figure option: :align: center
Weight from 0.0 to 1.0

**Roughness**
Roughness of the sheen reflection.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-sheen-roughness.webp).
> Figure option: :align: center
Roughness from 0.0 to 1.0

**Tint**
The color of the sheen reflection.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-sheen-tint.webp).
> Figure option: :align: center
Tint from white to green.

### Emission

Section anchor. ^rst-9097a4c621ab2d66

Light emission from the surface.

**Color**
Color of light emission from the surface.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-emission-color.webp).
> Figure option: :align: center
Emission color variations

**Strength**
Strength of the emitted light. A value of 1.0 ensures that the object
in the image has the exact same color as the *Emission Color*, i.e. make it 'shadeless'.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-emission-strength.webp).
> Figure option: :align: center
Strength from 0.0 to 10.0

### Thin Film **Cycles Only**

Section anchor. ^rst-5b2b96a8cd1bc947

Thin Film simulates the effect of interference in a thin film sitting on top of the material.
This causes the specular reflection to be colored in a way which strongly depends on the view
angle as well as the film thickness and the index of refraction ([IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91)) of the film and
the material itself.

This effect is commonly seen on e.g. oil films, soap bubbles or glass coatings. While its
influence is more obvious in specular highlights, it also affects transmission.

**Thickness**
The thickness of the film in nanometers. A value of 0 disables the simulation.
The interference effect is strongest between roughly 100 and 1000 nanometers, since this is
near the wavelengths of visible light.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-thin-film-thickness.webp).
> Figure option: :align: center
Thickness from 400 to 800 nanometers

**IOR**
Index of refraction ([IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91)) of the thin film.
The common range for this value is between 1.0 (vacuum and air) and roughly 2.0,
though some materials can reach higher values.
The default value of 1.33 is a good approximation for water.
Note that when the value is set to 1.0 or to the main IOR of the material, the thin film
effect disappears since the film optically blends into the air or the material.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_principled-thin-film-ior.webp).
> Figure option: :align: center
IOR from 1.0 to 1.5

## Outputs

Section anchor. ^rst-e1593fb32b8db608

**BSDF**
Standard shader output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/principled.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/principled.html)

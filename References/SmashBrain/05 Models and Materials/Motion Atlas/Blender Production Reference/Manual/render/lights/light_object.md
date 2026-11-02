---
title: "Light Objects"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/lights/light_object.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/lights/light_object.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/lights/light_object.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.Light`. ^rst-f8dd18b82e033cdd

# Light Objects

Section anchor. ^rst-c70c3c9fd4476af8

**UI reference**
:Panel:     **Properties → Object Data**
and **Shader Editor → Sidebar → Options**

## Common Settings

Section anchor. ^rst-fbcfe624eed4dd17

Reference anchor: `bpy.types.Light.type`. ^rst-90e4e0cf3f79c333

**Type**
Defines the type of light.

Reference anchor: `bpy.types.Light.use_temperature`. ^rst-629ab93fd4b70bde

Reference anchor: `bpy.types.Light.temperature`. ^rst-b98ffe4ebfbc56a8

**Temperature**
Blackbody temperature in Kelvin, for natural light emission colors.

Reference anchor: `bpy.types.Light.color`. ^rst-cd5dead8cc05a15a

**Color**
Color tint of the emitted light.

Reference anchor: `bpy.types.Light.exposure`. ^rst-a1dbfeab0655e02a

**Exposure**
Multiply the light intensity by $2^{exposure}$.
This makes it easy to control a large range of intensities with a single slider.

Reference anchor: `bpy.types.Light.normalize`. ^rst-15a79ece1efd3ad2

**Normalize**
By default, the total power of the light remains the same when the light size and shape changes.
By disabling this option, more light will be emitted when making the light bigger.

## Renderer Settings

Section anchor. ^rst-386f7c10c51bac07

- [EEVEE specific settings](../eevee/light_settings.md)
- [Cycles specific settings](../cycles/light_settings.md)

Reference anchor: `bpy.types.PointLight`. ^rst-c711c9e85ac38761

## Point Light

Section anchor. ^rst-6ad49ea7e71d08b9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_lights_light-object_viewport.png).
> Figure option: :align: right
> Figure option: :width: 260px
Point light.

The point light is an omnidirectional point of light,
that is, a point radiating the same amount of light in all directions.
It's visualized by a plain, circled dot.
Being a point light source, the direction of the light hitting an object's surface
is determined by the line joining the light and the point on the surface of the object itself.
It can be used as simple model of e.g. a light bulb.

Light intensity/energy decays based on (among other variables)
distance from the point light to the object. In other words,
surfaces that are further away will be rendered darker.

Reference anchor: `bpy.types.PointLight.energy`. ^rst-03c4e4f67b596f4a

**Power**
Power of the light. Higher values increase the intensity of the light.
Negative values can be set, but should be avoided for predictable and physically based result.

Reference anchor: `bpy.types.PointLight.shadow_soft_size`. ^rst-480a49d54ca196e8

**Radius**
When larger than zero, light will be emitted from a spherical surfaces with the specified radius.
Lights with larger size have softer shadows and specular highlights, and they will also appear dimmer
because their power is distributed over a larger area.

Reference anchor: `bpy.types.PointLight.use_soft_falloff`. ^rst-6e7ba3f4e208554d

**Soft Falloff**
Apply falloff to avoid sharp edges when the light geometry intersects with other objects.

Reference anchor: `bpy.types.SpotLight`. ^rst-e2275e9e09b5f9e2

## Spot Light

Section anchor. ^rst-90cb2eebb30f56ea

A spot light emits a cone-shaped beam of light from the tip of the cone,
in a given direction.

Reference anchor: `bpy.types.SpotLight.energy`. ^rst-3a20976e482ba55e

**Power**
Power of the light. Higher values increase the intensity of the light.
Negative values can be set, but should be avoided for predictable and physically based result.

Reference anchor: `bpy.types.SpotLight.shadow_soft_size`. ^rst-1e8997e722d1c243

**Radius**
When larger than zero, light will be emitted from a spherical surfaces with the specified radius.
Lights with larger size have softer shadows and specular highlights.

Reference anchor: `bpy.types.SpotLight.use_soft_falloff`. ^rst-37d46cbbae14f8db

**Soft Falloff**
Apply falloff to avoid sharp edges when the light geometry intersects with other objects.

### Beam Shape

Section anchor. ^rst-21ba86cf9b9d8753

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_lights_light-object_terms.png).
> Figure option: :width: 610px
Changing the spot options also changes the appearance of the spotlight as displayed in the 3D Viewport.

Reference anchor: `bpy.types.SpotLight.spot_size`. ^rst-71299b15e60d7a08

**Angle**
The size of the outer cone of a spot light, which determines how wide the light spreads.
A smaller angle produces a narrow, focused beam, while a larger angle results in a wider,
softer illumination area.

This value represents the angle at the top of the light cone in degrees,
and can range from **1.0°** (narrow beam) to **180.0°** (very wide beam).

**Table: Changing the spot *Angle* option — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_lights_light-object_size45.png).
> Figure option: :width: 320px
Angle: 45°

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_lights_light-object_size60.png).
> Figure option: :width: 320px
Angle: 60°

Reference anchor: `bpy.types.SpotLight.spot_blend`. ^rst-402f64ddbb7e19ab

**Blend**
The *Blend* slider controls the inner cone of the spot.
The *Blend* value can be between (0.0 to 1.0).
The value is proportional and represents that amount of space that the inner cone should
occupy inside the outer cone *Size*.

The inner cone boundary line indicates the point at which light from the spot will start to blur/soften;
before this point its light will mostly be full strength.
The larger the value of *Blend* the more blurred/soft the edges of the spotlight will be,
and the smaller the inner cone's circular area will be (as it starts to blur/soften earlier).

To make the spot have a sharper falloff rate and therefore less blurred/soft edges,
decrease the value of *Blend*.
Setting *Blend* to 0.0 results in very sharp spotlight edges, without any transition between light and shadow.

The falloff rate of the spot light is a ratio between the *Blend* and *Size* values;
the larger the circular gap between the two, the more gradual the light fades between *Blend* and *Size*.

*Blend* and *Size* only control the spot light cone's aperture and softness ("radial" falloff);
they do not control the shadow's softness as shown below.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_lights_light-object_shadow-spotlight.png).
> Figure option: :width: 400px
Render showing the soft edge spotlighted area and the sharp/hard object shadow.

Notice in the picture above that the object's shadow is sharp as a result of the ray tracing,
whereas the spotlight edges are soft.
If you want other items to cast soft shadows within the spot area, you will need to alter other shadow settings.

Reference anchor: `bpy.types.SpotLight.show_cone`. ^rst-01cfeafc2884d51b

**Show Cone**
Displays a transparent cone in 3D Viewport to visualize which objects are contained in it.

Reference anchor: `bpy.types.AreaLight`. ^rst-da7b5ad7c5da7107

## Area Light

Section anchor. ^rst-3653d89d52311ebd

The area light simulates light originating from a surface (or surface-like) emitter.
For example, a TV screen, office neon lights, a window,
or a cloudy sky are just a few types of area light. The area light produces shadows with
soft borders by sampling a light along a grid the size of which is defined by the user.
This is in direct contrast to point-like artificial lights which produce sharp borders.

Reference anchor: `bpy.types.AreaLight.energy`. ^rst-2fdc29ba544ce504

**Power**
Power of the light. Higher values increase the intensity of the light.
Negative values can be set, but should be avoided for predictable and physically based result.

Reference anchor: `bpy.types.AreaLight.shape`. ^rst-b06c2858ba9bc730

**Shape**
Shape of the light.

**:Rectangle:**
The shape of the light can be represented as a rectangle and changed with the "X" and "Y" values.
**:Square:**
The shape of the light can be represented as a square and changed with the *Size* property.
**:Disk:**
The shape of the light can be represented as a disk and changed with the *Size* property.
**:Ellipse:**
The shape of the light can be represented as an ellipse and changed with the X and Y values.

**Tip**
Choosing the appropriate shape for your area light will enhance the believability of your scene.
For example, you may have an indoor scene and would like to simulate light entering through a window.
You could place a *Rectangular* area light in a window (vertical) or from neon lights (horizontal)
with proper ratio for *Size X* and *Size Y*. For the simulation of the light emitted by
a TV screen, a vertical *Square* area light would be better in most cases.

Reference anchor: `bpy.types.AreaLight.size`. ^rst-b11f96447ab9300f

**Size / Size X / Size Y**
Dimensions for the *Square* or *Rectangle*.

Reference anchor: `bpy.types.SunLight`. ^rst-88b34bed44e94e16

## Sun Light

Section anchor. ^rst-c354a731dae87287

A sun light provides light of constant intensity emitted in a single direction from infinitely far away.
It can be very handy for a uniform clear daylight open-space illumination. In the 3D Viewport,
the sun light is represented by an encircled black dot with rays emitting from it,
plus a dashed line indicating the direction of the light.

**Note**
This direction can be changed by rotating the sun light, like any other object,
but because the light is emitted from a location considered infinitely far away,
the location of a sun light does not affect the rendered result.

Reference anchor: `bpy.types.SunLight.energy`. ^rst-2f8aa4d3723b4768

**Strength**
Strength of the lights. See more details at [Power of Lights](light_object.md#^rst-607f41d3b0e1a975).

Reference anchor: `bpy.types.SunLight.angle`. ^rst-e97f11f4ccd6e59b

**Angle**
The size of the sun light according to its
[angular diameter ](https://en.wikipedia.org/wiki/Angular_diameter#Use_in_astronomy)
as seen from earth.

## Power of Lights

Section anchor. ^rst-607f41d3b0e1a975

When Normalize is enabled, the power of sun lights is specified in Watts per square meter.
The power of point lights, spot lights, and area lights is specified in Watts.

But this is not the electrical Watts that consumer light bulbs are rated at.
It is [Radiant Flux or Radiant Power ](https://en.wikipedia.org/wiki/Radiant_flux) which is also measured in Watts.
It is the energy radiated from the light in the form of visible light.

If you want to set the power to real world values, you have to convert the wattage of consumer bulbs
or LED (Light-Emitting Diode) lights to radiant flux, but it is not a straightforward process.
The wattage of bulbs means the electrical power required to power them. LED lights have
a "Watt equivalent" which is neither the electrical power they require nor the amount of light they put out.
Some consumer lights specify [lumens or luminous flux ](https://en.wikipedia.org/wiki/Lumen_%28unit%29)
which is the radiant flux weighted with the wavelengths perceived by the human eye.

To save you from doing the conversion, here is a table of typical power values for point, spot, and area lights:

========================  =========   ======================
Real world light          Power       Suggested Light Type
========================  =========   ======================
Candle                    0.05 W      Point
800 lm LED bulb           2.1 W       Point
1000 lm light bulb        2.9 W       Point
1500 lm PAR38 floodlight  4 W         Area, Disk
2500 lm fluorescent tube  4.5 W       Area, Rectangle
5000 lm car headlight     22 W        Spot, size 125 degrees
========================  =========   ======================

And a table of typical Strength values for sun lights:

============  =====================
Sun type      Strength
============  =====================
Clear sky     1000 W/m\ <sup>2</sup>
Cloudy sky    500 W/m\ <sup>2</sup>
Overcast sky  200 W/m\ <sup>2</sup>
Moonlight     0.001 W/m\ <sup>2</sup>
============  =====================

These values will produce much brighter or dimmer lights than you would expect,
because our eyes adapt while a render engine does not. So to compensate,
adjust the *Exposure* in **Render → Film**.

To get realistic results, remember to also set the light size and color to realistic values.
The color of your lights will also influence how bright they appear to the human visual system.
If you leave the power unchanged, a green light will seem the brightest, red darker and blue the darkest.
Thus you might want to manually compensate for these perceived differences.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/lights/light_object.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/lights/light_object.html)

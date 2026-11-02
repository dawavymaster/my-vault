---
title: "Lights"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/preferences/lights.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/lights.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/lights.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.ops.preferences.studiolight`. ^rst-6667bc9cf3e71391

# Lights

Section anchor. ^rst-3b2653728c458fd5

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_preferences_section_lights.webp).
Blender Preferences Lights section.

Reference anchor: `prefs-lights-studio`. ^rst-527ae6725d497113

## Studio Lights

Section anchor. ^rst-d17daee9c2cdeb9e

Studio Lights are used to illuminate the 3D Viewport during *Solid View* and will not be rendered.
Unlike lights in the scene, the lighting direction follows the viewport orientation.

Reference anchor: `bpy.types.UserSolidLight`. ^rst-41c473268c65c5cd

### Editor

Section anchor. ^rst-047833ba00a79cd2

Reference anchor: `bpy.types.PreferencesSystem.use_studio_light_edit`. ^rst-d782f37e5d299fc1

Reference anchor: `bpy.ops.preferences.studiolight_new`. ^rst-928bd8cc55b2bfd9

There are up to four virtual light sources.

The Light toggles allow you to enable or disable individual lights.
At least one of the four lights must remain enabled for the 3D Viewport.
The lights are equal, except for their direction and color.
You can control the direction of the lights, as well as their diffuse and specular colors.

Reference anchor: `bpy.types.UserSolidLight.use`. ^rst-a368dce1fd5e1334

**Use Light**
Toggles the specific light.

Reference anchor: `bpy.types.UserSolidLight.diffuse_color`. ^rst-a1ec47887eb8d1b7

**Diffuse**
This is the constant color of the light.

Reference anchor: `bpy.types.UserSolidLight.specular_color`. ^rst-d6d7752b2569bd0d

**Specular**
This is the highlight color of the light.

Reference anchor: `bpy.types.UserSolidLight.smooth`. ^rst-6d127ff0495a35ec

**Smooth**
Smooth the shading from this light.

*This has the effect of lighting to be less direct.*

Reference anchor: `bpy.types.UserSolidLight.direction`. ^rst-899cbc8cdd30655d

**Direction**
The direction of the light, (see [ui-direction-button](../../interface/controls/buttons/buttons.md#^rst-7a10a236e264bd8e)).

The direction of the light will be the same as shown at the sphere surface.

Reference anchor: `bpy.types.PreferencesSystem.light_ambient`. ^rst-b2f6c991f80df041

**Ambient Color**
The color of unlit areas.

Reference anchor: `prefs-lights-matcaps`. ^rst-47075c84850709f3

## MatCaps

Section anchor. ^rst-751163674596d1b5

This panel manages [MatCap](../../glossary/index.md#^rst-dc0dba05144d06fd) image files
which can be used to light the view when [MatCap](../../render/workbench/lighting.md#^rst-c1c0dbfb780fe140) shading is enabled.

Two kinds of images are supported for MatCaps. Regular image files and
multilayered OpenEXR files. When using multilayered OpenEXR files,
the layer named "diffuse" will be used as a diffuse pass, the layer named "specular"
will be used as a specular pass. Regular images will be handled as "diffuse" and
will not support specular highlighting.

The diffuse pass is multiplied with the base color of the objects and the specular pass is added on top.
MatCaps, that only have a diffuse pass tend to look very metallic,
with a separate specular pass it is possible to simulate a wider variety of materials.

## HDRIs

Section anchor. ^rst-71c5d8186e7d09db

This panel manages [HDRI](../../glossary/index.md#^rst-186e99a34e2c9d72) image files
which can be used to light the view when [Material Preview](../3dview/display/shading.md#^rst-ea7f49a96520f10d) or
[Rendered](../3dview/display/shading.md#^rst-a6f37e4aaaa32b59) shading is enabled.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/preferences/lights.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/preferences/lights.html)

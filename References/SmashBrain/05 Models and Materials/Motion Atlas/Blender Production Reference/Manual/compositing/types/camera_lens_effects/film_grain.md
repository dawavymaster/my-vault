---
title: "Film Grain Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/camera_lens_effects/film_grain.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/film_grain.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/film_grain.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Film Grain
# Film Grain Node

Section anchor. ^rst-88c95876924f3f89

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeFilmGrain.webp).
> Figure option: :align: right
> Figure option: :alt: Film Grain node.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/film_grain.rst#L11).

The *Film Grain* simulates the appearance of photographic film by
adding realistic grain and subtle optical characteristics to an image.

Several presets are provided to emulate the look of different film gauges
and stocks, while custom controls allow fine adjustment of the grain characteristics.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/film_grain.rst#L19).

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Image**
Standard color input.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/film_grain.rst#L27).

**Factor**
Blends the generated film grain with the input image.

A value of zero disables the effect, while one applies the full effect.

**Preset**
Selects a predefined film profile.

**:8 mm Caffenol:**
Homemade Caffenol-processed film with heavy grain, high contrast,
and an uneven appearance.
**:8 mm Home Movie:**
Large luminance grain with reduced sharpness and contrast.
**:Super 8 mm:**
Large animated grain with a pronounced texture.
**:16 mm Broadcast:**
Moderate grain with good contrast, typical of broadcast film.
**:16 mm Indie Cinema:**
Soft overall appearance with dense, punchy midtone grain.
**:35 mm Portra 400:**
Fine, pleasant grain suitable for portrait photography.
**:Super 35 mm:**
Balanced grain typical of modern cinema film.
**:70 mm Cinema:**
Very fine, clean grain suitable for high-resolution cinema formats.
**:Custom:**
Enables manual control of the film characteristics.

**Animated**
Generates a different grain pattern every frame.

When disabled, the grain pattern remains fixed for the duration of the sequence.

### Custom Inputs
**Film Gauge**
Controls the simulated physical film size.

Smaller gauges produce larger, more visible grain, while larger gauges produce finer grain.

:8 mm: Largest grain.
:16 mm: Medium-large grain.
:35 mm: Fine grain.
:70 mm: Finest grain.

**Style**
Selects the overall grain response and optical characteristics.

**:Xpro Sharp:**
Simulates cross-processed film with increased sharpness and contrast.
**:Cinematic Gritty:**
Produces a coarse, high-contrast cinematic appearance.
**:Home Movie:**
Simulates consumer film with softer detail and heavier grain.
**:Studio Broadcast:**
Produces a cleaner, more neutral appearance.
**:Pro Photography:**
Fine photographic grain with balanced color response.
**:Cinematic Soft:**
Soft cinematic rendering with subtle grain.
**:Custom Style:**
Enables manual adjustment of all film characteristics.

### Custom Controls

Section anchor. ^rst-b9a10203021a5f47

Available when both *Preset* and *Style* are set to *Custom*.

**ISO**
Controls the simulated film sensitivity.

Higher ISO values produce stronger and coarser grain.

**Softness**
Simulates halation and optical softness around edges.

Higher values soften fine detail and introduce subtle bloom.

**Acutance**
Controls perceived edge sharpness.

Increasing this value enhances larger details and can produce a subtle
halo around high-contrast edges.

**Coarseness**
Controls the size and roughness of the grain structure.

**Patchiness**
Controls the uniformity of the grain distribution.

Higher values create uneven grain patterns and can introduce a subtle
flickering appearance when *Animated* is enabled.

**Saturation**
Controls the colorfulness of the grain.

**Luma Bias**
Controls how strongly grain responds to image brightness.

**Texture Scale**
Scales the size of the generated grain texture.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/film_grain.rst#L132).

## Outputs

Section anchor. ^rst-e365beedbe23ee5e

**Image**
The input image with the simulated film grain applied.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/camera_lens_effects/film_grain.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/camera_lens_effects/film_grain.html)

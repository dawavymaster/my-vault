---
title: MDN — WebGL by example
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c3855a427a9d01763390ad2f9f10fb8f945b40c5ef7083eb5f51ccf97c79aaac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 543
---

# MDN — WebGL by example

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [Basic scissoring](Web-API-WebGL_API-By_example-Basic_scissoring--845925090c.md) · [Boilerplate 1](Web-API-WebGL_API-By_example-Boilerplate_1--f481789062.md) · [Canvas size and WebGL](Web-API-WebGL_API-By_example-Canvas_size_and_WebGL--0a66d507ad.md) · [Clearing with colors](Web-API-WebGL_API-By_example-Clearing_with_colors--255a675e33.md) · [Color masking](Web-API-WebGL_API-By_example-Color_masking--f8a174c8b3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/by_example/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/by_example/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example)[MDN Next — Web/API/WebGL_API/By_example/Detect_WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example)

_WebGL by example_ is a series of live samples with short explanations that showcase WebGL concepts and capabilities.

The examples are sorted according to topic and level of difficulty, covering the WebGL rendering context, shader programming, textures, geometry, user interaction, and more.

## Examples by topic

The examples are sorted in order of increasing difficulty. But rather than just presenting them in a single long list, they are additionally divided into topics. Sometimes we revisit a topic several times, such as when needing to discuss it initially at a basic level, and later at intermediate and advanced levels.

Instead of trying to juggle shaders, geometry, and working with [GPU](https://developer.mozilla.org/en-US/docs/Glossary/GPU) memory, already in the first program, the examples here explore WebGL in an incremental way. We believe that it leads to a more effective learning experience and ultimately a deeper understanding of the underlying concepts.

Explanations about the examples are found in both the main text and in comments within the code. You should read all comments, because more advanced examples could not repeat comments about parts of the code that were previously explained.

### Getting to know the rendering context

- [Detect WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Detect_WebGL)
  - : This example demonstrates how to detect a [WebGL](https://developer.mozilla.org/en-US/docs/Glossary/WebGL) rendering context and reports the result to the user.
- [Clearing with colors](Web-API-WebGL_API-By_example-Clearing_with_colors--255a675e33.md)
  - : How to clear the rendering context with a solid color.
- [Clearing by clicking](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Clearing_by_clicking)
  - : How to combine user interaction with graphics operations. Clearing the rendering context with a random color when the user clicks.
- [Simple color animation](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Simple_color_animation)
  - : A very basic color animation, done by clearing the [WebGL](https://developer.mozilla.org/en-US/docs/Glossary/WebGL) drawing buffer with a different random color every second.
- [Color masking](Web-API-WebGL_API-By_example-Color_masking--f8a174c8b3.md)
  - : Modifying random colors by applying color masking and thus limiting the range of displayed colors to specific shades.
- [Basic scissoring](Web-API-WebGL_API-By_example-Basic_scissoring--845925090c.md)
  - : How to draw rectangles and squares with scissoring operations.
- [Canvas size and WebGL](Web-API-WebGL_API-By_example-Canvas_size_and_WebGL--0a66d507ad.md)
  - : The example explores the effect of setting (or not setting) the canvas size to its element size in [CSS](../glossary/Glossary-CSS--1deefa136a.md) pixels, as it appears in the browser window.
- [Boilerplate 1](Web-API-WebGL_API-By_example-Boilerplate_1--f481789062.md)
  - : The example describes repeated pieces of code that will be hidden from now on, as well as defining a JavaScript utility function to make WebGL initialization easier.
- [Scissor animation](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Scissor_animation)
  - : Some animation fun with scissoring and clearing operations.
- [Raining rectangles](Web-API-WebGL_API-By_example-Raining_rectangles--d6dfb80ed1.md)
  - : A game that demonstrates clearing with solid colors, scissoring, animation, and user interaction.

### Shader programming basics

- [Hello GLSL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Hello_GLSL)
  - : A very basic shader program that draws a solid color square.
- [Hello vertex attributes](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Hello_vertex_attributes)
  - : Combining shader programming and user interaction through vertex attributes.
- [Textures from code](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Textures_from_code)
  - : A demonstration of procedural texturing with fragment shaders.

### Miscellaneous advanced examples

- [Video textures](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example/Video_textures)
  - : This example demonstrates how to use video files as textures.

[MDN Next — Web/API/WebGL_API/By_example/Detect_WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/By_example)

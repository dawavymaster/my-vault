---
title: MDN — WebGL tutorial
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/Tutorial
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cffc70ce10bc1ef558056c0bd1e9d5ed4fc09e4c976085feb42297659ba9109e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 394
---

# MDN — WebGL tutorial

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Adding 2D content to a WebGL context](Web-API-WebGL_API-Tutorial-Adding_2D_content_to_a_WebGL_context--d93bb47c4e.md) · [Animating objects with WebGL](Web-API-WebGL_API-Tutorial-Animating_objects_with_WebGL--8646fe84c9.md) · [Animating textures in WebGL](Web-API-WebGL_API-Tutorial-Animating_textures_in_WebGL--dedbb4cb13.md) · [Creating 3D objects using WebGL](Web-API-WebGL_API-Tutorial-Creating_3D_objects_using_WebGL--5f6ef7352f.md) · [Getting started with WebGL](Web-API-WebGL_API-Tutorial-Getting_started_with_WebGL--192f2a8e1b.md) · [Lighting in WebGL](Web-API-WebGL_API-Tutorial-Lighting_in_WebGL--0d97b7c2b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/Tutorial) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/tutorial/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_api/tutorial/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/Tutorial)

This tutorial describes how to use the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element to draw WebGL graphics, starting with the basics. The examples provided should give you some clear ideas of what you can do with WebGL and will provide code snippets that may get you started in building your own content.

[WebGL](https://www.khronos.org/webgl/) enables web content to use an API based on [OpenGL ES](https://www.khronos.org/opengles/) 2.0 to perform 3D rendering in an HTML `<canvas>` in browsers that support it without the use of plug-ins. WebGL programs consist of control code written in JavaScript and special effects code (shader code) that is executed on a computer's Graphics Processing Unit (GPU). WebGL elements can be mixed with other HTML elements and composited with other parts of the page or page background.

## Before you start

Using the `<canvas>` element is not very difficult, but you do need a basic understanding of [HTML](../web-html/Web-HTML--861c0fcac6.md) and [JavaScript](../web-javascript/Web-JavaScript--814772e047.md). The `<canvas>` element and WebGL are not supported in some older browsers, but are supported in recent versions of all major browsers. In order to draw graphics on the canvas we use a JavaScript context object, which creates graphics on the fly.

## In this tutorial

- [Getting started with WebGL](Web-API-WebGL_API-Tutorial-Getting_started_with_WebGL--192f2a8e1b.md)
  - : How to set up a WebGL context.
- [Adding 2D content to a WebGL context](Web-API-WebGL_API-Tutorial-Adding_2D_content_to_a_WebGL_context--d93bb47c4e.md)
  - : How to render simple flat shapes using WebGL.
- [Using shaders to apply color in WebGL](Web-API-WebGL_API-Tutorial-Using_shaders_to_apply_color_in_WebGL--4bd13ade4e.md)
  - : Demonstrates how to add color to shapes using shaders.
- [Animating objects with WebGL](Web-API-WebGL_API-Tutorial-Animating_objects_with_WebGL--8646fe84c9.md)
  - : Shows how to rotate and translate objects to create simple animations.
- [Creating 3D objects using WebGL](Web-API-WebGL_API-Tutorial-Creating_3D_objects_using_WebGL--5f6ef7352f.md)
  - : Shows how to create and animate a 3D object (in this case, a cube).
- [Using textures in WebGL](Web-API-WebGL_API-Tutorial-Using_textures_in_WebGL--a6f8bdd733.md)
  - : Demonstrates how to map textures onto the faces of an object.
- [Lighting in WebGL](Web-API-WebGL_API-Tutorial-Lighting_in_WebGL--0d97b7c2b5.md)
  - : How to simulate lighting effects in your WebGL context.
- [Animating textures in WebGL](Web-API-WebGL_API-Tutorial-Animating_textures_in_WebGL--dedbb4cb13.md)
  - : Shows how to animate textures; in this case, by mapping an Ogg video onto the faces of a rotating cube.

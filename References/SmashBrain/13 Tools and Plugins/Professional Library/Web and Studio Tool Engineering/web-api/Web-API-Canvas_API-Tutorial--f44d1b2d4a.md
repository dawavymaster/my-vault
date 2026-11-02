---
title: MDN — Canvas tutorial
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 773841ef75745bf2080efd69ef70ec0841e23ae0e5568e67417edb77e26229b8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 366
---

# MDN — Canvas tutorial

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md) · [Canvas API](Web-API-Canvas_API--69725bfffc.md) · [Advanced animations](Web-API-Canvas_API-Tutorial-Advanced_animations--aadd898b25.md) · [Applying styles and colors](Web-API-Canvas_API-Tutorial-Applying_styles_and_colors--05746c1d8a.md) · [Basic animations](Web-API-Canvas_API-Tutorial-Basic_animations--79960d3544.md) · [Basic usage of canvas](Web-API-Canvas_API-Tutorial-Basic_usage--9e7d4f89de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvas_api/tutorial/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvas_api/tutorial/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Canvas API](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial)

This tutorial describes how to use the [**`<canvas>`**](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element to draw 2D graphics, starting with the basics. The examples provided should give you some clear ideas about what you can do with canvas, and will provide code snippets that may get you started in building your own content.

`<canvas>` is an [HTML](../web-html/Web-HTML--861c0fcac6.md) element which can be used to draw graphics via scripting (usually [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md)). This can, for instance, be used to draw graphs, combine photos, or create simple animations.

First introduced in WebKit by Apple for the macOS Dashboard, `<canvas>` has since been implemented in browsers. Today, all major browsers support it.

## Before you start

Using the `<canvas>` element is not very difficult, but you do need a basic understanding of [HTML](../web-html/Web-HTML--861c0fcac6.md) and [JavaScript](../web-javascript/Web-JavaScript--814772e047.md). The `<canvas>` element is not supported in some older browsers, but is supported in recent versions of all major browsers. The default size of the canvas is 300 pixels × 150 pixels (width × height). But custom sizes can be defined using the HTML `height` and `width` property. In order to draw graphics on the canvas we use a JavaScript context object, which creates graphics on the fly.

## In this tutorial

1. [Basic usage](Web-API-Canvas_API-Tutorial-Basic_usage--9e7d4f89de.md)
2. [Drawing shapes](Web-API-Canvas_API-Tutorial-Drawing_shapes--2eecaa9fd7.md)
3. [Applying styles and colors](Web-API-Canvas_API-Tutorial-Applying_styles_and_colors--05746c1d8a.md)
4. [Drawing text](Web-API-Canvas_API-Tutorial-Drawing_text--78ce47e210.md)
5. [Using images](Web-API-Canvas_API-Tutorial-Using_images--d6f6e31c49.md)
6. [Transformations](Web-API-Canvas_API-Tutorial-Transformations--ea78123f14.md)
7. [Compositing and clipping](Web-API-Canvas_API-Tutorial-Compositing--5a983c2bfd.md)
8. [Basic animations](Web-API-Canvas_API-Tutorial-Basic_animations--79960d3544.md)
9. [Advanced animations](Web-API-Canvas_API-Tutorial-Advanced_animations--aadd898b25.md)
10. [Pixel manipulation](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md)
11. [Optimizing the canvas](Web-API-Canvas_API-Tutorial-Optimizing_canvas--a9ed75c9bd.md)
12. [Finale](Web-API-Canvas_API-Tutorial-Finale--47c435d939.md)

## See also

- [Canvas topic page](Web-API-Canvas_API--69725bfffc.md)

[MDN Next — Web/API/Canvas_API/Tutorial/Basic_usage](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial)

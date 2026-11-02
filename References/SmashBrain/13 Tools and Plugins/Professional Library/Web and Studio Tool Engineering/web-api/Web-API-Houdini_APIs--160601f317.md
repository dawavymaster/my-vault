---
title: MDN — Houdini APIs
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Houdini_APIs
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9d8129b2f96eb561413a137a945e4071aee6d3f60d50d1af22daee3c5579f910
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 834
---

# MDN — Houdini APIs

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) · [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md) · [Using the CSS Painting API](Web-API-CSS_Painting_API-Guide--f54b6c1c01.md) · [CSS Properties and Values API](Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md) · [Using the CSS properties and values API](Web-API-CSS_Properties_and_Values_API-guide--f4f89675a7.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Houdini_APIs) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/houdini_apis/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/houdini_apis/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Houdini API](https://developer.mozilla.org/en-US/docs/Web/API/Houdini_APIs)

Houdini is a set of low-level APIs that exposes parts of the CSS engine,
giving developers the power to extend CSS by hooking into the styling and layout process of a browser's rendering engine.
Houdini is a group of APIs that give developers direct access to the [CSS Object Model](Web-API-CSS_Object_Model--bfdc281145.md) (CSSOM),
enabling developers to write code the browser can parse as CSS,
thereby creating new CSS features without waiting for them to be implemented natively in browsers.

## Advantages of Houdini

Houdini enables faster parse times than using JavaScript [HTMLElement.style](Web-API-HTMLElement-style--e3fa4f3b49.md) for style changes.
Browsers parse the CSSOM — including layout, paint, and composite processes —
before applying any style updates found in scripts.
In addition, layout, paint, and composite processes are repeated for JavaScript style updates.
Houdini code doesn't wait for that first rendering cycle to be complete.
Rather, it is included in that first cycle — creating renderable, understandable styles.
Houdini provides an object-based API for working with CSS values in JavaScript.

Houdini's [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) is a CSS Object Model with types and methods,
exposing values as JavaScript objects
making for more intuitive CSS manipulation than previous string based [HTMLElement.style](Web-API-HTMLElement-style--e3fa4f3b49.md) manipulations.
Every element and style sheet rule has a style map which is accessible via its [StylePropertyMap](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap).

A feature of CSS Houdini is the [Worklet](Web-API-Worklet--769d95ef3b.md).
With worklets, you can create modular CSS,
requiring a single line of JavaScript to import configurable components:
no pre-processors, post-processors or JavaScript frameworks needed.

```js
CSS.paintWorklet.addModule("css-component.js");
```

This added module contains [PaintWorkletGlobalScope.registerPaint](Web-API-PaintWorkletGlobalScope-registerPaint--7fabf4d66c.md) functions,
which register completely configurable worklets.

The CSS `paint()` function is an additional function supported by the [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) type.
It takes parameters that include the name of the worklet,
plus additional parameters needed by the worklet.
The worklet also has access to the element's custom properties:
they don't need to be passed as function arguments.

In the following example the `paint()` function is passed a worklet called `my-component`.

```css
li {
  background-image: paint(my-component, stroke, 10px);
  --highlights: blue;
  --theme: green;
}
```

> [!NOTE]
> With great power comes great responsibility!
> With Houdini you _could_ invent your own masonry, grid, or regions implementation,
> but doing so is not necessarily the best idea.
> The CSS Working group does a lot of work to ensure every feature is performant,
> handles all edge cases, and considers security, privacy, and accessibility.
> As you extend CSS with Houdini, make sure to keep these considerations in mind,
> and start small before moving on to more ambitious projects.

## The Houdini APIs

Below you can find links to the main reference pages covering the APIs that fall under the Houdini umbrella,
along with links to guides to help you if you need guidance in learning how to use them.

### CSS Properties and Values API

Defines an API for registering new CSS properties.
Properties registered using this API are provided with a parse syntax that defines a type,
inheritance behavior, and an initial value.

- [CSS Properties and Values API reference](Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md)
- [CSS Properties and Values API guide](Web-API-CSS_Properties_and_Values_API-guide--f4f89675a7.md)
- [Smarter custom properties with Houdini's new API](https://web.dev/articles/css-props-and-vals)

### CSS Typed OM

Converting CSSOM value strings into meaningfully typed JavaScript representations and back can incur a significant performance overhead.
The CSS Typed OM exposes CSS values as typed JavaScript objects to allow their performant manipulation.

- [CSS Typed OM reference](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
- [CSS Typed OM guide](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [Working with the new CSS Typed Object Model](https://developer.chrome.com/docs/css-ui/cssom)

### CSS Painting API

Developed to improve the extensibility of CSS,
the Painting API allows developers to write JavaScript functions that can draw directly into an element's background,
border, or content via the `paint()` CSS function.

- [CSS Painting API reference](Web-API-CSS_Painting_API--b1974a3ce8.md)
- [CSS Painting API guide](Web-API-CSS_Painting_API-Guide--f54b6c1c01.md)
- [CSS Paint API](https://developer.chrome.com/blog/paintapi/)
- [The CSS Paint API](https://css-tricks.com/the-css-paint-api/)
- [Simulating Drop Shadows with the CSS Paint API](https://css-tricks.com/simulating-drop-shadows-with-the-css-paint-api/)
- [CSS Paint API Being predictably random](https://jakearchibald.com/2020/css-paint-predictably-random/)

### Worklets

An API for running scripts in various stages of the rendering pipeline independent of the main JavaScript execution environment.
Worklets are conceptually similar to [Web Workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md),
and are called by and extend the rendering engine.

- [Worklets reference](Web-API-Worklet--769d95ef3b.md)

### CSS Layout API

Designed to improve the extensibility of CSS,
this API enables developers to write their own layout algorithms,
like masonry or line snapping.

_This API has some partial support in Chrome Canary. It is not yet documented on MDN._

### CSS Parser API

An API exposing the CSS parser more directly, for parsing arbitrary CSS-like languages into a mildly typed representation.

_This API is currently a proposal, and has no browser implementations or documentation on MDN._

- [Proposal](https://github.com/WICG/css-parser-api)

### Font Metrics API

An API exposing font metrics, giving access to typographic layout results.

_This API is currently a proposal, and has no browser implementations or documentation on MDN._

- [Proposal](https://github.com/w3c/css-houdini-drafts/blob/main/font-metrics-api/README.md)

## See also

- [A Practical Overview of CSS Houdini](https://www.smashingmagazine.com/2020/03/practical-overview-css-houdini/)
- [Smarter custom properties with Houdini's new API](https://web.dev/articles/css-props-and-vals)

---
title: 'MDN — Path2D: Path2D() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Path2D/Path2D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 44c4b29a2700bbd4925da998e0ad3310503353d36e6e49ad7cdf2ab0fd7c63f2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 228
---

# MDN — Path2D: Path2D() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Path2D](Web-API-Path2D--a278777724.md) · [Paths](../web-svg/Web-SVG-Tutorials-SVG_from_scratch-Paths--c54044873e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Path2D/Path2D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/path2d/path2d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/path2d/path2d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.Path2D.Path2D`

## Reference text

*[worker availability: see upstream page]*

The **`Path2D()`** constructor returns a newly instantiated `Path2D` object, optionally with another path as an argument (creates a copy), or optionally with a string consisting of [SVG path](../web-svg/Web-SVG-Tutorials-SVG_from_scratch-Paths--c54044873e.md) data.

## Syntax

```js-nolint
new Path2D()
new Path2D(path)
new Path2D(d)
```

### Parameters

- `path` *[optional]*
  - : When invoked with another `Path2D` object, a copy of the `path` argument is created.
- `d` *[optional]*
  - : When invoked with a string consisting of [SVG path](../web-svg/Web-SVG-Tutorials-SVG_from_scratch-Paths--c54044873e.md) data, a new path is created from that description.

## Examples

### Creating and copying paths

This example creates and copies a `Path2D` path. First, `path1` is a rectangular path. Then, we copy `path1` into `path2` and add a circle to it. Finally, we stroke `path2`, which contains both the rectangle and the circle. Note that `path1` remains unchanged, although we never draw it to the canvas. Its only purpose is to show how you can build up a complex path by building on existing paths.

```html
<canvas id="my-canvas"></canvas>
```

```js
const canvas = document.getElementById("my-canvas");
const ctx = canvas.getContext("2d");

const path1 = new Path2D();
path1.rect(10, 10, 100, 100);

const path2 = new Path2D(path1);
path2.moveTo(220, 60);
path2.arc(170, 60, 50, 0, 2 * Math.PI);

ctx.stroke(path2);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Path2D/Path2D)

### Using SVG paths

This example creates a `Path2D` path using [SVG path data](../web-svg/Web-SVG-Tutorials-SVG_from_scratch-Paths--c54044873e.md). The path will move to point (`M10 10`) and then move horizontally 80 points to the right (`h 80`), then 80 points down (`v 80`), then 80 points to the left (`h -80`), and then back to the start (`Z`).

```html
<canvas id="my-canvas"></canvas>
```

```js
const canvas = document.getElementById("my-canvas");
const ctx = canvas.getContext("2d");

const p = new Path2D("M10 10 h 80 v 80 h -80 Z");
ctx.fill(p);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Path2D/Path2D)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Path2D/Path2D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Path2D/Path2D)

## See also

- [Path2D](Web-API-Path2D--a278777724.md), the interface this constructor belongs to

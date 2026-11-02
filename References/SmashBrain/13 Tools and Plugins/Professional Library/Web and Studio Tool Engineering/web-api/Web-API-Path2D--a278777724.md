---
title: MDN — Path2D
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Path2D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fb32ef397b9b4333cb594de0b61843ef787f9da6ca2841e20d738ab65c33577e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 369
---

# MDN — Path2D

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: arc() method](Web-API-CanvasRenderingContext2D-arc--9841c31152.md) · [CanvasRenderingContext2D: arcTo() method](Web-API-CanvasRenderingContext2D-arcTo--e92030bcae.md) · [CanvasRenderingContext2D: bezierCurveTo() method](Web-API-CanvasRenderingContext2D-bezierCurveTo--a1b23ed052.md) · [CanvasRenderingContext2D: closePath() method](Web-API-CanvasRenderingContext2D-closePath--47f55892de.md) · [CanvasRenderingContext2D: ellipse() method](Web-API-CanvasRenderingContext2D-ellipse--9c4716252e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Path2D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/path2d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/path2d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Path2D`

## Reference text

*[worker availability: see upstream page]*

The **`Path2D`** interface of the Canvas 2D API is used to declare a path that can then be used on a [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) object. The [path methods](Web-API-CanvasRenderingContext2D--5eedd329b2.md) of the `CanvasRenderingContext2D` interface are also present on this interface, which gives you the convenience of being able to retain and replay your path whenever desired.

## Constructors

- [Path2D()](Web-API-Path2D-Path2D--3e62be7ce8.md)
  - : `Path2D` constructor. Creates a new `Path2D` object.

## Instance methods

- [Path2D.addPath()](https://developer.mozilla.org/en-US/docs/Web/API/Path2D/addPath)
  - : Adds a path to the current path.
- [Path2D.closePath()](Web-API-CanvasRenderingContext2D-closePath--47f55892de.md)
  - : Causes the point of the pen to move back to the start of the current sub-path. It tries to draw a straight line from the current point to the start. If the shape has already been closed or has only one point, this function does nothing.
- [Path2D.moveTo()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/moveTo)
  - : Moves the starting point of a new sub-path to the (`x, y`) coordinates.
- [Path2D.lineTo()](Web-API-CanvasRenderingContext2D-lineTo--1bd6c2f990.md)
  - : Connects the last point in the subpath to the (`x, y`) coordinates with a straight line.
- [Path2D.bezierCurveTo()](Web-API-CanvasRenderingContext2D-bezierCurveTo--a1b23ed052.md)
  - : Adds a cubic Bézier curve to the path. It requires three points. The first two points are control points and the third one is the end point. The starting point is the last point in the current path, which can be changed using `moveTo()` before creating the Bézier curve.
- [Path2D.quadraticCurveTo()](Web-API-CanvasRenderingContext2D-quadraticCurveTo--b09380bd19.md)
  - : Adds a quadratic Bézier curve to the current path.
- [Path2D.arc()](Web-API-CanvasRenderingContext2D-arc--9841c31152.md)
  - : Adds an arc to the path which is centered at (`x, y`) position with radius `r` starting at `startAngle` and ending at `endAngle` going in the given direction by `counterclockwise` (defaulting to clockwise).
- [Path2D.arcTo()](Web-API-CanvasRenderingContext2D-arcTo--e92030bcae.md)
  - : Adds a circular arc to the path with the given control points and radius, connected to the previous point by a straight line.
- [Path2D.ellipse()](Web-API-CanvasRenderingContext2D-ellipse--9c4716252e.md)
  - : Adds an elliptical arc to the path which is centered at (`x, y`) position with the radii `radiusX` and `radiusY` starting at `startAngle` and ending at `endAngle` going in the given direction by `counterclockwise` (defaulting to clockwise).
- [Path2D.rect()](Web-API-CanvasRenderingContext2D-rect--ace2dff780.md)
  - : Creates a path for a rectangle at position (`x, y`) with a size that is determined by `width` and `height`.
- [Path2D.roundRect()](Web-API-CanvasRenderingContext2D-roundRect--34f79958e6.md)
  - : Creates a path for a rounded rectangle at position (`x, y`) with a size that is determined by `width` and `height` and the radii of the circular arc to be used for the corners of the rectangle is determined by `radii`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Path2D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Path2D)

## See also

- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)

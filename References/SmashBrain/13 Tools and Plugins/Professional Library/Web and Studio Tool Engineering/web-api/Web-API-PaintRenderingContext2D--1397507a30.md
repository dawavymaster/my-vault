---
title: MDN — PaintRenderingContext2D
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaintRenderingContext2D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 35157c6530e46de8657f1bd7e3c313949c92ce453ed185d8dee52bd345d2b92d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1032
---

# MDN — PaintRenderingContext2D

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md) · [Using the CSS Painting API](Web-API-CSS_Painting_API-Guide--f54b6c1c01.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: arc() method](Web-API-CanvasRenderingContext2D-arc--9841c31152.md) · [CanvasRenderingContext2D: arcTo() method](Web-API-CanvasRenderingContext2D-arcTo--e92030bcae.md) · [CanvasRenderingContext2D: bezierCurveTo() method](Web-API-CanvasRenderingContext2D-bezierCurveTo--a1b23ed052.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaintRenderingContext2D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paintrenderingcontext2d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paintrenderingcontext2d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PaintRenderingContext2D`

## Reference text

The **`PaintRenderingContext2D`** interface of the [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md) is the API's rendering context for drawing to the bitmap. It implements a subset of the [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) API, with the following exceptions:

- It doesn't implement the [`CanvasImageData` pixel manipulation](Web-API-CanvasRenderingContext2D--5eedd329b2.md), [`CanvasUserInterface` focus](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawFocusIfNeeded), [`CanvasText` text drawing](Web-API-CanvasRenderingContext2D--5eedd329b2.md), or [`CanvasTextDrawingStyles` text style](Web-API-CanvasRenderingContext2D--5eedd329b2.md) interface methods.
- The output bitmap is the size of the object it is rendering to.
- The value `currentColor`, when used as a color, is treated as opaque black.

The interface is only available in [PaintWorkletGlobalScope](Web-API-PaintWorkletGlobalScope--2cab821491.md).

## Instance properties and methods

_The `PaintRenderingContext2D` implements a subset of the [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) API, with all properties and methods having the same usage as in `CanvasRenderingContext2D`_

### Context

- [CanvasRenderingContext2D.isContextLost()](Web-API-CanvasRenderingContext2D-isContextLost--2ad0d7e195.md)
  - : Returns `true` if the rendering context was lost.

### State

- [CanvasRenderingContext2D.save()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/save)
  - : Saves the current drawing style state using a stack so you can revert any change you make to it using `restore()`.
- [CanvasRenderingContext2D.restore()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/restore)
  - : Restores the drawing style state to the last element on the 'state stack' saved by `save()`.
- [CanvasRenderingContext2D.reset()](Web-API-CanvasRenderingContext2D-reset--ab803781de.md)
  - : Resets the current drawing style state to the default values.

### Transformations

- [CanvasRenderingContext2D.getTransform()](Web-API-CanvasRenderingContext2D-getTransform--700baaccca.md)
  - : Retrieves the current transformation matrix being applied to the context as a [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md).
- [CanvasRenderingContext2D.rotate()](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md)
  - : Adds a rotation to the transformation matrix. The angle argument represents a clockwise rotation angle and is expressed in radians.
- [CanvasRenderingContext2D.scale()](Web-API-CanvasRenderingContext2D-scale--a84722a47d.md)
  - : Adds a scaling transformation to the canvas units by x horizontally and by y vertically.
- [CanvasRenderingContext2D.translate()](Web-API-CanvasRenderingContext2D-translate--ed2cadd7a3.md)
  - : Adds a translation transformation by moving the canvas and its origin x horizontally and y vertically on the grid.
- [CanvasRenderingContext2D.transform()](Web-API-CanvasRenderingContext2D-transform--c7107b285a.md)
  - : Multiplies the current transformation matrix with the matrix described by its arguments.
- [CanvasRenderingContext2D.setTransform()](Web-API-CanvasRenderingContext2D-setTransform--c0db6b26a1.md)
  - : Resets the current transform to the identity matrix, and then invokes the `transform()` method with the same arguments.
- [CanvasRenderingContext2D.resetTransform()](Web-API-CanvasRenderingContext2D-resetTransform--4f03a2ac7f.md)
  - : Resets the current transform by the identity matrix.

### Compositing

- [CanvasRenderingContext2D.globalAlpha](Web-API-CanvasRenderingContext2D-globalAlpha--a383c48f43.md)
  - : Alpha value that is applied to shapes and images before they are composited onto the canvas.
- [CanvasRenderingContext2D.globalCompositeOperation](Web-API-CanvasRenderingContext2D-globalCompositeOperation--7d2ce41594.md)
  - : With `globalAlpha` applied, this sets how shapes and images are drawn onto the existing bitmap.

### Image smoothing

- [CanvasRenderingContext2D.imageSmoothingEnabled](Web-API-CanvasRenderingContext2D-imageSmoothingEnabled--bbc23120d7.md)
  - : Image smoothing mode; if disabled, images will not be smoothed if scaled.
- [CanvasRenderingContext2D.imageSmoothingQuality](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/imageSmoothingQuality)
  - : Allows you to set the quality of image smoothing.

### Fill and stroke styles

- [CanvasRenderingContext2D.fillStyle](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md)
  - : Color or style to use inside shapes.
- [CanvasRenderingContext2D.strokeStyle](Web-API-CanvasRenderingContext2D-strokeStyle--7901c06680.md)
  - : Color or style to use for the lines around shapes.

### Gradients and patterns

- [CanvasRenderingContext2D.createConicGradient()](Web-API-CanvasRenderingContext2D-createConicGradient--44fa0e6878.md)
  - : Creates a conic gradient around a point given by coordinates represented by the parameters.
- [CanvasRenderingContext2D.createLinearGradient()](Web-API-CanvasRenderingContext2D-createLinearGradient--d994616bf7.md)
  - : Creates a linear gradient along the line given by the coordinates represented by the parameters.
- [CanvasRenderingContext2D.createRadialGradient()](Web-API-CanvasRenderingContext2D-createRadialGradient--2696e3ca81.md)
  - : Creates a radial gradient given by the coordinates of the two circles represented by the parameters.
- [CanvasRenderingContext2D.createPattern()](Web-API-CanvasRenderingContext2D-createPattern--71f1de913d.md)
  - : Creates a [CanvasPattern](https://developer.mozilla.org/en-US/docs/Web/API/CanvasPattern) pattern of the specified image repeated in the directions specified by the repetition argument.

### Shadows

- [CanvasRenderingContext2D.shadowBlur](Web-API-CanvasRenderingContext2D-shadowBlur--b772634d32.md)
  - : Specifies the amount of blur as a number.
- [CanvasRenderingContext2D.shadowColor](Web-API-CanvasRenderingContext2D-shadowColor--6f7f93c44a.md)
  - : Specifies the color of the shadow as a CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color).
- [CanvasRenderingContext2D.shadowOffsetX](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/shadowOffsetX)
  - : Specifies the horizontal distance the shadow will be offset as a number.
- [CanvasRenderingContext2D.shadowOffsetY](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/shadowOffsetY)
  - : Specifies the vertical distance the shadow will be offset as a number.

### Drawing rectangles

- [CanvasRenderingContext2D.clearRect()](Web-API-CanvasRenderingContext2D-clearRect--4364053a5a.md)
  - : Erases the pixels in the given rectangle, setting them to transparent black.
- [CanvasRenderingContext2D.fillRect()](Web-API-CanvasRenderingContext2D-fillRect--00c2f9dd33.md)
  - : Paints the pixels of the given rectangle, filling it with the current fill style.
- [CanvasRenderingContext2D.strokeRect()](Web-API-CanvasRenderingContext2D-strokeRect--7e3b2d5856.md)
  - : Paints the outline of the given rectangle using the current stroke style.

### Drawing paths

- [CanvasRenderingContext2D.beginPath()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/beginPath)
  - : Starts a new path, emptying the list of sub-paths. Call this method when you want to create a new path.
- [CanvasRenderingContext2D.fill()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fill)
  - : Fills the sub-paths of the current path with the current fill style.
- [CanvasRenderingContext2D.stroke()](Web-API-CanvasRenderingContext2D-stroke--b659995ac2.md)
  - : Strokes the sub-paths of the current path with the current stroke style.
- [CanvasRenderingContext2D.clip()](Web-API-CanvasRenderingContext2D-clip--6f7c35a696.md)
  - : Turns the current or given path into the current clipping region, using the given fill rule to determine which points are in the path. Subsequent path modifications will appear inside the clipping path only.
- [CanvasRenderingContext2D.isPointInPath()](Web-API-CanvasRenderingContext2D-isPointInPath--278efd6b8e.md)
  - : A boolean whose value is `true` if the specified point is contained in the current or specified path.
- [CanvasRenderingContext2D.isPointInStroke()](Web-API-CanvasRenderingContext2D-isPointInStroke--6c60d2a0d3.md)
  - : A boolean whose value is `true` if the point is inside the area contained by the stroking of a path

### Drawing images

- [CanvasRenderingContext2D.drawImage()](Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md)
  - : Draws the given image or specified portion thereof, optionally at a specified size and position.

### Line styles

- [CanvasRenderingContext2D.lineWidth](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineWidth)
  - : A number specifying the line width, in coordinate space units.
- [CanvasRenderingContext2D.lineCap](Web-API-CanvasRenderingContext2D-lineCap--ddc20280bd.md)
  - : Type of endings on the end of lines. Possible values: `butt` (default), `round`, `square`.
- [CanvasRenderingContext2D.lineJoin](Web-API-CanvasRenderingContext2D-lineJoin--b068e82587.md)
  - : Defines the type of corners where two lines meet. Possible values: `round`, `bevel`, `miter` (default).
- [CanvasRenderingContext2D.miterLimit](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/miterLimit)
  - : A number specifying the miter limit ratio, in coordinate space units.
- [CanvasRenderingContext2D.getLineDash()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/getLineDash)
  - : Returns the current line dash pattern as an [`Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of numbers that specify the lengths of the alternative lines and gaps in coordinate space units.
- [CanvasRenderingContext2D.setLineDash()](Web-API-CanvasRenderingContext2D-setLineDash--686f82a9ab.md)
  - : Sets the list of line and dash distances as the current line dash pattern (as used when stroking).
- [CanvasRenderingContext2D.lineDashOffset](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineDashOffset)
  - : Specifies where to start a dash array on a line.

### Paths

- [CanvasRenderingContext2D.closePath()](Web-API-CanvasRenderingContext2D-closePath--47f55892de.md)
  - : Marks the current subpath as closed, drawing a straight line from the current point to the start, and starts a new subpath with a point the same as the start and end of the newly closed subpath. If the shape has already been closed or has only one point, this function does nothing.
- [CanvasRenderingContext2D.moveTo()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/moveTo)
  - : Moves the starting point of a new sub-path to the (x, y) coordinates.
- [CanvasRenderingContext2D.lineTo()](Web-API-CanvasRenderingContext2D-lineTo--1bd6c2f990.md)
  - : Connects the last point in the current sub-path to the specified (x, y) coordinates with a straight line.
- [CanvasRenderingContext2D.bezierCurveTo()](Web-API-CanvasRenderingContext2D-bezierCurveTo--a1b23ed052.md)
  - : Adds a cubic Bézier curve to the current path.
- [CanvasRenderingContext2D.quadraticCurveTo()](Web-API-CanvasRenderingContext2D-quadraticCurveTo--b09380bd19.md)
  - : Adds a quadratic Bézier curve to the current path.
- [CanvasRenderingContext2D.arc()](Web-API-CanvasRenderingContext2D-arc--9841c31152.md)
  - : Adds a circular arc to the current path.
- [CanvasRenderingContext2D.arcTo()](Web-API-CanvasRenderingContext2D-arcTo--e92030bcae.md)
  - : Adds an arc to the current path with the given control points and radius, connected to the previous point by a straight line.
- [CanvasRenderingContext2D.ellipse()](Web-API-CanvasRenderingContext2D-ellipse--9c4716252e.md)
  - : Adds an elliptical arc to the current path.
- [CanvasRenderingContext2D.rect()](Web-API-CanvasRenderingContext2D-rect--ace2dff780.md)
  - : Creates a path for a rectangle at position (x, y) with a size that is determined by _width_ and _height_.
- [CanvasRenderingContext2D.roundRect()](Web-API-CanvasRenderingContext2D-roundRect--34f79958e6.md)
  - : Creates a path for a rectangle with rounded corners at position (x, y) with a size that is determined by _width_ and _height_ and radii determined by _radii_.

### Filters

- [CanvasRenderingContext2D.filter](Web-API-CanvasRenderingContext2D-filter--d232a5920a.md) [Upstream template: Non-standard_Inline]
  - : Applies a CSS or SVG filter to the canvas, e.g., to change its brightness or blurriness.

## Examples

See full examples at [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaintRenderingContext2D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaintRenderingContext2D)

## See also

- [Using the CSS Painting API](Web-API-CSS_Painting_API-Guide--f54b6c1c01.md)
- [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md)
- [Houdini APIs](Web-API-Houdini_APIs--160601f317.md)

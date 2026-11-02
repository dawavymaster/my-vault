---
title: 'MDN — SVGPathElement: setPathData() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/setPathData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b5edef98f9e04f794ce7fd110b3424335be2d0bde6af68ec7e8e881049a04e5f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
upstream_status:
- experimental
---

# MDN — SVGPathElement: setPathData() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGPathElement: getPathData() method](Web-API-SVGPathElement-getPathData--fc30de29ed.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [d](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/setPathData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgpathelement/setpathdata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgpathelement/setpathdata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SVGPathElement.setPathData`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/setPathData)

The **`SVGPathElement.setPathData()`** method sets the sequence of path segments as the new path data.

## Syntax

```js-nolint
setPathData(pathData)
```

### Parameters

- `pathData`
  - : An array of path segments.
    Each path segment is an object with the following properties:
    - `type`
      - : A [path commands](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md).
        If [`options.normalize`](Web-API-SVGPathElement-getPathData--fc30de29ed.md) is true this will be one of the absolute commands: `'M'`, `'L'`, `'C'` and `'Z'`.
    - `values`
      - : An array or value containing the parameters for the corresponding command.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Example

### Set path data

Consider the following `<path>` element, drawing a square:

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64">
  <path d="M0,0 h64 v64 h-64 z" />
</svg>
```

The code below uses [getPathData()](Web-API-SVGPathElement-getPathData--fc30de29ed.md) method to return the normalized path data as [absolute commands](../web-svg/Web-SVG-Reference-Attribute-d--44968ae390.md).
Setting the returned data back to the `<path>` element using the `setPathData()` method will result in the different set of path commands in the DOM:

```js
const svgPath = document.querySelector("path");
const pathData = path.getPathData({ normalize: true });

svgPath.setPathData(pathData);

// <path d="M 0 0 L 64 0 L 64 64 L 0 64 Z" />
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/setPathData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/setPathData)

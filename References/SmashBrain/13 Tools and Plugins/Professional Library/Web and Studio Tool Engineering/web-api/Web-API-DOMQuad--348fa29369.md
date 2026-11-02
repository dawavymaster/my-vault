---
title: MDN — DOMQuad
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f3d6ad6e50fcf57ea859ad7d309718086305ab9449bd4cc5ef229de960da07f6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 159
---

# MDN — DOMQuad

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md) · [DOMRect](Web-API-DOMRect--644afed58e.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domquad/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domquad/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DOMQuad`

## Reference text

*[worker availability: see upstream page]*

A `DOMQuad` is a collection of four `DOMPoint`s defining the corners of an arbitrary quadrilateral. Returning `DOMQuad`s lets `getBoxQuads()` return accurate information even when arbitrary 2D or 3D transforms are present. It has a handy `bounds` attribute returning a `DOMRectReadOnly` for those cases where you just want an axis-aligned bounding rectangle.

## Constructor

- [DOMQuad()](https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad/DOMQuad)
  - : Creates a new `DOMQuad` object.

## Instance properties

- [DOMQuad.p1](https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad/p1) *[read-only]*
  - : A [DOMPoint](Web-API-DOMPoint--d32220380e.md) representing one corner of the `DOMQuad`.
- [DOMQuad.p2](https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad/p2) *[read-only]*
  - : A [DOMPoint](Web-API-DOMPoint--d32220380e.md) representing one corner of the `DOMQuad`.
- [DOMQuad.p3](https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad/p3) *[read-only]*
  - : A [DOMPoint](Web-API-DOMPoint--d32220380e.md) representing one corner of the `DOMQuad`.
- [DOMQuad.p4](https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad/p4) *[read-only]*
  - : A [DOMPoint](Web-API-DOMPoint--d32220380e.md) representing one corner of the `DOMQuad`.

## Instance methods

- [DOMQuad.getBounds()](https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad/getBounds)
  - : Returns a [DOMRect](Web-API-DOMRect--644afed58e.md) object with the coordinates and dimensions of the `DOMQuad` object.
- [DOMQuad.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad/toJSON)
  - : Returns a JSON-serializable plain object representing the `DOMQuad` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Static methods

- [DOMQuad.fromQuad()](https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad/fromQuad_static)
  - : Returns a new `DOMQuad` object based on the provided set of coordinates in the shape of another `DOMQuad` object.
- [DOMQuad.fromRect()](https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad/fromRect_static)
  - : Returns a new `DOMQuad` object based on the provided set of coordinates in the shape of a [DOMRect](Web-API-DOMRect--644afed58e.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMQuad)

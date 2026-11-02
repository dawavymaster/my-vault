---
title: MDN — Range
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Range
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 80ceb27e3b895d6e3cda4edfd762a5edbf4842ee6030e5a94decd79b4c2f11e5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 366
---

# MDN — Range

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md) · [DOMRect](Web-API-DOMRect--644afed58e.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [Element: getClientRects() method](Web-API-Element-getClientRects--359330b661.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Range) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Range`

## Reference text

The **`Range`** interface represents a fragment of a document that can contain nodes and parts of text nodes.

A range can be created by using the [Document.createRange()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createRange) method. Range objects can also be retrieved by using the [getRangeAt()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/getRangeAt) method of the [Selection](Web-API-Selection--72c9e5cc5c.md) object or the [caretRangeFromPoint()](https://developer.mozilla.org/en-US/docs/Web/API/Document/caretRangeFromPoint) method of the [Document](Web-API-Document--50ea3a2869.md) object.

There also is the [Range()](https://developer.mozilla.org/en-US/docs/Web/API/Range/Range) constructor available.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range)

## Constructor

- [Range()](https://developer.mozilla.org/en-US/docs/Web/API/Range/Range)
  - : Returns a `Range` object with the global [Document](Web-API-Document--50ea3a2869.md) as its start and end.

## Instance properties

_Also inherits properties from its parent interface, [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md)._

- [Range.commonAncestorContainer](Web-API-Range-commonAncestorContainer--a1892287f6.md) *[read-only]*
  - : Returns the deepest [Node](Web-API-Node--b814dc1657.md) that contains the `startContainer` and `endContainer` nodes.

## Instance methods

_There are no inherited methods._

- [Range.collapse()](https://developer.mozilla.org/en-US/docs/Web/API/Range/collapse)
  - : Collapses the `Range` to one of its boundary points.
- [Range.compareBoundaryPoints()](Web-API-Range-compareBoundaryPoints--a59d78f572.md)
  - : Compares the boundary points of the `Range` with another `Range`.
- [Range.compareNode()](https://developer.mozilla.org/en-US/docs/Web/API/Range/compareNode) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns a constant representing whether the [Node](Web-API-Node--b814dc1657.md) is before, after, inside, or surrounding the range.
- [Range.comparePoint()](Web-API-Range-comparePoint--9887c9f9a9.md)
  - : Returns -1, 0, or 1 indicating whether the point occurs before, inside, or after the `Range`.
- [Range.cloneContents()](https://developer.mozilla.org/en-US/docs/Web/API/Range/cloneContents)
  - : Returns a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) copying the nodes of a `Range`.
- [Range.cloneRange()](https://developer.mozilla.org/en-US/docs/Web/API/Range/cloneRange)
  - : Returns a `Range` object with boundary points identical to the cloned `Range`.
- [Range.createContextualFragment()](Web-API-Range-createContextualFragment--d282686c9e.md)
  - : Returns a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) created from a given string of code.
- [Range.deleteContents()](https://developer.mozilla.org/en-US/docs/Web/API/Range/deleteContents)
  - : Removes the contents of a `Range` from the [Document](Web-API-Document--50ea3a2869.md).
- [Range.detach()](https://developer.mozilla.org/en-US/docs/Web/API/Range/detach) *[deprecated]*
  - : Does nothing. Kept for compatibility.
- [Range.extractContents()](https://developer.mozilla.org/en-US/docs/Web/API/Range/extractContents)
  - : Moves contents of a `Range` from the document tree into a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md).
- [Range.getBoundingClientRect()](https://developer.mozilla.org/en-US/docs/Web/API/Range/getBoundingClientRect)
  - : Returns a [DOMRect](Web-API-DOMRect--644afed58e.md) object which bounds the entire contents of the `Range`; this would be the union of all the rectangles returned by [range.getClientRects()](https://developer.mozilla.org/en-US/docs/Web/API/range/getClientRects).
- [Range.getClientRects()](https://developer.mozilla.org/en-US/docs/Web/API/Range/getClientRects)
  - : Returns a list of [DOMRect](Web-API-DOMRect--644afed58e.md) objects that aggregates the results of [Element.getClientRects()](Web-API-Element-getClientRects--359330b661.md) for all the elements in the `Range`.
- [Range.isPointInRange()](https://developer.mozilla.org/en-US/docs/Web/API/Range/isPointInRange)
  - : Returns a `boolean` indicating whether the given point is in the `Range`.
- [Range.insertNode()](https://developer.mozilla.org/en-US/docs/Web/API/Range/insertNode)
  - : Insert a [Node](Web-API-Node--b814dc1657.md) at the start of a `Range`.
- [Range.intersectsNode()](https://developer.mozilla.org/en-US/docs/Web/API/Range/intersectsNode)
  - : Returns a `boolean` indicating whether the given node intersects the `Range`.
- [Range.selectNode()](https://developer.mozilla.org/en-US/docs/Web/API/Range/selectNode)
  - : Sets the `Range` to contain the [Node](Web-API-Node--b814dc1657.md) and its contents.
- [Range.selectNodeContents()](https://developer.mozilla.org/en-US/docs/Web/API/Range/selectNodeContents)
  - : Sets the `Range` to contain the contents of a [Node](Web-API-Node--b814dc1657.md).
- [Range.setEnd()](Web-API-Range-setEnd--5b34d2af9f.md)
  - : Sets the end position of a `Range`.
- [Range.setStart()](Web-API-Range-setStart--e0c9ad29a6.md)
  - : Sets the start position of a `Range`.
- [Range.setEndAfter()](https://developer.mozilla.org/en-US/docs/Web/API/Range/setEndAfter)
  - : Sets the end position of a `Range` relative to another [Node](Web-API-Node--b814dc1657.md).
- [Range.setEndBefore()](https://developer.mozilla.org/en-US/docs/Web/API/Range/setEndBefore)
  - : Sets the end position of a `Range` relative to another [Node](Web-API-Node--b814dc1657.md).
- [Range.setStartAfter()](https://developer.mozilla.org/en-US/docs/Web/API/Range/setStartAfter)
  - : Sets the start position of a `Range` relative to another [Node](Web-API-Node--b814dc1657.md).
- [Range.setStartBefore()](https://developer.mozilla.org/en-US/docs/Web/API/Range/setStartBefore)
  - : Sets the start position of a `Range` relative to another [Node](Web-API-Node--b814dc1657.md).
- [Range.surroundContents()](https://developer.mozilla.org/en-US/docs/Web/API/Range/surroundContents)
  - : Moves content of a `Range` into a new [Node](Web-API-Node--b814dc1657.md).
- [Range.toString()](https://developer.mozilla.org/en-US/docs/Web/API/Range/toString)
  - : Returns the text of the `Range`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range)

## See also

- [The DOM interfaces index](Web-API-Document_Object_Model--aeb1a18583.md)

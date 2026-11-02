---
title: 'MDN — StaticRange: StaticRange() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/StaticRange/StaticRange
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ac44e1af3098c08b5d64449b6bacfc48502ad6d89a6844c15352fa1361716f69
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
---

# MDN — StaticRange: StaticRange() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md) · [Node](Web-API-Node--b814dc1657.md) · [StaticRange](Web-API-StaticRange--bf584c6670.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/StaticRange/StaticRange) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/staticrange/staticrange/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/staticrange/staticrange/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.StaticRange.StaticRange`

## Reference text

The **`StaticRange()`** constructor
creates a new [StaticRange](Web-API-StaticRange--bf584c6670.md) object representing a span of content within
the DOM.

This constructor includes properties identifying the start and end positions of
the range as well as a Boolean indicating whether or not the range is
**collapsed** (that is, empty).

## Syntax

```js-nolint
new StaticRange(rangeSpec)
```

### Parameters

- `rangeSpec`
  - : The required `rangeSpec` parameter is an object
    containing the four following properties:
    - `startContainer`
      - : The [Node](Web-API-Node--b814dc1657.md) in which the starting point of the range is located.
    - `startOffset`
      - : The offset into the starting node at which the first character of the range is
        found.
    - `endContainer`
      - : The `Node` in which the end point of the range is located.
    - `endOffset`
      - : The offset into the node indicated by `endOffset` at which the last
        character in the range is located.

### Return value

A new `StaticRange` object initialized with the values given in
the `rangeSpec` object.

### Exceptions

- `InvalidNodeTypeError`
  - : A [DOMException](Web-API-DOMException--e2b088cb9e.md) fired if either or both of the
    `startContainer` and/or `endContainer` are a type of node which
    you can't include in a range. Those node types
    are `Node.DOCUMENT_TYPE_NODE` (representing the [DocumentType](Web-API-DocumentType--ba83bc53a0.md)
    node derived from the [DTD](https://developer.mozilla.org/en-US/docs/Glossary/Doctype) identified using the `doctype`
    preamble in the HTML, for example) and the [Attr](Web-API-Attr--cccf5b5864.md) node describing an
    attribute of an element on the DOM.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StaticRange/StaticRange)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/StaticRange/StaticRange)

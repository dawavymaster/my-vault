---
title: 'MDN — Range: setEnd() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Range/setEnd
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 97b1fafee20ca8ea5d2c5680214df23139466f015f5c6b1d71cf717bf095f7d6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
---

# MDN — Range: setEnd() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [Node](Web-API-Node--b814dc1657.md) · [Range](Web-API-Range--ab92e795b9.md) · [Range: setStart() method](Web-API-Range-setStart--e0c9ad29a6.md) · [Text](Web-API-Text--2792566aeb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Range/setEnd) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/setend/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/setend/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Range.setEnd`

## Reference text

The **`Range.setEnd()`** method sets the end position of a [Range](Web-API-Range--ab92e795b9.md) to be located at the given offset into the specified node. Setting
the end point above (higher in the document) than the start point will result in a
collapsed range with the start and end points both set to the specified end position.

## Syntax

```js-nolint
setEnd(endNode, endOffset)
```

### Parameters

- `endNode`
  - : The [Node](Web-API-Node--b814dc1657.md) inside which the [Range](Web-API-Range--ab92e795b9.md) should end.
- `endOffset`
  - : An integer greater than or equal to zero representing the offset for the end of the `Range` from the start of `endNode`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidNodeTypeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The node specified by `endNode` is a doctype node; range endpoints cannot be located inside a doctype node.
- `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The value specified by `endOffset` is either greater than or equal to the length of the node or is less than zero.

## Usage notes

If the `endNode` is a [Node](Web-API-Node--b814dc1657.md) of type [Text](Web-API-Text--2792566aeb.md),
[Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment), or [CDataSection](https://developer.mozilla.org/en-US/docs/Web/API/CDataSection), then `endOffset` is
the number of characters from the start of `endNode`. For other
[Node](Web-API-Node--b814dc1657.md) types, `endOffset` is the number of child nodes between
the start of the `endNode`.

## Examples

```js
const range = document.createRange();
const endNode = document.getElementsByTagName("p").item(3);
const endOffset = endNode.childNodes.length;
range.setEnd(endNode, endOffset);
```

> [!NOTE]
> `setEnd()` is commonly used in conjunction with
> [setStart()](Web-API-Range-setStart--e0c9ad29a6.md) to fully configure a range.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/setEnd)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/setEnd)

## See also

- [The DOM interfaces index](Web-API-Document_Object_Model--aeb1a18583.md)

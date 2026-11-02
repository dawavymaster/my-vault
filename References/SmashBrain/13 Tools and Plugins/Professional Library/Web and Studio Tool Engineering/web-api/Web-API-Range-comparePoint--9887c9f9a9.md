---
title: 'MDN — Range: comparePoint() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Range/comparePoint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 83cfedc5f26e6ff6bed0b56be7fd9f32ecf6fd09c44a3302fc9527dd1e085373
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — Range: comparePoint() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [Node](Web-API-Node--b814dc1657.md) · [Range](Web-API-Range--ab92e795b9.md) · [Text](Web-API-Text--2792566aeb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Range/comparePoint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/comparepoint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/comparepoint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Range.comparePoint`

## Reference text

The **`comparePoint()`** method of the [Range](Web-API-Range--ab92e795b9.md) interface determines whether a specified point is before, within, or after the [Range](Web-API-Range--ab92e795b9.md). The point is specified by a reference node and an offset within that node.

## Syntax

```js-nolint
comparePoint(referenceNode, offset)
```

### Parameters

- `referenceNode`
  - : The [Node](Web-API-Node--b814dc1657.md) that the `offset` is relative to.
- `offset`
  - : An integer greater than or equal to zero describing the position inside `referenceNode` of the point to be checked. If `referenceNode` is a [Node](Web-API-Node--b814dc1657.md) of type [Text](Web-API-Text--2792566aeb.md), [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment), or [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection), then `offset` is the number of characters from the start of `referenceNode`. For other [Node](Web-API-Node--b814dc1657.md) types, `offset` is the number of child nodes from the start of the `referenceNode`.

### Return value

A number.

- `-1` if the point specified by the `referenceNode` and `offset` is before the start of this `Range`.
- `0` if the point specified by the `referenceNode` and `offset` is within this `Range` (including the start and end points of the range).
- `1` if the point specified by the `referenceNode` and `offset` is after the end of this `Range`.

## Examples

```js
const text = new Text("0123456789");

const thisRange = new Range();
thisRange.setStart(text, 1);
thisRange.setEnd(text, 6);

thisRange.comparePoint(text, 3); // 0
thisRange.comparePoint(text, 0); // -1
thisRange.comparePoint(text, 6); // 0
thisRange.comparePoint(text, 7); // 1
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/comparePoint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/comparePoint)

## See also

- [The DOM interfaces index](Web-API-Document_Object_Model--aeb1a18583.md)

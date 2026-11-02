---
title: 'MDN — Range: setStart() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Range/setStart
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1b9d4b0a9c5e045a482354bba4a8dd2a2edb892e41c2d8b4ef07e6752c8d99d8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — Range: setStart() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [Node](Web-API-Node--b814dc1657.md) · [Range](Web-API-Range--ab92e795b9.md) · [Range: setEnd() method](Web-API-Range-setEnd--5b34d2af9f.md) · [Text](Web-API-Text--2792566aeb.md) · [`<br>` HTML line break element](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Range/setStart) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/setstart/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/range/setstart/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Range.setStart`

## Reference text

The **`Range.setStart()`** method sets the start position of a
[Range](Web-API-Range--ab92e795b9.md).

If the `startNode` is a [Node](Web-API-Node--b814dc1657.md) of type [Text](Web-API-Text--2792566aeb.md),
[Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment), or [CDataSection](https://developer.mozilla.org/en-US/docs/Web/API/CDataSection), then `startOffset` is
the number of characters from the start of `startNode`. For other
`Node` types, `startOffset` is the number of child nodes between
the start of the `startNode`.

Setting the start point below (lower in the document) the end point will result in a
collapsed range with the start and end points both set to the specified start position.

## Syntax

```js-nolint
setStart(startNode, startOffset)
```

### Parameters

- `startNode`
  - : The [Node](Web-API-Node--b814dc1657.md) where the [Range](Web-API-Range--ab92e795b9.md) should start.
- `startOffset`
  - : An integer greater than or equal to zero representing the offset for the start of
    the [Range](Web-API-Range--ab92e795b9.md) from the start of `startNode`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

### Highlight part of an element

This example uses the `Range.setStart()` and [Range.setEnd()](Web-API-Range-setEnd--5b34d2af9f.md)
methods to add part of an address to a range. The selected range is then highlighted
using [Range.surroundContents()](https://developer.mozilla.org/en-US/docs/Web/API/Range/surroundContents).

The address contains nine nodes: five text nodes, and four [br](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md)
elements.

#### HTML

```html
<p id="address">
  Wyatt Earp<br />
  101 E. Main St.<br />
  Dodge City, KS<br />
  67801<br />
  USA
</p>

<hr />
<p>Nodes in the original address:</p>
<ol id="log"></ol>
```

#### JavaScript

```js
const address = document.getElementById("address");
const log = document.getElementById("log");

// Log info
address.childNodes.forEach((node) => {
  const li = document.createElement("li");
  li.textContent = `${node.nodeName}, ${node.nodeValue}`;
  log.appendChild(li);
});

// Highlight the street and city
const startOffset = 2; // Start at third node: 101 E. Main St.
const endOffset = 5; // End at fifth node: Dodge City, KS
const range = document.createRange();
range.setStart(address, startOffset);
range.setEnd(address, endOffset);

const mark = document.createElement("mark");
range.surroundContents(mark);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/setStart)

### Get characters from a text node

This example uses the `Range.setStart()` and [Range.setEnd()](Web-API-Range-setEnd--5b34d2af9f.md)
methods to define the contents of a range. The resulting range contains the first
through fifth characters within a text node.

#### HTML

```html
<p id="content">0123456789</p>
<p id="log"></p>
```

#### JavaScript

```js
const element = document.getElementById("content");
const textNode = element.childNodes[0];
const range = document.createRange();
range.setStart(textNode, 0); // Start at first character
range.setEnd(textNode, 5); // End at fifth character
document.getElementById("log").textContent = range;
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/setStart)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/setStart)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Range/setStart)

## See also

- [The DOM interfaces index](Web-API-Document_Object_Model--aeb1a18583.md)

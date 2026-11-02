---
title: 'MDN — Text: splitText() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Text/splitText
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5be36157e552fb3f8dc8a30f13ef702acb1abc769c6c074f54e8ed9867e3e258
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 204
---

# MDN — Text: splitText() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Text](Web-API-Text--2792566aeb.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [`<u>` HTML unarticulated annotation (underline) element](../web-html/Web-HTML-Reference-Elements-u--6762a6c094.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Text/splitText) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/text/splittext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/text/splittext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Text.splitText`

## Reference text

The **`splitText()`** method of the [Text](Web-API-Text--2792566aeb.md) interface
breaks the [Text](Web-API-Text--2792566aeb.md) node into two nodes at the specified offset,
keeping both nodes in the tree as siblings.

After the split, the current node contains all the content
up to the specified offset point,
and a newly created node of the same type contains the remaining text.
The newly created node is returned to the caller.
If the original node had a parent, the new node is inserted as the next sibling of the original node.
If the offset is equal to the length of the original node,
the newly created node has no data.

Separated text nodes can be concatenated using the [Node.normalize()](https://developer.mozilla.org/en-US/docs/Web/API/Node/normalize)
method.

## Syntax

```js-nolint
splitText(offset)
```

### Parameters

- `offset`
  - : The index immediately before which to break the text node.

### Return value

Returns the newly created [Text](Web-API-Text--2792566aeb.md) node that contains the text after the
specified offset point.

### Exceptions

- `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified offset is negative or is greater
    than the number of 16-bit units in the node's text.
- `NoModificationAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the node is read-only.

## Example

In this example, the text of a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) is split into two text nodes, and a
[u](../web-html/Web-HTML-Reference-Elements-u--6762a6c094.md) is inserted between them.

```html
<p>foobar</p>
```

```js
const p = document.querySelector("p");

// Get contents of <p> as a text node
const foobar = p.firstChild;

// Split 'foobar' into two text nodes, 'foo' and 'bar',
// and save 'bar' as a const
const bar = foobar.splitText(3);

// Create a <u> element containing ' new content '
const u = document.createElement("u");
u.appendChild(document.createTextNode(" new content "));

// Add <u> before 'bar'
p.insertBefore(u, bar);

// The result is: <p>foo<u> new content </u>bar</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Text/splitText)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Text/splitText)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Text/splitText)

## See also

- The [Text](Web-API-Text--2792566aeb.md) interface it belongs to.
- The opposite method: [Node.normalize](https://developer.mozilla.org/en-US/docs/Web/API/Node/normalize).

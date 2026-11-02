---
title: 'MDN — Node: previousSibling property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/previousSibling
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5b04df318b6e47b18182a8a4049461d79bf64168c4c8ab4569778205ed0c90d4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — Node: previousSibling property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Node](Web-API-Node--b814dc1657.md) · [Node: childNodes property](Web-API-Node-childNodes--569be46329.md) · [Node: firstChild property](Web-API-Node-firstChild--937c463083.md) · [Node: nextSibling property](Web-API-Node-nextSibling--8e6a68df24.md) · [Handling whitespace](../web-css/Web-CSS-Guides-Text-Whitespace--f739860ad3.md) · [`<span>` HTML content span element](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/previousSibling) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/previoussibling/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/previoussibling/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Node.previousSibling`

## Reference text

The read-only **`previousSibling`** property of the [Node](Web-API-Node--b814dc1657.md) interface
returns the node immediately preceding the specified one in its parent's
[childNodes](Web-API-Node-childNodes--569be46329.md) list,
or `null` if the specified node is the first in that list.

> [!NOTE]
> Browsers insert text nodes into a document to represent whitespace in the source markup.
> Therefore a node obtained, for example, using [`Node.firstChild`](Web-API-Node-firstChild--937c463083.md)
> or `Node.previousSibling`
> may refer to a whitespace text node rather than the actual element the author intended to get.
>
> See [Working with whitespace in the DOM](../web-css/Web-CSS-Guides-Text-Whitespace--f739860ad3.md) for more information.
>
> You can use [`previousElementSibling`](https://developer.mozilla.org/en-US/docs/Web/API/Element/previousElementSibling)
> to get the previous element node (skipping text nodes and any other non-element nodes).
>
> To navigate the opposite way through the child nodes list use [Node.nextSibling](Web-API-Node-nextSibling--8e6a68df24.md).

## Value

A [Node](Web-API-Node--b814dc1657.md) representing the previous sibling of the current node,
or `null` if there are none.

## Examples

The following examples demonstrate how `previousSibling` works with and without text nodes mixed in with elements.

### First example

In this example, we have a series of [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements directly adjacent to each other, with no whitespace between them.

```html
<span id="b0"></span><span id="b1"></span><span id="b2"></span>
```

```js
document.getElementById("b1").previousSibling; // <span id="b0">
document.getElementById("b2").previousSibling.id; // "b1"
```

### Second example

In this example, there are whitespace text nodes (line breaks) between the [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements.

```html
<span id="b0"></span>
<span id="b1"></span>
<span id="b2"></span>
```

```js
document.getElementById("b1").previousSibling; // #text
document.getElementById("b1").previousSibling.previousSibling; // <span id="b0">
document.getElementById("b2").previousSibling.previousSibling; // <span id="b1">
document.getElementById("b2").previousSibling; // #text
document.getElementById("b2").previousSibling.id; // undefined
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/previousSibling)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/previousSibling)

## See also

- [Node.nextSibling](Web-API-Node-nextSibling--8e6a68df24.md)
- [Element.previousElementSibling](https://developer.mozilla.org/en-US/docs/Web/API/Element/previousElementSibling)

---
title: 'MDN — Node: nextSibling property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/nextSibling
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0ffdc02632fe88f9302462bcf236c162a1b933aa34b8d9553580588cc1db21ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 175
---

# MDN — Node: nextSibling property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Node](Web-API-Node--b814dc1657.md) · [Node: childNodes property](Web-API-Node-childNodes--569be46329.md) · [Node: firstChild property](Web-API-Node-firstChild--937c463083.md) · [Node: previousSibling property](Web-API-Node-previousSibling--988e996f85.md) · [Text](Web-API-Text--2792566aeb.md) · [Handling whitespace](../web-css/Web-CSS-Guides-Text-Whitespace--f739860ad3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/nextSibling) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/nextsibling/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/nextsibling/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Node.nextSibling`

## Reference text

The read-only **`nextSibling`** property of the [Node](Web-API-Node--b814dc1657.md) interface
returns the node immediately following the specified one in their
parent's [childNodes](Web-API-Node-childNodes--569be46329.md), or returns `null`
if the specified node is the last child in the parent element.

> [!NOTE]
> Browsers insert [Text](Web-API-Text--2792566aeb.md) nodes into a document to represent whitespace in the source markup.
> Therefore a node obtained, for example, using [`Node.firstChild`](Web-API-Node-firstChild--937c463083.md)
> or [`Node.previousSibling`](Web-API-Node-previousSibling--988e996f85.md)
> may refer to a whitespace text node rather than the actual element the author
> intended to get.
>
> The section [Working with whitespace in the DOM](../web-css/Web-CSS-Guides-Text-Whitespace--f739860ad3.md)
> contains more information about this behavior.
>
> You can use [Element.nextElementSibling](https://developer.mozilla.org/en-US/docs/Web/API/Element/nextElementSibling) to obtain the next element
> skipping any whitespace nodes, other between-element text, or comments.
>
> To navigate the opposite way through the child nodes list use [Node.previousSibling](Web-API-Node-previousSibling--988e996f85.md).

## Value

A [Node](Web-API-Node--b814dc1657.md) representing the next sibling of the current node,
or `null` if there are none.

## Example

```html
<div id="div-1">Here is div-1</div>
<div id="div-2">Here is div-2</div>
<br />
<output><em>Not calculated.</em></output>
```

```js
let el = document.getElementById("div-1").nextSibling;
let i = 1;

let result = "Siblings of div-1:\n";

while (el) {
  result += `${i}. ${el.nodeName}\n`;
  el = el.nextSibling;
  i++;
}

const output = document.querySelector("output");
output.innerText = result;
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/nextSibling)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/nextSibling)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/nextSibling)

## See also

- [Element.nextElementSibling](https://developer.mozilla.org/en-US/docs/Web/API/Element/nextElementSibling)
- [Node.previousSibling](Web-API-Node-previousSibling--988e996f85.md)

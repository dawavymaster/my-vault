---
title: 'MDN — Node: textContent property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 50ed7d4dad738a09d5ad8f16d74d7741f81384e71cbfc08c610eab58db7ea260
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 396
---

# MDN — Node: textContent property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [HTMLElement: innerText property](Web-API-HTMLElement-innerText--7175173c90.md) · [HTMLScriptElement: text property](Web-API-HTMLScriptElement-text--4af21fa022.md) · [HTMLScriptElement: textContent property](Web-API-HTMLScriptElement-textContent--b6ebcdd289.md) · [Node](Web-API-Node--b814dc1657.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/textcontent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/textcontent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Node.textContent`

## Reference text

The **`textContent`** property of the [Node](Web-API-Node--b814dc1657.md) interface represents the text content of the node and its descendants.

> [!NOTE]
> `textContent` and [HTMLElement.innerText](Web-API-HTMLElement-innerText--7175173c90.md) are easily confused, but the two properties are [different in important ways](#differences_from_innertext).

## Value

A string, or [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md). Its value depends on the situation:

- If the node is a [document](Web-API-Document--50ea3a2869.md) or a [doctype](https://developer.mozilla.org/en-US/docs/Glossary/doctype), `textContent` returns [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md).

  > [!NOTE]
  > To get _all_ of the text and [CDATA data](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection) for the whole document, use `document.documentElement.textContent`.

- If the node is a [CDATA section](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection), a comment, a [processing instruction](Web-API-ProcessingInstruction--5c322b2c57.md), or a [text node](Web-API-Text--2792566aeb.md), `textContent` returns, or sets, the text inside the node, i.e., the [Node.nodeValue](https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeValue).
- For other node types, `textContent` returns the concatenation of the `textContent` of every child node, excluding comments and processing instructions. (This is an empty string if the node has no children.)

> [!WARNING]
> Setting `textContent` on a node removes _all_ of the node's children and replaces them with a single text node with the given string value.

### Differences from innerText

Don't get confused by the differences between `Node.textContent` and [HTMLElement.innerText](Web-API-HTMLElement-innerText--7175173c90.md). Although the names seem similar, there are important differences:

- `textContent` gets the content of _all_ elements, including [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) and [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) elements. In contrast, `innerText` only shows "human-readable" elements.
- `textContent` returns every element in the node. In contrast, `innerText` is aware of styling and won't return the text of "hidden" elements.
  - Moreover, since `innerText` takes CSS styles into account, reading the value of `innerText` triggers a [reflow](https://developer.mozilla.org/en-US/docs/Glossary/reflow) to ensure up-to-date computed styles. (Reflows can
    be computationally expensive, and thus should be avoided when possible.)

### Differences from innerHTML

[Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md) gets or sets HTML, as its name indicates. We advise against using `innerHTML` to get or set text inside an element because it deals with raw HTML rather than plain text and can be susceptible to [XSS attacks](https://developer.mozilla.org/en-US/docs/Glossary/Cross-site_scripting). Even if you are sure that the text never contains HTML syntax, it is still less semantic and slower because it needs to invoke the HTML parser.

## Examples

Start with this HTML fragment.

```html
<div id="divA">This is <span>some</span> text!</div>
```

You can use `textContent` to get the element's text content:

```js
let text = document.getElementById("divA").textContent;
// The text variable is now: 'This is some text!'
```

If you prefer to set the element's text content, you can do:

```js
document.getElementById("divA").textContent = "This text is different!";
// The HTML for divA is now:
// <div id="divA">This text is different!</div>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent)

## See also

- [HTMLScriptElement.textContent](Web-API-HTMLScriptElement-textContent--b6ebcdd289.md) and [HTMLScriptElement.text](Web-API-HTMLScriptElement-text--4af21fa022.md)
- [HTMLElement.innerText](Web-API-HTMLElement-innerText--7175173c90.md)
- [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md)

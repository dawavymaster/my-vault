---
title: 'MDN — HTMLElement: innerText property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/innerText
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a04940ccc441b8872e233e3249dc12cff4130b70e3818f0e1d55ce50a3543a14
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — HTMLElement: innerText property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLElement: outerText property](Web-API-HTMLElement-outerText--84baa70075.md) · [HTMLScriptElement: innerText property](Web-API-HTMLScriptElement-innerText--16a9ef99a9.md) · [Node: textContent property](Web-API-Node-textContent--bc984df7ef.md) · [`<br>` HTML line break element](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/innerText) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/innertext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/innertext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLElement.innerText`

## Reference text

The **`innerText`** property of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface represents the rendered text content of a node and its descendants.

As a getter, it approximates the text the user would get if they highlighted the contents of the element with the cursor and then copied it to the clipboard.
As a setter this will replace the element's children with the given value, converting any line breaks into [br](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md) elements.

> [!NOTE]
> `innerText` is easily confused with [Node.textContent](Web-API-Node-textContent--bc984df7ef.md), but there are important differences between the two.
> Basically, `innerText` is aware of the rendered appearance of text, while `textContent` is not.

## Value

A string representing the rendered text content of an element.

If the element itself is not [being rendered](https://html.spec.whatwg.org/multipage/rendering.html#being-rendered) (for example, is detached from the document or is hidden from view), the returned value is the same as the [Node.textContent](Web-API-Node-textContent--bc984df7ef.md) property.

> [!WARNING]
> Setting `innerText` on a node removes _all_ of the node's children and replaces them with a single text node with the given string value.

## Examples

This example compares `innerText` with [Node.textContent](Web-API-Node-textContent--bc984df7ef.md).
Note how `innerText` is aware of things like [br](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md) elements, and ignores hidden elements.

### HTML

```html
<h3>Source element:</h3>
<p id="source">
  <style>
    #source {
      color: red;
    }
    #text {
      text-transform: uppercase;
    }
  </style>
  <span id="text">
    Take a look at<br />
    how this text<br />
    is interpreted below.
  </span>
  <span style="display:none">HIDDEN TEXT</span>
</p>
<h3>Result of textContent:</h3>
<textarea id="textContentOutput" rows="18" cols="40" readonly>…</textarea>
<h3>Result of innerText:</h3>
<textarea id="innerTextOutput" rows="6" cols="40" readonly>…</textarea>
```

### JavaScript

```js
const source = document.getElementById("source");
const textContentOutput = document.getElementById("textContentOutput");
const innerTextOutput = document.getElementById("innerTextOutput");

textContentOutput.value = source.textContent;
innerTextOutput.value = source.innerText;
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/innerText)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/innerText)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/innerText)

## See also

- [HTMLScriptElement.innerText](Web-API-HTMLScriptElement-innerText--16a9ef99a9.md)
- [HTMLElement.outerText](Web-API-HTMLElement-outerText--84baa70075.md)
- [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md)

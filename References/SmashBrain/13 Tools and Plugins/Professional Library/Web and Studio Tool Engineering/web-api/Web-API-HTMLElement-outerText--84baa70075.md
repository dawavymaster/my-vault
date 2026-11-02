---
title: 'MDN — HTMLElement: outerText property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/outerText
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a6fefd769c6715e6b99822282112ff89ccadb6a2d49b326f15cae100a1fe4e13
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 215
---

# MDN — HTMLElement: outerText property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: outerHTML property](Web-API-Element-outerHTML--634aa33351.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLElement: innerText property](Web-API-HTMLElement-innerText--7175173c90.md) · [Node: textContent property](Web-API-Node-textContent--bc984df7ef.md) · [`<br>` HTML line break element](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/outerText) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/outertext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/outertext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLElement.outerText`

## Reference text

The **`outerText`** property of the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface returns the same value as [HTMLElement.innerText](Web-API-HTMLElement-innerText--7175173c90.md).
When used as a setter it replaces the whole current node with the given text (this differs from `innerText`, which replaces the content _inside_ the current node).

See [HTMLElement.innerText](Web-API-HTMLElement-innerText--7175173c90.md) for more information and examples showing how both properties are used as getters.

## Value

A string representing the rendered text content of an element and its descendants.

If the element itself is not [being rendered](https://html.spec.whatwg.org/multipage/rendering.html#being-rendered) (for example, is detached from the document or is hidden from view), the returned value is the same as the [Node.textContent](Web-API-Node-textContent--bc984df7ef.md) property.

When used as a setter it replaces the current node with the given text, converting any line breaks into [br](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md) elements.

## Examples

This example highlights the fundamental difference between `outerText` and `innerText` when used as setters (they are the same when used by getters).

> [!NOTE]
> The example is a modified version of [What is the difference between innerText and outerText?](https://stackoverflow.com/questions/18481382/what-is-the-difference-between-innertext-and-outertext/18481435#18481435) (Stack overflow) by [codingintrigue](https://stackoverflow.com/users/571194/codingintrigue), is licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

Consider a page that contains the following HTML:

```html
<div>
  <p>Original content</p>
</div>
```

`outerText` replaces the whole selected element, so the JavaScript `p.outerText = "Whole element replaced"` replaces the whole selected `p` element:

```html
<div>Whole element replaced</div>
```

By contrast, `p.innerText = "Content inside element replaced"` replaces the content _inside_ the selected `p` element:

```html
<div>
  <p>Content inside element replaced</p>
</div>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/outerText)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/outerText)

## See also

- [HTMLElement.innerText](Web-API-HTMLElement-innerText--7175173c90.md)
- [Element.outerHTML](Web-API-Element-outerHTML--634aa33351.md)

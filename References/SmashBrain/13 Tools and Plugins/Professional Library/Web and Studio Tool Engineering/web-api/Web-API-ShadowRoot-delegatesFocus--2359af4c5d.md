---
title: 'MDN — ShadowRoot: delegatesFocus property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/delegatesFocus
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 030bc345759f27614889c8d535b850630d82c4edd3b77c1361514ced782ba923
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 276
---

# MDN — ShadowRoot: delegatesFocus property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: attachShadow() method](Web-API-Element-attachShadow--bf9aad782b.md) · [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) · [`<template>` HTML content template element](../web-html/Web-HTML-Reference-Elements-template--d459404402.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/delegatesFocus) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/delegatesfocus/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/delegatesfocus/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ShadowRoot.delegatesFocus`

## Reference text

The **`delegatesFocus`** read-only property of the [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) interface returns `true` if the shadow root delegates focus, and `false` otherwise.

If `true`, when a non-focusable part of the shadow DOM is clicked, or `.focus()` is called on the host element, the first focusable part inside the host's shadow DOM is given focus, and the shadow host is given any available `:focus` styling.

Focus is of particular importance for keyboard users (including those using screen readers). `delegatesFocus` default behavior is to focus the first focusable element — which may be undesirable if that element is not meant to be part of the tabbing order (for example, an element with `tabindex="-1"`), or if a more 'important' focusable element should receive initial focus (for instance, the first text field rather than the 'close' button which precedes it). In such cases, the `autofocus` attribute can be specified on the element which should receive initial focus. Use the `autofocus` attribute with caution as it can introduce accessibility issues, such as bypassing important content which may go unnoticed due to focus being set to an element later in the DOM order.

The property value is originally set using the `delegatesFocus` property of the object passed to [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md), or using the [`shadowrootdelegatesfocus`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the [`<template>`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element when a shadow root is created declaratively.

## Value

`true` if the shadow root delegates focus, and `false` otherwise.

## Examples

```js
const customElem = document.querySelector("my-shadow-dom-element");
const shadow = customElem.shadowRoot;

// …

// Does it delegate focus?
const hostElem = shadow.delegatesFocus;
```

The [Declarative Shadow DOM with delegated focus](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) example in the `<template>` documentation demonstrates the effects of delegating focus.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/delegatesFocus)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/delegatesFocus)

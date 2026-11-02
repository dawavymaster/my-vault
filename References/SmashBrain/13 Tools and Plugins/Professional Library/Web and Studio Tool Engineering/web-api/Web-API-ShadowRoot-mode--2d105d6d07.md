---
title: 'MDN — ShadowRoot: mode property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/mode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de34076cd6c536a8200d8568cb8bc5062a3506498e053c57b073ab001426bd71
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 159
---

# MDN — ShadowRoot: mode property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: attachShadow() method](Web-API-Element-attachShadow--bf9aad782b.md) · [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) · [`<template>` HTML content template element](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/mode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/mode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/mode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ShadowRoot.mode`

## Reference text

The **`mode`** read-only property of the [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) specifies its mode — either `open` or `closed`.
This defines whether or not the shadow root's internal features are accessible from JavaScript.

When the `mode` of a shadow root is `"closed"`, the shadow root's implementation internals are inaccessible and unchangeable from JavaScript—in the same way the implementation internals of, for example, the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element are inaccessible and unchangeable from JavaScript.

The property value is set using the `mode` property of the object passed to [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md), or using the [`shadowrootmode`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the [`<template>`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element when a shadow root is created declaratively.

## Value

A string value that can have either of the values:

- `open`
  - : Elements of the shadow root are accessible from JavaScript outside the root.
- `closed`
  - : Nodes inside the closed shadow tree cannot be accessed by JavaScript outside of the root.

## Examples

```js
// We create a closed shadow root, that is not accessible
let element = document.createElement("div");
element.attachShadow({ mode: "closed" });
console.log(element.shadowRoot); // logs null as the shadow root is closed

// We create an open shadow root, that is accessible
let element2 = document.createElement("div");
element2.attachShadow({ mode: "open" });
console.log(`The shadow is ${element2.shadowRoot.mode}`); // logs "The shadow is open"
element2.shadowRoot.textContent = "Opened shadow"; // The shadow is open, we can access it from outside
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/mode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/mode)

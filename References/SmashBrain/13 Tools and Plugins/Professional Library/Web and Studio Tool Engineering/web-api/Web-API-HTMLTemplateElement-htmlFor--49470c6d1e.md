---
title: 'MDN — HTMLTemplateElement: htmlFor property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/htmlFor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed37d41c4470b5032ccbc6d6c273613b1acb7b7cc3f7e147dec3feb046030e39
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
upstream_status:
- experimental
---

# MDN — HTMLTemplateElement: htmlFor property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md) · [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) · [`<template>` HTML content template element](../web-html/Web-HTML-Reference-Elements-template--d459404402.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/htmlFor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltemplateelement/htmlfor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltemplateelement/htmlfor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLTemplateElement.htmlFor`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/htmlFor)

The **`htmlFor`** property of the [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md) interface is the ID of the Processing Instruction marker to replace with the contents of the associated `<template>` element. It reflects the value of, and is used to set and get the [`for`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) content attribute.

## Value

A string containing the ID of the Processing Instruction marker to replace with the contents of this `<template>` element.

## Description

The `for` attribute of a `<template>` element is used for [template out-of-order patching](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) using `<?marker>` and `<?start>`/`<?end>` [processing instruction](Web-API-ProcessingInstruction--5c322b2c57.md) markers. Those markers are replaced with the contents of the `<template>` element when it is parsed and processed.

The `htmlFor` attribute provides JavaScript access to the attribute value. `htmlFor` is used instead of `for` to avoid clashing with the JavaScript `for` reserved word ([this is no longer strictly necessary, so may change in the future](https://github.com/whatwg/html/issues/9379)).

## Examples

### Basic usage

```html
<template for="my-identifier"> Lorem Ipsum... </template>
```

```js
console.log(document.querySelector("template").htmlFor);
// my-identifier
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/htmlFor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/htmlFor)

## See also

- [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md)

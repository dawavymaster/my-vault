---
title: 'MDN — HTMLTemplateElement: shadowRootMode property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/shadowRootMode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8dd227c3cd923fd8a88875ac894a52481cec19bf81c5470b979cf6baaf11f7b0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — HTMLTemplateElement: shadowRootMode property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md) · [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) · [ShadowRoot: mode property](Web-API-ShadowRoot-mode--2d105d6d07.md) · [`<template>` HTML content template element](../web-html/Web-HTML-Reference-Elements-template--d459404402.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/shadowRootMode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltemplateelement/shadowrootmode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltemplateelement/shadowrootmode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLTemplateElement.shadowRootMode`

## Reference text

The **`shadowRootMode`** property of the [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md) interface reflects the value of the [`shadowrootmode`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the associated [`<template>`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element.

> [!NOTE]
> This property is not useful for developers, and is only documented for completeness.
> If a `<template>` element is used to declaratively create a [`ShadowRoot`](Web-API-ShadowRoot--5907a1a93f.md), then this object and property do not exist.
> Otherwise, if an `HTMLTemplateElement` is created, the value of this property is irrelevant because the object is not a shadow root and cannot subsequently be changed to a shadow root.

## Value

Reflects the value of the [`shadowrootmode`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the associated [`<template>`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/shadowRootMode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/shadowRootMode)

## See also

- [`shadowrootmode`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the `<template>` element
- [`ShadowRoot.mode`](Web-API-ShadowRoot-mode--2d105d6d07.md)

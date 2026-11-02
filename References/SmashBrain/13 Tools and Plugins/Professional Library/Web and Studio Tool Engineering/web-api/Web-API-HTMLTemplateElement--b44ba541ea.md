---
title: MDN — HTMLTemplateElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d097abde2eb2334f88847e44e96a94f6b1326564bc4c8f7d6fee9015e18cc2ed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 290
---

# MDN — HTMLTemplateElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLTemplateElement: content property](Web-API-HTMLTemplateElement-content--d461203e1c.md) · [HTMLTemplateElement: htmlFor property](Web-API-HTMLTemplateElement-htmlFor--49470c6d1e.md) · [HTMLTemplateElement: shadowRootClonable property](Web-API-HTMLTemplateElement-shadowRootClonable--85b01e0642.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltemplateelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltemplateelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLTemplateElement`

## Reference text

The **`HTMLTemplateElement`** interface enables access to the contents of an HTML [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element.

> [!NOTE]
> An HTML parser can create either an `HTMLTemplateElement` or a [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) when it parses a [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element, depending on the `<template>` attributes.
> If an `HTMLTemplateElement` is created the "shadow" attributes are reflected from the template.
> However these are not useful, because an `HTMLTemplateElement` is not a shadow root and cannot subsequently be changed to a shadow root.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement)

## Instance properties

_This interface inherits the properties of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [content](Web-API-HTMLTemplateElement-content--d461203e1c.md) *[read-only]*
  - : A read-only [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) which contains the DOM subtree representing the [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element's template contents.
- [htmlFor](Web-API-HTMLTemplateElement-htmlFor--49470c6d1e.md) *[experimental]*
  - : A string reflecting the [`for`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) HTML attribute, containing the ID of the Processing Instruction marker to replace with the contents of this `<template>` element.
- [shadowRootMode](Web-API-HTMLTemplateElement-shadowRootMode--ba7350eae4.md)
  - : A string that reflects the value of the [`shadowrootmode`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the associated `<template>` element.
- [shadowRootDelegatesFocus](Web-API-HTMLTemplateElement-shadowRootDelegatesFocus--4635f1512c.md)
  - : A boolean that reflects the value of the [`shadowrootdelegatesfocus`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the associated `<template>` element.
- [shadowRootClonable](Web-API-HTMLTemplateElement-shadowRootClonable--85b01e0642.md)
  - : A boolean that reflects the value of the [`shadowrootclonable`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the associated `<template>` element.
- [shadowRootCustomElementRegistry](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/shadowRootCustomElementRegistry)
  - : A string that reflects the value of the [`shadowrootcustomelementregistry`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the associated `<template>` element, indicating that the declarative shadow root will use a scoped [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md).
- [shadowRootSerializable](Web-API-HTMLTemplateElement-shadowRootSerializable--15b6fbdb82.md)
  - : A boolean that reflects the value of the [`shadowrootserializable`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the associated `<template>` element.
- [shadowRootSlotAssignment](Web-API-HTMLTemplateElement-shadowRootSlotAssignment--d916c0f376.md)
  - : A string that reflects the value of the [`shadowrootslotassignment`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the associated `<template>` element.

## Instance methods

_This interface inherits the methods of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement)

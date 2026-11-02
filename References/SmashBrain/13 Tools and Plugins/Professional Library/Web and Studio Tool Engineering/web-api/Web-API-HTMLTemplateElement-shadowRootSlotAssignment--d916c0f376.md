---
title: 'MDN — HTMLTemplateElement: shadowRootSlotAssignment property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/shadowRootSlotAssignment
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 060bd38e7b9de225659e0c9b1e1276aa414c41a2d5ddd4d95f2e7abf1f78e9cf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 326
---

# MDN — HTMLTemplateElement: shadowRootSlotAssignment property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: attachShadow() method](Web-API-Element-attachShadow--bf9aad782b.md) · [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md) · [ShadowRoot: slotAssignment property](Web-API-ShadowRoot-slotAssignment--8db92578a2.md) · [Using templates and slots](Web-API-Web_components-Using_templates_and_slots--35b78cee69.md) · [`<template>` HTML content template element](../web-html/Web-HTML-Reference-Elements-template--d459404402.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/shadowRootSlotAssignment) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltemplateelement/shadowrootslotassignment/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltemplateelement/shadowrootslotassignment/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLTemplateElement.shadowRootSlotAssignment`

## Reference text

The **`shadowRootSlotAssignment`** property of the [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md) interface indicates whether the element has been configured to use [named or unnamed slot assignment](Web-API-Web_components-Using_templates_and_slots--35b78cee69.md).

This property can be used to [detect support for the declarative attribute](#feature_detection_for_shadowrootslotassignment) on the [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element.

The property can't be read to determine the slot assignment method of a shadow root.
This is because a `<template>` element declaration results in the creation of either an `HTMLTemplateElement` or a `ShadowRoot`.
If a shadow root is created, then the `HTMLTemplateElement` does not, so you can't use it to check the slot assignment.
If a `HTMLTemplateElement` is created then it isn't a shadow root, and it can't easily be changed into one - so the value is irrelevant

If defined, it reflects the value of the [`shadowrootslotassignment`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the associated [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element.

## Value

A string that reflects the value of the [`shadowrootslotassignment`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the associated [`<template>`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element.
Possible values are `"named"` and `"manual"`.

## Examples

### Feature detection for `shadowrootslotassignment`

If you're declaratively creating shadow roots that rely on unnamed slot assignment, using [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) elements, you can use the existence of this property on the `HTMLTemplateElement` to feature check for support.
This works because the property was added as the same time as unnamed assignment using the `"manual"` value.

```js
const isShadowRootSlotAssignmentSupported = Object.hasOwn(
  HTMLTemplateElement.prototype,
  "shadowRootSlotAssignment",
);
```

The value of `isShadowRootSlotAssignmentSupported` could then be used to fall back to attaching the shadow root with [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md), or to inform the user of what browser versions they need to use.

Note that if you're using named slot assignment there is no need to feature check for `shadowrootslotassignment`, because named assignment is supported by default.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/shadowRootSlotAssignment)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/shadowRootSlotAssignment)

## See also

- [`shadowrootslotassignment`](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) attribute of the `<template>` element
- [`ShadowRoot.slotAssignment`](Web-API-ShadowRoot-slotAssignment--8db92578a2.md)

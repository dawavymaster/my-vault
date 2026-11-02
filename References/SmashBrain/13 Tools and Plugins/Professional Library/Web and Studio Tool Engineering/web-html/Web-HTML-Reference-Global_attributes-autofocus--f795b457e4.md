---
title: MDN — `autofocus` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/autofocus
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da245b6d27a4a221b3050c4ba38777ed3000618054efd2f2e20f51871a086006
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 272
---

# MDN — `autofocus` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<dialog>` HTML dialog element](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) · [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) · [`contenteditable` HTML global attribute](Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) · [`popover` HTML global attribute](Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) · [URI fragment](../web-uri/Web-URI-Reference-Fragment--4ebdbf920a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/autofocus) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/autofocus/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/autofocus/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.autofocus`

## Reference text

The **`autofocus`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) is a Boolean attribute indicating whether the element should be focused on page load or, if it is nested inside a [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) or [`popover`](Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) element, when the `<dialog>` or popover is shown.

```html
<input name="q" autofocus />
```

Only one element inside a document, `<dialog>` element, or popover may have this attribute specified. If applied to multiple elements, the first focusable one will receive focus.

> [!NOTE]
> The `autofocus` attribute applies to all elements, not just form controls. For example, it might be used on a [contenteditable](Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) area.

> [!NOTE]
> On page load, if a [URI fragment identifier](../web-uri/Web-URI-Reference-Fragment--4ebdbf920a.md) is specified and identifies an element, the element with the `autofocus` attribute does not receive focus via the `autofocus` attribute. Generally, the element indicated by the fragment receives focus instead.

## Accessibility concerns

Automatically focusing a form control can confuse visually-impaired people using screen-reading technology and people with cognitive impairments. When `autofocus` is assigned, screen-readers "teleport" their user to the form control without warning them beforehand.

Use careful consideration for accessibility when applying the `autofocus` attribute. Automatically focusing on a control can cause the page to scroll on load. The focus can also cause dynamic keyboards to display on some touch devices. While a screen reader will announce the label of the form control receiving focus, the screen reader will not announce anything before the label, and the sighted user on a small device will equally miss the context created by the preceding content.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/autofocus)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/autofocus)

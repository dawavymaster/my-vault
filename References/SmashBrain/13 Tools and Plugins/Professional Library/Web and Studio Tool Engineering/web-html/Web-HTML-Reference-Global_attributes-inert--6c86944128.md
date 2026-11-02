---
title: MDN — `inert` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inert
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ecd2c0aad08cac84d0e9c3ed649823779cea214f9eb4ccdb648432b5b1a1916a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 468
---

# MDN — `inert` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: click event](../web-api/Web-API-Element-click_event--d744aafd10.md) · [HTMLDialogElement: showModal() method](../web-api/Web-API-HTMLDialogElement-showModal--120b4d756c.md) · [HTMLElement: inert property](../web-api/Web-API-HTMLElement-inert--3a4ac21d18.md) · [`interactivity` CSS property](../web-css/Web-CSS-Reference-Properties-interactivity--05ef21dc6a.md) · [`user-select` CSS property](../web-css/Web-CSS-Reference-Properties-user-select--7bc5a7e0da.md) · [`disabled` HTML attribute](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inert) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/inert/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/inert/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.inert`

## Reference text

The **`inert`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) is a Boolean attribute indicating that the element and all of its flat tree descendants become _inert_. The `inert` attribute can be added to sections of content that should not be interactive. When an element is inert, it along with all of the element's descendants, including normally interactive elements such as links, buttons, and form controls are disabled because they cannot receive focus or be clicked. The `inert` attribute can also be added to elements that should be offscreen or hidden. An inert element, along with its descendants, gets removed from the tab order and accessibility tree.

Modal [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md)s generated with [`showModal()`](../web-api/Web-API-HTMLDialogElement-showModal--120b4d756c.md) escape inertness, meaning that they don't inherit inertness from their ancestors, but can be made inert by having the `inert` attribute explicitly set on themselves. No other element can escape inertness.

> [!NOTE]
> While `inert` is a global attribute and can be applied to any element, it is generally used for sections of content. To make individual controls "inert", consider using the [`disabled`](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md) attribute, along with CSS [:disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:disabled) styles, instead.

Inert HTML elements and their flat tree descendants:

- Do not have [click](../web-api/Web-API-Element-click_event--d744aafd10.md) events fired when clicked on.
- Cannot be focused and [focus](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event) events cannot be fired on them.
- Are not searchable via browser find-in-page features (none of their content is found/matched).
- Disallow users from selecting text contained within their content — akin to using the CSS property [user-select](../web-css/Web-CSS-Reference-Properties-user-select--7bc5a7e0da.md) to disable text selection.
- Cannot have otherwise-editable content edited. This includes, for example, the contents of textual [input](Web-HTML-Reference-Elements-input--468e218f3a.md) fields, and text elements with [`contenteditable`](Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) set on them.
- Are hidden from assistive technologies as they are excluded from the accessibility tree.

The following other features can be used to set an element and its descendants to an inert state:

- The CSS [interactivity](../web-css/Web-CSS-Reference-Properties-interactivity--05ef21dc6a.md) property.
- The [HTMLElement.inert](../web-api/Web-API-HTMLElement-inert--3a4ac21d18.md) DOM property.

## Accessibility concerns

Use careful consideration for accessibility when applying the `inert` attribute. By default, there is no visual way to tell whether or not an element or its subtree is inert. As a web developer, it is your responsibility to clearly indicate the content parts that are active and those that are inert.

While providing visual and non-visual cues about content inertness, also remember that the visual viewport may contain only sections of content. Users may be zoomed in to a small section of content, or users may not be able to view the content at all. Inert sections not being obviously inert can lead to frustration and bad user experience.

## Examples

In this example, the second [div](Web-HTML-Reference-Elements-div--54711d13fa.md) and all of its descendants are made inert via the `inert` attribute:

```html
<div>
  <label for="button1">Button 1</label>
  <button id="button1">I am not inert</button>
</div>
<div inert>
  <label for="button2">Button 2</label>
  <button id="button2">I am inert</button>
</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inert)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inert)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inert)

## See also

- HTML [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element
- [HTMLElement.inert](../web-api/Web-API-HTMLElement-inert--3a4ac21d18.md) DOM property
- CSS [interactivity](../web-css/Web-CSS-Reference-Properties-interactivity--05ef21dc6a.md) property

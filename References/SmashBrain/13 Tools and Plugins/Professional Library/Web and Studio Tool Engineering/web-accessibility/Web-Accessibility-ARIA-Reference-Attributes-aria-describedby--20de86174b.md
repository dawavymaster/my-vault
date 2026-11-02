---
title: 'MDN — ARIA: aria-describedby attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-describedby
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dea630662d5da5855b0b5b8ffbeffcf044fdd9e031051f609ceaf16953a1973f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 617
---

# MDN — ARIA: aria-describedby attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: ariaDescribedByElements property](../web-api/Web-API-Element-ariaDescribedByElements--57840b56b6.md) · [ElementInternals: ariaDescribedByElements property](../web-api/Web-API-ElementInternals-ariaDescribedByElements--8ed319e5c9.md) · [ARIA: aria-description attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-description--40f3337a76.md) · [ARIA: aria-details attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-describedby) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-describedby/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-describedby/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-describedby`

## Reference text

The global `aria-describedby` attribute identifies the element (or elements) that describes the element on which the attribute is set.

## Description

The `aria-describedby` attribute lists the [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md)s of the elements that describe the object. It is used to establish a relationship between widgets or groups and the text that describes them.

The `aria-describedby` attribute is not limited to form controls. It can also be used to associate static text with widgets, groups of elements, regions that have a heading, definitions, and more. The `aria-describedby` attribute can be used with semantic HTML elements and with elements that have an ARIA [`role`](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md).

The `aria-describedby` attribute is very similar to the [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) attribute. While `aria-labelledby` lists the `id`s of the labels or elements that describe the essence of an object, `aria-describedby` lists the `id`s of the descriptions or elements providing more information that the user might need. Both `aria-labelledby` and `aria-describedby` reference other elements to calculate a text alternative, but a label should be concise, while a description is intended to provide more verbose information; a label describes the essence of an object, while a description provides more information that the user might need.

The elements linked via `aria-describedby` don't need to be visible. It is possible to reference an element even if that element is hidden. For example, a form control can have a description that is hidden by default and revealed on request using a disclosure widget like a "more information" icon. The sighted users click on the icon to view the description, while assistive technology users can immediately access it as the description is referenced from that form control with `aria-describedby`.

The `aria-describedby` property is appropriate when the associated content contains plain text. If the content is extensive, contains useful semantics, or has a complex structure requiring user navigation, use [`aria-details`](Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) instead. `aria-details` allows assistive technology users to visit the associated structured content and provides additional navigation commands, making it easier to understand the structure, or to experience the information in smaller pieces.

> [!NOTE]
> The `aria-describedby` content should only be a text string. If there are important underlying semantics in the content, consider using [`aria-details`](Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md).

## Example

```html
<button aria-describedby="trash-desc">Move to trash</button>
…
<p id="trash-desc">
  Items in the trash will be permanently removed after 30 days.
</p>
```

> [!NOTE]
> The `aria-describedby` attribute is not designed to reference descriptions from external resources. As its value is one or more `id`s (space-separated if multiple), it must reference elements in the same DOM document.

## Values

- ID reference list
  - : The `id` or space-separated list of element `id`s that describe the current element.

## Associated interfaces

- [Element.ariaDescribedByElements](../web-api/Web-API-Element-ariaDescribedByElements--57840b56b6.md)
  - : The `ariaDescribedByElements` property is part of each element's interface.
    Its value is an array of subclasses of [Element](../web-api/Web-API-Element--269bf6482f.md) that reflect the `id` references in the `aria-describedby` attribute ([with some caveats](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)).
- [ElementInternals.ariaDescribedByElements](../web-api/Web-API-ElementInternals-ariaDescribedByElements--8ed319e5c9.md)
  - : The `ariaDescribedByElements` property is part of each custom element's interface.
    Its value is an array of subclasses of [Element](../web-api/Web-API-Element--269bf6482f.md) that reflect the `id` references in the `aria-describedby` attribute ([with some caveats](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)).

## Associated roles

Used in **all** roles. Usable in all HTML elements as well.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-describedby)

## See also

- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)
- [`aria-description`](Web-Accessibility-ARIA-Reference-Attributes-aria-description--40f3337a76.md)
- [`aria-details`](Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md)
- [Browser and AT support for `aria-describedby`](https://a11ysupport.io/tech/aria/aria-describedby_attribute)

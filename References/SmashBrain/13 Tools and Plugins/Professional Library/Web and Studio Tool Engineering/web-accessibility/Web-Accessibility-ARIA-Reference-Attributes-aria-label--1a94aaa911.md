---
title: 'MDN — ARIA: aria-label attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-label
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 546284ae0191fc6531d3f60595b7675b42786b6a9f5efe7cc8a3e217e8df1b90
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1150
---

# MDN — ARIA: aria-label attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessible name](../glossary/Glossary-Accessible_name--71e33c7353.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-description attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-description--40f3337a76.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-label) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-label/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-label/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-label`

## Reference text

The `aria-label` attribute defines a string value that can be used to name an element, as long as the element's role does not [prohibit naming](#associated_roles).

## Description

Sometimes, the default [accessible name](../glossary/Glossary-Accessible_name--71e33c7353.md) of an element is missing or the accessible name does not accurately describe the contents of the element and there is no content visible in the DOM that can be associated with the object to give it meaning. A common example of such an element is a button containing an SVG icon without any text.

In cases where an element that is not part of the [prohibited list](#associated_roles), has no accessible name or an accessible name is not accurate and there is no content visible in the DOM that can be referenced via the [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) attribute, the `aria-label` attribute can be used to define a string that labels the interactive element on which it is set. This provides the element an accessible name.

The code below shows an example of how to use the `aria-label` attribute to provide an accessible name for a `<button>` element. The button in this example contains an SVG graphic and lacks textual content, making the `aria-label` essential for screen reader users to understand its function, which in this case is "Close".

```html
<button aria-label="Close">
  <svg
    aria-hidden="true"
    focusable="false"
    width="17"
    height="17"
    xmlns="http://www.w3.org/2000/svg">
    <path
      d="m.967 14.217 5.8-5.906-5.765-5.89L3.094.26l5.783 5.888L14.66.26l2.092 2.162-5.766 5.889 5.801 5.906-2.092 2.162-5.818-5.924-5.818 5.924-2.092-2.162Z"
      fill="black" />
  </svg>
</button>
```

```js
document.querySelector("button").addEventListener("click", () => {
  myDialog.close();
});
```

> [!NOTE]
> `aria-label` is intended for naming elements where the implicit or explicit role does not prohibit naming. It is strongly recommended to prioritize the use of `aria-labelledby` over `aria-label` if a visible label exists for the element to reference and receive its name from.

Most content has an accessible name generated from its immediate wrapping element's text content. Accessible names can also be created by certain attributes or associated elements.

By default, a button's accessible name is the content between the opening and closing [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) tags, an image's accessible name is the content of its [`alt`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute, and a form input's accessible name is the content of the associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element.

If none of these options are available or if the default accessible name is not appropriate, use the `aria-label` attribute to define the accessible name of an element.

> [!NOTE]
> While `aria-label` can be used on any element that can have an accessible name, in practice however, it is supported only on interactive elements, [widgets](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md), [landmarks](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md), images, and iframes.

When using `aria-label`, you also need to consider [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md):

- `aria-label` can be used in cases where text that could label the element is _not_ visible. If there is visible text that labels an element, use `aria-labelledby` instead.
- The purpose of `aria-label` is the same as `aria-labelledby`. Both provide an accessible name for an element. If there is no visible name for the element you can reference, use `aria-label` to provide the user with a recognizable accessible name. If label text is available in the DOM and it's possible to reference it for an acceptable user experience, prefer to use `aria-labelledby`. Don't use both on the same element because `aria-labelledby` will take precedence over `aria-label` if both are applied.

Keep the following additional guidelines in mind when using `aria-label`:

- The `aria-label` attribute can be used with regular, semantic HTML elements; it is not limited to elements that have an [ARIA `role`](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) assigned.
- Don't "overuse" `aria-label`. Remember that it's primarily for assistive technologies. To provide additional instructions or to clarify the UI, use visible text with `aria-describedby` or [`aria-description`](Web-Accessibility-ARIA-Reference-Attributes-aria-description--40f3337a76.md), not `aria-label`. Instructions should be accessible to all users, not just to those with screen readers (or preferably, make your UI more intuitive).

  > [!NOTE]
  > Since `aria-label` content isn't displayed outside assistive technologies, consider making important information visible for all users.

- Not all elements can be given an accessible name. Neither `aria-label` nor `aria-labelledby` should be used with inline structural roles such as with `code`, `term`, and `emphasis`, and roles not mapped to the accessibility API, including `none`. The `aria-label` attribute is intended for elements including links, videos, form controls, and those with [landmark roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) or [widget roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md); `aria-label` provides an accessible name when no visible label exists in the DOM.
- If you assign a `title` to an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), define an `alt` attribute for an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), or add [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) for an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), `aria-label` is not necessary. However, if an `aria-label` attribute is present, it will take precedence over the iframe's `title`, the image's `alt`, or the input's `<label>` text as the accessible name for that element.

## Values

- `<string>`
  - : A string of text that will be the accessible name for the object.

## Associated interfaces

- [Element.ariaLabel](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLabel)
  - : The [`ariaLabel`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLabel) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-label` attribute.
- [ElementInternals.ariaLabel](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaLabel)
  - : The [`ariaLabel`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaLabel) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-label` attribute.

## Associated roles

Used in almost all roles **except** roles that cannot be provided an accessible name by the author.

The `aria-label` attribute is **NOT** supported in:

- [`caption`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`code`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`definition`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`deletion`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`emphasis`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`generic`](Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md)
- [`insertion`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`mark`](Web-Accessibility-ARIA-Reference-Roles-mark_role--2d9c5b1571.md)
- [`paragraph`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) / [`none`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role)
- [`strong`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`subscript`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`suggestion`](Web-Accessibility-ARIA-Reference-Roles-suggestion_role--da9b974454.md)
- [`superscript`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`term`](Web-Accessibility-ARIA-Reference-Roles-term_role--5953c0de4d.md)
- [`time`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-label)

## See also

- [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element
- [`aria-description`](Web-Accessibility-ARIA-Reference-Attributes-aria-description--40f3337a76.md)
- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)
- [Using HTML landmark roles to improve accessibility](https://developer.mozilla.org/en-US/blog/aria-accessibility-html-landmark-roles/) on MDN blog (2023)

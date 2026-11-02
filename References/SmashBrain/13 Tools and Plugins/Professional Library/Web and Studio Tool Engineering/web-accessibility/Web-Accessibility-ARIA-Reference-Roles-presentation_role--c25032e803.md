---
title: 'MDN — ARIA: presentation role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/presentation_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a9ba2d47e9b237883f7db17f58f01f9991d21e292e4149f5583a44c94f975421
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 529
---

# MDN — ARIA: presentation role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-describedby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) · [ARIA: aria-hidden attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [`<h1>–<h6>` HTML section heading elements](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/presentation_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/presentation_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/presentation_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#presentation`

## Reference text

The `presentation` role and its synonym `none` remove an element's implicit ARIA semantics from being exposed to the accessibility tree.

The content of the element will still be available to assistive technologies; it is only the semantics of the container — and in some instance, required associated descendants — which will no longer expose their mappings to the accessibility API.

## Description

While ARIA is primarily used to express semantics, there are some situations where hiding an element's semantics from assistive technologies is helpful. This is done with the `presentation` role or its synonym role `none`, which declare that an element is being used only for presentation and therefore does not have any accessibility semantics.

Writing `<h2 role="presentation">Democracy Dies in Darkness</h2>` removes the heading semantics of the [h2](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) element, making it the equivalent of `<div>Democracy Dies in Darkness</div>`. The heading role semantics are removed, but the content itself is still available.

When an element has required descendants, such as the various [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), elements and [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)s children of a [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) or [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md), the `presentation` or `none` role on the table or list removes the default semantics of the element on which it was applied and their required descendant elements.

If `presentation` or `none` is applied to a [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element, the descendant [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md), [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md), and [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) elements inherit the role and are thus not exposed to assistive technologies. But, elements inside of the [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) and [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) elements, including nested tables, are exposed to assistive technologies.

```html
<ul role="presentation">
  <li>
    <a href="#">Link 1</a>
  </li>
  <li>
    <a href="#">Link 2</a>
  </li>
  <li>
    <a href="#">Link 3</a>
  </li>
</ul>
```

Because the `presentation` role was applied to the [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) element, every child [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) element inherits the `presentation` role. This is because ARIA requires the `listitem` elements to have a parent `list` element. While the [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) elements, in this case, are not exposed to assistive technologies, descendants of those required elements are exposed. If we had nested a list within one of those [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)'s, they would be visible to assistive technologies. For elements with no required children, any elements nested inside the element with `role="presentation"` or `role="none"` preserve their semantics. In this case, the [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements contained inside of those [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) elements are exposed.

The [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) is a special case. Its role would have been exposed even if it had the `presentation` or `none` role directly applied to it. Browsers ignore `role="presentation"` and `role="none"` on focusable elements, including link and inputs, or anything with a [tabindex](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) attribute set. Browsers also ignore the inclusion of the role if any of the element contains any global ARIA states and properties, such as [`aria-describedby`](Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md).

> [!NOTE]
> The element with `role="presentation"` is not part of the accessibility tree and should not have an accessible name. Do **not** use [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) or [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md).

### Associated WAI-ARIA roles, states, and properties

None. If a global ARIA state and property is set, `presentation` or `none` will be ignored, and the implicit role of the element will be used.

## Examples

```html
<hr role="none" />
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/presentation_role)

## See also

- [`aria-hidden`](Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) versus [`role="presentation/none"`](https://www.scottohara.me/blog/2018/05/05/hidden-vs-none.html) - by Scott O'Hara

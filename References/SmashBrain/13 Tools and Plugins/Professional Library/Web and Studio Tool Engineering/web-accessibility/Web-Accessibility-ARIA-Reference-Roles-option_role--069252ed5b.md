---
title: 'MDN — ARIA: option role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/option_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bac1b312a242ca91a4b6a7ee84cb7463130c0f5e6714c4f9e24dcecaa533c1ce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 788
---

# MDN — ARIA: option role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessibility tree](../glossary/Glossary-Accessibility_tree--add096b20c.md) · [ARIA: aria-busy attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md) · [ARIA: aria-checked attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) · [ARIA: aria-disabled attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md) · [ARIA: aria-hidden attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) · [ARIA: aria-invalid attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/option_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/option_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/option_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#option', 'https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-scrollable/']`

## Reference text

The `option` role is used for selectable items in a `listbox`.

## Description

The `option` role is used to identify selections a user can make in a [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md). These options are similar to the [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements in a [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element, but they can contain images.

All selectable options should have [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) match their state, `true` when selected and `false` when not. If an option is not selectable, `aria-selected` can be omitted. A disabled option can have [`aria-disabled="true"`](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md) and `aria-selected="false"` to communicate to the user that the option is present, albeit disabled.

The `option` role is for identifying selectable choices of a `listbox`. Options must be provided an accessible name. Generally, the accessible name for an option should come from the element's descendant content.

Authors can also explicitly provide an accessible name by specifying [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) or [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) to the element with the `option` role. If using `aria-label` or `aria-labelledby`, and the option also displays a visible text label, authors must ensure they adhere to <a href="https://www.w3.org/WAI/WCAG21/Understanding/label-in-name.html">WCAG Success Criterion 2.5.3 Label in Name</a>.

It is highly recommended to use a [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element or an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element with the `checkbox` or `radio` type instead, when possible. These native HTML elements provide keyboard interactivity to manage focus for all the descendants for you automatically.

### All descendants are presentational

There are some types of user interface components that, when represented in a platform accessibility API, can only contain text. Accessibility APIs do not have a way of representing semantic elements contained in an `option`. To deal with this limitation, browsers automatically apply role [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) to all descendant elements of any `option` element as it is a role that does not support semantic children.

For example, consider the following `option` element, which contains a heading.

```html
<div role="option"><h3>Title of my option</h3></div>
```

Because descendants of `option` are presentational, the following code is equivalent:

```html
<div role="option"><h3 role="presentation">Title of my option</h3></div>
```

From the assistive technology user's perspective, the heading does not exist since the previous code snippets are equivalent to the following in the [accessibility tree](../glossary/Glossary-Accessibility_tree--add096b20c.md):

```html
<div role="option">Title of my option</div>
```

### Associated ARIA roles, states, and properties

#### Associated Roles

- [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md)
  - : An `option` _must_ be contained in or owned by a `listbox`.

#### States and Properties

- [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md)
  - : Used to describe the selection state of the option.

- [`aria-checked`](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md)
  - : Used to describe the checked state when options are used in a multiple selection fashion. Supports `true`, `false` and `mixed`. Optional.

- [`aria-posinset`](Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md)
  - : Used to describe the position in the set of options when it does not match the DOM, such as virtual scrolling where only some options are present at a time. Optional.

- [`aria-setsize`](Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md)
  - : Used in conjunction with `aria-posinset` to declare the total number of options. Optional.

- [`aria-disabled`](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md)
  - : Used to indicate that the option is present but not editable. Optional.

- [`aria-hidden`](Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md)
  - : Used to hide the option from accessibility tools. It should only be used to hide non-visible content or visible content if it improves the experience of assistive technology, such as redundant content. Optional.

- [`aria-invalid`](Web-Accessibility-ARIA-Reference-Attributes-aria-invalid--077202b8e7.md)
  - : Used to indicate that the value of the option is considered invalid by the application. Optional.

- [`aria-busy`](Web-Accessibility-ARIA-Reference-Attributes-aria-busy--5763d80611.md)
  - : Used to indicate that an element is being modified, such as while it is loading. Optional.

- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)
  - : Used to indicate which element labels the option. The content of the option should be used instead where appropriate. Optional.

- [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)
  - : Used to label the option. If the label is present in the DOM, `aria-labelledby` should be used instead. Optional.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/option_role)

## See also

- HTML [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element
- HTML [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element
- HTML [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) element
- [ARIA: `combobox` role](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)
- [ARIA: `list` role](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md)
- [ARIA: `listbox` role](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md)

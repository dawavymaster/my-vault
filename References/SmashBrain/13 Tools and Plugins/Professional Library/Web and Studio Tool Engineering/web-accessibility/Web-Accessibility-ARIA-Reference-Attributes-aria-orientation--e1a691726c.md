---
title: 'MDN — ARIA: aria-orientation attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-orientation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 94bd5ca2ed200ef43f10f8666102a2cb4b2ecc7a1ad9ec2c5ecd0ba700c05efc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 522
---

# MDN — ARIA: aria-orientation attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: listbox role](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md) · [ARIA: menu role](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md) · [ARIA: menubar role](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md) · [ARIA: radiogroup role](Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-orientation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-orientation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-orientation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-orientation`

## Reference text

The `aria-orientation` attribute indicates whether the element's orientation is horizontal, vertical, or unknown/ambiguous.

## Description

It may be important for the user to know the orientation to know how to navigate certain widgets, as orientation impacts the expected behaviors of the left, right, up and down arrows. The `aria-orientation` attribute is used to indicate to assistive technology users whether an element's orientation is `horizontal` or `vertical`, or `undefined`.

Several widgets have default orientations:

Horizontal by default:

- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`tablist`](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md)
- [`toolbar`](Web-Accessibility-ARIA-Reference-Roles-toolbar_role--a7c3f46f37.md)
- [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md)

Vertical by default:

- [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md)
- [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md)
- [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md)
- [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md)

Each [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md) should have `aria-orientation` consistent with the separator's orientation.

When nodes in a tree are arranged horizontally instead of its default vertical orientation, or when a tab list is vertical instead of its default horizontal, the down arrow performs as a right arrow normally would, and the up arrow performs as a left arrow normally would. In these instances, assistive technology users need to know the widget's orientation so as to navigate correctly.

Up and down arrows are generally available for normal browser scrolling, even when focus is inside a tree or tab list. Include `aria-orientation` to enable alerting users when a widget doesn't have the default, expected orientation and associated navigation.

Always remember that ARIA only modifies how assistive technology presents content to your users; altering the behavior of arrow keys requires JavaScript.

## Values

- `horizontal`
  - : The element is oriented horizontally.
- `undefined` (default)
  - : The element's orientation is unknown/ambiguous.
- `vertical`
  - : The element is oriented vertically.

## Associated interfaces

- [Element.ariaOrientation](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaOrientation)
  - : The [`ariaOrientation`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaOrientation) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-orientation` attribute.
- [ElementInternals.ariaOrientation](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaOrientation)
  - : The [`ariaOrientation`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaOrientation) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-orientation` attribute.

## Associated roles

Used in roles:

- [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md)
- [`select`](Web-Accessibility-ARIA-Reference-Roles-select_role--f0ee2db130.md)
- [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`tablist`](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md)
- [`toolbar`](Web-Accessibility-ARIA-Reference-Roles-toolbar_role--a7c3f46f37.md)

Inherited into roles:

- [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md)
- [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md)
- [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md)
- [`radiogroup`](Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md)
- [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md)
- [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-orientation)

## See also

- [Understanding WCAG: Keyboard](Web-Accessibility-Guides-Understanding_WCAG-Keyboard--0cbe84c63f.md)

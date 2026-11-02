---
title: 'MDN — ARIA: aria-posinset attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-posinset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2f1da08d4c9eece47f1bccf96489f595409c89350818e21d88e661568f3f1334
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 579
---

# MDN — ARIA: aria-posinset attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-setsize attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md) · [ARIA: article role](Web-Accessibility-ARIA-Reference-Roles-article_role--5bf4418c02.md) · [ARIA: comment role](Web-Accessibility-ARIA-Reference-Roles-comment_role--68a7f28e7c.md) · [ARIA: feed role](Web-Accessibility-ARIA-Reference-Roles-feed_role--9c6266a184.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-posinset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-posinset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-posinset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-posinset`

## Reference text

The `aria-posinset` attribute defines an element's number or position in the current set of listitems or treeitems when not all items are present in the DOM.

## Description

Short for "position in set", the `aria-posinset` attribute defines the position of the element within the whole set of listitems or treeitems when only a subset of the items are present in the DOM.

If all the items in a list are present in the DOM, the browser can calculate the total and the position of each, making `aria-posinset` unnecessary. When only a portion of a set is in the DOM, include `aria-posinset` to provide information about the element's position within the set along with [`aria-setsize`](Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md) to inform the user how many items are in the full set.

The following example shows a listbox with four element options out of the 118 in the periodic table of chemical elements.

```html
<h2 id="periodic-table">Periodic table of chemical elements</h2>
<ul role="listbox" aria-labelledby="periodic-table">
  <li role="option" aria-setsize="118" aria-posinset="1">Hydrogen</li>
  <li role="option" aria-setsize="118" aria-posinset="3">Lithium</li>
  <li role="option" aria-setsize="118" aria-posinset="11">Sodium</li>
  <li role="option" aria-setsize="118" aria-posinset="19">Potassium</li>
</ul>
```

The value of each `aria-posinset` is an integer greater than or equal to `1`, and less than or equal to the size of the set when that size is known.

> [!NOTE]
> When using `aria-posinset` you must also include value for [`aria-setsize`](Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md), which is the size of the entire set. If the size of the entire set is unknown, set `aria-setsize="-1"`.

For [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md), [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md), or [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md), set the value of `aria-posinset` with respect to the total number of items in the menu, excluding any separators.

In a [`feed`](Web-Accessibility-ARIA-Reference-Roles-feed_role--9c6266a184.md), each [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md) element has `aria-posinset` set to a value that represents its position in the feed along with the `aria-setsize` set to either the number of articles that have been loaded or the total number in the feed, depending on which value is most helpful to users.

## Values

- `<integer>`
  - : Integer greater than or equal to 1, and less than or equal to the value of `aria-setsize`.

## Associated interfaces

- [Element.ariaPosInSet](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaPosInSet)
  - : The [`ariaPosInSet`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaPosInSet) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-posinset` attribute.
- [ElementInternals.ariaPosInSet](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaPosInSet)
  - : The [`ariaPosInSet`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaPosInSet) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-posinset` attribute.

## Associated roles

Used in roles:

- [`article`](Web-Accessibility-ARIA-Reference-Roles-article_role--5bf4418c02.md)
- [`associationlistitemkey`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`associationlistitemvalue`](Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md)
- [`comment`](Web-Accessibility-ARIA-Reference-Roles-comment_role--68a7f28e7c.md)
- [`listitem`](Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md)
- [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md)
- [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md)
- [`radio`](Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md)
- [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
- [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md)

Inherits into roles:

- [`comment`](Web-Accessibility-ARIA-Reference-Roles-comment_role--68a7f28e7c.md)
- [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md)
- [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md)
- [`treeitem`](Web-Accessibility-ARIA-Reference-Roles-treeitem_role--078754127f.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-posinset)

## See also

- [`aria-setsize`](Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md)

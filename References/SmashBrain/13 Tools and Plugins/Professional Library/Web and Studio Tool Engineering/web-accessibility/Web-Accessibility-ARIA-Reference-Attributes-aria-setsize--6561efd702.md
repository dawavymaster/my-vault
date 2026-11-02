---
title: 'MDN — ARIA: aria-setsize attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-setsize
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a73a275967d90ca9f4d26bd8a512dd9383421de7fce091dd28953b7b660e0778
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 865
---

# MDN — ARIA: aria-setsize attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-level attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-level--9c26ef0473.md) · [ARIA: aria-posinset attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md) · [ARIA: article role](Web-Accessibility-ARIA-Reference-Roles-article_role--5bf4418c02.md) · [ARIA: comment role](Web-Accessibility-ARIA-Reference-Roles-comment_role--68a7f28e7c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-setsize) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-setsize/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-setsize/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-setsize`

## Reference text

The `aria-setsize` attribute defines the number of items in the current set of listitems or treeitems when not all items in the set are present in the DOM.

## Description

Browsers automatically calculate the set size and position for each item in a group of items, like the number of [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)s in a list, buttons in a same-named group of [radio buttons](../web-html/Web-HTML-Reference-Elements-input-radio--0b301d254c.md), and [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md)s in a [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md). Assistive technologies, like screen readers, take advantage of this state management to report set sizes to the user.

When the DOM is not complete, the browser calculation of the number of items in a set can be incorrect. When only a subset of items, such as list items, are loaded into the DOM, the browser calculates the number of items based only on those present. The `aria-setsize` attribute should be used to override the browser's incorrect count. It defines the number of items in the current set of listitems or treeitems had the entire set been loaded.

`aria-setsize` attribute is set on each item, rather than on any containing element. The value is the same for each item: an integer reflecting number of items in the complete set, or `-1` if the set size is unknown. If all the items are present in the DOM, the browser can calculate the set size and the position of each item, making both `aria-setsize` and `aria-posinset` unnecessary.

Elements with the `aria-setsize` generally have the [`aria-posinset`](Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md) attribute included as well to indicate the position of that item within the set. The `aria-posinset` value is between `1` and the positive value of `aria-setsize`.

For example, in a page's comments section, When comments in are not all in the DOM, such as when comments are paginated, the level, total number of comments, and position of each comment should be set with ARIA. The hierarchical level of comments can be indicated with [`aria-level`](Web-Accessibility-ARIA-Reference-Attributes-aria-level--9c26ef0473.md). Group positional information is indicated with `aria-posinset` and `aria-setsize`.

When a feed has a static number of articles, `aria-setsize` can be added to each article element with the value being either the total number of articles loaded or the total number in the feed. The value chosen depends on which value is most helpful to users. If the number of articles is extremely large, indefinite, or changes often, `aria-setsize="-1"` can be set to communicate the size of the set is unknown.

In a [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md), when the complete set of available options is not present in the DOM due to dynamic loading on scroll, both `aria-setsize` and `aria-posinset` can be set on each [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md).

In a tree view, if the complete set of available nodes is not present in the DOM due to dynamic loading as the user moves focus in or scrolls the tree, each node has `aria-level`, `aria-setsize`, and `aria-posinset` set.

In a menu, `aria-setsize` is set on all [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md), [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md), or [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md) roles, with the value being the total number of items in the menu, excluding any separators.

## Example

The following example shows items 5 through 8 in a set of 16.

```html
<h2 id="label_fruit">Available Fruit</h2>
<ul role="listbox" aria-labelledby="label_fruit">
  <li role="option" aria-setsize="16" aria-posinset="5">apples</li>
  <li role="option" aria-setsize="16" aria-posinset="6">bananas</li>
  <li role="option" aria-setsize="16" aria-posinset="7">cantaloupes</li>
  <li role="option" aria-setsize="16" aria-posinset="8">dates</li>
</ul>
```

To orient the user, assistive technologies would list the bananas above as "item 6 out of 16."

## Values

- `<integer>`
  - : The number of items in the full set or `-1` is the set size is unknown.

## Associated interfaces

- [Element.ariaSetSize](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaSetSize)
  - : The [`ariaSetSize`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaSetSize) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-setsize` attribute.
- [ElementInternals.ariaSetSize](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaSetSize)
  - : The [`ariaSetSize`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaSetSize) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-setsize` attribute.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-setsize)

## See also

- [`aria-posinset`](Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md)
- W3C WAI-ARIA practices:
  - [Treegrid Email Inbox example](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/examples/treegrid-1/)
  - [Navigation Treeview example](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/)
  - [File Directory Treeview Example Using Declared Properties](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-1b/)

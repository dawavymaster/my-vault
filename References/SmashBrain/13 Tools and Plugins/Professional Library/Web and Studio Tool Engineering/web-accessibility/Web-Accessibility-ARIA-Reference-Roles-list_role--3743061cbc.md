---
title: 'MDN — ARIA: list role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/list_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ade213df2ff028ebdfbc419392e27ee63c81666fed5a5f8a227791479b49f9b0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 463
---

# MDN — ARIA: list role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: listitem role](Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md) · [ARIA: presentation role](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) · [ARIA: tab role](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) · [ARIA: tablist role](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md) · [ARIA: tabpanel role](Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md) · [`<li>` HTML list item element](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/list_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/list_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/list_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#list`

## Reference text

The ARIA `list` role can be used to identify a list of items. It is normally used in conjunction with the `listitem` role, which is used to identify a list item contained inside the list.

```html
<div role="list">
  <div role="listitem">List item 1</div>
  <div role="listitem">List item 2</div>
  <div role="listitem">List item 3</div>
</div>
```

## Description

Any content that consists of an outer container with a list of elements inside can be identified to assistive technologies using the `list` and `listitem` containers, respectively. A `list` can only contain zero or more `listitem` children.

There are no hard and fast rules about which elements you should use to mark up the list and list items, but you should make sure that the list items make sense in the context of a list, e.g., a shopping list, recipe steps, driving directions.

> [!NOTE]
> Best practices dictate using the appropriate semantic HTML elements over ARIA roles to mark up lists and listitems — [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md), [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) and [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md). See [Best practices](#best_practices) for a full example.

### Associated WAI-ARIA roles, states, and properties

- [`listitem`](Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md) role
  - : A single item in a list. Elements with role `listitem` can only be found in an element with the role `list`.

## Best practices

Only use `role="list"` and `role="listitem"` if you have to — for example if you don't have control over your HTML but are able to improve accessibility dynamically after the fact with JavaScript.

Unlike the HTML [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) and [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md), the ARIA `list` roles doesn't distinguish between ordered and unordered lists. If at all possible, you should use the appropriate semantic HTML elements to mark up a list ([ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) and [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md)) and list items ([li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)). For example, our above example should be rewritten as follows:

```html
<ul>
  <li>List item 1</li>
  <li>List item 2</li>
  <li>List item 3</li>
</ul>
```

or use an ordered list if the order of the list items matters:

```html
<ol>
  <li>List item 1</li>
  <li>List item 2</li>
  <li>List item 3</li>
</ol>
```

> [!NOTE]
> The ARIA `list` / `listitem` roles don't distinguish between ordered and unordered lists.

As an aside, note that if you are using the semantic HTML elements of `<ol>` or `<ul>` and apply a role of [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md), each child `<li>` element inherits the `presentation` role because ARIA requires the `listitem` elements to have the parent `list` element. So, the `<li>` elements are not exposed to assistive technologies, but elements contained inside of those `<li>` elements, including nested lists, are visible to assistive technologies.

> [!NOTE]
> If you are marking up a list of items that will function as a tabbed interface, you should instead use the [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md), [`tabpanel`](Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md), and [`tablist`](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md) roles.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/list_role)

## See also

- The [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) element
- The [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) element
- The [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) element
- [ARIA: listitem role](Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md)
- [ARIA Lists examples](https://www.scottohara.me/blog/2018/05/26/aria-lists.html) — by Scott O'Hara
- [Accessibility Object Model](https://wicg.github.io/aom/spec/)
- [ARIA in HTML](https://w3c.github.io/html-aria/)

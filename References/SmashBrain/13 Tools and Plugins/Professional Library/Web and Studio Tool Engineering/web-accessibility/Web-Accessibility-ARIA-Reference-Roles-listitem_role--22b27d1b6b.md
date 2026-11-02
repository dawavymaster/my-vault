---
title: 'MDN — ARIA: listitem role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/listitem_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 272ed453789ffde12e2285c530c76055e2af27c62cef88dba7c82d83531991b0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 490
---

# MDN — ARIA: listitem role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: group role](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) · [ARIA: list role](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) · [ARIA: tab role](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) · [ARIA: tablist role](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md) · [ARIA: tabpanel role](Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md) · [`<li>` HTML list item element](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/listitem_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/listitem_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/listitem_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#listitem`

## Reference text

The ARIA `listitem` role can be used to identify an item inside a list of items. It is normally used in conjunction with the [`list`](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) role, which is used to identify a list container.

```html
<section role="list">
  <div role="listitem">List item 1</div>
  <div role="listitem">List item 2</div>
  <div role="listitem">List item 3</div>
</section>
```

## Description

Any content that consists of an outer container with a list of elements inside it can be identified to assistive technologies using the `list` and `listitem` containers respectively.

There are no hard and fast rules about which elements you should use to mark up the list and list items, but you should make sure that the list items make sense in the context of a list, e.g., a shopping list, recipe steps, driving directions.

> [!NOTE]
> If at all possible in your work, you should use the appropriate semantic HTML elements to mark up a list and its listitems — [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md)/[ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) and [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md). See [Best practices](#best_practices) for a full example.

### Associated WAI-ARIA Roles, States, and Properties

- [`list`](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md)
  - : A list of items. Elements with role `list` must have one or more elements with the role `listitem` as children, or one or more elements with the role of `group` that have one or more elements with the `listitem` role as children.
- [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md)
  - : A collection of related objects, limited to list items when nested in a list, not important enough to have their own place in a page's table of contents.

## Best practices

Only use `role="list"` and `role="listitem"` if you have to — for example if you don't have control over your HTML but are able to improve accessibility dynamically after the fact with JavaScript.

If at all possible, you should use the appropriate semantic HTML elements to mark up a list and listitems — [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md), [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) and [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md). For example, our above example should be rewritten as follows:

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

> [!NOTE]
> Styling a list with `list-style: none;` in CSS removes the list semantics. Adding `role="listitem"` returns the semantics.

> [!NOTE]
> If you are marking up a list of items that will function as a tabbed interface, you should instead use the [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md), [`tabpanel`](Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md), and [`tablist`](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md) roles.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/listitem_role)

## See also

- [HTML `<li>` element](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)
- [HTML `<ul>` element](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md)
- [HTML `<ol>` element](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md)
- [ARIA: `list` role](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md)
- [ARIA: `group` role](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md)
- [Accessibility Object Model](https://wicg.github.io/aom/spec/)
- [ARIA in HTML](https://w3c.github.io/html-aria/)
- [ARIA Lists examples](https://www.scottohara.me/blog/2018/05/26/aria-lists.html) — by Scott O'Hara

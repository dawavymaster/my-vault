---
title: 'MDN — ARIA: group role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/group_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cea70a0b9d86b827e1aeae9b43c99d1560f146d9f836626c8fdcbda42d3aef9f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 500
---

# MDN — ARIA: group role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA Roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) · [ARIA: graphics-object role](Web-Accessibility-ARIA-Reference-Roles-graphics-object_role--71809c8e15.md) · [ARIA: list role](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) · [ARIA: listbox role](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md) · [ARIA: listitem role](Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md) · [ARIA: menu role](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/group_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/group_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/group_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `https://w3c.github.io/aria/#group`

## Reference text

The `group` role identifies a set of user interface objects that is not intended to be included in a page summary or table of contents by assistive technologies.

## Description

Most closely related to HTML's [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) element, the `group` document structure role is used to identify a set of user interface objects which, as compared to [`region`](Web-Accessibility-ARIA-Reference-Roles-region_role--d1ba4511b7.md), is not intended to be included in the page's summary or table of contents.

The `group` role should be used to form a logical collection of items with related functionality, such as children in a [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md) widget forming a collection of siblings in a hierarchy, or a collection of items having the same container in a [`directory`](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/directory_role).

When a `group` is used in the context of [`list`](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md), limit the children of the `group` to [`listitem`](Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md) elements. In this case, it is recommended to use multiple ordered or unordered lists, [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) or [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md), with nested [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) children.

When used in the context of a [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md), the only children allowed are [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements. In this case, it is recommended to use [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) and [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md) instead.

`Group` elements may be nested.

The `group` role should not be used for major perceivable sections of a page. If a section is significant enough that it should be included in the page's table of contents, use the `region` role or a standard [landmark role](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md).

When the role is added to an element, the browser will send out an accessible group event to assistive technology products, which can then notify the user about it.

### Scrollable content areas

A visually overflowing container may need `tabindex="0"` so that keyboard-only users can focus it and scroll. A focusable container should have a role and an accessible name. If there is no appropriate native role and the content does not warrant a page landmark, use the `group` role.

```html
<div
  role="group"
  aria-labelledby="transcript-heading"
  tabindex="0"
  style="max-height: 12rem; overflow: auto;">
  <h3 id="transcript-heading">Interview transcript</h3>
  <!-- Long transcript content -->
</div>
```

## Examples

The HTML code example below uses the `group` role with a `tree` view:

```html
<div id="tree1" role="tree" tabindex="-1">
  <div
    id="animals"
    class="groupHeader"
    role="presentation"
    aria-owns="animalGroup"
    aria-expanded="true">
    <img
      role="presentation"
      tabindex="-1"
      src="images/treeExpanded.gif"
      alt="" />
    <span role="treeitem" tabindex="0">Animals</span>
  </div>
  <div id="animalGroup" role="group">
    <div id="birds" role="treeitem">
      <span tabindex="-1">Birds</span>
    </div>
    <div
      id="cats"
      class="groupHeader"
      role="presentation"
      aria-owns="catGroup"
      aria-expanded="false">
      <img
        role="presentation"
        tabindex="-1"
        src="images/treeContracted.gif"
        alt="" />
      <span role="treeitem" tabindex="0">Cats</span>
    </div>
    <div id="catGroup" role="group">
      <div id="siamese" role="treeitem">
        <span tabindex="-1">Siamese</span>
      </div>
      <div id="tabby" role="treeitem">
        <span tabindex="-1">Tabby</span>
      </div>
    </div>
  </div>
</div>
```

The following example uses the `group` role with a drop-down [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md) containing [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md)s:

```html
<div role="menu">
  <ul role="group">
    <li role="menuitem">Inbox</li>
    <li role="menuitem">Archive</li>
    <li role="menuitem">Trash</li>
  </ul>
  <ul role="group">
    <li role="menuitem">Custom Folder 1</li>
    <li role="menuitem">Custom Folder 2</li>
    <li role="menuitem">Custom Folder 3</li>
  </ul>
  <ul role="group">
    <li role="menuitem">New Folder</li>
  </ul>
</div>
```

This menu could be constructed using [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) and [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements. In this case, the `group` role would be most similar to the [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md) element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/group_role)

## See also

- The [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) Element
- [ARIA: `graphics-object` role](Web-Accessibility-ARIA-Reference-Roles-graphics-object_role--71809c8e15.md)
- [ARIA: `section` role](Web-Accessibility-ARIA-Reference-Roles-section_role--65cee9712d.md)
- [ARIA: `row` role](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
- [ARIA: `select` role](Web-Accessibility-ARIA-Reference-Roles-select_role--f0ee2db130.md)
- [ARIA: `toolbar` role](Web-Accessibility-ARIA-Reference-Roles-toolbar_role--a7c3f46f37.md)

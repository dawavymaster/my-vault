---
title: 'MDN — ARIA: menuitemcheckbox role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menuitemcheckbox_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5ddef390948d1325b38b326281658f4a69c48447877e8b3487862ce5b3e848b8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1365
---

# MDN — ARIA: menuitemcheckbox role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessibility tree](../glossary/Glossary-Accessibility_tree--add096b20c.md) · [ARIA: aria-checked attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: aria-owns attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) · [ARIA: aria-posinset attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menuitemcheckbox_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/menuitemcheckbox_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/menuitemcheckbox_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#menuitemcheckbox', 'https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/']`

## Reference text

A `menuitemcheckbox` is a `menuitem` with a checkable state whose possible values are `true`, `false`, or `mixed`.

## Description

The items in menu and menubars are menu items. There are three types of menu items: [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md), [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md), and `menuitemcheckbox`.

These three elements can only be contained in, or owned by, an element with role [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md) or [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md), optionally nested within a grouping element with role of [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md). Being nested or otherwise owned (see [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md)) in a `menu` or `menubar` identifies the menu items as being related widgets.

Menu items, including `menuitemcheckbox` elements, may be grouped within `group` elements or separated by elements with the [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md) role or other equivalent native role such as [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) and [hr](../web-html/Web-HTML-Reference-Elements-hr--77f78e7360.md).

Menu items containing the role of `menuitemcheckbox` must include the [`aria-checked`](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) attribute to expose the checkbox's state to assistive technology, unless using [`<input type="checkbox">`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md), in which case the [`checked`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) attribute should be used.

Similar to the `checked` attribute of [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)s of type `checkbox`, the `aria-checked` attribute of a `menuitemcheckbox` indicates whether the menu item is checked (`true`), unchecked (`false`), or represents a sub-level menu of other menu items that have a mixture of checked and unchecked values (`mixed`). The `mixed` value is similar to the checkbox's [`indeterminate`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) attribute, which gives the appearance of a third, neither checked nor unchecked, state.

An accessible name is required. Ideally, the accessible name should come from an associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element if using `<input type="checkbox">` or visible, descendant content. Realize if the label or descendant content is not sufficient and, preferably, [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) is used referencing non-descendant content or [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) is used, these two ARIA properties will hide other descendant content from assistive technologies.

If all elements in the set are not present in the DOM include the [`aria-setsize`](Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md) and [`aria-posinset`](Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md) properties. When specifying `aria-setsize` and `aria-posinset` on a `menuitemcheckbox`, set the value with respect to the total number of items in the menu, excluding any separators.

The `menuitemcheckbox` element can have phrasing content, but cannot have interactive content as descendants and no descendants with a `tabindex` attribute specified.

### All descendants are presentational

There are some types of user interface components that, when represented in a platform accessibility API, can only contain text. Accessibility APIs do not have a way of representing semantic elements contained in a `menuitemcheckbox`. To deal with this limitation, browsers automatically apply role [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) to all descendant elements of any `menuitemcheckbox` element as it is a role that does not support semantic children.

For example, consider the following `menuitemcheckbox` element, which contains a heading.

```html
<div role="menuitemcheckbox"><h6>Name of my checkbox</h6></div>
```

Because descendants of `menuitemcheckbox` are presentational, the following code is equivalent:

```html
<div role="menuitemcheckbox">
  <h6 role="presentation">Name of my checkbox</h6>
</div>
```

From the assistive technology user's perspective, the heading does not exist since the previous code snippets are equivalent to the following in the [accessibility tree](../glossary/Glossary-Accessibility_tree--add096b20c.md):

```html
<div role="menuitemcheckbox">Name of my checkbox</div>
```

### Associated WAI-ARIA roles, states, and properties

- [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md) role
  - : Widget that offers a list of common actions or functions the user can invoke.
- [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md) role
  - : Similar to `menu` for a consistent set of frequently used commands remaining visible and usually presented horizontally.
- [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) role
  - : Container for a group of `menuitem` elements, including `menuitemcheckbox` elements within a `menu` or `menubar`.
- [`aria-checked`](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) (Required)
  - : Set to `true`, `false`, or `mixed`, it indicates the current "checked" state of the menuitemcheckbox

### Keyboard interactions

When a `menu` opens, or when a `menubar` receives focus, keyboard focus is placed on the first item. All items in both are focusable, including all `menuitemcheckbox` elements.

If the `menuitemcheckbox` is in a submenu in a `menubar` or a menu opened with a menu button, the following keyboard interactions must be programmed in. :

- <kbd>Enter</kbd>
  - : Toggles the `aria-checked` state of the `menuitemcheckbox` and closes the menu.
- <kbd>Space</kbd>
  - : Toggles the `aria-checked` state of the `menuitemcheckbox`. Does not close the menu.
- <kbd>Escape</kbd>
  - : Closes menu. In menubar, moves focus to parent menubar item.
- <kbd>Right Arrow</kbd>
  - : Closes submenu. In menubar, moves focus to next item in the menubar, opening any submenu if there is one.
- <kbd>Left Arrow</kbd>
  - : Closes menu. In menubar, moves focus to previous item in the menubar, opening any submenu if there is one.
- <kbd>Down Arrow</kbd>
  - : Moves focus to the next item in the menu. If focus is on the last item, moves focus to the first item.
- <kbd>Up Arrow</kbd>
  - : Moves focus to previous item in the menu. If focus is on the first item, moves focus to the last item.
- <kbd>Home</kbd>
  - : Moves focus to the first item in the menu.
- <kbd>End</kbd>
  - : Moves focus to the last item in the menu.
- <kbd>Character</kbd>
  - : Moves focus to the next item having a name that starts with the typed character. If none of the items have a name starting with the typed character, focus does not move.

### Required JavaScript

#### Required event handlers

- `onclick`
  - : Handle mouse clicks on both the checkbox and the associated label that will change the state of the checkbox by changing the value of the `aria-checked` attribute and the appearance of the checkbox so it appears checked or unchecked to the sighted user
- `onKeyDown`
  - : Handle the case where the user presses the <kbd>Space</kbd> key to change the state of the checkbox by changing the value of the `aria-checked` attribute and the appearance of the checkbox so it appears checked or unchecked to the sighted user. Also handles all keys listed in the keyboard navigation section above.

## Examples

```html
<li role="menuitemcheckbox" tabindex="-1" aria-checked="false">Purple</li>
```

The [`tabindex="-1"`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) makes the `menuitemcheckbox` focusable but not part of the page tab sequence. Had we included `aria-checked="true"` it would have indicated that the `menuitemcheckbox` was checked, and we would have visually styled the selected state to look checked using the attribute selector `[role='menuitemcheckbox'][aria-checked='true']`. Instead, the presence of `aria-checked="false"` indicates to assistive technologies that the `menuitemcheckbox` is checkable but not currently checked. The accessible name "purple" comes from the contents.

The visual appearance of the selected state is a checked checkbox which we can create using [generated content](../web-css/Web-CSS-Guides-Generated_content--c763742bd2.md), making it visible and the same color as the content by synchronizing with the `aria-checked` value using CSS [attribute selectors](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) and [inheriting](../web-css/Web-CSS-Reference-Values-inherit--3446314b8e.md) the color.

```css
[role="menuitemcheckbox"]::before {
  display: inline-block;
  content: "";
  color: transparent;
  width: 1em;
  text-align: center;
  outline: 1px solid;
  margin-inline-end: 2px;
  font-family: sans-serif;
}
[role="menuitemcheckbox"][aria-checked="true"]::before {
  color: inherit;
  content: "X";
}
```

### Prefer HTML

The first rule of ARIA is: if a native HTML element or attribute has the semantics and behavior you require, use it instead of re-purposing an element and adding an ARIA role, state or property to make it accessible. As such, it is recommended to use the native [HTML checkbox](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) form control instead of recreating a checkbox's functionality with JavaScript and ARIA.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menuitemcheckbox_role)

## See also

- [`menuitemradio` role](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md)
- [`checkbox` role](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md)
- [`<input type="checkbox">`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md)

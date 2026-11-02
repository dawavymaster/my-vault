---
title: 'MDN — ARIA: menuitemradio role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menuitemradio_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1474ed6ff7eef05e8b0678435929369534152a823a9ab80799493299f46ed985
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1556
---

# MDN — ARIA: menuitemradio role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessibility tree](../glossary/Glossary-Accessibility_tree--add096b20c.md) · [ARIA: aria-checked attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: aria-owns attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) · [ARIA: aria-posinset attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menuitemradio_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/menuitemradio_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/menuitemradio_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#menuitemradio', 'https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/']`

## Reference text

A `menuitemradio` is checkable menuitem in a set of elements with the same role, only one of which can be checked at a time.

## Description

The items in menu and menubars are menu items. There are three types of menu items: [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md), [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md), and `menuitemradio`. To limit the number of checked menu items to one within a group, use the `menuitemradio` role on all the elements in the group.

A `menuitemradio` is checkable menuitem in a set of elements with the same role, of which only can be checked at a time.

The three menu item elements can only be contained in, or owned by, an element with role [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md) or [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md), optionally nested within a grouping element with role of [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md). Being nested or otherwise owned (see [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md)) in a `menu` or `menubar` identifies the menu items as being related widgets.

When all items in a submenu are members of the same radio group, the `group` is defined by the menu element; the `group` element is not necessary.

Menu items containing the role of `menuitemradio` must include the [`aria-checked`](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) attribute to expose the radio button's state to assistive technology, unless using [`<input type="radio">`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md), in which case the [`checked`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) attribute should be used.

Similar to the `checked` attribute of [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)s of type `radio`, the `aria-checked` attribute of a `menuitemradio` indicates whether the menu item is checked (`true`), unchecked (`false`). There is no `mixed` value like there is for `menuitemcheckbox`.

Only one `menuitemradio` in a group can be checked at the same time. When one item in the group is checked, the `aria-checked` attribute gets set to `true`, while the previously checked `menuitemradio` element in the same group, if there was one, becomes unchecked, by having the `aria-checked` attribute value switched to `false`.

If your want more than one item in a group to be checked, or if you want to enable checking and unchecking an item, consider using `menuitemcheckbox`.

If a `menu` or `menubar` contains more than one group of `menuitemradio` elements, or if the `menu` contains a group of `menuitemradio` elements as well as other, unrelated `menuitem` elements and/or `menuitemcheckbox` elements, contain each set of related `menuitemradio` elements in a `group` element or delimit the group the `menuitemradio` elements from the other menu items with a `separator` element (or an HTML element with an equivalent role such as a [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) grouping or a thematic break [hr](../web-html/Web-HTML-Reference-Elements-hr--77f78e7360.md) separator).

An accessible name is required. Ideally, the accessible name should come from an associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element if using `<input type="radio">` or visible, descendant content. Realize if the label or descendant content is not sufficient and, preferably, [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) is used referencing non-descendant content or [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) is used, these two ARIA properties will hide other descendant content from assistive technologies.

If all elements in the set are not present in the DOM include the [`aria-setsize`](Web-Accessibility-ARIA-Reference-Attributes-aria-setsize--6561efd702.md) and [`aria-posinset`](Web-Accessibility-ARIA-Reference-Attributes-aria-posinset--05815a6bd8.md) properties. When specifying `aria-setsize` and `aria-posinset` on a `menuitemradio`, set the value with respect to the total number of items in the menu, excluding any separators.

The `menuitemradio` element can have phrasing content, but cannot have interactive content as descendants and no descendants with a `tabindex` attribute specified.

### All descendants are presentational

There are some types of user interface components that, when represented in a platform accessibility API, can only contain text. Accessibility APIs do not have a way of representing semantic elements contained in a `menuitemradio`. To deal with this limitation, browsers automatically apply role [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) to all descendant elements of any `menuitemradio` element as it is a role that does not support semantic children.

For example, consider the following `menuitemradio` element, which contains a heading.

```html
<div role="menuitemradio"><h6>Name of my radio button</h6></div>
```

Because descendants of `menuitemradio` are presentational, the following code is equivalent:

```html
<div role="menuitemradio">
  <h6 role="presentation">Name of my radio button</h6>
</div>
```

From the assistive technology user's perspective, the heading does not exist since the previous code snippets are equivalent to the following in the [accessibility tree](../glossary/Glossary-Accessibility_tree--add096b20c.md):

```html
<div role="menuitemradio">Name of my radio button</div>
```

### Associated WAI-ARIA roles, states, and properties

- [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md) role
  - : Widget that offers a list of common actions or functions the user can invoke.
- [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md) role
  - : Similar to `menu` for a consistent set of frequently used commands remaining visible and usually presented horizontally.
- [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) role
  - : Container for a group of `menuitem` elements, including `menuitemradio` elements within a `menu` or `menubar`.
- [`aria-checked`](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) (Required)
  - : Set to `true` or `false`, it indicates the current "checked" state of the menuitemradio

### Keyboard interactions

When a `menu` opens, or when a `menubar` receives focus, keyboard focus is placed on the first item. All items in both are focusable, including all `menuitemradio` elements.

If the `menuitemradio` is in a submenu in a `menubar` or a menu opened with a menu button, the following keyboard interactions must be programmed in. :

- <kbd>Enter</kbd>
  - : If not checked, checks the focused `menuitemradio` and unchecks any other checked `menuitemradio` element in the same group. Also, closes the menu.
- <kbd>Space</kbd>
  - : If not checked, checks the focused `menuitemradio` and unchecks any other checked `menuitemradio` element in the same group without closing the menu.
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
  - : Handle mouse clicks on both the radio button and the associated label that will change the state of the radio button by changing the value of the `aria-checked` attribute and the appearance of the radio button so it appears checked or unchecked to the sighted user
- `onKeyDown`
  - : Handle the case where the user presses the <kbd>Space</kbd> key to change the state of the radio button by changing the value of the `aria-checked` attribute and the appearance of the radio button so it appears checked or unchecked to the sighted user. Also handles all keys listed in the keyboard navigation section above.

## Examples

```html
<li role="menuitemradio" tabindex="-1" aria-checked="false">Purple</li>
```

The [`tabindex="-1"`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) makes the `menuitemradio` focusable but not part of the page tab sequence. Had we included `aria-checked="true"` it would have indicated that the `menuitemradio` was checked, and we would have visually styled the selected state to look checked using the attribute selector `[role='menuitemradio'][aria-checked='true']`. Instead, the presence of `aria-checked="false"` indicates to assistive technologies that the `menuitemradio` is checkable but not currently checked. The accessible name "purple" comes from the contents.

The visual appearance of the selected state is a checked radio button which we can create using [generated content](../web-css/Web-CSS-Guides-Generated_content--c763742bd2.md), making it visible and the same color as the content by synchronizing with the `aria-checked` value using CSS [attribute selectors](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) and changing the [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md).

```css
[role="menuitemradio"]::before {
  display: inline-block;
  content: "";
  width: 1em;
  height: 1em;
  padding: 0.1em;
  border: 2px solid #333333;
  border-radius: 50%;
  box-sizing: border-box;
  background-clip: content-box;
  margin-inline-end: 2px;
}
[role="menuitemradio"][aria-checked="true"]::before {
  background-color: purple;
}
```

Don't use the [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) shorthand property, as that will override the [background-clip](../web-css/Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md) property we used to create the radio button effect.

### Prefer HTML

The first rule of ARIA is: if a native HTML element or attribute has the semantics and behavior you require, use it instead of re-purposing an element and adding an ARIA role, state or property to make it accessible. As such, it is recommended to use the native [HTML radio button](../web-html/Web-HTML-Reference-Elements-input-radio--0b301d254c.md) form control instead of recreating a radio button's functionality with JavaScript and ARIA.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menuitemradio_role)

## See also

- [`radio` role](Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md)
- [`<input type="radio">`](../web-html/Web-HTML-Reference-Elements-input-radio--0b301d254c.md)

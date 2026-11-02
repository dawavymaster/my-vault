---
title: 'MDN — ARIA: menubar role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menubar_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6cc897bb71ccf84bc6f941533980eb0697f54ea5e36ef39c1f74fd7c6d347f91
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1120
---

# MDN — ARIA: menubar role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: aria-orientation attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md) · [ARIA: group role](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) · [ARIA: menuitem role](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md) · [ARIA: menuitemcheckbox role](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menubar_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/menubar_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/menubar_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#menubar', 'https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/']`

## Reference text

A `menubar` is a presentation of `menu` that usually remains visible and is usually presented horizontally.

## Description

A menu is a widget that offers a list of choices to the user, such as a set of actions or functions. The menubar type of menu is usually presented as a persistently visible horizontal bar of commands. Menubars behave like native operating system menubars, such as the menubars containing pull down menus, commonly found at the top of many desktop application windows.

The `menubar` role is used to create a menu bar similar to those found near the top of the window in many desktop applications, visually persistent, typically horizontal, bar of menu items offering the user quick access to a consistent set of commands.

A `menubar` contains three types of menu items, including [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md), [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md) and [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md). These menu items may optionally be nested in one or more [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) containers. Groups or items may optionally by separated with [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md) elements. While every menu item must be able to receive focus, even if disabled, the `group` and `separator` elements are not focusable.

An example of a native menubar is the bar which may be present at the top of the screen if you are reading this in a desktop browser. An example of a web-based menubar is the horizontal menu bar that reads "File Edit View Insert Format", etc., which is usually visible under the document name in a Google doc.

Menubar interactions should be similar to the typical menu bar interaction in a desktop graphical user interface. In Google Docs, each of those menu items is a `menuitem` with a popup submenu, so each has an `aria-haspopup` attribute set to `true`. The `menubar` element does not.

The menubar and all the menu items are focusable and have a [tabindex](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) attribute set. When the menubar receives focus through tabbing, keyboard focus is placed on the first menuitem. Each item in the menu has `tabindex` set to `-1`, except the first item has which has its `tabindex` set to `0`.

If a menubar receives focus as a result of a context action, such as a shortcut key, <kbd>Escape</kbd> or <kbd>Enter</kbd> may return focus to the invoking context. That said, make sure not to create shortcut keys that interfere with user agent, operating system, or assistive technology shortcuts - any UA, OS, or AT.

Every menu item, no matter how deeply nested, is able to receive focus, even if disabled.

If a `menubar` has a visible label, include [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) set to a value that refers to the labeling element. Otherwise, provide the menubar with an accessible name by including a descriptive [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md).

A `menuitem` element in the `menubar` can contain a child submenu of menu items. Submenus can be nested several deep. Generally, the outer `menubar` is horizontal and all the submenus are vertical. If this is not the case, if your menubar is vertical, include [`aria-orientation="vertical"`](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md) on the `menubar` element. Otherwise, this attribute is not necessary, as the default value is horizontal.

### Associated WAI-ARIA roles, states, and properties

- [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) role
  - : Identifies a set of menu items
- [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md) role
  - : An option in a set of choices contained by a `menubar`. May have a submenu.
- [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md) role
  - : A checkable menu item in a set of elements with the same role, only one of which can be checked at a time.
- [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md) role
  - : a menu item with a checkable state whose possible values are `true`, `false`, or `mixed`.
- [`aria-orientation`](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md)
  - : Include `aria-orientation="vertical"` on `menubar` element if it's the menubar is vertical. The default orientation is `horizontal`.

### Keyboard interactions

When focus is in a `menubar` it is always on a menu item within the menu bar. When focus is on a top level `menuitem` in a menu bar, the following keyboard interactions must be supported:

- <kbd>Down Arrow</kbd>
  - : If the currently focused `menuitem` has a submenu, opens the submenu and places focus on the first item in the submenu.
- <kbd>Up Arrow</kbd>
  - : (Optional) If the currently focused `menuitem` has a submenu, opens the submenu and places focus on the _last_ item in the submenu.
- <kbd>Right Arrow</kbd>
  - : Moves focus to the next item, optionally wrapping from the last to the first.
- <kbd>Left Arrow</kbd>
  - : Moves focus to the previous item, optionally wrapping from the first to the last.
- <kbd>Home</kbd>
  - : If arrow key wrapping is not supported, moves focus to the first item in the `menubar`.
- <kbd>End</kbd>
  - : If arrow key wrapping is not supported, moves focus to the last item in the `menubar`.
- <kbd>Tab</kbd>
  - : Moves focus to the next element in the tab sequence. If that makes it exit the menubar, all submenus in the menubar get closed.
- <kbd>shift + Tab</kbd>
  - : Moves focus to the previous element in the tab sequence. If that makes it exit the menubar, all submenus in the menubar get closed.

See [`menuitem` keyboard interactions](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md), [`menuitemradio` keyboard interactions](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md), and [`menuitemcheckbox` keyboard interactions](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md) for more information on keyboard interactions when focus is on a menuitem in a menubar (which it always is).

Note: The above interactions assumed the `menubar` is horizontal. If the `menubar` is vertical, include `aria-orientation="vertical"` and change the following keyboard keys accordingly:

- <kbd>Down Arrow</kbd>
  - : Performs like the <kbd>Right Arrow</kbd> as described above.
- <kbd>Up Arrow</kbd>
  - : Performs like the <kbd>Left Arrow</kbd> as described above
- <kbd>Right Arrow</kbd>
  - : Performs like the <kbd>Down Arrow</kbd> as described above.
- <kbd>Left Arrow</kbd>
  - : Performs as the <kbd>Up Arrow</kbd> as described above

## Examples

- [W3C WAI-ARIA practices: navigation `menubar` example](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/)
- [W3C WAI-ARIA practices: editor `menubar` example](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-editor/)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menubar_role)

## See also

- [`toolbar` role](Web-Accessibility-ARIA-Reference-Roles-toolbar_role--a7c3f46f37.md)

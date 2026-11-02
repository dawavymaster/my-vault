---
title: 'MDN — ARIA: menuitem role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menuitem_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 12cd2b620631d762ce887a77906ee2d2781ab16b8a34a0a81506e95610c2f68f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1276
---

# MDN — ARIA: menuitem role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-disabled attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md) · [ARIA: aria-haspopup attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: aria-owns attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) · [ARIA: group role](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menuitem_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/menuitem_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/menuitem_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#menuitem', 'https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/']`

## Reference text

The `menuitem` role indicates the element is an option in a set of choices contained by a `menu` or `menubar`.

## Description

A `menuitem` is one of the three types of options in a set of choices contained by a [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md) or [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md); the other two being [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md) and [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md). The `menuitem` is only found as a descendant of, or owned by, elements with role `menu` or `menubar`, optionally nested within an element with role [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) that is contained in, or owned by, a menu.

If the `menuitem` is not a descendant of a menu in the DOM, include the [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) attribute on menu to indicate the relationship. If `aria-owns` is set on the menu container to include elements that are not DOM children of the container, those elements will appear in the reading order in the sequence they are referenced and after any items that are DOM children in supporting technologies. Ensure the visual focus order matches the assistive technology reading order.

Every `menuitem` in a menu is focusable, whether or not it is disabled. Indicate a `menuitem` is disabled by setting [`aria-disabled="true"`](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md) on the element with the role.

If a `menuitem` has a submenu, program it to display a new sub-level menu when the menu item is activated and include [`aria-haspopup="menu"`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) or with the `true` value to indicate to assistive technologies that the menu item is used to open a submenu.

A common convention for indicating that a `menuitem` launches a dialog box is to append "…" (ellipsis) to the menu item label, e.g., "Save as …".

Every `menuitem` must have an accessible name. This name comes from the element's contents by default. If the contents don't provide for a useful accessible name, [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) can be used to reference visible label. If no visible content is available to provide the accessible name, an accessible name can be provided with [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md).

### Associated WAI-ARIA roles, states, and properties

- [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md) role
  - : A widget providing a list of choices. Required context role (or `menubar`)
- [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md) role
  - : A presentation of a `menu` that usually remains visible and is usually presented horizontally. Required context role (or `menu`)
- [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) role
  - : Can be used to identify a set of related `menuitem`s within or otherwise owned by a `menu` or `menubar`
- [`aria-disabled`](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md)
  - : Indicates the element is perceivable but disabled, so it is not operable
- [`aria-haspopup`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md)
  - : Indicates the availability and type of interactive popup that can be triggered by the `menuitem`

### Keyboard interactions

- <kbd>Enter</kbd> and <kbd>Space</kbd>
  - : If the `menuitem` has a submenu, opens the submenu and places focus on its first item. Otherwise, activates the item and closes the menu.
- <kbd>Down Arrow</kbd>
  - : On a `menuitem` that has a submenu in a `menubar`, opens the submenu and places focus on the first item in the submenu. Otherwise, moves focus to the next item, optionally wrapping from the last to the first.
- <kbd>Up Arrow</kbd>
  - : Moves focus to the previous item, optionally wrapping from the first to the last. Optionally, if the `menuitem` is in a menubar and has a submenu, opens the submenu and places focus on the last item in the submenu.
- <kbd>Right Arrow</kbd>
  - : If in a `menu` opened with a menubutton and not in a `menubar`, if the menuitem does not have a submenu, does nothing. When focus is in a `menubar`, moves focus to the next item, optionally wrapping from the last to the first. When focus is in a `menu` and on a `menuitem` that has a submenu, opens the submenu and places focus on its first item. When focus is in a `menu` and on an item that does not have a submenu, closes the submenu and any parent menus, moves focus to the next item in the `menubar`, and, if focus is now on a `menuitem` with a submenu, either opens the submenu of that `menuitem` without moving focus into the submenu, or opens the submenu of that `menuitem` and places focus on the first item in the submenu.
- <kbd>Left Arrow</kbd>
  - : When focus is in a `menubar`, moves focus to the previous item, optionally wrapping from the first to the last. When focus is in a submenu of an item in a menu, closes the submenu and returns focus to the parent `menuitem`. When focus is in a submenu of an item in a `menubar`, closes the submenu, moves focus to the previous item in the `menubar`, and, if focus is now on a `menuitem` with a submenu, either opens the submenu of that `menuitem` without moving focus into the submenu, or opens the submenu of that `menuitem` and places focus on the first item in the submenu.
- <kbd>Home</kbd>
  - : If arrow key wrapping is not supported, moves focus to the first item in the current `menu` or `menubar`.
- <kbd>End</kbd>
  - : If arrow key wrapping is not supported, moves focus to the last item in the current `menu` or `menubar`.
- Any key that corresponds to a printable character (Optional)
  - : Move focus to the next item in the current menu whose label begins with that printable character.
- <kbd>Escape</kbd>
  - : Close the menu that contains focus and return focus to the element or context, e.g., menu button or parent `menuitem`, from which the menu was opened.
- <kbd>Tab</kbd>
  - : Moves focus to the next element in the tab sequence, and if the item that had focus is not in a menubar, closes its menu and all open parent menu containers.
- <kbd>Shift + Tab</kbd>
  - : Moves focus to the previous element in the tab sequence, and if the item that had focus is not in a menubar, closes its menu and all open parent menu containers.

If a menu is opened or a menu bar receives focus as a result of a context action, <kbd>Escape</kbd> or <kbd>Enter</kbd> may return focus to the invoking context.

Some implementations of navigation menubars may have menuitem elements that both perform a function and open a submenu. In such implementations, <kbd>Enter</kbd> and <kbd>Space</kbd> perform a navigation function while <kbd>Down Arrow</kbd>, in a horizontal menubar, opens the submenu associated with that same menuitem.

When items in a `menubar` are arranged vertically and items in menu containers are arranged horizontally the <kbd>Down Arrow</kbd> performs as <kbd>Right Arrow</kbd> is described above, the <kbd>Up Arrow</kbd> performs as <kbd>Left Arrow</kbd> is described above, and vice versa.

## Examples

```html
<div>
  <button id="menubutton" aria-haspopup="true" aria-controls="menu">
    <img src="hamburger.svg" alt="Page Sections" />
  </button>
  <ul id="menu" role="menu" aria-labelledby="menubutton">
    <li role="presentation">
      <a role="menuitem" href="#description">Description</a>
    </li>
    <li role="presentation">
      <a
        role="menuitem"
        href="#associated_wai-aria_roles_states_and_properties">
        Associated WAI-ARIA roles, states, and properties
      </a>
    </li>
    <li role="presentation">
      <a role="menuitem" href="#keyboard_interactions">
        Keyboard interactions
      </a>
    </li>
    <li role="presentation">
      <a role="menuitem" href="#examples">Examples</a>
    </li>
    <li role="presentation">
      <a role="menuitem" href="#specifications">Specifications</a>
    </li>
    <li role="presentation">
      <a role="menuitem" href="#see_also">See Also</a>
    </li>
  </ul>
</div>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menuitem_role)

## See also

- [`menuitemcheckbox` role](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md)
- [`menuitemradio` role](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md)
- [`listitem` role](Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md)
- [`option` role](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md)

---
title: 'MDN — ARIA: menu role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menu_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8d4d899a2b768a553de3167ed753e006e0c8d0d8e7291ae506c8b07a1a059678
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1706
---

# MDN — ARIA: menu role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-activedescendant attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) · [ARIA: aria-disabled attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md) · [ARIA: aria-expanded attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) · [ARIA: aria-haspopup attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menu_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/menu_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/menu_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#menu', 'https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/']`

## Reference text

The `menu` role is a type of composite widget that offers a list of choices to the user.

## Description

A `menu` generally represents a grouping of common actions or functions that the user can invoke. The `menu` role is appropriate when a list of menu items is presented in a manner similar to a menu on a desktop application. Submenus, also known as pop-up menus, also have the role `menu`.

While the term "menu" is a generically used term to describe site navigation, the `menu` role is for a list of actions or functions that require complex functionality, such as composite widget focus management and first-character navigation

A menu can be a permanently visible list of controls or a widget that can be made to open and close. A closed `menu` widget is usually opened, or made visible, by activating a menu button, choosing an item in a menu that opens a submenu, or by invoking a command, such as <kbd>Shift + F10</kbd> in Windows which opens a context specific menu.

When a user activates a choice in a menu that has been opened, the menu usually closes. If the menu choice action invokes a submenu, the menu will remain open and the submenu is displayed.

When a menu opens, keyboard focus is placed on the first menu item. To be keyboard accessible, you need to [manage focus](https://primer.style/accessibility/design-guidance/focus-management/) for all descendants: all menu items within the `menu` are focusable. The menu button which opens the menu and the menu items, rather than the menu itself, are the focusable elements.

Menu items include [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md), [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md), and [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md). [Disabled](Web-Accessibility-ARIA-Reference-Attributes-aria-disabled--75177f0312.md) menu items are focusable but cannot be activated.

Menu items can be grouped in elements with the [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) role, and separated by elements with role [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md). Neither `group` nor `separator` receive focus or are interactive.

If a `menu` is opened as a result of a context action, <kbd>Escape</kbd> or <kbd>Enter</kbd> may return focus to the invoking context. If focus was on the menu button, <kbd>Enter</kbd> opens the menu, giving focus to the first menu item. If focus is on the menu itself, <kbd>Escape</kbd> closes the menu and returns focus to the menu button or parent menubar item (or the context action that opened the menu).

Elements with the role `menu` have an implicit [`aria-orientation`](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md) value of `vertical`. For horizontally oriented menu, use [`aria-orientation="horizontal"`](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md).

If the menu is visually persistent, consider the [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md) role instead.

### Associated WAI-ARIA roles, states, and properties

- [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md), [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md), and [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md) roles
  - : Roles of items contained in a containing `menu` or `menubar`, known collectively as "menu items". These must be able to receive focus.
- [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) role
  - : Menu items can be nested in a [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md)
- [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md) role
  - : A divider that separates and distinguishes sections of content or groups of menu items within the menu

- [`tabindex`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) attribute
  - : The `menu` container has `tabindex` set to `-1` or `0` and each item in the menu has `tabindex` set to `-1`.
- [`aria-activedescendant`](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md)
  - : Set to the ID of the focused item, if there is one.
- [`aria-orientation`](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md)
  - : indicates whether the menu orientation is horizontal or vertical; defaults to `vertical` if omitted.
- [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) or [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)
  - : The `menu` is required to have an accessible name. Use `aria-labelledby` if a visible label is present, otherwise use `aria-label`. Either include the `aria-labelledby` set to the `id` of the `menuitem` or `button` that controls its display or use `aria-label` to define the label.
- [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md)
  - : Only set on the menu container to include elements that are not DOM children of the container. If set, those elements will appear in the reading order in the sequence they are referenced and after any items that are DOM children. When managing focus, ensure the visual focus order matches this assistive technology reading order.

### Keyboard interactions

- <kbd>Space</kbd> / <kbd>Enter</kbd>
  - : If the item is a parent menu item, it opens the submenu and moves focus to the first item in the submenu. Otherwise, activates the menu item, which loads new content and places focus on the heading that titles the content.
- <kbd>Escape</kbd>
  - : When in a submenu, it closes the submenu and moves focus to the parent menu or menubar item.
- <kbd>Right Arrow</kbd>
  - : In a menubar, moves focus to the next item in the menubar. If focus is on the last item, it moves focus to the first item. If in a submenu, if focus is on an item that does not have a submenu, it closes the submenu and moves focus to the next item in the menubar. Otherwise, it opens the submenu of the newly focused menubar item, keeping focus on that parent menubar item. If not in a menubar or submenu and not on a `menuitem` with a submenu, if focus is not the last focusable element in the menu, it optionally moves focus to the next focusable element.
- <kbd>Left Arrow </kbd>
  - : Moves focus to the previous item in the menubar. If focus is on the first item, it moves focus to the last item. If in a submenu, it closes the submenu and moves focus to the parent menu item. If not in a menubar or submenu, if focus is not the first focusable element in the menu, it optionally moves focus to the last focusable element.
- <kbd>Down Arrow</kbd>
  - : Opens submenu and moves focus to the first item in the submenu.
- <kbd>Up Arrow</kbd>
  - : Opens submenu and moves focus to the last item in the submenu.
- <kbd>Home</kbd>
  - : Moves focus to the first item in the menubar.
- <kbd>End</kbd>
  - : Moves focus to the last item in the menubar.
- Any character key
  - : Moves focus to the next item in the menubar having a name that starts with the typed character. If none of the items have a name starting with the typed character, focus does not move.

## Examples

Below are two example menu implementations.

### Example 1: navigation menu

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

To progressively enhance this navigation widget that is by default accessible, the class to hide the `menu` and the inclusion of `tabindex="-1"` on the interactive menuitem content should be added with JavaScript on load.

When including a "menu" for site navigation, do not use the `menu` role. Rather, for the main site navigation use the native HTML [nav](../web-html/Web-HTML-Reference-Elements-nav--d0fb363bf0.md) element or simply a list of links. The `menu` role should be reserved for composite widgets requiring focus management. See [ARIA practices for disclosure navigation](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/) for an explanation and additional examples.

### Example 2: menubar submenu option picker

The following snippet of code is a popup menu nested in a menubar. It is displayed when the menu button is activated. It is a menu to select the text color from a list of color options:

```html
<div>
  <button
    type="button"
    aria-haspopup="menu"
    aria-controls="colormenu"
    tabindex="0"
    aria-label="Text Color: purple">
    Purple
  </button>
  <ul role="menu" id="colormenu" aria-label="Color Options" tabindex="-1">
    <li
      role="menuitemradio"
      aria-checked="true"
      style="color: purple"
      tabindex="-1">
      Purple
    </li>
    <li
      role="menuitemradio"
      aria-checked="false"
      style="color: magenta"
      tabindex="-1">
      Magenta
    </li>
    <li
      role="menuitemradio"
      aria-checked="false"
      style="color: black;"
      tabindex="-1">
      Black
    </li>
  </ul>
</div>
```

The button that opens the menu has [`aria-haspopup="menu"`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) set, explicitly indicating that the popup it controls is a `menu`.

For a menu to open, the user generally interacts with a menu button as the opener. The menu button must be focusable and respond to both click and keyboard events. When focused, selecting <kbd>Enter</kbd>, <kbd>Space</kbd>, <kbd>Down Arrow</kbd>, or the <kbd>Up Arrow</kbd> should open the menu and place focus on a menu item.

The opening and closing of the menu toggles the [`aria-expanded="true"`](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) attribute on the button. It is added when the menu is open. Removed or set to `false` when the menu is closed. The `true` value indicates that the menu is displayed and that activating the menu button closes the menu.

When the menu is open, the button itself generally does not receive focus as users arrow through the menu items. Rather, <kbd>Escape</kbd> and optionally <kbd>Shift + Tab</kbd> closes the menu and returns focus to the menu button.

The `menu` role was set on the [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md), identifying the `<ul>` element as a menu.

The showing and hiding of the menu can be done with CSS. For example, in these code examples we can use the attribute and next-sibling selectors to toggle the visibility of the menu:

```css
[role="menu"] {
  display: none;
}
[aria-expanded="true"] + [role="menu"] {
  display: block;
}
```

The navigation example has a static button. The submenu example has a button that gets updated when the user selects a new value. In this case, the `aria-label="Text Color: purple"` is set on the `menu` element. It defines the accessible name for the menu as "Text color: purple"; identifying the purpose of the menu (selecting a text color) and the current value (purple). When a new color is selected, the value of the `aria-label` property should be updated as well.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/menu_role)

## See also

- [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md)
- [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md)
- [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md)
- [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md)
- [`aria-haspopup`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md)

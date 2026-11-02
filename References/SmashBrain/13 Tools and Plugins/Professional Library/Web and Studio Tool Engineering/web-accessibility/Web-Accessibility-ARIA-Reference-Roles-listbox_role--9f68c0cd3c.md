---
title: 'MDN — ARIA: listbox role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/listbox_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0bb3abc42957d2ab1c9fc82de46beca7db9b9d1051f2b293de5dbf6b6c1f7fb7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2169
---

# MDN — ARIA: listbox role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-activedescendant attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) · [ARIA: aria-expanded attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) · [ARIA: aria-labelledby attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [ARIA: aria-multiselectable attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-multiselectable--745dea71ae.md) · [ARIA: aria-orientation attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/listbox_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/listbox_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/listbox_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#listbox', 'https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-scrollable/']`

## Reference text

<!-- cSpell:ignore labelled -->

The `listbox` role is used for lists from which a user may select one or more items which are static and, unlike HTML [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) elements, may contain images.

## Description

The `listbox` role is used to identify an element that creates a list from which a user may select one or more static items, similar to the HTML [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element. Unlike [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), a listbox can contain images. Listboxes contain children whose role is [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md) or elements whose role is [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) which in turn contain children whose role is `option`.

It is highly recommended using the HTML select element, or a group of radio buttons if only one item can be selected, or a group of checkboxes if multiple items can be selected, because there is a lot of keyboard interactivity to manage focus for all the descendants, and native HTML elements provide this functionality for you for free.

Elements with the role `listbox` have an implicit [`aria-orientation`](Web-Accessibility-ARIA-Reference-Attributes-aria-orientation--e1a691726c.md) value of `vertical`.

When a list is tabbed to, the first item in the list will be selected if nothing else already is. Up/down arrows navigate the list, and pressing Shift + Up/Down arrows will move and extend the selection. Typing one or more letters will navigate the list items (same letter goes to each item starting with that, different letters go to the first item starting with that entire string). If the current item has an associated context menu, Shift+F10 will launch that menu. If list items are checkable, Space can be used to toggle [checkboxes](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md). For selectable list items, Space toggles their selection, Shift+Space can be used to select contiguous items, Ctrl+Arrow moves without selecting, and Ctrl+Space can be used to select non-contiguous items. It is recommended that a checkbox, link or other method be used to select all items, and Ctrl+A could be used as a shortcut key for this.

When the listbox role is added to an element, or such an element becomes visible, screen readers announce the label and role of the listbox when it gets focus. If an option or item is focused within the list, it gets announced next, followed by an indication of the item's position with the list if the screen reader supports this. As focus moves within the list, the screen reader announces the relevant items.

### Associated ARIA roles, states, and properties

#### Associated Roles

- [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md) role
  - : One or more nested options are required. All selected options have [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) set to `true`. All options that are not selected have [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) set to `false`. If an option is not selectable, omit the [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md).
- [`list`](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) role
  - : A section containing `listitem` elements

#### States and Properties

- [`aria-activedescendant`](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md)
  - : Holds the `id` string of the currently active element within the listbox. If that's an option element, then that would be the `id` of the most recently interacted with option, regardless of whether that option has an [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) value of `true` or not. Takes the value of only one `id`, even in a multiselectable listbox. If the `id` does not refer to a DOM descendant of the listbox, then that `id` must be included among the IDs in the [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) attribute.
- [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md)
  - : This is a space-separated list of element IDs which are not DOM child elements of the listbox. IDs listed here cannot also be listed in [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) attributes of any other elements.

- [`aria-multiselectable`](Web-Accessibility-ARIA-Reference-Attributes-aria-multiselectable--745dea71ae.md)
  - : Include and set to `true` if the user can select more than one option. If set to `true`, _every_ selectable option should have an [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) attribute included and set to `true` or `false`. Options which are _not_ selectable _should not_ have the [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) attribute. If `false` or omitted, only the currently selected option, if any option is selected, needs the [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) attribute, and it must be set to `true`.

- [`aria-required`](Web-Accessibility-ARIA-Reference-Attributes-aria-required--0c20288172.md)
  - : A Boolean attribute which indicates that an option with a non-empty string value must be selected.

- [`aria-readonly`](Web-Accessibility-ARIA-Reference-Attributes-aria-readonly--7bc5c05aac.md)
  - : The user cannot change which options are selected or unselected, but the listbox is otherwise operable.

- [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)
  - : A human-readable string value which identifies the listbox. If there's a visible label, then [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) should be used instead to refer to that label.

- [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)
  - : Identifies the visible element or elements in a space-separated list of element IDs which identify the listbox. If there's no visible label, then [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md) should be used instead to include a label. (Note: "labelled", with two L's, is the correct spelling based on the accessibility API conventions.)

- [`aria-roledescription`](Web-Accessibility-ARIA-Reference-Attributes-aria-roledescription--a2257bf10b.md)
  - : A human-readable string value which more clearly identifies the role of the listbox. Screen readers will often read this value to the user after reading the label (if there is one), in place of saying "listbox".

### Keyboard interactions

- When a single-select listbox receives focus:
  - If none of the options are selected before the listbox receives focus, the first option receives focus. Optionally, the first option may be automatically selected.
  - If an option is selected before the listbox receives focus, focus is set on the selected option.

- When a multi-select listbox receives focus:
  - If none of the options are selected before the listbox receives focus, focus is set on the first option and there is no automatic change in the selection state.
  - If one or more options are selected before the listbox receives focus, focus is set on the first option in the list that is selected.

- <kbd>Down Arrow</kbd>

  : Moves focus to the next option. Optionally, in a single-select listbox, selection may also move with focus.

- <kbd>Up Arrow</kbd>

  : Moves focus to the previous option. Optionally, in a single-select listbox, selection may also move with focus.

- <kbd>Home</kbd>

  (Optional): Moves focus to first option. Optionally, in a single-select listbox, selection may also move with focus. Supporting this key is strongly recommended for lists with more than five options.

- <kbd>End</kbd>

  (Optional): Moves focus to last option. Optionally, in a single-select listbox, selection may also move with focus. Supporting this key is strongly recommended for lists with more than five options.

- Type-ahead is recommended for all listboxes, especially those with more than seven options:
  - Type a character: focus moves to the next item with a name that starts with the typed character.
  - Type multiple characters in rapid succession: focus moves to the next item with a name that starts with the string of characters typed.

- **Multiple Selection**: Authors may implement either of two interaction models to support multiple selection: a recommended model that does not require the user to hold a modifier key, such as <kbd>Shift</kbd> or <kbd>Control</kbd>, while navigating the list or an alternative model that does require modifier keys to be held while navigating in order to avoid losing selection states.
  - Recommended selection model — holding modifier keys is not necessary:
    - <kbd>Space</kbd>: changes the selection state of the focused option.
    - <kbd>Shift + Down Arrow</kbd> (Optional): Moves focus to and toggles the selected state of the next option.
    - <kbd>Shift + Up Arrow</kbd> (Optional): Moves focus to and toggles the selected state of the previous option.
    - <kbd>Shift + Space</kbd> (Optional): Selects contiguous items from the most recently selected item to the focused item.
    - <kbd>Control + Shift + Home</kbd> (Optional): Selects the focused option and all options up to the first option. Optionally, moves focus to the first option.
    - <kbd>Control + Shift + End</kbd> (Optional): Selects the focused option and all options down to the last option. Optionally, moves focus to the last option.
    - <kbd>Control + A</kbd> (Optional): Selects all options in the list. Optionally, if all options are selected, it may also unselect all options.

### Required JavaScript features

#### selecting an option in a single select listbox

When the user selects an option, the following must occur:

1. Deselect the previously selected option, setting the [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) to `false`, or removing the attribute altogether, changing the appearance of the newly unselected option to appear not selected.
2. Select the newly selected option, setting `aria-selected="true"` on the option and changing the appearance of the newly selected option to appear selected.
3. Update the [`aria-activedescendant`](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) value on the listbox to the id of the newly selected option
4. Visually handle the blur, focus, and selected states of the option

#### Toggling the state of an option in a multi select listbox

When the user clicks on an option, hits <kbd>Space</kbd> when focused on an option, or otherwise toggles the state of an option, the following must occur:

1. Toggle the [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) state of the currently focused option, changing the state of the `aria-selected` to true if it was false or false if it was true.
2. Change the appearance of the option to reflect its selected state
3. Update the [`aria-activedescendant`](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) value on the listbox to the ID of the option the user just interacted with, even if they toggled the option to be unselected.

> [!NOTE]
> The first rule of ARIA use is you can use a native feature with the semantics and behavior you require already built in, instead of re-purposing an element and **adding** an ARIA role, state or property to make it accessible, then do so. The [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element with descendant [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements handles all the needed interactions natively.

## Examples

### Example 1: A single select listbox that uses `aria-activedescendant`

The snippet below, using [`aria-activedescendant`](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md), shows how the listbox role is added directly into the HTML source code.

```html
<p id="listbox1label" role="label">Select a color:</p>
<div
  role="listbox"
  tabindex="0"
  id="listbox1"
  aria-labelledby="listbox1label"
  aria-activedescendant="listbox1-1">
  <div role="option" id="listbox1-1" class="selected" aria-selected="true">
    Green
  </div>
  <div role="option" id="listbox1-2">Orange</div>
  <div role="option" id="listbox1-3">Red</div>
  <div role="option" id="listbox1-4">Blue</div>
  <div role="option" id="listbox1-5">Violet</div>
  <div role="option" id="listbox1-6">Periwinkle</div>
</div>
```

```js
const listbox = document.getElementById("listbox1");
listbox.addEventListener("click", listItemClick);
listbox.addEventListener("keydown", listItemKeyEvent);
listbox.addEventListener("keypress", listItemKeyEvent);
```

This could have more easily been handled with the native HTML [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) and [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) elements.

```html
<label for="listbox1">Select a color:</label>
<select id="listbox1">
  <option selected>Green</option>
  <option>Orange</option>
  <option>Red</option>
  <option>Blue</option>
  <option>Violet</option>
  <option>Periwinkle</option>
</select>
```

### More examples

- [Scrollable Listbox Example](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-scrollable/): Single-select listbox that scrolls to reveal more options, similar to HTML [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) with `size` attribute greater than one.
- [Listbox Example with Grouped Options](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-grouped/): Single-select listbox with grouped options, similar to HTML [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) with the attribute `size` set to greater than `"1"` and options grouped with `optgroup` elements.
- [Example Listboxes with Rearrangeable Options](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-rearrangeable/): Examples of both single-select and multi-select listboxes with accompanying toolbars where options can be added, moved, and removed.

## Best practices

- To be keyboard-accessible, authors should [manage focus](https://w3c.github.io/aria/#managingfocus) of all descendants of this role.
- It is recommended that authors use different styling for the selection when the list is not focused, e.g., a non-active selection is often shown with a lighter background color.
- If the listbox is not part of another widget, it should have the [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) property set.
- If one or more entries are not DOM children of listbox, additional `aria-*` properties will need to be set (see [ARIA Best Practices](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/)).
- If there is a valid reason to [expand](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) the listbox, the [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md) role may be more appropriate.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/listbox_role)

## See also

- HTML [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element
- HTML [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element
- HTML [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) element
- [ARIA: `combobox` role](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)
- [ARIA: `option` role](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md)
- [ARIA: `list` role](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md)
- [ARIA: `listitem` role](Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md)
- [ARIA Best Practices – Listbox](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/)

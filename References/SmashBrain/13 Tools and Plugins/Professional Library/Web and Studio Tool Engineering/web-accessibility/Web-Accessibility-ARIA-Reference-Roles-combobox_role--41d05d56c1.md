---
title: 'MDN — ARIA: combobox role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/combobox_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 72d9cabff1dc866230bbd1889dbe670ba1e59f22b42e70110e542d5c7b21eb8c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1461
---

# MDN — ARIA: combobox role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: aria-activedescendant attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) · [ARIA: aria-autocomplete attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-autocomplete--16b07f7fec.md) · [ARIA: aria-controls attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) · [ARIA: aria-expanded attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) · [ARIA: aria-haspopup attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) · [ARIA: aria-label attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/combobox_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/combobox_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/combobox_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`
- spec-urls: `['https://w3c.github.io/aria/#combobox,', 'https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-select-only/']`

## Reference text

The `combobox` role identifies an element as either an `input` or a `button` that controls another element, such as a `listbox` or `grid`, that can dynamically pop up to help the user set the value. A combobox can be either editable (allowing text input) or select-only (only allowing selection from the popup).

## Description

A `combobox` is a composite widget that combines a named input field with a popup providing possible values for that input field. The purpose of this widget is to improve user experience by helping the user select a value without having to type in the complete value and, optionally depending whether supported values are limited, preventing the user from entering invalid or otherwise unsupported values.

The `combobox` role can be set on either an input element for editable comboboxes, or a button element for select-only comboboxes. This element controls another element, such as a listbox or grid, that can dynamically pop up to help the user set a value.

The element with the `combobox` role can be either an editable single-line text field (using an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element, similar to one with a [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md)), or a select-only element (using a `button` element) that only displays the current value without allowing direct text input.

A WAI-ARIA combobox requires only one attribute: [`aria-expanded`](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md). However, several other attributes are typically necessary depending on the implementation: [`aria-haspopup`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md), [`aria-controls`](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md), [`aria-activedescendant`](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md), and [`aria-autocomplete`](Web-Accessibility-ARIA-Reference-Attributes-aria-autocomplete--16b07f7fec.md).

Typically, the initial state of a combobox is collapsed, with `aria-expanded="false"` set. In the collapsed state, only the combobox element and, optionally a sibling button to invoke the popup, are visible. The [`aria-expanded`](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md), with the value set to `false`, is required when collapsed, because it indicates to assistive technologies that the widget is expandable.

The combobox is in the expanded state when both the combobox element showing its current value and its associated popup element are visible. When expanded, `aria-expanded="true"` must be set.

The popup element associated with a `combobox` can be either a [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md), [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md), [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md), or [`dialog`](Web-Accessibility-ARIA-Reference-Roles-dialog_role--2be1b387e0.md) element.

Comboboxes have an implicit [`aria-haspopup`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md) value of `listbox`, so including this attribute is optional if the popup is a `listbox`. If the combobox popup element is a `tree`, `grid`, or `dialog` (anything other than a `listbox`), the `aria-haspopup` attribute is required. The value of `aria-haspopup` must be either the `tree`, `grid`, `dialog`, or `listbox` role. Note that for this property, `true` means `menu`, so make sure that the value corresponds to the role of the popup, not a Boolean value.

When a combobox's popup is displayed, ensure the [`aria-controls`](Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) attribute on the combobox element is set to the [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) of the popup `listbox`, `tree`, `grid`, or `dialog` element. This is how the relationship between the element with the `combobox` role and the popup it controls is indicated. (Note: In older ARIA specs, this was `aria-owns` rather than `aria-controls`, so you may see `aria-owns` in older combobox implementations. The `aria-owns` in the code should be updated to `aria-controls`!)

If the combobox UI includes a visible control, such as an icon, that allows the visibility of the popup to be controlled via pointer and touch events, that control should be a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of type `button`, or a [`button`](Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md) role element with a [`tabindex`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) of `-1`. Doing so will allow the button to be focusable but not included in keyboard tab sequence. It must not be a descendant of the element with role `combobox`.

To be keyboard accessible, keyboard support for moving focus between the `combobox` element and elements contained in the popup `listbox`, `tree`, `grid`, or `dialog`, must be programmed in. One common convention is that <kbd>Down Arrow</kbd> moves focus from the input to the first focusable descendant of the popup element.

The [`aria-activedescendant`](Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) property can be used to identify the currently active element of the combobox popup, for instance an `option` within a popup `listbox`, for implementations where DOM focus remains on the combobox. If DOM focus does not remain on the combobox when its popup is invoked, but rather DOM focus moves into the popup, such as a dialog, then `aria-activedescendant` may not be necessary.

If the combobox is implemented as an editable [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element, the value of the combobox is the input's value. For select-only comboboxes implemented with a `button` element, the value comes from the selected option in the popup.

The [`aria-autocomplete`](Web-Accessibility-ARIA-Reference-Attributes-aria-autocomplete--16b07f7fec.md) attribute is only applicable for editable comboboxes that support text input. For these comboboxes, set the attribute to a value that corresponds to the provided behavior: `inline`, `list`, or `both`. The attribute indicates that inputting text will trigger display of one or more predictions of the user's intended value and specifies how these predictions will be presented. For select-only comboboxes using a `button` element, `aria-autocomplete` should not be used since no text input is possible.

Every `combobox` must have an accessible name, which can be provided in one of three ways:

1. For an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element, use an associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md).
2. If a visible label exists in the UI, use [`aria-labelledby`](Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) referencing the label element's `id`.
3. If no visible label is present, use [`aria-label`](Web-Accessibility-ARIA-Reference-Attributes-aria-label--1a94aaa911.md).

> [!NOTE]
> Use only one of these methods; do not combine them.

### Associated WAI-ARIA roles, states, and properties

- [`aria-expanded`](Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md)
  - : Required. Identifies whether the combobox is open (`true`) or closed (`false`).
- [`aria-haspopup`](Web-Accessibility-ARIA-Reference-Attributes-aria-haspopup--84ad494d8f.md)
  - : Implied. If omitted, defaults to `listbox`. Also supports `tree`, `grid`, or `dialog`. Identifies the combobox has having a popout, and indicates the type.

### Keyboard interactions

- <kbd>Down Arrow</kbd>
  - : Opens the popup if closed and moves focus to the next option, or to the first option if none was selected.

- <kbd>Alt</kbd> + <kbd>Down Arrow</kbd> (Optional)
  - : If the popup is available but not displayed, displays the popup without moving focus.

- <kbd>Up Arrow</kbd>
  - : Opens the popup if closed and moves focus to the previous option, or to the last option if none was selected.

- <kbd>Alt</kbd> + <kbd>Up Arrow</kbd> (Optional)
  - : If the popup has focus, returns focus to the combobox, otherwise it closes the popup.

- <kbd>Escape</kbd>
  - : Closes the popup if open. If the popup is already closed, clears the combobox value for editable comboboxes.

#### Editable combobox keyboard interactions

- <kbd>Enter</kbd>
  - : If an autocomplete suggestion is selected in the popup, accepts the suggestion by updating the combobox value and placing the input cursor at the end.
    May also trigger a default action (e.g., in a messaging application, adding the accepted value to a list of recipients).

- <kbd>Tab</kbd>
  - : Accepts the current value and moves focus to the next focusable element.

#### Select-only combobox keyboard interactions

- <kbd>Enter</kbd> or <kbd>Space</kbd>
  - : When the popup is closed, opens the popup. When the popup is open and an option is selected, accepts the selected option as the combobox value and closes the popup.

- <kbd>Tab</kbd>
  - : Accepts the current selection and moves focus to the next focusable element.

- <kbd>Home</kbd> or <kbd>End</kbd>
  - : When the popup is open, moves focus to the first or last option respectively.

## Examples

```html
<label for="jokes">Pick what type of jokes you like</label>
<div class="combo-wrap">
  <input
    type="text"
    id="jokes"
    role="combobox"
    aria-controls="joketypes"
    aria-autocomplete="list"
    aria-expanded="false"
    data-active-option="item1"
    aria-activedescendant="" />
  <span aria-hidden="true" data-trigger="multiselect"></span>
  <ul id="joketypes" role="listbox" aria-label="Jokes">
    <li class="active" role="option" id="item1">Puns</li>
    <li class="option" role="option" id="item2">Riddles</li>
    <li class="option" role="option" id="item3">Observations</li>
    <li class="option" role="option" id="item4">Knock-knock</li>
    <li class="option" role="option" id="item5">One liners</li>
  </ul>
</div>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/combobox_role)

## See also

- HTML [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element
- HTML [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element
- HTML [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) element
- HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element
- [ARIA: `listbox` role](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md)
- [ARIA: `option` role](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md)
- [ARIA: `list` role](Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md)
- [ARIA: `listitem` role](Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md)
- [ARIA Best Practices – Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/)
- [Accessible combobox module](https://dequelabs.github.io/combobo/demo/) examples by Deque

---
title: 'MDN — ARIA: aria-disabled attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-disabled
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a9f2a128c3af358ec072be66a00498b48c926c985c14c938500d95551a7bf822
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1400
---

# MDN — ARIA: aria-disabled attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [User agent](../glossary/Glossary-User_agent--946b146bb9.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-hidden attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) · [ARIA: aria-readonly attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-readonly--7bc5c05aac.md) · [ARIA: application role](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-disabled) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-disabled/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-disabled/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-disabled`

## Reference text

The `aria-disabled` state indicates that the element is perceivable but disabled, so it is not editable or otherwise operable.

## Description

The `aria-disabled` attribute, when set to `true`, indicates that the element upon which it is set and all of its focusable descendants are meant to be in the disabled state. This declaration will inform people using assistive technologies, such as screen readers, that such elements are not meant to be editable or otherwise operable.

Unlike HTML's [`disabled`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) Boolean attribute, which will communicate a form control as semantically being disabled, change its styling to reflect its state and suppress all functionality along with disallowing the element's value from participating in form submission, the `aria-disabled="true"` <strong>only</strong> semantically exposes these elements as being disabled. Web developers must manually ensure such elements have their functionality suppressed when exposed to the disabled state.

When needing to disable native HTML form controls, developers will need to specify the `disabled` attribute, as it provides all of the generally expected features of disabling a control by default. However, there can be instances where elements need to be exposed as disabled, but are still available for users to find when navigating via the <kbd>Tab</kbd> key. Doing so can improve their discoverability as they will not be removed from the focus order of the web page, as `aria-disabled` does not change the focusability of such elements, nor will the elements be dimmed by default browser styling, making them easier to read. Some examples of where this may be useful include:

- The header button element associated with non-collapsible accordion panel,
- A button which is important to keep in the page's focus order, but its action is presently unavailable - such as submitting a form,
- Temporarily inactive items in a menu widget that would otherwise be skipped over via standard keyboard navigation.

In each of these cases, one may want users to find these elements through standard keyboard navigation, though the functionality of that control is removed or "disabled". Developers will still need to use JavaScript to fully disable the functionality of the element while also changing the appearance of the element so sighted users know it is disabled.

> [!NOTE]
> The state of being disabled applies to the element with `aria-disabled="true"` and all of its focusable descendants. Take care when using this attribute on container elements. Particularly in the case where a container may have both form controls and links - where the intent may be to expose the form controls as being in the disabled state, but <strong>not</strong> to communicate the links as being "disabled".

Another reason to use the `aria-disabled` attribute over the HTML `disabled` attribute is if you have created custom controls which need to be marked as disabled, but are not using an element that allows for the `disabled` attribute. For instance, in the following snippet a `<div>` was used to create a custom button which needs to be marked as disabled. However, the `<div>` element does not expect, nor respect the `disabled` attribute - even if it were to be given a `role="button"` to change its exposed ARIA role. The `aria-disabled` attribute is required to disable such custom controls.

```html
<div role="button" aria-disabled="true" tabindex="-1">Edit</div>
```

Similarly to needing to use JavaScript to ensure an element with `aria-disabled="true"` is not functional, the element will also need styling adjustments. In contrast to the HTML `disabled` attribute, where specifying it provides `:disabled` user-agent styles to be applied, adding `aria-disabled="true"` doesn't. The element can be styled with the [attribute selector](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) `[aria-disabled="true"]`.

```css
[aria-disabled="true"] {
  opacity: 0.5;
}
```

If you are purposefully using the `aria-disabled` attribute to allow for a form control to remain in the page's keyboard focus order, particularly if the element represents important content that all users should be able to perceive, then you may need to use styling that still passes color contrast requirements. For instance, a disabled button/heading that introduces a non-collapsible accordion panel is content that still needs to be legible.

```css
@media (forced-colors: active) {
  [aria-disabled="true"] {
    border-color: GrayText;
    color: GrayText;
  }
}
```

The [`forced-colors` media query](../web-css/Web-CSS-Reference-At-rules--media-forced-colors--0e19fdfa30.md) detects if the [user agent](../glossary/Glossary-User_agent--946b146bb9.md) has enabled a forced colors mode; if so, the text and border colors are both set to the [system color `greyText`](../web-css/Web-CSS-Reference-Values-system-color--bfd4e54605.md).

Another thing to keep in mind, when using `aria-disabled` over the native HTML attribute, is that the ARIA attribute will require the manual styling necessary to visually communicate the element as disabled in Windows High Contrast Mode.

> [!NOTE]
> If you are using CSS's [`pointer-events: none;`](../web-css/Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) to make an element non-clickable, make sure you disable interactivity with JavaScript as well. `pointer-events: none;` prevents mouse clicks, but does not prevent the element from being activated via the keyboard.

```js
function onClick(event) {
  event.preventDefault();
}

function toggleDisabled(element, status, update) {
  if (status) {
    // element.input.disabled = false;
    element.setAttribute("aria-disabled", "false");
    update.textContent = "The element is now enabled.";
    element.addEventListener("click", onClick);
  } else {
    // element.input.disabled = true;
    element.setAttribute("aria-disabled", "true");
    update.textContent = "The element is now disabled.";
    element.removeEventListener("click", onClick);
  }
}
```

When toggling from `aria-disabled="true"` to `"false"`, use JavaScript to:

1. Toggle the value to `false` (or remove the attribute entirely),
2. Enable the element, and
3. Let the user know the control is now enabled.

If you used just CSS to style the disabled state using an attribute selector, the selector will no longer match and the disabled styling will no longer be in effect.

## Values

- `true`
  - : The element is disabled

- `false`
  - : The element is not disabled

## Associated interfaces

- [Element.ariaDisabled](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaDisabled)
  - : The [`ariaDisabled`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaDisabled) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-disabled` attribute, which indicates that the element is perceivable but disabled, so it is not editable or otherwise operable.
- [ElementInternals.ariaDisabled](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaDisabled)
  - : The [`ariaDisabled`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaDisabled) property of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface reflects the value of the `aria-disabled` attribute.

## Associated roles

Used in roles:

- [`application`](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md)
- [`button`](Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md)
- [`composite`](Web-Accessibility-ARIA-Reference-Roles-composite_role--344a14b002.md)
- [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [`group`](Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md)
- [`input`](Web-Accessibility-ARIA-Reference-Roles-input_role--c0ad95fedc.md)
- [`link`](Web-Accessibility-ARIA-Reference-Roles-link_role--9278a06e16.md)
- [`menuitem`](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md)
- [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md)
- [`separator`](Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md)
- [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md)

Inherits into roles:

- [`checkbox`](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md)
- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)
- [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md)
- [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md)
- [`menu`](Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md)
- [`menubar`](Web-Accessibility-ARIA-Reference-Roles-menubar_role--d96f0131e4.md)
- [`menuitemcheckbox`](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md)
- [`menuitemradio`](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md)
- [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md)
- [`radio`](Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md)
- [`radiogroup`](Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md)
- [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)
- [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md)
- [`select`](Web-Accessibility-ARIA-Reference-Roles-select_role--f0ee2db130.md)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)
- [`switch`](Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md)
- [`tablist`](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md)
- [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md)
- [`toolbar`](Web-Accessibility-ARIA-Reference-Roles-toolbar_role--a7c3f46f37.md)
- [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md)
- [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)
- [`treeitem`](Web-Accessibility-ARIA-Reference-Roles-treeitem_role--078754127f.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-disabled)

## See also

- [Making disabled buttons more inclusive](https://css-tricks.com/making-disabled-buttons-more-inclusive/) by Sandrina Pereira
- [Styling for Windows high contrast with new standards for forced colors](https://blogs.windows.com/msedgedev/2020/09/17/styling-for-windows-high-contrast-with-new-standards-for-forced-colors/)
- [disabled](../web-html/Web-HTML-Reference-Attributes-disabled--91db9ec82b.md)
- [Element.ariaDisabled](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaDisabled)
- [ElementInternals.ariaDisabled](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaDisabled)
- [`aria-hidden`](Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md)
- [`aria-readonly`](Web-Accessibility-ARIA-Reference-Attributes-aria-readonly--7bc5c05aac.md)

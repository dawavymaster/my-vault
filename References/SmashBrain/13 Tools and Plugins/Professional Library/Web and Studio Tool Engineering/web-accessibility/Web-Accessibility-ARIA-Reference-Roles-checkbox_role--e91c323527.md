---
title: 'MDN — ARIA: checkbox role'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/checkbox_role
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a0445642b4b7e754f81a609c134f5768e6f2cc391aea1e859eec4fcbd641db42
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 873
---

# MDN — ARIA: checkbox role

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessibility tree](../glossary/Glossary-Accessibility_tree--add096b20c.md) · [ARIA: aria-checked attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) · [ARIA: menuitem role](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md) · [ARIA: menuitemcheckbox role](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md) · [ARIA: menuitemradio role](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md) · [ARIA: option role](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/checkbox_role) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/checkbox_role/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/roles/checkbox_role/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-role`

## Reference text

The `checkbox` role is for checkable interactive controls. Elements containing `role="checkbox"` must also include the [`aria-checked`](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) attribute to expose the checkbox's state to assistive technology.

```html
<span
  role="checkbox"
  aria-checked="false"
  tabindex="0"
  aria-labelledby="chk1-label"></span>
<label id="chk1-label">Remember my preferences</label>
```

> [!NOTE]
> The first rule of ARIA is if a native HTML element or attribute has the semantics and behavior you require, use it instead of re-purposing an element and adding ARIA. Instead use the native [HTML checkbox of `<input type="checkbox">`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) (with an associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md)), which natively provides all the functionality required:

```html
<input type="checkbox" id="chk1-label" name="RememberPreferences" />
<label for="chk1-label">Remember my preferences</label>
```

## Description

The native HTML checkbox ([`<input type="checkbox">`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md)) form control had two states ("checked" or "not checked"), with an [`indeterminate`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) state settable via JavaScript. Similarly, an element with `role="checkbox"` can expose three states through the `aria-checked` attribute: `true`, `false`, or `mixed`.

Since a checkbox is an interactive control, it must be focusable and keyboard accessible. If the role is applied to a non-focusable element, use the [`tabindex`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) attribute to change this. The expected keyboard shortcut for activating a checkbox is the <kbd>Space</kbd> key.

The developer is required to change the value of the `aria-checked` attribute dynamically when the checkbox is activated.

### All descendants are presentational

There are some types of user interface components that, when represented in a platform accessibility API, can only contain text. Accessibility APIs do not have a way of representing semantic elements contained in a `checkbox`. To deal with this limitation, browsers automatically apply role [`presentation`](Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) to all descendant elements of any `checkbox` element as it is a role that does not support semantic children.

For example, consider the following `checkbox` element, which contains a heading.

```html
<div role="checkbox"><h6>Name of my checkbox</h6></div>
```

Because descendants of `checkbox` are presentational, the following code is equivalent:

```html
<div role="checkbox"><h6 role="presentation">Name of my checkbox</h6></div>
```

From the assistive technology user's perspective, the heading does not exist since the previous code snippets are equivalent to the following in the [accessibility tree](../glossary/Glossary-Accessibility_tree--add096b20c.md):

```html
<div role="checkbox">Name of my checkbox</div>
```

### Associated WAI-ARIA roles, states, and properties

- [`aria-checked`](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md)
  - : The value of `aria-checked` defines the state of a checkbox. This attribute has one of three possible values:
    - `true`
      - : The checkbox is checked.
    - `false`
      - : The checkbox is not checked.
    - `mixed`
      - : The checkbox is partially checked, or indeterminate.

- `tabindex="0"`
  - : Used to make it focusable so the assistive technology user can tab to it and start reading right away.

### Keyboard interactions

| Key              | Function               |
| ---------------- | ---------------------- |
| <kbd>Space</kbd> | Activates the checkbox |

### Required JavaScript

#### Required event handlers

- `onclick`
  - : Handle mouse clicks on both the checkbox and the associated label that will change the state of the checkbox by changing the value of the `aria-checked` attribute and the appearance of the checkbox so it appears checked or unchecked to the sighted user
- `onKeyDown`
  - : Handle the case where the user presses the <kbd>Space</kbd> key to change the state of the checkbox by changing the value of the `aria-checked` attribute and the appearance of the checkbox so it appears checked or unchecked to the sighted user

## Examples

The following example creates an otherwise non-semantic checkbox element using CSS and JavaScript to handle the checked or unchecked status of the element.

### HTML

```html
<span
  role="checkbox"
  id="chkPref"
  aria-checked="false"
  tabindex="0"
  aria-labelledby="chk1-label"></span>
<label id="chk1-label">Remember my preferences</label>
```

### CSS

```css
[role="checkbox"] {
  padding: 5px;
}

[role="checkbox"]:focus {
  border: 2px solid #0198e1;
}

[aria-checked="true"]::before {
  content: "[x]";
}

[aria-checked="false"]::before {
  content: "[ ]";
}
```

### JavaScript

```js
const item = document.getElementById("chkPref");
const label = document.getElementById("chk1-label");

function changeCheckbox(code) {
  const checked = item.getAttribute("aria-checked");

  if (code && code !== "Space") {
    return;
  }
  if (checked === "true") {
    item.setAttribute("aria-checked", "false");
  } else {
    item.setAttribute("aria-checked", "true");
  }
}

item.addEventListener("keydown", (event) => {
  changeCheckbox(event.code);
});

label.addEventListener("keydown", (event) => {
  changeCheckbox(event.code);
});

item.addEventListener("click", changeCheckbox);
label.addEventListener("click", changeCheckbox);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/checkbox_role)

## Accessibility concerns

When the `checkbox` role is added to an element, the user agent should do the following:

- Expose the element as having a `checkbox` role in the operating system's accessibility API.
- When the `aria-checked` value changes, send an accessible state changed event.

Assistive technology products should do the following:

- Screen readers should announce the element as a checkbox, and optionally provide instructions on how to activate it.

People implementing checkboxes should do the following:

- Ensure that the checkbox can be reached and interacted with by both keyboard controls and clicks
- Keep the `aria-checked` attribute up to date following user interactions
- Provide styles that indicate when the checkbox has focus

> [!NOTE]
> Opinions may differ on how assistive technology should handle this technique. The information provided above is one of those opinions and may change.

## Best practices

The first rule of ARIA is: if a native HTML element or attribute has the semantics and behavior you require, use it instead of re-purposing an element and adding an ARIA role, state or property to make it accessible. As such, it is recommended to use the native [HTML checkbox](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) using form control instead of recreating a checkbox's functionality with JavaScript and ARIA.

## See also

- [`<input type="checkbox">`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md)
- [ARIA: `radio` role](Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md)
- [ARIA: `menuitem` role](Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md)
- [ARIA: `menuitemcheckbox` role](Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md)
- [ARIA: `menuitemradio` role](Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md)
- [ARIA: `switch` role](Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md)
- [ARIA: `option` role](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md)

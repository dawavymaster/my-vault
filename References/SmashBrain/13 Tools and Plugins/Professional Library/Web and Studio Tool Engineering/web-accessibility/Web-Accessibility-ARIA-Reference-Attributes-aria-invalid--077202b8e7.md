---
title: 'MDN — ARIA: aria-invalid attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-invalid
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ac10414e2468471679decdf924953f5b2704a847074d0d4ed9d3426ee02eb19e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 887
---

# MDN — ARIA: aria-invalid attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: ariaInvalid property](../web-api/Web-API-Element-ariaInvalid--92b56da042.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ElementInternals: ariaInvalid property](../web-api/Web-API-ElementInternals-ariaInvalid--1f9f5dd10c.md) · [ARIA: aria-errormessage attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-invalid) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-invalid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-invalid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-invalid`

## Reference text

The `aria-invalid` state indicates the entered value does not conform to the format expected by the application.

## Description

The `aria-invalid` attribute is used to indicate that the value entered into an input field is not in a format or a value the application will accept. This may include formats such as email addresses or telephone numbers. `aria-invalid` can also be used to indicate that a required field is empty.

The `aria-invalid` attribute can be used with any typical HTML form element, and is not limited to elements that have an ARIA role assigned.

The attribute should be set with JavaScript as a result of a validation process. If a value is determined to be invalid or out-of-range, set `aria-invalid="true"` **and** tell the user there is an error. For better user experience, provide suggestions for how the error can be corrected. Do not set `aria-invalid="true"` on empty required elements until after the user attempts to submit the form. They may still be working on filling it out.

> [!NOTE]
> When `aria-invalid` is used in conjunction with the `aria-required` attribute, `aria-invalid` should not be set to true before the form is submitted - only in response to validation.

There are currently four values: in addition to `true` and `false` we have `grammar` which can be used when a grammatical error is detected and `spelling` for spelling errors. If the attribute is not present, or its value is false, or its value is an empty string, the default value of false applies. Any other value is treated as if `true` were set.

### Native HTML validation

HTML has native form validation. When a user submits a form with a control containing errors, the first form control with an invalid value displays an error message, natively.

If there is a [`required`](../web-html/Web-HTML-Reference-Attributes-required--f011ed4fd1.md) attribute on a form control that isn't filled out, the form will not submit, and an error message appears reading "Please fill out this field" or something similar. The messaging for native validation varies depending on the browser, and cannot be styled.

```html
<input type="number" step="2" min="0" max="100" required />
```

If the user had entered a value in the preceding input example above the maximum, below the minimum, or that doesn't match the step value, an error message would appear. If the user had entered "3", the native error message would be similar to "Please enter a valid value."

If you are creating your own form validation scripts, make sure to include `aria-invalid` on invalid form controls, along with styling (use the `[aria-invalid="true"]` attribute selector) and messaging (with [`aria-errormessage`](Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md)) to help users understand where the mistake is and how they can fix it.

## Values

- `grammar`
  - : A grammatical error was detected.
- `false` (default)
  - : There are no detected errors in the value.
- `spelling`
  - : A spelling error was detected.
- `true`
  - : The value entered by the user has failed validation.

Any value not in this list will be treated as `true`.

## Example

The following snippet shows a simplified version of two form fields with a validation function attached to the blur event. Note that since the default value for `aria-invalid` is `false`, it is not strictly necessary to add the attribute to input.

```html
<ul>
  <li>
    <label for="name">Full Name</label>
    <input
      type="text"
      name="name"
      id="name"
      aria-required="true"
      aria-invalid="false" />
  </li>
  <li>
    <label for="email">Email Address</label>
    <input
      type="email"
      name="email"
      id="email"
      aria-required="true"
      aria-invalid="false" />
  </li>
</ul>
```

```js
document.getElementById("name").addEventListener("blur", () => {
  checkValidity(
    "name",
    " ",
    "Invalid name entered (requires both first and last name)",
  );
});

document.getElementById("email").addEventListener("blur", () => {
  checkValidity("email", "@", "Invalid email address");
});
```

Note that it is not necessary to validate the fields immediately on blur; the application could wait until the form is submitted (though this is not necessarily recommended).

The snippet below shows a validation function, which only checks for the presence of a particular character (in the real world, validation will likely be more sophisticated):

```js
function checkValidity(id, searchTerm, msg) {
  const elem = document.getElementById(id);
  if (elem.value.includes(searchTerm)) {
    elem.setAttribute("aria-invalid", "false");
    updateAlert();
  } else {
    elem.setAttribute("aria-invalid", "true");
    updateAlert(msg);
  }
}
```

The snippet below shows the alert functions, which add (or remove) the error message:

```js
function updateAlert(msg) {
  const oldAlert = document.getElementById("alert");
  if (oldAlert) {
    oldAlert.remove();
  }

  if (msg) {
    const newAlert = document.createElement("div");
    newAlert.setAttribute("role", "alert");
    newAlert.setAttribute("id", "alert");
    const content = document.createTextNode(msg);
    newAlert.appendChild(content);
    document.body.appendChild(newAlert);
  }
}
```

Note that the alert has the ARIA role attribute set to [`alert`](Web-Accessibility-ARIA-Reference-Roles-alert_role--d9c80d468d.md).

## Associated interfaces

- [Element.ariaInvalid](../web-api/Web-API-Element-ariaInvalid--92b56da042.md)
  - : The [`ariaInvalid`](../web-api/Web-API-Element-ariaInvalid--92b56da042.md) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-invalid` attribute, which indicates whether the element is exposed to an accessibility API.
- [ElementInternals.ariaInvalid](../web-api/Web-API-ElementInternals-ariaInvalid--1f9f5dd10c.md)
  - : The [`ariaInvalid`](../web-api/Web-API-ElementInternals-ariaInvalid--1f9f5dd10c.md) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-invalid` attribute.

## Associated roles

Used in roles:

- [`application`](Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md)
- [`checkbox`](Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md)
- [`combobox`](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)
- [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md)
- [`radiogroup`](Web-Accessibility-ARIA-Reference-Roles-radiogroup_role--bfd82541fa.md)
- [`slider`](Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md)
- [`spinbutton`](Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md)
- [`textbox`](Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md)
- [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md)

Inherited into role:

- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)
- [`searchbox`](Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md)
- [`switch`](Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md)
- [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-invalid)

## See also

- [`aria-errormessage`](Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md)
- CSS [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) pseudoclass
- CSS [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudoclass
- [Form Validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) tutorial

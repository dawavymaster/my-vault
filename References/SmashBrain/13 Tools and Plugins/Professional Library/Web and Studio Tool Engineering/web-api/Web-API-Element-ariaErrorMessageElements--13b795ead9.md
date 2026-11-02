---
title: 'MDN — Element: ariaErrorMessageElements property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaErrorMessageElements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 220c51eda85b0ceb3bc0d5c57bb4247edfeee1565079aafc1a67f981996774d1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 484
---

# MDN — Element: ariaErrorMessageElements property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: ariaInvalid property](Web-API-Element-ariaInvalid--92b56da042.md) · [ElementInternals: ariaErrorMessageElements property](Web-API-ElementInternals-ariaErrorMessageElements--9c7ccb21f8.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [ValidityState: typeMismatch property](Web-API-ValidityState-typeMismatch--837df3063e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaErrorMessageElements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariaerrormessageelements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariaerrormessageelements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.ariaErrorMessageElements`

## Reference text

The **`ariaErrorMessageElements`** property of the [Element](Web-API-Element--269bf6482f.md) interface is an array containing the element (or elements) that provide an error message for the element it is applied to.

The [`aria-errormessage`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) topic contains additional information about how the attribute and property should be used.

## Value

An array of subclasses of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md).
The inner text of these elements can be joined with spaces to get the error message.

When read, the returned array is static and read-only.
When written, the assigned array is copied: subsequent changes to the array do not affect the value of the property.

## Description

The property is a flexible alternative to using the [`aria-errormessage`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) attribute to set the error message for an element.
Unlike `aria-errormessage`, the elements assigned to this property do not have to have an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute.

The property reflects the element's [`aria-errormessage`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) attribute when it is defined, but only for listed reference `id` values that match valid in-scope elements.
If the property is set, then the corresponding attribute is cleared.
For more information about reflected element references and scope see [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide.

## Examples

### Email input with error message

This example shows how we use the `aria-errormessage` to set the error message for reporting entry of an invalid email address, and demonstrates how we can get and set the message using `ariaErrorMessageElements`.

#### HTML

First we define an HTML email input, setting its `aria-errormessage` attribute to reference an element with the `id` of `err1`.
We then define a `<span>` element that has this id, and which contains an error message.

```html
<p>
  <label for="email">Email address:</label>
  <input type="email" name="email" id="email" aria-errormessage="err1" />
  <span id="err1" class="errormessage">Error: Enter a valid email address</span>
</p>
```

#### CSS

We create some styles to hide the error message by default, but make it visible and styled as an error when `aria-invalid` is set on the element.

```css
.errormessage {
  visibility: hidden;
}

[aria-invalid="true"] {
  outline: 2px solid red;
}

[aria-invalid="true"] ~ .errormessage {
  visibility: visible;
}
```

#### JavaScript

We then check for input, and set [ariaInvalid](Web-API-Element-ariaInvalid--92b56da042.md) to `true` or `false` based on the [`typeMismatch`](Web-API-ValidityState-typeMismatch--837df3063e.md) constraint violation.
`ariaInvalid` is in turn reflected in the `aria-invalid` attribute, which hides and displays the error as needed.

```js
const email = document.querySelector("#email");

email.addEventListener("input", (event) => {
  if (email.validity.typeMismatch) {
    email.ariaInvalid = true;
  } else {
    email.ariaInvalid = false;
  }
});
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 70px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

We then log the value of the `aria-errormessage` attribute, the `ariaErrorMessageElements` and the inner text of the `ariaErrorMessageElements`

```js
log(`aria-errormessage: ${email.getAttribute("aria-errormessage")}`);
// Feature test for ariaErrorMessageElements
if ("ariaErrorMessageElements" in Element.prototype) {
  // Get ariaErrorMessageElements
  const propElements = email.ariaErrorMessageElements;
  log(`ariaErrorMessageElements: ${propElements}`);

  // Accessible text from element inner text
  const text = propElements.map((e) => e.textContent.trim()).join(" ");
  log(`Error message details: ${text}`);
} else {
  log("element.ariaErrorMessageElements: not supported by browser");
}
```

#### Result

As you enter an email address, the error text will be displayed until the email address is valid.
Note that the log shows the error message reference read from the attribute, the element from `ariaErrorMessageElements`, and the inner text of the element, which is its error message.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaErrorMessageElements)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaErrorMessageElements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaErrorMessageElements)

## See also

- [`aria-errormessage`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) attribute
- [ElementInternals.ariaErrorMessageElements](Web-API-ElementInternals-ariaErrorMessageElements--9c7ccb21f8.md)
- [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Attribute reflection_ guide.

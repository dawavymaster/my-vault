---
title: 'MDN — ValidityState: typeMismatch property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/typeMismatch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a4c871d0628d5499eb7185344df6f58c0751b9247d6768ab7d8a60164c41bda7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 486
---

# MDN — ValidityState: typeMismatch property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TLD](../glossary/Glossary-TLD--efa7b08eeb.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [ValidityState: badInput property](Web-API-ValidityState-badInput--2e4769532d.md) · [ValidityState: customError property](Web-API-ValidityState-customError--575babc3a4.md) · [ValidityState: valid property](Web-API-ValidityState-valid--ceea40aa32.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/typeMismatch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/typemismatch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/typemismatch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ValidityState.typeMismatch`

## Reference text

The read-only **`typeMismatch`** property of the [`ValidityState`](Web-API-ValidityState--8e18cc259e.md) interface indicates if the value of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), after having been edited by the user, does not conform to the constraints set by the element's [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute.

If the `type` attribute expects specific strings, such as the [email](../web-html/Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) and [url](../web-html/Web-HTML-Reference-Elements-input-url--05e02f204a.md) types and the value doesn't conform to the constraints set by the type, the `typeMismatch` property will be true.

The [email](../web-html/Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) input type expects one or more valid email addresses, depending on whether the [`multiple`](../web-html/Web-HTML-Reference-Attributes-multiple--a55acaabc7.md) attribute is present. A valid email address includes an email prefix and a domain, with or without a top-level domain. If the value of the email input is not an empty string, a single valid email address, or one or more comma separated email address if the [`multiple`](../web-html/Web-HTML-Reference-Attributes-multiple--a55acaabc7.md) attribute is present, there is a `typeMismatch`.

The [url](../web-html/Web-HTML-Reference-Elements-input-url--05e02f204a.md) input type expects one or more valid URLs, depending on whether the [`multiple`](../web-html/Web-HTML-Reference-Attributes-multiple--a55acaabc7.md) attribute is present. A valid URL includes a protocol, optionally with an IP address, or an optional subdomain, domain, and top-level domain combination. If the value of the URL input is not an empty string, a single valid URL, or one or more comma separated URLS if the [`multiple`](../web-html/Web-HTML-Reference-Attributes-multiple--a55acaabc7.md) attribute is present, there is a `typeMismatch`.

| Input type                              | Value             | Expected value                                                 |
| --------------------------------------- | ----------------- | -------------------------------------------------------------- |
| [email](../web-html/Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) | `x@y` or `x@y.z`  | email address, with or without [TLD](../glossary/Glossary-TLD--efa7b08eeb.md) |
| [url](../web-html/Web-HTML-Reference-Elements-input-url--05e02f204a.md)     | `x:` or `x://y.z` | protocol or full URL with protocol                             |

## Value

A boolean that is `true` if the `ValidityState` does not conform to the constraints.

## Examples

### Type mismatch on input element

The `typeMismatch` occurs when there is a disconnect between the [`value`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) expected via the [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute and the data that is actually present.
The `typeMismatch` is only one of the many possible errors and is only relevant for the [email](../web-html/Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) and [url](../web-html/Web-HTML-Reference-Elements-input-url--05e02f204a.md) types.
When the value provided doesn't match the expected value based on the type for other input types, you get different errors.
For example, if the [number](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) input value is not a floating point number, the `badInput` is `true`.
If the email is [`required`](../web-html/Web-HTML-Reference-Attributes-required--f011ed4fd1.md) but is empty, the [valueMissing](Web-API-ValidityState-valueMissing--3b9c8bfbd9.md) will be `true`.

```html
<pre id="log">Validation logged here...</pre>
<p>
  <label>
    Enter an email address:
    <input id="emailInput" type="email" value="example.com" required />
  </label>
</p>
```

```css
input:invalid {
  border: red solid 3px;
}
```

```css hidden
body {
  margin: 0.5rem;
}
pre {
  padding: 1rem;
  height: 2rem;
  background-color: lightgrey;
  outline: 1px solid grey;
}
```

```js
const emailInput = document.getElementById("emailInput");
const logElement = document.getElementById("log");

function log(text) {
  logElement.innerText = text;
}

emailInput.addEventListener("input", () => {
  emailInput.reportValidity();
  if (emailInput.validity.valid) {
    log("Input OK…");
  } else if (emailInput.validity.typeMismatch) {
    log("Input is not an email.");
  } else {
    log(`Validation failed: ${emailInput.validationMessage}`);
  }
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/typeMismatch)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/typeMismatch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/typeMismatch)

## See also

- ValidityState [badInput](Web-API-ValidityState-badInput--2e4769532d.md), [valid](Web-API-ValidityState-valid--ceea40aa32.md), [customError](Web-API-ValidityState-customError--575babc3a4.md) properties.
- [Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Forms: Data form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [Regular Expressions](../web-javascript/Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md)

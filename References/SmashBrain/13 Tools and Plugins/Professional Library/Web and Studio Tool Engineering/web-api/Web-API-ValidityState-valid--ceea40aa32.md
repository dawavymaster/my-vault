---
title: 'MDN — ValidityState: valid property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/valid
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 90c1919eb473da74213346e173f2f9ffcc1ac3ba470c5b96cb511b4bd3207dd3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — ValidityState: valid property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [ValidityState: badInput property](Web-API-ValidityState-badInput--2e4769532d.md) · [ValidityState: customError property](Web-API-ValidityState-customError--575babc3a4.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [`:valid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/valid) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/valid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/valid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ValidityState.valid`

## Reference text

The read-only **`valid`** property of the [`ValidityState`](Web-API-ValidityState--8e18cc259e.md) interface indicates if the value of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element meets all its validation constraints, and is therefore considered to be valid.

If `true`, the element matches the [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) CSS pseudo-class; otherwise the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-class applies.

## Value

A boolean that is `true` if the `ValidityState` does conform to all the constraints.

## Examples

### Displaying validity state

The following example checks the validity of a [numeric input element](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md).
A constraint has been added using the [`min` attribute](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) which sets a minimum value of `18` for the input.
If the user enters any value that's not a number greater than 17, the element fails constraint validation, and the styles matching `input:invalid` are applied.

```css
input:invalid {
  outline: red solid 3px;
}
input:valid {
  outline: palegreen solid 3px;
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

```html
<pre id="log">Validation logged here...</pre>
<input type="number" id="age" min="18" required />
```

```js
const userInput = document.getElementById("age");
const logElement = document.getElementById("log");

function log(text) {
  logElement.innerText = text;
}

userInput.addEventListener("input", () => {
  userInput.reportValidity();
  if (userInput.validity.valid) {
    log("Input OK…");
  } else {
    log("Bad input detected…");
  }
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/valid)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/valid)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/valid)

## See also

- ValidityState [badInput](Web-API-ValidityState-badInput--2e4769532d.md), [customError](Web-API-ValidityState-customError--575babc3a4.md) properties.
- [Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Forms: Data form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)

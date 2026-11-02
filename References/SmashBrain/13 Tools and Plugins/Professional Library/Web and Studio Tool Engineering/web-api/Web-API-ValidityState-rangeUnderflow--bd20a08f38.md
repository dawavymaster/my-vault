---
title: 'MDN — ValidityState: rangeUnderflow property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/rangeUnderflow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 47df57d3ef1dad55f1f619a1635091c932163d64bc82711048dbede57246b524
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 230
---

# MDN — ValidityState: rangeUnderflow property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [ValidityState: rangeOverflow property](Web-API-ValidityState-rangeOverflow--63f4356292.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [Using HTML form validation and the Constraint Validation API](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) · [`max` HTML attribute](../web-html/Web-HTML-Reference-Attributes-max--2f82ad3f6b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/rangeUnderflow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/rangeunderflow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/rangeunderflow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ValidityState.rangeUnderflow`

## Reference text

The read-only **`rangeUnderflow`** property of the [`ValidityState`](Web-API-ValidityState--8e18cc259e.md) interface indicates if the value of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), after having been edited by the user, does not conform to the constraints set by the element's [`min`](../web-html/Web-HTML-Reference-Attributes-min--120cfcf429.md) attribute.

If the field is numeric in nature, including the [date](../web-html/Web-HTML-Reference-Elements-input-date--7151c95cc1.md), [month](../web-html/Web-HTML-Reference-Elements-input-month--aac761fc8f.md), [week](../web-html/Web-HTML-Reference-Elements-input-week--0fe8b03d83.md), [time](../web-html/Web-HTML-Reference-Elements-input-time--377fc4fbeb.md), [datetime-local](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), [number](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) and [range](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md) types and a `min` value is set, if the value doesn't conform to the constraints set by the [`min`](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md) value, the `rangeUnderflow` property will be true.

## Value

A boolean that is `true` if the `ValidityState` does not conform to the constraints.

## Examples

### Input with numeric underflow

The following example checks the validity of a [numeric input element](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md).
A constraint has been added using the [`min` attribute](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) which sets a minimum value of `18` for the input.
If the user enters a number lower than 18, the element fails constraint validation, and the styles matching [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) CSS pseudo-classes

```css
/* or :invalid */
input:out-of-range {
  outline: red solid 3px;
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
<input type="number" id="age" min="18" />
```

```js
const userInput = document.getElementById("age");
const logElement = document.getElementById("log");

function log(text) {
  logElement.innerText = text;
}

userInput.addEventListener("input", () => {
  userInput.reportValidity();
  if (userInput.validity.rangeUnderflow) {
    log("Number is too low!");
  } else {
    log("Valid…");
  }
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/rangeUnderflow)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/rangeUnderflow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/rangeUnderflow)

## See also

- [ValidityState.rangeOverflow](Web-API-ValidityState-rangeOverflow--63f4356292.md)
- [Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Forms: Data form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [`step` attribute](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md)
- [`max` attribute](../web-html/Web-HTML-Reference-Attributes-max--2f82ad3f6b.md)

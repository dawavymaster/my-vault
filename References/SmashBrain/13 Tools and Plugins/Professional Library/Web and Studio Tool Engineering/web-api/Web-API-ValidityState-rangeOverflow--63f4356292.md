---
title: 'MDN — ValidityState: rangeOverflow property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/rangeOverflow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5f2bdd9844fe3a058593ef349ccb22259669ef38a5a3f3bdd4185f6f03edd857
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 230
---

# MDN — ValidityState: rangeOverflow property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [ValidityState: rangeUnderflow property](Web-API-ValidityState-rangeUnderflow--bd20a08f38.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [Using HTML form validation and the Constraint Validation API](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) · [`max` HTML attribute](../web-html/Web-HTML-Reference-Attributes-max--2f82ad3f6b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/rangeOverflow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/rangeoverflow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/rangeoverflow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ValidityState.rangeOverflow`

## Reference text

The read-only **`rangeOverflow`** property of the [`ValidityState`](Web-API-ValidityState--8e18cc259e.md) interface indicates if the value of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), after having been edited by the user, does not conform to the constraints set by the element's [`max`](../web-html/Web-HTML-Reference-Attributes-max--2f82ad3f6b.md) attribute.

If the field is numeric in nature, including the [date](../web-html/Web-HTML-Reference-Elements-input-date--7151c95cc1.md), [month](../web-html/Web-HTML-Reference-Elements-input-month--aac761fc8f.md), [week](../web-html/Web-HTML-Reference-Elements-input-week--0fe8b03d83.md), [time](../web-html/Web-HTML-Reference-Elements-input-time--377fc4fbeb.md), [datetime-local](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), [number](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) and [range](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md) types and a `max` value is set, if the value doesn't conform to the constraints set by the [`max`](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md) value, the `rangeOverflow` property will be true.

## Value

A boolean that is `true` if the `ValidityState` does not conform to the constraints.

## Examples

### Input with numeric overflow

The following example checks the validity of a [numeric input element](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md).
A constraint has been added using the [`max` attribute](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) which sets a maximum value of `18` for the input.
If the user enters a number higher than 18, the element fails constraint validation, and the styles matching [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) CSS pseudo-classes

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
<input type="number" id="age" max="18" />
```

```js
const userInput = document.getElementById("age");
const logElement = document.getElementById("log");

function log(text) {
  logElement.innerText = text;
}

userInput.addEventListener("input", () => {
  userInput.reportValidity();
  if (userInput.validity.rangeOverflow) {
    log("Number is too high!");
  } else {
    log("Input is valid…");
  }
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/rangeOverflow)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/rangeOverflow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/rangeOverflow)

## See also

- [ValidityState.rangeUnderflow](Web-API-ValidityState-rangeUnderflow--bd20a08f38.md)
- [Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Forms: Data form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [`step` attribute](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md)
- [`min` attribute](../web-html/Web-HTML-Reference-Attributes-min--120cfcf429.md)

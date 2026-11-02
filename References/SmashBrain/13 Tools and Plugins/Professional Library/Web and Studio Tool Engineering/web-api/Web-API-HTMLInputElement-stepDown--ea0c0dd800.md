---
title: 'MDN — HTMLInputElement: stepDown() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/stepDown
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 850304a0b88da923ef72bde9aede8fde71181b55d6c4de41f796d57a8b6dcb82
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 765
---

# MDN — HTMLInputElement: stepDown() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: stepUp() method](Web-API-HTMLInputElement-stepUp--3982e8899b.md) · [`max` HTML attribute](../web-html/Web-HTML-Reference-Attributes-max--2f82ad3f6b.md) · [`min` HTML attribute](../web-html/Web-HTML-Reference-Attributes-min--120cfcf429.md) · [`step` HTML attribute](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/stepDown) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/stepdown/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/stepdown/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLInputElement.stepDown`

## Reference text

The
**`HTMLInputElement.stepDown()`** method decrements the
value of a numeric type of [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element by the value of the
[`step`](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md) attribute or up
to `n` multiples of the step attribute if a number is passed as the
parameter.

The method, when invoked, decrements the
[`value`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) by ([`step`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) \* n), where n
defaults to 1 if not specified, and
[`step`](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md) defaults to the
default value for `step` if not specified.

Valid on all numeric, date, and time input types that support the step attribute,
including [date](../web-html/Web-HTML-Reference-Elements-input-date--7151c95cc1.md), [month](../web-html/Web-HTML-Reference-Elements-input-month--aac761fc8f.md),
[week](../web-html/Web-HTML-Reference-Elements-input-week--0fe8b03d83.md), [time](../web-html/Web-HTML-Reference-Elements-input-time--377fc4fbeb.md),
[datetime-local](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md),
[number](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md), and [range](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md).

Given `<input id="myTime" type="time" max="17:00" step="900" value="17:00">`,
invoking `myTime.stepDown(3)` will change the value to 16:15, decrementing the
time by `3 * 900`, or 45 minutes. `myTime.stepDown()`, with no
parameter, would have resulted in `16:45`, as `n` defaults to
`1`.

```html
<!-- decrements by intervals of 900 seconds (15 minute) -->
<input type="time" max="17:00" step="900" />

<!-- decrements by intervals of 7 days (one week) -->
<input type="date" max="2019-12-25" step="7" />

<!-- decrements by intervals of 12 months (one year) -->
<input type="month" max="2019-12" step="12" />
```

However, calling `stepDown` on `<input type="time" max="17:00" step="900">` would not set the value to `17:00`, as one would expect — and as it does for `stepUp` when the input is `<input type="time" min="17:00" step="900">`. Instead, the first call to `stepDown` will set the initial value to `23:45` even though the `max` attribute is set. The second call will set the value to `17:00`. And the third call to will set the value to `16:45`.

```js
let input1 = document.createElement("input");
input1.setAttribute("type", "time");
input1.setAttribute("min", "17:00");
input1.setAttribute("step", 900);
console.log(input1.value); // ""
input1.stepUp();
console.log(input1.value); // "17:00"
// However
let input2 = document.createElement("input");
input2.setAttribute("type", "time");
input2.setAttribute("max", "17:00");
input2.setAttribute("step", 900);
console.log(input2.value); // ""
input2.stepDown();
console.log(input2.value); // "23:45"
input2.stepDown();
console.log(input2.value); // "17:00"
input2.stepDown();
console.log(input2.value); // "16:45"
```

The method, when invoked, changes the form control's value by the value given in the
`step` attribute, multiplied by the parameter, within the constraints set
within the form control. The default value for the parameter, if not is passed, is 1.
The method will not cause the value to go below the
[`min`](../web-html/Web-HTML-Reference-Attributes-min--120cfcf429.md) value set or defy the
constraints set by the
[`step`](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md) attribute. A
negative value for `n` will increment the value, but will not increment
beyond the [`max`](../web-html/Web-HTML-Reference-Attributes-max--2f82ad3f6b.md) value.

If the value before invoking the `stepDown()` method is invalid, for
example, if it doesn't match the constraints set by the `step` attribute,
invoking the `stepDown()` method will return a value that does match the form
controls constraints.

If the form control is non time, date, or numeric in nature, and therefore does not
support the `step` attribute (see the list of supported input types above), or if the `step` value is set to `any`, an
`InvalidStateError` exception is thrown.

## Syntax

```js-nolint
stepDown()
stepDown(stepDecrement)
```

### Parameters

- `stepDecrement` *[optional]*
  - : A numeric value. If no parameter is passed, _stepDecrement_ defaults to 1.

    If the value is a float, the value will decrement as if
    [`Math.floor(stepDecrement)`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Math-floor--5db194fd60.md)
    was passed. If the value is negative, the value will be incremented instead of
    decremented.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown in one of the following cases:
    - if the method is not applicable to for the current
      [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) value,
    - if the element has no [`step`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) value,
    - if the [`value`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) cannot be converted to a number,
    - if the resulting value is above the [`max`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) or below the
      [`min`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md).

## Examples

Click the button in this example to decrement the [number](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) input type:

### HTML

```html
<p>
  <label for="theNumber">
    Enter a number between 0 and 400 that is divisible by 5:
  </label>
  <input type="number" step="5" id="theNumber" min="0" max="400" />
</p>
<p>
  <label for="decrementButton">
    Enter how many values of step you would like to decrement by or leave it
    blank:
  </label>
  <input type="number" step="1" id="decrementInput" min="-2" max="15" />
</p>
<input type="button" value="Decrement" id="theButton" />
```

### JavaScript

```js
/* make the button call the function */
let button = document.getElementById("theButton");
button.addEventListener("click", () => {
  stepOnDown();
});

function stepOnDown() {
  let input = document.getElementById("theNumber");
  let val = document.getElementById("decrementInput").value;

  if (val) {
    // decrement with a parameter
    input.stepDown(val);
  } else {
    // or without a parameter. Try it with 0, 5, -2, etc.
    input.stepDown();
  }
}
```

### CSS

```css
input:invalid {
  border: red solid 3px;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/stepDown)

Note if you don't pass a parameter to the `stepDown()` method, it defaults
to 1. Any other value is a multiplier of the `step` attribute value, which in
this case is 5. If we pass `4` as the `stepDecrement`, the input will `stepDown` by
`4 * 5`, or `20`. If the parameter is `0`, the number will not be
decremented. The `stepDown()` method will not allow the input to go out of range, in this
case stopping when it reaches 0 and rounding down and floats that are passed as a
parameter.

Try setting the step decrement input to `1.2`. What happens when you invoke the
method?

Try setting the value to `44`, which is not valid. What happens when you
invoke the method?

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/stepDown)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/stepDown)

## See also

- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md)
- [HTMLInputElement.stepUp()](Web-API-HTMLInputElement-stepUp--3982e8899b.md)
- [`step`](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md),
  [`min`](../web-html/Web-HTML-Reference-Attributes-min--120cfcf429.md) and
  [`max`](../web-html/Web-HTML-Reference-Attributes-max--2f82ad3f6b.md) attributes

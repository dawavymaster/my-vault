---
title: 'MDN — HTMLInputElement: stepUp() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/stepUp
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3291242412f7a23ba9a83b5b92808c13f2338856b7f0440b097ae3abdc126157
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 678
---

# MDN — HTMLInputElement: stepUp() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: stepDown() method](Web-API-HTMLInputElement-stepDown--ea0c0dd800.md) · [`max` HTML attribute](../web-html/Web-HTML-Reference-Attributes-max--2f82ad3f6b.md) · [`min` HTML attribute](../web-html/Web-HTML-Reference-Attributes-min--120cfcf429.md) · [`step` HTML attribute](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/stepUp) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/stepup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/stepup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLInputElement.stepUp`

## Reference text

The **`HTMLInputElement.stepUp()`** method increments the value
of a numeric type of [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element by the value of the
[`step`](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md) attribute, or the
default `step` value if the step attribute is not explicitly set. The method,
when invoked, increments the [`value`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) by
([`step`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) \* n), where `n` defaults to
`1` if not specified, and
[`step`](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md) defaults to the
default value for `step` if not specified.

<table class="no-markdown">
  <thead>
    <tr>
      <th>Input type</th>
      <th>Default step value</th>
      <th>Example step declaration</th>
    </tr>
    <tr>
      <td>[date](../web-html/Web-HTML-Reference-Elements-input-date--7151c95cc1.md)</td>
      <td><code>1</code> (day)</td>
      <td>
        7 day (one week) increments:<br />
        <code>&#x3C;input type="date" min="2019-12-25" step="7"></code>
      </td>
    </tr>
    <tr>
      <td>[month](../web-html/Web-HTML-Reference-Elements-input-month--aac761fc8f.md)</td>
      <td><code>1</code> (month)</td>
      <td>
        12 month (one year) increments:<br />
        <code>&#x3C;input type="month" min="2019-12" step="12"></code>
      </td>
    </tr>
    <tr>
      <td>[week](../web-html/Web-HTML-Reference-Elements-input-week--0fe8b03d83.md)</td>
      <td><code>1</code> (week)</td>
      <td>
        Two week increments:<br />
        <code>&#x3C;input type="week" min="2019-W23" step="2"></code>
      </td>
    </tr>
    <tr>
      <td>[time](../web-html/Web-HTML-Reference-Elements-input-time--377fc4fbeb.md)</td>
      <td><code>60</code> (seconds)</td>
      <td>
        900 second (15 minute) increments:<br />
        <code>&#x3C;input type="time" min="09:00" step="900"></code>
      </td>
    </tr>
    <tr>
      <td>
        [datetime-local](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md)
      </td>
      <td><code>1</code> (day)</td>
      <td>
        Same day of the week:<br />
        <code>&#x3C;input type="datetime-local" min="019-12-25T19:30"
          step="7"></code>
      </td>
    </tr>
    <tr>
      <td>[number](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md)</td>
      <td><code>1</code></td>
      <td>
        0.1 increments<br />
        <code>&#x3C;input type="number" min="0" step="0.1" max="10"></code>
      </td>
    </tr>
    <tr>
      <td>[range](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md)</td>
      <td><code>1</code></td>
      <td>
        Increments by 2:<br />
        <code>&#x3C;input type="range" min="0" step="2" max="10"></code>
      </td>
    </tr>
  </thead>
</table>

The method, when invoked, changes the form control's value by the value given in the
`step` attribute, multiplied by the parameter, within the constraints set on
the form control. The default value for the parameter, if no value is passed, is
`1`. The method will not cause the value to exceed the
set [`max`](../web-html/Web-HTML-Reference-Attributes-max--2f82ad3f6b.md) value, or defy
the constraints set by the
[`step`](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md) attribute.

If the value before invoking the `stepUp()` method is invalid—for example,
if it doesn't match the constraints set by the step attribute—invoking the
`stepUp()` method will return a value that does match the form controls
constraints.

If the form control is non time, date, or numeric in nature, and therefore does not
support the `step` attribute (see the list of supported input types in the
table above), or if the step value is set to `any`, an
`InvalidStateError` exception is thrown.

## Syntax

```js-nolint
stepUp()
stepUp(stepIncrement)
```

### Parameters

- `stepIncrement` *[optional]*
  - : A numeric value. If no parameter is passed, `stepIncrement` defaults to `1`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

Click the button in this example to increment the [number](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) input type:

### HTML

```html
<p>
  <label for="theNumber">
    Enter a number between 0 and 400 that is divisible by 5:
  </label>
  <input type="number" step="5" id="theNumber" min="0" max="400" />
</p>
<p>
  <label>
    Enter how many values of step you would like to increment by or leave it
    blank:
  </label>
  <input type="number" step="1" id="incrementInput" min="0" max="25" />
</p>
<input type="button" value="Increment" id="theButton" />
```

### JavaScript

```js
/* make the button call the function */
const button = document.getElementById("theButton");
button.addEventListener("click", () => {
  stepOnUp();
});

function stepOnUp() {
  let input = document.getElementById("theNumber");
  let val = document.getElementById("incrementInput").value;

  if (val) {
    /* increment with a parameter */
    input.stepUp(val);
  } else {
    /* or without a parameter. Try it with 0 */
    input.stepUp();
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/stepUp)

Note if you don't pass a parameter to the `stepUp` method, it defaults to
`1`. Any other value is a multiplier of the `step` attribute
value, which in this case is `5`. If you pass `4` as the
`stepIncrement`, the input will `stepUp` by
`4 * 5`, or `20`. If the parameter is `0`, the number
will not be incremented. The stepUp will not allow the input to out of range, in this
case stopping when it reaches `400`, and rounding down any floats that are
passed as a parameter.

Try setting the step increment input to `1.2`. What happens when you invoke the
method?

Try setting the value to `4`, which is not valid. What happens when you
invoke the method?

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/stepUp)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/stepUp)

## See also

- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md)
- [HTMLInputElement.stepDown](Web-API-HTMLInputElement-stepDown--ea0c0dd800.md)
- [`step`](../web-html/Web-HTML-Reference-Attributes-step--2df54bf0ca.md),
  [`min`](../web-html/Web-HTML-Reference-Attributes-min--120cfcf429.md) and
  [`max`](../web-html/Web-HTML-Reference-Attributes-max--2f82ad3f6b.md) attributes

---
title: MDN — `step` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/step
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 39970cb01f88618cc1f4d36f6e23b6cb27f27c7102be2627c88d5b3df88f59d3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 811
---

# MDN — `step` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState: stepMismatch property](../web-api/Web-API-ValidityState-stepMismatch--1258246799.md) · [ARIA: aria-describedby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) · [ARIA: aria-labelledby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [Using HTML form validation and the Constraint Validation API](Web-HTML-Guides-Constraint_validation--b2d8faef64.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/step) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/step/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/step/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.elements.input.step`

## Reference text

The **`step`** attribute is a number that specifies the granularity that the value must adhere to or the keyword `any`. It is valid for the numeric input types, including the [date](Web-HTML-Reference-Elements-input-date--7151c95cc1.md), [month](Web-HTML-Reference-Elements-input-month--aac761fc8f.md), [week](Web-HTML-Reference-Elements-input-week--0fe8b03d83.md), [time](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md), [datetime-local](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), [number](Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) and [range](Web-HTML-Reference-Elements-input-range--60f4d792b3.md) types.

The `step` sets the _stepping interval_ when clicking up and down spinner buttons, moving a slider left and right on a range, and validating the different date types. If not explicitly included, `step` defaults to 1 for `number` and `range`, and 1 unit type (minute, week, month, day) for the date/time input types. The value must be a positive number - integer or float — or the special value `any`, which means no stepping is implied and any value is allowed (barring other constraints, such as [`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md) and [`max`](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md)).

Only values which are a whole number of steps from the step base are valid. The step base is [`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md) if specified, [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) otherwise, or `0` if neither is provided (except for `week`, which has a default step base of −259,200,000, representing the start of week `1970-W01`).

## Syntax

<table class="no-markdown">
  <caption>
    Default values for step
  </caption>
  <thead>
    <tr>
      <th>Input type</th>
      <th>Value</th>
      <th>Example</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[date](Web-HTML-Reference-Elements-input-date--7151c95cc1.md)</td>
      <td>1 (day)</td>
      <td><code>&#x3C;input type="date" min="2019-12-25" step="1"></code></td>
    </tr>
    <tr>
      <td>[month](Web-HTML-Reference-Elements-input-month--aac761fc8f.md)</td>
      <td>1 (month)</td>
      <td><code>&#x3C;input type="month" min="2019-12" step="12"></code></td>
    </tr>
    <tr>
      <td>[week](Web-HTML-Reference-Elements-input-week--0fe8b03d83.md)</td>
      <td>1 (week)</td>
      <td><code>&#x3C;input type="week" min="2019-W23" step="2"></code></td>
    </tr>
    <tr>
      <td>[time](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md)</td>
      <td>60 (seconds)</td>
      <td><code>&#x3C;input type="time" min="09:00" step="900"></code></td>
    </tr>
    <tr>
      <td>
        [datetime-local](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md)
      </td>
      <td>60 (seconds)</td>
      <td>
        <code
          >&#x3C;input type="datetime-local" min="2019-12-25T19:30"
          step="900"></code
        >
      </td>
    </tr>
    <tr>
      <td>[number](Web-HTML-Reference-Elements-input-number--8d2a0c8992.md)</td>
      <td>1</td>
      <td>
        <code>&#x3C;input type="number" min="0" step="0.1" max="10"></code>
      </td>
    </tr>
    <tr>
      <td>[range](Web-HTML-Reference-Elements-input-range--60f4d792b3.md)</td>
      <td>1</td>
      <td><code>&#x3C;input type="range" min="0" step="2" max="10"></code></td>
    </tr>
  </tbody>
</table>

If `any` is not explicitly set, valid values for the `number`, date/time input types, and `range` input types are equal to the basis for stepping - the [`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md) value and increments of the step value, up to the [`max`](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md) value, if specified. The following example results in any even integer, 10 or greater, being valid:

```html
<input type="number" min="10" step="2" />
```

If `step` is omitted, any integer is valid but floats like 4.2 are not valid as `step` defaults to 1. For 4.2 to be valid:

- either `step` would have to be set to `any`, 0.1, or 0.2,
- or the `min` value would have to be a number ending in .2, such as 0.2, 1.2, or -5.2.

## Examples

### `min` impact on step

The value of `min` defines valid values, even if the `step` attribute is not included. This is because `step` defaults to `1` for the `number` input type.

In this example, we add a big red border around invalid inputs:

```css
input:invalid {
  border: solid red 3px;
}
```

We then define an input with a minimum value of 1.2 and a step value of 2:

```html
<input id="myNumber" name="myNumber" type="number" step="2" min="1.2" />
```

Valid values include 1.2, 3.2, 5.2, 7.2, 9.2, 11.2, and so on. Only floats with an odd-numbered integer part and a decimal part of .2 are valid. The number spinner, if present, generates valid float values of 1.2 and greater, in increments of 2.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/step)

> [!NOTE]
> When the data entered by the user doesn't adhere to the stepping configuration, the value is considered invalid in constraint validation and will match the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) pseudoclasses.

See [Client-side validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md) and [stepMismatch](../web-api/Web-API-ValidityState-stepMismatch--1258246799.md) for more information.

## Accessibility concerns

Provide instructions to help users understand how to complete the form and use individual form controls. Indicate any required and optional input, data formats, and other relevant information. When using the `min` attribute, ensure this minimum requirement is understood by the user. Providing instructions within the [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) may be sufficient. If providing instructions outside of labels, which allows more flexible positioning and design, consider using [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) or [`aria-describedby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/step)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/step)

## See also

- [`max`](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md)
- [`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md)
- [Constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [validityState.stepMismatch](../web-api/Web-API-ValidityState-stepMismatch--1258246799.md)
- [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
- [date](Web-HTML-Reference-Elements-input-date--7151c95cc1.md), [month](Web-HTML-Reference-Elements-input-month--aac761fc8f.md), [week](Web-HTML-Reference-Elements-input-week--0fe8b03d83.md), [time](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md), [datetime-local](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), [number](Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) and [range](Web-HTML-Reference-Elements-input-range--60f4d792b3.md) types, and the [meter](Web-HTML-Reference-Elements-meter--b17168a103.md)

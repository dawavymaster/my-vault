---
title: MDN — `min` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/min
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b307d73fc31e1731b877b36d1f1bad0284d5f64d3a7acf14026d1bfa487ce0cd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 793
---

# MDN — `min` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState: rangeUnderflow property](../web-api/Web-API-ValidityState-rangeUnderflow--bd20a08f38.md) · [ARIA: aria-describedby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) · [ARIA: aria-labelledby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [`<number>` CSS type](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/min) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/min/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/min/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.input.min', 'html.elements.meter.min']`

## Reference text

The **`min`** attribute defines the minimum value that is acceptable and valid for the input containing the attribute. If the [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) of the element is less than this, the element fails [validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md). This value must be less than or equal to the value of the `max` attribute.

Some input types have a default minimum. If the input has no default minimum and a value is specified for `min` that can't be converted to a valid number (or no minimum value is set), the input has no minimum value.

It is valid for the input types including: [date](Web-HTML-Reference-Elements-input-date--7151c95cc1.md), [month](Web-HTML-Reference-Elements-input-month--aac761fc8f.md), [week](Web-HTML-Reference-Elements-input-week--0fe8b03d83.md), [time](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md), [datetime-local](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), [number](Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) and [range](Web-HTML-Reference-Elements-input-range--60f4d792b3.md) types, and the [meter](Web-HTML-Reference-Elements-meter--b17168a103.md) element.

## Syntax

<table class="no-markdown">
  <caption>
    Syntax for
    <code>min</code>
    values by input
    <code>type</code>
  </caption>
  <thead>
    <tr>
      <th>Input type</th>
      <th>Syntax</th>
      <th>Example</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[date](Web-HTML-Reference-Elements-input-date--7151c95cc1.md)</td>
      <td><code>yyyy-mm-dd</code></td>
      <td><code>&#x3C;input type="date" min="2019-12-25" step="1"></code></td>
    </tr>
    <tr>
      <td>[month](Web-HTML-Reference-Elements-input-month--aac761fc8f.md)</td>
      <td><code>yyyy-mm</code></td>
      <td><code>&#x3C;input type="month" min="2019-12" step="12"></code></td>
    </tr>
    <tr>
      <td>[week](Web-HTML-Reference-Elements-input-week--0fe8b03d83.md)</td>
      <td><code>yyyy-W##</code></td>
      <td><code>&#x3C;input type="week" min="2019-W23" step=""></code></td>
    </tr>
    <tr>
      <td>[time](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md)</td>
      <td><code>HH:mm</code></td>
      <td><code>&#x3C;input type="time" min="09:00" step="900"></code></td>
    </tr>
    <tr>
      <td>
        [datetime-local](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md)
      </td>
      <td><code>yyyy-mm-ddTHH:mm</code></td>
      <td>
        <code>&#x3C;input type="datetime-local" min="2019-12-25T19:30"></code>
      </td>
    </tr>
    <tr>
      <td>[number](Web-HTML-Reference-Elements-input-number--8d2a0c8992.md)</td>
      <td><a href="../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md">&#x3C;number></a></td>
      <td>
        <code>&#x3C;input type="number" min="0" step="5" max="100"></code>
      </td>
    </tr>
    <tr>
      <td>[range](Web-HTML-Reference-Elements-input-range--60f4d792b3.md)</td>
      <td><a href="../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md">&#x3C;number></a></td>
      <td>
        <code>&#x3C;input type="range" min="60" step="5" max="100"></code>
      </td>
    </tr>
  </tbody>
</table>

> [!NOTE]
> When the data entered by the user doesn't adhere to the min value set, the value is considered invalid in constraint validation and will match the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) pseudo-classes.

See [Client-side validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md) and [rangeUnderflow](../web-api/Web-API-ValidityState-rangeUnderflow--bd20a08f38.md) for more information.

For the [meter](Web-HTML-Reference-Elements-meter--b17168a103.md) element, the `min` attribute defines the lower numeric bound of the measured range. This must be less than the maximum value ([`max`](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md) attribute), if specified. In both cases, if omitted, the value defaults to 1.

<table class="no-markdown">
  <caption>
    Syntax for
    <code>min</code>
    values for other elements
  </caption>
  <thead>
    <tr>
      <th>Input type</th>
      <th>Syntax</th>
      <th>Example</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[meter](Web-HTML-Reference-Elements-meter--b17168a103.md)</td>
      <td><a href="../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md">&#x3C;number></a></td>
      <td>
        <code
          >&#x3C;meter id="fuel" min="0" max="100" low="33" high="66"
          optimum="80" value="40"> at 40/100&#x3C;/meter></code
        >
      </td>
    </tr>
  </tbody>
</table>

### Impact on step

The value of `min` and `step` define what are valid values, even if the `step` attribute is not included, as `step` defaults to `0`.

We add a big red border around invalid inputs:

```css
input:invalid {
  border: solid red 3px;
}
```

Then define an input with a minimum value of 7.2, omitting the step attribute, wherein it defaults to 1.

```html
<input id="myNumber" name="myNumber" type="number" min="7.2" value="8" />
```

Because `step` defaults to 1, valid values include `7.2`, `8.2`, `9.2`, and so on. The value 8 is not valid. As we included an invalid value, supporting browsers will show the value as invalid.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/min)

If not explicitly included, `step` defaults to 1 for `number` and `range`, and 1 unit type (second, week, month, day) for the date/time input types.

## Accessibility concerns

Provide instructions to help users understand how to complete the form and use individual form controls. Indicate any required and optional input, data formats, and other relevant information. When using the `min` attribute, ensure this minimum requirement is understood by the user. Providing instructions within the [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) may be sufficient. If providing instructions outside of labels, which allows more flexible positioning and design, consider using [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) or [`aria-describedby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/min)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/min)

## See also

- [`step`](Web-HTML-Reference-Attributes-step--2df54bf0ca.md)
- [`max`](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md)
- other meter attributes: [`low`](Web-HTML-Reference-Elements-meter--b17168a103.md), [`high`](Web-HTML-Reference-Elements-meter--b17168a103.md), [`optimum`](Web-HTML-Reference-Elements-meter--b17168a103.md)
- [Constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [validityState.rangeUnderflow](../web-api/Web-API-ValidityState-rangeUnderflow--bd20a08f38.md)
- [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
- [date](Web-HTML-Reference-Elements-input-date--7151c95cc1.md), [month](Web-HTML-Reference-Elements-input-month--aac761fc8f.md), [week](Web-HTML-Reference-Elements-input-week--0fe8b03d83.md), [time](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md), [datetime-local](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), [number](Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) and [range](Web-HTML-Reference-Elements-input-range--60f4d792b3.md) types, and the [meter](Web-HTML-Reference-Elements-meter--b17168a103.md)

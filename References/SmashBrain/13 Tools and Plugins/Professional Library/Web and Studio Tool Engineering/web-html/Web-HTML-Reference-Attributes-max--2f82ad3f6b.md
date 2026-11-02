---
title: MDN — `max` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/max
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8bbd6ea685f289bcc2dcc41b00e148c1628dd7bd4599745f3822a415ebe89425
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 766
---

# MDN — `max` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState: rangeOverflow property](../web-api/Web-API-ValidityState-rangeOverflow--63f4356292.md) · [ARIA: aria-describedby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) · [ARIA: aria-labelledby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [`<number>` CSS type](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/max) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/max/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/max/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `['html.elements.input.max', 'html.elements.meter.max', 'html.elements.progress.max']`

## Reference text

The **`max`** attribute defines the maximum value that is acceptable and valid for the input containing the attribute. If the [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) of the element is greater than this, the element fails [validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md). This value must be greater than or equal to the value of the [`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md) attribute. If the `max` attribute is present but is not specified or is invalid, no `max` value is applied. If the `max` attribute is valid and a non-empty value is greater than the maximum allowed by the `max` attribute, constraint validation will prevent form submission.

The max attribute is valid for the numeric input types, including the [date](Web-HTML-Reference-Elements-input-date--7151c95cc1.md), [month](Web-HTML-Reference-Elements-input-month--aac761fc8f.md), [week](Web-HTML-Reference-Elements-input-week--0fe8b03d83.md), [time](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md), [datetime-local](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), [number](Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) and [range](Web-HTML-Reference-Elements-input-range--60f4d792b3.md) types, and both the [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md) and [meter](Web-HTML-Reference-Elements-meter--b17168a103.md) elements. It is a number that specifies the most positive value a form control to be considered valid.

If the value exceeds the max value allowed, the [validityState.rangeOverflow](../web-api/Web-API-ValidityState-rangeOverflow--63f4356292.md) will be true, and the control will be matched by the [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) and [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudo-classes.

## Syntax

<table class="no-markdown">
  <caption>
    Syntax for
    <code>max</code>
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
      <td><code>&#x3C;input type="date" max="2019-12-25" step="1"></code></td>
    </tr>
    <tr>
      <td>[month](Web-HTML-Reference-Elements-input-month--aac761fc8f.md)</td>
      <td><code>yyyy-mm</code></td>
      <td><code>&#x3C;input type="month" max="2019-12" step="12"></code></td>
    </tr>
    <tr>
      <td>[week](Web-HTML-Reference-Elements-input-week--0fe8b03d83.md)</td>
      <td><code>yyyy-W##</code></td>
      <td><code>&#x3C;input type="week" max="2019-W23" step=""></code></td>
    </tr>
    <tr>
      <td>[time](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md)</td>
      <td><code>HH:mm</code></td>
      <td><code>&#x3C;input type="time" max="17:00" step="900"></code></td>
    </tr>
    <tr>
      <td>
        [datetime-local](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md)
      </td>
      <td><code>yyyy-mm-ddTHH:mm</code></td>
      <td>
        <code>&#x3C;input type="datetime-local" max="2019-12-25T23:59"></code>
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
> When the data entered by the user doesn't adhere to the maximum value set, the value is considered invalid in constraint validation and will match the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) and [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range) pseudo-classes.

See [Client-side validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md) and [rangeOverflow](../web-api/Web-API-ValidityState-rangeOverflow--63f4356292.md) for more information.

For the [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md) element, the `max` attribute describes how much work the task indicated by the `progress` element requires. If present, must have a value greater than zero and be a valid floating point number. For the [meter](Web-HTML-Reference-Elements-meter--b17168a103.md) element, the `max` attribute defines the upper numeric bound of the measured range. This must be greater than the minimum value ([`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md) attribute), if specified. In both cases, if omitted, the value defaults to 1.

<table class="no-markdown">
  <caption>
    Syntax for
    <code>max</code>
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
      <td>[progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md)</td>
      <td><a href="../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md">&#x3C;number></a></td>
      <td>
        <code
          >&#x3C;progress id="file" max="100" value="70"> 70%
          &#x3C;/progress></code
        >
      </td>
    </tr>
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

## Accessibility concerns

Provide instructions to help users understand how to complete the form and use individual form controls. Indicate any required and optional input, data formats, and other relevant information. When using the `max` attribute, ensure this maximum requirement is understood by the user. Providing instructions within the [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) may be sufficient. If providing instructions outside of labels, which allows more flexible positioning and design, consider using [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) or [`aria-describedby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/max)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/max)

## See also

- [`step`](Web-HTML-Reference-Attributes-step--2df54bf0ca.md)
- [`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md)
- [Constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [validityState.rangeOverflow](../web-api/Web-API-ValidityState-rangeOverflow--63f4356292.md)
- [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
- [date](Web-HTML-Reference-Elements-input-date--7151c95cc1.md), [month](Web-HTML-Reference-Elements-input-month--aac761fc8f.md), [week](Web-HTML-Reference-Elements-input-week--0fe8b03d83.md), [time](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md), [datetime-local](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), [number](Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) and [range](Web-HTML-Reference-Elements-input-range--60f4d792b3.md) types, and the [meter](Web-HTML-Reference-Elements-meter--b17168a103.md)

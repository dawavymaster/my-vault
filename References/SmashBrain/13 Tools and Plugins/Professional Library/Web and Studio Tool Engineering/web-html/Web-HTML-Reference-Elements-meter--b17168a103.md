---
title: MDN — `<meter>` HTML meter element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c7d1253968e582a4ea20002637cf325bbbd2d7a753789d79c96a6415a0cf658e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 655
---

# MDN — `<meter>` HTML meter element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMeterElement](../web-api/Web-API-HTMLMeterElement--d308255752.md) · [ARIA: document structural roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md) · [Creating vertical form controls](../web-css/Web-CSS-Guides-Writing_modes-Vertical_controls--33440b42da.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`max` HTML attribute](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.meter`

## Reference text

The **`<meter>`** [HTML](Web-HTML--861c0fcac6.md) element represents either a scalar value within a known range or a fractional value.

[MDN InteractiveExample — HTML Demo: &lt;meter&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meter)

```html interactive-example
<label for="fuel">Fuel level:</label>

<meter id="fuel" min="0" max="100" low="33" high="66" optimum="80" value="50">
  at 50/100
</meter>
```

```css interactive-example
label {
  padding-right: 10px;
  font-size: 1rem;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `value`
  - : The current numeric value. This must be between the minimum and maximum values (`min` attribute and `max` attribute) if they are specified. If unspecified or malformed, the value is `0`. If specified, but not within the range given by the `min` attribute and `max` attribute, the value is equal to the nearest end of the range.

    > [!NOTE]
    > Unless the `value` attribute is between `0` and `1` (inclusive), the `min` and `max` attributes should define the range so that the `value` attribute's value is within it.

- [`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md)
  - : The lower numeric bound of the measured range. This must be less than the maximum value (`max` attribute), if specified. If unspecified, the minimum value is `0`.
- [`max`](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md)
  - : The upper numeric bound of the measured range. This must be greater than the minimum value (`min` attribute), if specified. If unspecified, the maximum value is `1`.
- `low`
  - : The upper numeric bound of the low end of the measured range. This must be greater than the minimum value (`min` attribute), and it also must be less than the high value and maximum value (`high` attribute and `max` attribute, respectively), if any are specified. If unspecified, or if less than the minimum value, the `low` value is equal to the minimum value.
- `high`
  - : The lower numeric bound of the high end of the measured range. This must be less than the maximum value (`max` attribute), and it also must be greater than the low value and minimum value (`low` attribute and `min` attribute, respectively), if any are specified. If unspecified, or if greater than the maximum value, the `high` value is equal to the maximum value.
- `optimum`
  - : This attribute indicates the optimal numeric value. It must be within the range (as defined by the `min` attribute and `max` attribute). When used with the `low` attribute and `high` attribute, it gives an indication where along the range is considered preferable. For example, if it is between the `min` attribute and the `low` attribute, then the lower range is considered preferred. The browser may color the meter's bar differently depending on whether the value is less than or equal to the optimum value.

## Examples

### Basic Example

#### HTML

```html
<p>Battery level: <meter min="0" max="100" value="75">75%</meter></p>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meter)

### High and low range example

Note that in this example the [`min`](#min) attribute is omitted. This is allowed, as it will default to `0`.

#### HTML

```html
<p>
  Student's exam score:
  <meter low="50" high="80" max="100" value="84">84%</meter>
</p>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meter)

## Technical Summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >, labelable content, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Phrasing content</a
        >, but there must be no <code>&#x3C;meter></code> element among its
        descendants.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md">meter</a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLMeterElement](../web-api/Web-API-HTMLMeterElement--d308255752.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meter)

## See also

- [Creating vertical form controls](../web-css/Web-CSS-Guides-Writing_modes-Vertical_controls--33440b42da.md)
- [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md)
- [::-webkit-meter-bar](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-meter-bar), [::-webkit-meter-inner-element](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-meter-inner-element), [::-webkit-meter-even-less-good-value](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-meter-even-less-good-value), [::-webkit-meter-optimum-value](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-meter-optimum-value), [::-webkit-meter-suboptimum-value](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-meter-suboptimum-value): non-standard pseudo-elements

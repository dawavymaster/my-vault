---
title: MDN — `<input type="date">` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/date
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 06a040a1d29ee4791f0b9a8506f5b5c9a946d3db982a5656f942d490acfe0f91
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1461
---

# MDN — `<input type="date">` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [The HTML5 input types](../learn_web_development/Learn_web_development-Extensions-Forms-HTML5_input_types--a1aa37e7d9.md) · [Element: input event](../web-api/Web-API-Element-input_event--250b05ab6d.md) · [HTMLElement: change event](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: value property](../web-api/Web-API-HTMLInputElement-value--91e567f694.md) · [HTMLInputElement: valueAsDate property](../web-api/Web-API-HTMLInputElement-valueAsDate--527c2d390c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/date) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/date/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/date/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.input.type_date`

## Reference text

[input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements of **`type="date"`** create input fields that let the user enter a date. The appearance of the date picker input UI varies based on the browser and operating system. The value is normalized to the format `yyyy-mm-dd`.

The resulting value includes the year, month, and day, but _not_ the time. The [time](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md) and [datetime-local](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md) input types support time and date+time input.

[MDN InteractiveExample — HTML Demo: &lt;input type=&quot;date&quot;&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/date)

```html interactive-example
<label for="start">Start date:</label>

<input
  type="date"
  id="start"
  name="trip-start"
  value="2018-07-22"
  min="2018-01-01"
  max="2018-12-31" />
```

```css interactive-example
label {
  display: block;
  font:
    1rem "Fira Sans",
    sans-serif;
}

input,
label {
  margin: 0.4rem 0;
}
```

## Value

A string representing the date entered in the input. The date is formatted according to [Date strings format](Web-HTML-Guides-Date_and_time_formats--e336f2d1fd.md).

You can set a default value for the input with a date inside the [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, like so:

```html
<input type="date" value="2017-06-01" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/date)

> [!NOTE]
> The displayed date format will differ from the actual `value` — the displayed date is formatted _based on the locale of the user's browser_, but the parsed `value` is always formatted `yyyy-mm-dd`.

You can get and set the date value in JavaScript with the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) `value` and `valueAsNumber` properties. For example:

```js
const dateControl = document.querySelector('input[type="date"]');
dateControl.value = "2017-06-01";
console.log(dateControl.value); // prints "2017-06-01"
console.log(dateControl.valueAsNumber); // prints 1496275200000, a JavaScript timestamp (ms)
```

This code finds the first [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element whose `type` is `date`, and sets its value to `2017-06-01` (June 1st, 2017). It then reads that value back in string and number formats.

## Additional attributes

In addition to [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) and the [input attributes](Web-HTML-Reference-Elements-input--468e218f3a.md) common to all [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements, the `date` input supports the following attributes:

### max

The latest date to accept. If the [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) entered into the element occurs afterward, the element fails [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md). If the value of the `max` attribute isn't a possible date string in the format `yyyy-mm-dd`, then the element has no maximum date value.

If both the `max` and `min` attributes are set, this value must be a date string **later than or equal to** the one in the `min` attribute.

### min

The earliest date to accept. If the [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) entered into the element occurs beforehand, the element fails [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md). If the value of the `min` attribute isn't a possible date string in the format `yyyy-mm-dd`, then the element has no minimum date value.

If both the `max` and `min` attributes are set, this value must be a date string **earlier than or equal to** the one in the `max` attribute.

### step

The `step` attribute is a number that specifies the granularity that the value must adhere to, or the special value `any`, which is described below. Only values which are a whole number of steps from the step base are valid. The step base is [`min`](#min) if specified, [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) otherwise, or `0` (the Unix epoch, `1970-01-01`) if neither is provided.

For `date` inputs, the value of `step` is given in days and is treated as a number of milliseconds equal to 86,400,000 times the `step` value (the underlying numeric value is in milliseconds). The default value is 1, indicating 1 day.

A string value of `any` means that no stepping is implied, and any value is allowed (barring other constraints, such as [`min`](#min) and [`max`](#max)). In reality, it has the same effect as `1` for `date` inputs because the picker UI only allows selecting whole days.

> [!NOTE]
> When the data entered by the user doesn't adhere to the stepping configuration, the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) may round to the nearest valid value, preferring numbers in the positive direction when there are two equally close options.

## Using date inputs

Date inputs provide an easy interface for choosing dates, and they normalize the data format sent to the server regardless of the user's locale.

In this section, we'll look at basic and then more complex uses of `<input type="date">`.

### Basic uses of date

The most basic use of `<input type="date">` involves one `<input>` combined with its [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md), as seen below:

```html
<label>
  Enter your birthday:
  <input type="date" name="bday" />
</label>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/date)

If this input is included in a form submitted to `https://example.com` using the `GET` method, the entered date is sent under the key `bday` — resulting in a URL like `https://example.com/?bday=1955-06-08`.

### Setting maximum and minimum dates

You can use the [`min`](Web-HTML-Reference-Elements-input--468e218f3a.md) and [`max`](Web-HTML-Reference-Elements-input--468e218f3a.md) attributes to restrict the dates that can be chosen by the user. In the following example, we set a minimum date of `2017-04-01` and a maximum date of `2017-04-30`:

```html
<label>
  Choose your preferred party date:
  <input type="date" name="party" min="2017-04-01" max="2017-04-30" />
</label>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/date)

The result is that only days in April 2017 can be selected — the month and year parts of the textbox will be uneditable, and dates outside April 2017 can't be selected in the picker widget.

You can use the [`step`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute to vary the number of days jumped each time the date is incremented (e.g., to only make Saturdays selectable).

### Controlling input size

`<input type="date">` doesn't support form sizing attributes such as [`size`](Web-HTML-Reference-Elements-input--468e218f3a.md). Prefer [CSS](../web-css/Web-CSS--2f6ea8623d.md) for sizing it.

## Validation

By default, `<input type="date">` doesn't validate the entered value beyond its format. The interfaces generally don't let you enter anything that isn't a date — which is helpful.

If you use [`min`](Web-HTML-Reference-Elements-input--468e218f3a.md) and [`max`](Web-HTML-Reference-Elements-input--468e218f3a.md) to restrict the available dates (see [Setting maximum and minimum dates](#setting_maximum_and_minimum_dates)), the form control disables invalid dates, and will display an error if you try to submit a date that is out of bounds.

You can also use the [`required`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute to make filling in the date mandatory — an error will be displayed if you try to submit an empty date field.

Let's look at an example of minimum and maximum dates, and also make a field required:

```html
<form>
  <label>
    Choose your preferred party date (required, April 1st to 20th):
    <input
      type="date"
      name="party"
      min="2017-04-01"
      max="2017-04-20"
      required />
    <span class="validity"></span>
  </label>

  <p>
    <button>Submit</button>
  </p>
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

If you try to submit the form with an incomplete date (or with a date outside the set bounds), the browser displays an error. Try playing with the example now:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/date)

Here's the CSS used in the above example. We make use of the [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) and [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) [pseudo-elements](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) to add an icon next to the input, based on whether the current value is valid. We had to put the icon on a [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md) next to the input, not on the input itself, because in Chrome at least the input's generated content is placed inside the form control, and can't be styled or shown effectively.

```css
label {
  display: flex;
  align-items: center;
}

span::after {
  padding-left: 5px;
}

input:invalid + span::after {
  content: "✖";
}

input:valid + span::after {
  content: "✓";
}
```

> [!WARNING]
> Client-side form validation _is not a substitute_ for validating on the server. It's easy for someone to modify the HTML, or bypass your HTML entirely and submit the data directly to your server. If your server fails to validate the received data, disaster could strike with data that is badly-formatted, too large, of the wrong type, etc.

## Examples

In this example, we create a date picker using the native `<input type="date">` picker.

### HTML

The HTML looks like so:

```html
<div class="nativeDatePicker">
  <label for="bday">Enter your birthday:</label>
  <input type="date" id="bday" name="bday" />
  <span class="validity"></span>
</div>
```

### CSS

The CSS looks like so:

```css
input:invalid + span::after {
  content: " ✖";
}

input:valid + span::after {
  content: " ✓";
}
```

### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/date)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <td><strong><a href="#value">Value</a></strong></td>
      <td>
        A string representing a date in YYYY-MM-DD
        format, or empty
      </td>
    </tr>
    <tr>
      <td><strong>Events</strong></td>
      <td>
        [change](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md) and
        [input](../web-api/Web-API-Element-input_event--250b05ab6d.md)
      </td>
    </tr>
    <tr>
      <td><strong>Supported common attributes</strong></td>
      <td>
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>autocomplete</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>list</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>readonly</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>step</code></a>
      </td>
    </tr>
    <tr>
      <td><strong>IDL attributes</strong></td>
      <td>
        <a href="../web-api/Web-API-HTMLInputElement-value--91e567f694.md"><code>value</code></a>,
        <a href="../web-api/Web-API-HTMLInputElement-valueAsDate--527c2d390c.md"><code>valueAsDate</code></a>,
        <a href="../web-api/Web-API-HTMLInputElement-valueAsNumber--fa0cb84dab.md"><code>valueAsNumber</code></a>
      </td>
    </tr>
    <tr>
      <td><strong>DOM interface</strong></td>
      <td><p>[HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md)</p></td>
    </tr>
    <tr>
      <td><strong>Implicit ARIA Role</strong></td>
      <td><a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role">no corresponding role</a></td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/date)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/date)

## See also

- The generic [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element and the interface used to manipulate it, [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md)
- [Date and Time picker tutorial](../learn_web_development/Learn_web_development-Extensions-Forms-HTML5_input_types--a1aa37e7d9.md)
- [Date and time formats used in HTML](Web-HTML-Guides-Date_and_time_formats--e336f2d1fd.md)

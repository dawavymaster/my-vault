---
title: MDN — `<input type="range">` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1d534bc07c4d80326b8f3d2e29638c7529dc8f4082af70c7bfd56fa6b157aed7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1893
---

# MDN — `<input type="range">` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Element: input event](../web-api/Web-API-Element-input_event--250b05ab6d.md) · [HTMLElement: change event](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: valueAsNumber property](../web-api/Web-API-HTMLInputElement-valueAsNumber--fa0cb84dab.md) · [ValidityState: rangeOverflow property](../web-api/Web-API-ValidityState-rangeOverflow--63f4356292.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/range/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/range/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.input.type_range`

## Reference text

[input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements of type **`range`** let the user specify a numeric value which must be no less than a given value, and no more than another given value. The precise value, however, is not considered important. This is typically represented using a slider or dial control rather than a text entry box like the [number](Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) input type.

Because this kind of widget is imprecise, it should only be used if the control's exact value isn't important.

If the user's browser doesn't support type `range`, it will fall back and treat it as a `{{HTMLElement('input/text', 'text')}}` input.

[MDN InteractiveExample — HTML Demo: &lt;input type=&quot;range&quot;&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range)

```html interactive-example
<p>Audio settings:</p>

<div>
  <input type="range" id="volume" name="volume" min="0" max="11" />
  <label for="volume">Volume</label>
</div>

<div>
  <input
    type="range"
    id="cowbell"
    name="cowbell"
    min="0"
    max="100"
    value="90"
    step="10" />
  <label for="cowbell">Cowbell</label>
</div>
```

```css interactive-example
p,
label {
  font:
    1rem "Fira Sans",
    sans-serif;
}

input {
  margin: 0.4rem;
}
```

## Value

The value of an `<input type="range">` element is set using the [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute which accepts a string representing the selected number. The value is never an empty string (`""`). The default value is halfway between the specified minimum and maximum—unless the maximum is actually less than the minimum, in which case the default is set to the value of the `min` attribute. The algorithm for determining the default value is:

```js
defaultValue =
  rangeElem.max < rangeElem.min
    ? rangeElem.min
    : rangeElem.min + (rangeElem.max - rangeElem.min) / 2;
```

If an attempt is made to set the value lower than the minimum, it is set to the minimum. Similarly, an attempt to set the value higher than the maximum results in it being set to the maximum.

### Validation

There is no pattern validation available; however, the following forms of automatic validation are performed:

- If the [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) is set to something which can't be converted into a valid floating-point number, validation fails because the input is suffering from a bad input.
- The value won't be less than [`min`](Web-HTML-Reference-Elements-input--468e218f3a.md). The default is 0.
- The value won't be greater than [`max`](Web-HTML-Reference-Elements-input--468e218f3a.md). The default is 100.
- The value will be a multiple of [`step`](Web-HTML-Reference-Elements-input--468e218f3a.md). The default is 1.

## Additional attributes

In addition to the attributes shared by all [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements, range inputs offer the following attributes.

> [!NOTE]
> The following input attributes do not apply to the input range: `accept`, `alt`, `checked`, `dirname`, `formaction`, `formenctype`, `formmethod`, `formnovalidate`, `formtarget`, `height`, `maxlength`, `minlength`, `multiple`, `pattern`, `placeholder`, `readonly`, `required`, `size`, and `src`. Any of these attributes, if included, will be ignored.

### list

The value of the `list` attribute is the [id](https://developer.mozilla.org/en-US/docs/Web/API/Element/id) of a [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) element located in the same document. The [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) provides a list of predefined values to suggest to the user for this input. Any values in the list that are not compatible with the [`type`](Web-HTML-Reference-Elements-input--468e218f3a.md) are not included in the suggested options. The values provided are suggestions, not requirements: users can select from this predefined list or provide a different value.

See the [adding tick marks](#adding_tick_marks) below for an example of how the options on a range are denoted in supported browsers.

### max

The greatest value in the range of permitted values. If the [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) entered into the element exceeds this, the element fails [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md). If the value of the [`max`](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md) attribute isn't a number, then the element has no maximum value.

This value must be greater than or equal to the value of the [`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md) attribute. See the HTML [`max`](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md) attribute.

### min

The lowest value in the range of permitted values. If the [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) of the element is less than this, the element fails [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md). If a value is specified for `min` that isn't a valid number, the input has no minimum value.

This value must be less than or equal to the value of the [`max`](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md) attribute. See the HTML [`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md) attribute.

> [!NOTE]
> If the `min` and `max` values are equal or the `max` value is lower than the `min` value the user will not be able to interact with the range.

### step

The `step` attribute is a number that specifies the granularity that the value must adhere to, or the special value `any`, which is described below. Only values which are a whole number of steps from the step base are valid. The step base is [`min`](#min) if specified, [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) otherwise, or `0` if neither is provided.

The default stepping value for `step` inputs is `1`, allowing only integers to be entered—_unless_ the stepping base is not an integer.

A string value of `any` means that no stepping is implied, and any value is allowed (barring other constraints, such as [`min`](#min) and [`max`](#max)). See the [Setting step to the `any` value](#setting_step_to_any) example for how this works in supported browsers.

> [!NOTE]
> When the value entered by a user doesn't adhere to the stepping configuration, the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) may round off the value to the nearest valid value, preferring to round numbers up when there are two equally close options.

## Non-standard attributes

### orient

Similar to the -moz-orient non-standard CSS property impacting the [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md) and [meter](Web-HTML-Reference-Elements-meter--b17168a103.md) elements, the `orient` attribute defines the orientation of the range slider. Values include `horizontal`, meaning the range is rendered horizontally, and `vertical`, where the range is rendered vertically.

## Examples

While the `number` type lets users enter a number with optional constraints forcing their value to be between a minimum and a maximum value, it does require that they enter a specific value. The `range` input type lets you ask the user for a value in cases where the user may not even care—or know—what the specific numeric value selected is.

A few examples of situations in which range inputs are commonly used:

- Audio controls such as volume and balance, or filter controls.
- Color configuration controls such as color channels, transparency, brightness, etc.
- Game configuration controls such as difficulty, visibility distance, world size, and so forth.
- Password length for a password manager's generated passwords.

As a rule, if the user is more likely to be interested in the percentage of the distance between minimum and maximum values than the actual number itself, a range input is a great candidate. For example, in the case of a home stereo volume control, users typically think "set volume at halfway to maximum" instead of "set volume to 0.5".

### Specifying the minimum and maximum

By default, the minimum is 0 and the maximum is 100. If that's not what you want, you can easily specify different bounds by changing the values of the [`min`](Web-HTML-Reference-Elements-input--468e218f3a.md) and/or [`max`](Web-HTML-Reference-Elements-input--468e218f3a.md) attributes. These can be any floating-point value.

For example, to ask the user for a value between -10 and 10, you can use:

```html
<input type="range" min="-10" max="10" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range)

### Setting the value's granularity

By default, the granularity is 1, meaning the value is always an integer. To control the granularity, you can change the [`step`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute. For example, if you need a value to be halfway between 5 and 10, you should set the value of `step` to 0.5:

#### Setting the step attribute

```html
<input type="range" min="5" max="10" step="0.5" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range)

#### Setting step to `any`

If you want to accept any value regardless of how many decimal places it extends to, you can specify a value of `any` for the [`step`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute:

##### HTML

```html
<input id="pi_input" type="range" min="0" max="3.14" step="any" />
<p>Value: <output id="value"></output></p>
```

##### JavaScript

```js
const value = document.querySelector("#value");
const input = document.querySelector("#pi_input");
value.textContent = input.value;
input.addEventListener("input", (event) => {
  value.textContent = event.target.value;
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range)

This example lets the user select any value between 0 and π without any restriction on the fractional part of the value selected. JavaScript is used to show how the value changes as the user interacts with the range.

### Adding tick marks

To add tick marks to a range control, include the `list` attribute, giving it the `id` of a [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) element which defines a series of tick marks on the control. Each point is represented using an [option](Web-HTML-Reference-Elements-option--fc17878b99.md) element with its [`value`](Web-HTML-Reference-Elements-option--fc17878b99.md) set to the range's value at which a mark should be drawn.

#### HTML

```html
<label for="temp">Choose a comfortable temperature:</label><br />
<input type="range" id="temp" name="temp" list="markers" />

<datalist id="markers">
  <option value="0"></option>
  <option value="25"></option>
  <option value="50"></option>
  <option value="75"></option>
  <option value="100"></option>
</datalist>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range)

### Using the same datalist for multiple range controls

To help you from repeating code you can reuse that same [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) for multiple `<input type="range">` elements, and other [input](Web-HTML-Reference-Elements-input--468e218f3a.md) types.

> [!NOTE]
> If you also want to [show the labels](#adding_labels) as in the example below then you would need a `datalist` for each range input.

#### HTML

```html
<p>
  <label for="temp1">Temperature for room 1:</label>
  <input type="range" id="temp1" name="temp1" list="values" />
</p>
<p>
  <label for="temp2">Temperature for room 2:</label>
  <input type="range" id="temp2" name="temp2" list="values" />
</p>

<p>
  <label for="temp3">Temperature for room 3:</label>
  <input type="range" id="temp3" name="temp3" list="values" />
</p>

<datalist id="values">
  <option value="0" label="0"></option>
  <option value="25" label="25"></option>
  <option value="50" label="50"></option>
  <option value="75" label="75"></option>
  <option value="100" label="100"></option>
</datalist>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range)

### Adding labels

You can label tick marks by giving the `<option>` elements `label` attributes. However, the label content will not be displayed by default. You can use CSS to show the labels and to position them correctly. Here's one way you could do this.

#### HTML

```html
<label for="tempB">Choose a comfortable temperature:</label><br />
<input type="range" id="tempB" name="temp" list="values" />

<datalist id="values">
  <option value="0" label="very cold!"></option>
  <option value="25" label="cool"></option>
  <option value="50" label="medium"></option>
  <option value="75" label="getting warm!"></option>
  <option value="100" label="hot!"></option>
</datalist>
```

#### CSS

```css
datalist {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  writing-mode: vertical-lr;
  width: 200px;
}

option {
  padding: 0;
}

input[type="range"] {
  width: 200px;
  margin: 0;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range)

### Creating vertical range controls

By default, browsers render range inputs as sliders with the knob sliding left and right.

To create a vertical range wherein the thumb slides up and down, set the [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) property with a value of either `vertical-rl` or `vertical-lr`:

```html hidden
<input type="range" min="0" max="10" value="8" />
```

```css
input[type="range"] {
  writing-mode: vertical-lr;
}
```

This causes the range slider to render vertically:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range)

You can also set the CSS [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md) property to the non-standard `slider-vertical` value if you want to support older versions of Chrome and Safari, and include the non-standard `orient="vertical"` attribute to support older versions of Firefox.

See [Creating vertical form controls](../web-css/Web-CSS-Guides-Writing_modes-Vertical_controls--33440b42da.md) for examples.

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <td><strong><a href="#value">Value</a></strong></td>
      <td>
        A string containing the string representation
        of the selected numeric value; use
        [valueAsNumber](../web-api/Web-API-HTMLInputElement-valueAsNumber--fa0cb84dab.md)
        to get the value as a number.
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
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>max</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>min</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>step</code></a>
      </td>
    </tr>
    <tr>
      <td><strong>IDL attributes</strong></td>
      <td>
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>list</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>value</code></a>,
        <code>valueAsNumber</code>
      </td>
    </tr>
    <tr>
      <td><strong>DOM interface</strong></td>
      <td><p>[HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md)</p></td>
    </tr>
    <tr>
      <td><strong>Implicit ARIA Role</strong></td>
      <td>
        <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md">slider</a></code>
      </td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/range)

## See also

- [HTML Forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md) and the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) interface it's based upon
- [`<input type="number">`](Web-HTML-Reference-Elements-input-number--8d2a0c8992.md)
- [validityState.rangeOverflow](../web-api/Web-API-ValidityState-rangeOverflow--63f4356292.md) and [validityState.rangeUnderflow](../web-api/Web-API-ValidityState-rangeUnderflow--bd20a08f38.md)
- [Controlling multiple parameters with ConstantSourceNode](../web-api/Web-API-Web_Audio_API-Controlling_multiple_parameters_with_Consta--c53e691ca9.md)
- [Creating vertical form controls](../web-css/Web-CSS-Guides-Writing_modes-Vertical_controls--33440b42da.md)
- [Styling the range element](https://css-tricks.com/sliding-nightmare-understanding-range-input/)

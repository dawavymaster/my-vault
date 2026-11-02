---
title: MDN — `<input type="color">` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: df4aea0dba853bd21b49e9b88938589ea430d8fe4bcefef2976b4ff12935fdbb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1114
---

# MDN — `<input type="color">` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Boolean attribute (HTML)](../glossary/Glossary-Boolean-HTML--f99b777725.md) · [Color space](../glossary/Glossary-Color_space--ad2bcc55fd.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [RGB](../glossary/Glossary-RGB--2c5cf715e5.md) · [Element: input event](../web-api/Web-API-Element-input_event--250b05ab6d.md) · [HTMLElement: change event](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `['html.elements.input.type_color', 'html.elements.input.alpha', 'html.elements.input.colorspace']`

## Reference text

[input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements of type **`color`** provide a user interface element that lets a user specify a color, either by using a visual color picker interface or by entering the color into a text field in a [CSS color value](../web-css/Web-CSS-Reference-Values-color_value--d48afe8bad.md) format.

The element's presentation may vary substantially from one browser and/or platform to another—it might be a basic textual input that automatically validates to ensure that the color information is entered in the proper format, or a platform-standard color picker, or some kind of custom color picker window.

[MDN InteractiveExample — HTML Demo: &lt;input type=&quot;color&quot;&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/color)

```html interactive-example
<p>Choose your colors:</p>

<div>
  <input type="color" id="foreground" name="foreground" value="#e66465" />
  <label for="foreground">Foreground color</label>
</div>

<div>
  <input
    type="color"
    id="background"
    name="background"
    value="oklab(50% 0.1 0.1 / 0.5)"
    colorspace="display-p3"
    alpha />
  <label for="background">Background color</label>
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

A [CSS color value](../web-css/Web-CSS-Reference-Values-color_value--d48afe8bad.md).

> [!NOTE]
> Historically, only basic hexadecimal colors (without alpha channel) were allowed. Now, any CSS color format, including named colors, functional notations, and hexadecimal colors with an alpha channel, can be used. The default value is `#000000` (black) if a `value` is omitted or is invalid.

## Additional attributes

In addition to the [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) and the [input attributes](Web-HTML-Reference-Elements-input--468e218f3a.md) common to all [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements, the `color` input also supports the following attributes:

- `alpha` *[experimental]*
  - : A [boolean](../glossary/Glossary-Boolean-HTML--f99b777725.md) attribute, if present, indicates the color's alpha component can be manipulated by the end user and does not have to be fully opaque.

- `colorspace` *[experimental]*
  - : Defines the [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) for the color and hints at the desired user interface for the color picker widget. Possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are:
    - `"limited-srgb"`: The color is in the [sRGB](../glossary/Glossary-RGB--2c5cf715e5.md) color space. This includes [rgb()](../web-css/Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md), [hsl()](../web-css/Web-CSS-Reference-Values-color_value-hsl--83fe495589.md), [hwb()](../web-css/Web-CSS-Reference-Values-color_value-hwb--244577e662.md), and [hex-color](../web-css/Web-CSS-Reference-Values-hex-color--920ca3fa55.md) values. The color value is limited to 8-bits per `r`, `g`, and `b` component. This is the default.
    - `"display-p3"`: The [Display P3 color space](../glossary/Glossary-Color_space--ad2bcc55fd.md), e.g., `color(display-p3 1.84 -0.19 0.72 / 0.6)`

## Using color inputs

Inputs of type `color` are simple, due to the limited number of attributes they support.

### Providing a default color

You can update the example above to set a default value, so that the color picker is pre-filled with the default color and the color picker (if any) will also default to that color.

```html
<input type="color" value="#ff0000" />
<input
  type="color"
  id="body"
  name="body"
  value="oklab(50% 0.1 0.1 / 0.5)"
  colorspace="display-p3"
  alpha />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/color)

If you don't specify a value or if the value is invalid or otherwise not supported by the browser, the value defaults to `#000000`, which is opaque black.

### Tracking color changes

As is the case with other [input](Web-HTML-Reference-Elements-input--468e218f3a.md) types, there are two events that can be used to detect changes to the color value: [input](../web-api/Web-API-Element-input_event--250b05ab6d.md) and [change](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md). `input` is fired on the `<input>` element every time the color changes. The `change` event is fired when the user dismisses the color picker. In both cases, you can determine the new value of the element by looking at its [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md).

Here's an example that watches changes over time to the color value:

```js
colorPicker.addEventListener("input", updateFirst);
colorPicker.addEventListener("change", watchColorPicker);

function watchColorPicker(event) {
  document.querySelectorAll("p").forEach((p) => {
    p.style.color = event.target.value;
  });
}
```

### Selecting the value

When a browser doesn't support a color picker interface, its implementation of color inputs will be a text box that validates the contents automatically to ensure that the value is in the correct format. In this case you can use the [select()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select) method to select the text currently in the edit field.

If the browser instead uses a color picker, `select()` does nothing. You should be aware of this behavior so your code can respond appropriately in either case.

```js
colorPicker.select();
```

## Validation

A color input's value is considered to be invalid if the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) is unable to convert the user's input into seven-character lower-case hexadecimal notation. If and when this is the case, the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudo-class is applied to the element.

## Example

Let's create an example which does a little more with the color input by tracking the [change](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md) and [input](../web-api/Web-API-Element-input_event--250b05ab6d.md) events to take the new color and apply it to every [p](Web-HTML-Reference-Elements-p--efd25df974.md) element in the document.

### HTML

The HTML is fairly straightforward — a couple of paragraphs of descriptive material with an [input](Web-HTML-Reference-Elements-input--468e218f3a.md) of type `color` with the ID `color-picker`, which we'll use to change the color of the paragraphs' text.

```html
<p>
  An example demonstrating the use of the
  <code>&lt;input type="color"&gt;</code> control.
</p>

<label for="color-picker">Color:</label>
<input type="color" value="#ff0000" id="color-picker" />

<p>
  Watch the paragraph colors change when you adjust the color picker. As you
  make changes in the color picker, the first paragraph's color changes, as a
  preview (this uses the <code>input</code> event). When you close the color
  picker, the <code>change</code> event fires, and we detect that to change
  every paragraph to the selected color.
</p>
```

### JavaScript

#### Initialization

The following code initializes the color input:

```js
const defaultColor = "#0000ff";
const colorPicker = document.querySelector("#color-picker");
colorPicker.value = defaultColor;
colorPicker.addEventListener("input", updateFirst);
colorPicker.addEventListener("change", updateAll);
colorPicker.select();
```

This gets a reference to the color `<input>` element in a variable called `colorPicker`, then sets the color input's value to the value in `defaultColor`. Then the color input's [input](../web-api/Web-API-Element-input_event--250b05ab6d.md) event is set up to call our `updateFirst()` function, and the [change](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md) event is set to call `updateAll()`. These are both seen below.

Finally, we call [select()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select) to select the text content of the color input if the control is implemented as a text field (this has no effect if a color picker interface is provided instead).

#### Reacting to color changes

We provide two functions that deal with color changes. The `updateFirst()` function is called in response to the `input` event. It changes the color of the first paragraph element in the document to match the new value of the color input. Since `input` events are fired every time an adjustment is made to the value (for example, if the brightness of the color is increased), these will happen repeatedly as the color picker is used.

```js
function updateFirst(event) {
  const p = document.querySelector("p");
  if (p) {
    p.style.color = event.target.value;
  }
}
```

When the color picker is dismissed, indicating that the value will not change again (unless the user re-opens the color picker), a `change` event is sent to the element. We handle that event using the `updateAll()` function, using [`Event.target.value`](Web-HTML-Reference-Elements-input--468e218f3a.md) to obtain the final selected color:

```js
function updateAll(event) {
  document.querySelectorAll("p").forEach((p) => {
    p.style.color = event.target.value;
  });
}
```

This sets the color of every [p](Web-HTML-Reference-Elements-p--efd25df974.md) block so that its [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) attribute matches the current value of the color input, which is referred to using [event.target](https://developer.mozilla.org/en-US/docs/Web/API/Event/target).

### Result

The final result looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/color)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <td><strong><a href="#value">Value</a></strong></td>
      <td>
        Any CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value in any notation.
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
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>autocomplete</code></a> and
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>list</code></a>
      </td>
    </tr>
    <tr>
      <td><strong>IDL attributes</strong></td>
      <td>
        <a href="https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/alpha"><code>alpha</a></code>,
        <a href="https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/colorSpace"><code>colorSpace</code></a>,
        <a href="https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/list"><code>list</code></a>, and
        <a href="../web-api/Web-API-HTMLInputElement-value--91e567f694.md"><code>value</code></a>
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/color)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/color)

## See also

- [HTMLInputElement.alpha](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/alpha)
- [HTMLInputElement.colorspace](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/colorspace)

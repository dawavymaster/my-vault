---
title: MDN — Creating vertical form controls
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Vertical_controls
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 707fa03007d235297a28e7a1a56deb40cff767c92efcf322d30852ef62654af6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1794
---

# MDN — Creating vertical form controls

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML: A good basis for accessibility](../learn_web_development/Learn_web_development-Core-Accessibility-HTML--08ce3ad5cc.md) · [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md) · [Styling web forms](../learn_web_development/Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md) · [`appearance` CSS property](Web-CSS-Reference-Properties-appearance--57c927fd1b.md) · [`direction` CSS property](Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [`transform` CSS property](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Vertical_controls) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/writing_modes/vertical_controls/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/writing_modes/vertical_controls/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The guide explains how to use the CSS [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) and [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) properties to create and configure vertical form controls. This includes:

- [`<input type="range">`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md) sliders, [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) bars, and [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) elements.
- [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) elements.
- [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements and button input types such as [`<input type="button">`](../web-html/Web-HTML-Reference-Elements-input-button--2ecae0da2a.md), [`<input type="reset">`](../web-html/Web-HTML-Reference-Elements-input-reset--ab9a7ebcf3.md), and [`<input type="submit">`](../web-html/Web-HTML-Reference-Elements-input-submit--4379eb3f87.md).
- [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements and text-based input types such as [`<input type="text">`](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), [`<input type="datetime-local">`](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), and [`<input type="url">`](../web-html/Web-HTML-Reference-Elements-input-url--05e02f204a.md).

## General technique

In modern browsers, the [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) property can be set to a vertical value to vertically display form controls with text characters that are normally horizontal (for example in Latin languages), with text displayed at a 90-degree angle from the default. Normally vertical text characters, for example in Chinese or Japanese, are unaffected in this regard.

This is useful when creating vertical language forms.

Specifically:

- `writing-mode: vertical-lr` will create vertical form controls with a left-to-right block flow direction, meaning that in controls with wrapping or multiple lines of text, subsequent lines will appear to the right of previous lines.
- `writing-mode: vertical-rl` will create vertical form controls with a right-to-left block flow direction, meaning that in controls with wrapping or multiple lines of text, subsequent lines will appear to the left of previous lines.

You could use a [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) to rotate the controls by 90 degrees, but that would place the controls in their own layer and cause unintended layout side effects such as other content being overlapped. Using `writing-mode` offers a more reliable solution.

> [!NOTE]
> While the [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) property is well supported, creating vertically-oriented form controls with `writing-mode` only gained full browser support in 2024.

> [!NOTE]
> The experimental `sideways-lr` and `sideways-rl` values have a similar effect as `vertical-lr` and `vertical-rl` respectively, except that normally vertical text characters (for example in Chinese or Japanese) are rotated 90 degrees to display on their sides, while horizontal text characters (for example in Latin languages) are unaffected by these values.

In addition, the [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) property can be used to control the direction of the content inside the controls:

- `direction: ltr` will cause the content to start at the top and flow towards the bottom.
- `direction: rtl` will cause the content to start at the bottom and flow towards the top.

The `direction` property can be used to set the **inline base direction** — the primary direction in which content is ordered on a line, which defines on which sides the "start" and "end" of a line are. For text-based form controls the difference is obvious — the flow of text starts at the top or bottom. In non-text-based controls such as range sliders, `direction` sets the direction in which the control is drawn. For example, including `direction: ltr` on a vertical slider sets the lowest value at the top of the slider and the highest value at the bottom of the slider.

The sections below show how to create different types of vertical form control, along with examples of each. Consult the browser compatibility information on each of the linked reference pages to find out the exact support information for each type.

## Range sliders, meters, and progress bars

Let's have a look at creating vertical range sliders, meters, and progress bars.

### Basic example

A typical set of visual [`<input type="range">`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md) slider, [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md), and [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) controls is created like this:

```html
<input type="range" min="0" max="11" value="9" step="1" />
<meter id="fuel" min="0" max="100" low="33" high="66" optimum="80" value="20">
  at 50/100
</meter>
<progress id="file" max="100" value="70">70%</progress>
```

> [!NOTE]
> Best practice is to include a [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element for each form control, to associate a meaningful text description with each field for accessibility purposes (see [Use meaningful text labels](../learn_web_development/Learn_web_development-Core-Accessibility-HTML--08ce3ad5cc.md) for more information). We haven't done that here, as this article focuses purely on aspects of the form controls' visual rendering, but you should make sure you do so in production code.

To display the controls vertically, we can use CSS like this:

```css
input[type="range"],
meter,
progress {
  margin-block-end: 20px;
  writing-mode: vertical-lr;
}
```

[writing-mode: vertical-lr](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md) (and `vertical-rl`) causes the controls to be displayed vertically in modern browsers.

The result of this looks like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Vertical_controls)

### Drawing the control from bottom to top

By default, the controls have a [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) value of `ltr`. This causes your sliders, meters, and progress bars to be drawn from top to bottom, as seen above.

You can change this by setting `direction: rtl` — this causes them to be drawn from bottom to top instead:

```html hidden
<input type="range" min="0" max="11" value="9" step="1" />
<meter id="fuel" min="0" max="100" low="33" high="66" optimum="80" value="20">
  at 50/100
</meter>
<progress id="file" max="100" value="70">70%</progress>
```

```css
input[type="range"],
meter,
progress {
  margin-block-end: 20px;
  writing-mode: vertical-lr;
  direction: rtl;
}
```

The result of this looks like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Vertical_controls)

### Creating vertical range sliders in older browsers

In older browsers that do not support the creation of vertical form controls with `writing-mode` and `direction`, there are limited alternatives available. The following only work on `<input type="range">`, causing the text to flow from bottom to top — they have no effect on `<meter>` and `<progress>` elements:

- The non-standard [`appearance: slider-vertical`](Web-CSS-Reference-Properties-appearance--57c927fd1b.md) property can be used in older versions of Safari and Chrome.
- The non-standard `orient="vertical"` attribute can be added to the `<input type="range">` element itself in older versions of Firefox.

The HTML for this example includes an [`<input type="range">`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md) slider only, with `orient="vertical"` added to make it display vertically in older Firefox versions:

```html
<input type="range" min="0" max="11" value="9" step="1" orient="vertical" />
```

To cause the controls to also display vertically in older versions of Chrome and Safari, we can use `appearance: slider-vertical`:

```css
input[type="range"] {
  margin-block-end: 20px;
  appearance: slider-vertical;
}
```

The result looks like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Vertical_controls)

## Select elements

This section shows how to handle vertical [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) elements.

### Select basic example

The below HTML creates two `<select>` elements, one where a single selection can be made and one with multiple selections:

```html
<select multiple>
  <option>First</option>
  <option>Second</option>
  <option>Third</option>
  <option>Fourth</option>
  <option>Fifth</option>
</select>
<select>
  <option>First</option>
  <option>Second</option>
  <option>Third</option>
  <option>Fourth</option>
  <option>Fifth</option>
</select>
```

To display the controls vertically, we can use CSS like this:

```css
select {
  inline-size: 100px;
  margin-block-end: 20px;
  writing-mode: vertical-rl;
}
```

The result of this looks like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Vertical_controls)

### Adjusting text direction and option order

Again, it is possible to use a [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) property value of `rtl` to set the text direction to go from bottom to top, instead of the default direction of top to bottom.

It is also worth noting that in the above example, the inline direction for the select options goes from right to left because we used `writing-mode: vertical-rl`. If we use `writing-mode: vertical-lr` instead, the `<option>` text will appear from left to right.

We'll explore these two use cases using three listbox (`multiple`) `<select>` elements, to enable comparing the effects side-by-side.

```html
<div class="controls">
  <div>
    <h2>writing-mode: vertical-lr</h2>
    <select multiple>
      <option>First</option>
      <option>Second</option>
      <option>Third</option>
      <option>Fourth</option>
      <option>Fifth</option>
    </select>
  </div>
  <div class="direction">
    <h2>direction: rtl & writing-mode: vertical-lr</h2>
    <select multiple>
      <option>First</option>
      <option>Second</option>
      <option>Third</option>
      <option>Fourth</option>
      <option>Fifth</option>
    </select>
  </div>
  <div class="reverse-option-order">
    <h2>writing-mode: vertical-rl</h2>
    <select multiple>
      <option>First</option>
      <option>Second</option>
      <option>Third</option>
      <option>Fourth</option>
      <option>Fifth</option>
    </select>
  </div>
</div>
```

In the CSS for this example, we set the following properties on the three listboxes:

1. `writing-mode: vertical-rl`, displaying just like in the previous example — text flowing top-to-bottom, and options displaying right-to-left.
2. `writing-mode: vertical-rl` and `direction: rtl`, with the options going from right-to-left but reversing the text flow from bottom-to-top.
3. `writing-mode: vertical-lr`, with the text going from top-to-bottom while reversing the option order from left-to-right.

```css hidden
.controls {
  box-sizing: border-box;
  display: flex;
  gap: 20px;
  font-family: sans-serif;
}

h2 {
  margin-top: 0;
  font-size: 1rem;
  text-align: center;
  flex: 1 0 100%;
}

.controls > div {
  margin-bottom: 20px;
  flex: 1;
  display: flex;
  align-items: flex-start;
  justify-content: space-around;
  flex-flow: row wrap;
}
```

```css
select {
  inline-size: 100px;
  margin-block-end: 20px;
  writing-mode: vertical-rl;
}

.direction select {
  direction: rtl;
}

.reverse-option-order select {
  writing-mode: vertical-lr;
}
```

The result looks like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Vertical_controls)

## Buttons

This section shows how to handle vertical [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements. Note that while we have only used a `<button>` element in the examples below, the behavior is the same for other elements that create buttons, such as [`<input>`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) types of [`button`](../web-html/Web-HTML-Reference-Elements-input-button--2ecae0da2a.md), [`reset`](../web-html/Web-HTML-Reference-Elements-input-reset--ab9a7ebcf3.md), and [`submit`](../web-html/Web-HTML-Reference-Elements-input-submit--4379eb3f87.md).

### Basic button example

The below HTML creates two `<button>` elements, one with a single line of text, and one with three:

```html
<button>Press me</button> <button>Press me<br />Please?<br />Thanks</button>
```

To display the buttons vertically, we can use CSS like this:

```css
button {
  inline-size: 100px;
  margin-block-end: 20px;
  writing-mode: vertical-rl;
}
```

The result looks like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Vertical_controls)

### Adjusting button text line order

When you swap the `writing-mode` value of `vertical-rl` to `vertical-lr`, subsequent lines of text will appear to the right of previous lines, rather than the left.

This example uses two copies of the three-text-line button we saw in the previous example, so you can easily see the effects of changing the writing mode:

```html
<div>
  <h2>writing-mode: vertical-lr</h2>
  <button>Press me<br />Please?<br />Thanks</button>
</div>
<div class="reverse-line-order">
  <h2>writing-mode: vertical-rl</h2>
  <button>Press me<br />Please?<br />Thanks</button>
</div>
```

In the CSS, we set `writing-mode: vertical-rl` on the first button to lay out the line order from right to left. On the second button, we set `writing-mode: vertical-lr` to reverse the line order — left to right:

```css hidden
body {
  box-sizing: border-box;
  display: flex;
  gap: 20px;
  font-family: sans-serif;
}

h2 {
  margin-top: 0;
  font-size: 1rem;
  text-align: center;
  flex: 1 0 100%;
}

div {
  margin-bottom: 20px;
  flex: 1;
  display: flex;
  align-items: flex-start;
  justify-content: space-around;
  flex-flow: row wrap;
}
```

```css
button {
  inline-size: 100px;
  margin-block-end: 20px;
  writing-mode: vertical-rl;
}

.reverse-line-order button {
  writing-mode: vertical-lr;
}
```

The result looks like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Vertical_controls)

## Text-based form controls

Last but not least, we'll look at handling vertical [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)s and textual `<input>` types. Note that, while the only `<input>` type we are including is an `<input type="text">` element in the examples below, the behavior is the same for other textual [`<input>`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) types: [`password`](../web-html/Web-HTML-Reference-Elements-input-button--2ecae0da2a.md), [`number`](../web-html/Web-HTML-Reference-Elements-input-reset--ab9a7ebcf3.md), [`url`](../web-html/Web-HTML-Reference-Elements-input-submit--4379eb3f87.md), etc.

### Basic text input and textarea example

The below HTML creates a `<textarea>` and an `<input type="text">`:

```html
<textarea>This is my textarea</textarea>
<input type="text" value="Input text" />
```

To display the input and textarea vertically, we can use CSS like this:

```css
textarea,
input[type="text"] {
  inline-size: 100px;
  margin-block-end: 20px;
  writing-mode: vertical-rl;
}
```

The result looks like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Vertical_controls)

### Adjusting text direction and line layout order

You can use a [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) property value of `rtl` to change the text direction from the default top-to-bottom to bottom-to-top. You can also set `writing-mode` to `vertical-lr` instead of `vertical-rl`, to cause multiple lines of text in `<textarea>`s to appear from left-to-right rather than the default right-to-left.

This example uses three copies of the same text controls we saw in the previous example, so you can easily see the effects of changing `direction` and `writing-mode` as discussed above:

```html
<div class="controls">
  <div>
    <h2>writing-mode: vertical-lr</h2>
    <textarea>This is my textarea</textarea>
    <input type="text" value="Input text" />
  </div>
  <div class="direction">
    <h2>direction: rtl & writing-mode: vertical-lr</h2>
    <textarea>This is my textarea</textarea>
    <input type="text" value="Input text" />
  </div>
  <div class="reverse-line-order">
    <h2>writing-mode: vertical-rl</h2>
    <textarea>This is my textarea</textarea>
    <input type="text" value="Input text" />
  </div>
</div>
```

In the CSS, we set the following properties on the three sets of text controls:

1. `writing-mode: vertical-rl` to make it display just like in the previous example — text flowing top-to-bottom, and lines flowing right-to-left.
2. `writing-mode: vertical-rl` and `direction: rtl` to flow the lines from right-to-left but reverse the text flow from bottom-to-top.
3. `writing-mode: vertical-lr` to flow the text top-to-bottom but reverse the flow of lines — left-to-right. Note that this has no effect on `<input type="text">` elements, as they are always single lines.

```css hidden
.controls {
  box-sizing: border-box;
  display: flex;
  gap: 20px;
  font-family: sans-serif;
}

h2 {
  margin-top: 0;
  font-size: 1rem;
  text-align: center;
  flex: 1 0 100%;
}

.controls > div {
  margin-bottom: 20px;
  flex: 1;
  display: flex;
  align-items: flex-start;
  justify-content: space-around;
  flex-flow: row wrap;
}
```

```css
textarea,
input[type="text"] {
  inline-size: 100px;
  margin-block-end: 20px;
  writing-mode: vertical-rl;
}

.direction textarea,
.direction input[type="text"] {
  writing-mode: vertical-rl;
  direction: rtl;
}

.reverse-line-order textarea,
.reverse-line-order input[type="text"] {
  writing-mode: vertical-lr;
}
```

The result looks like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Writing_modes/Vertical_controls)

## See also

- The [`<input>`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element.
- Other relevant elements: [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md), [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md), and [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md).
- [Learn: Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md)
- [Styling web forms](../learn_web_development/Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md)

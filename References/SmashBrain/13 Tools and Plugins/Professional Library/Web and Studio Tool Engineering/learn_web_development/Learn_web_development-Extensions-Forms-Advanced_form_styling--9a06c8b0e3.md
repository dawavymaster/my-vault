---
title: MDN — Advanced form styling
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Advanced_form_styling
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 542ef1321efe6538e7f6937f052843e1ad5d467b228e982b2a694d8b906b6a73
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2524
---

# MDN — Advanced form styling

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [CSS styling basics](Learn_web_development-Core-Styling_basics--fe237d2fbc.md) · [Customizable select elements](Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [Styling web forms](Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md) · [UI pseudo-classes](Learn_web_development-Extensions-Forms-UI_pseudo-classes--e698237db2.md) · [`accent-color` CSS property](../web-css/Web-CSS-Reference-Properties-accent-color--ff9fe4f908.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Advanced_form_styling) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/advanced_form_styling/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/advanced_form_styling/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Extensions/Forms/Styling_web_forms](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Advanced_form_styling)

In this article, we will see what can be done with CSS to style the types of form control that are more difficult to style — the "bad" and "ugly" categories. As we saw [in the previous article](Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md), text fields and buttons are perfectly easy to style; now we will dig into styling the more problematic bits.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        A basic understanding of
        <a href="Learn_web_development-Core-Structuring_content--5f44fc4322.md">HTML</a> and
        <a href="Learn_web_development-Core-Styling_basics--fe237d2fbc.md">CSS</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>
        To understand what parts of forms are hard to style, and why; to learn
        what can be done to customize them.
      </td>
    </tr>
  </tbody>
</table>

To recap what we said in the previous article, we have:

**The bad**: Some elements are more difficult to style, requiring more complex CSS or some more specific tricks:

- Checkboxes and radio buttons
- [`<input type="search">`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md)

**The ugly**: Some elements can't be styled thoroughly using CSS. These include:

- Elements involved in creating dropdown widgets, including [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md), [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md) and [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md).
  > [!NOTE]
  > Some browsers now support [Customizable select elements](Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md), a set of HTML and CSS features that together enable full customization of `<select>` elements and their contents just like any regular DOM elements.
- [`<input type="color">`](../web-html/Web-HTML-Reference-Elements-input-color--1d5881e49e.md)
- Date-related controls such as [`<input type="datetime-local">`](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md)
- [`<input type="range">`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md)
- [`<input type="file">`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md)
- [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) and [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md)

Let's first talk about the [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md) property, which is useful for making all of the above more stylable.

## `appearance`: controlling OS-level styling

In the previous article, we mentioned that historically, the styling of web form controls was largely derived from the underlying operating system, which is part of the reason for the difficulty in customizing the look of these controls.

The [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md) property was created as a way to control what OS- or system-level styling was applied to web form controls. By far the most helpful value, and probably the only one you'll use, is `none`. This stops any control you apply it to from using system-level styling, as much as possible, and lets you build up the styles yourself using CSS.

For example, let's take the following controls:

```html
<p>
  <label for="search">search: </label>
  <input id="search" name="search" type="search" />
</p>
<p>
  <label for="text">text: </label>
  <input id="text" name="text" type="text" />
</p>
<p>
  <label for="date">date: </label>
  <input id="date" name="date" type="datetime-local" />
</p>
<p>
  <label for="radio">radio: </label>
  <input id="radio" name="radio" type="radio" />
</p>
<p>
  <label for="checkbox">checkbox: </label>
  <input id="checkbox" name="checkbox" type="checkbox" />
</p>
<p><input type="submit" value="submit" /></p>
<p><input type="button" value="button" /></p>
```

Applying the following CSS to them removes system-level styling.

```css
input {
  appearance: none;
}
```

The following live example shows you what they look like in your system — default on the left, and with the above CSS applied on the right.

```html hidden live-sample___appearance-tester
<div>
  <div class="controls">
    <div>
      <label for="search1">search: </label>
      <input id="search1" name="search1" type="search" />
    </div>
    <div>
      <label for="text1">text: </label>
      <input id="text1" name="text1" type="text" />
    </div>
    <div>
      <label for="date1">date: </label>
      <input id="date1" name="date1" type="datetime-local" />
    </div>
    <div>
      <label for="radio1">radio: </label>
      <input id="radio1" name="radio1" type="radio" />
    </div>
    <div>
      <label for="checkbox1">checkbox: </label>
      <input id="checkbox1" name="checkbox1" type="checkbox" />
    </div>
    <div><input type="submit" value="submit" /></div>
    <div><input type="button" value="button" /></div>
  </div>
</div>
<div class="appearance">
  <div class="controls">
    <div>
      <label for="search2">search: </label>
      <input id="search2" name="search2" type="search" />
    </div>
    <div>
      <label for="text2">text: </label>
      <input id="text2" name="text2" type="text" />
    </div>
    <div>
      <label for="date2">date: </label>
      <input id="date2" name="date2" type="datetime-local" />
    </div>
    <div>
      <label for="radio2">radio: </label>
      <input id="radio2" name="radio2" type="radio" />
    </div>
    <div>
      <label for="checkbox2">checkbox: </label>
      <input id="checkbox2" name="checkbox2" type="checkbox" />
    </div>
    <div><input type="submit" value="submit" /></div>
    <div><input type="button" value="button" /></div>
  </div>
</div>
```

```css hidden live-sample___appearance-tester
body {
  margin: 20px auto;
  max-width: 800px;
  justify-content: space-around;
}

body,
.controls > div {
  display: flex;
}

.controls > div {
  margin-bottom: 20px;
}

.appearance input {
  appearance: none;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Advanced_form_styling)

In most cases, the effect is to remove the stylized border, which makes CSS styling a bit easier, but isn't essential. In a couple of cases, such as radio buttons and checkboxes, it becomes way more useful. We'll look at those now.

### Search boxes and `appearance`

The `appearance: none;` value used to be particularly useful for consistently styling [`<input type="search">`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md) elements. Without it, Safari didn't allow [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) or [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) values to be set on them. However, this is no longer the case in Safari 16 and later. You may still want to target `input[type="search"]` explicitly with `appearance: none;` if your browser support matrix includes Safari versions older than 16.

In search inputs, the "x" delete button, which appears when the value is not null, disappears when the input loses focus in Edge and Chrome, but stays put in Safari. To remove via CSS, you can use this following rule:

```css
input[type="search"]:not(:focus, :active)::-webkit-search-cancel-button {
  display: none;
}
```

### Setting form control color tints using `accent-color`

If you only want to style the primary tint color of checkboxes, radio buttons, or range sliders, the [accent-color](../web-css/Web-CSS-Reference-Properties-accent-color--ff9fe4f908.md) will do it without requiring `appearance: none`. This is useful for basic styling cases, as the controls maintain their OS-level styling, but with an altered main color.

```html live-sample___accent-color
<fieldset>
  <legend>Fruit preferences</legend>

  <p>
    <label>
      <input type="checkbox" name="fruit" value="cherry" checked />
      I like cherry
    </label>
  </p>
  <p>
    <label>
      <input type="radio" name="favorite" value="banana" checked />
      Banana is my favorite
    </label>
  </p>
  <p>
    <label>
      How much do you like fruit?
      <input type="range" name="amount" min="0" max="10" value="7" />
    </label>
  </p>
</fieldset>
```

```css live-sample___accent-color
input {
  accent-color: rebeccapurple;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Advanced_form_styling)

Because the controls keep their native appearance, they follow platform conventions — including forced-colors modes — with no further work on your part. In addition, the browser automatically chooses a complementary secondary color with enough contrast to the `accent-color` to keep the control accessible. Play with the above live example and set some light and dark `accent-color` values to see the effects.

### Styling checkboxes and radio buttons using `appearance`

Further styling of a checkbox or a radio button requires more effort. The default sizes of checkboxes and radio buttons were not meant to be changed, and browsers react very differently when you try. Some increase the control size, and some keep it the same and add extra space around the control.

A much better approach is to remove the default appearance of checkboxes and radio buttons altogether with [appearance: none;](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md), and then add your own styles to their various states.

Let's take this example HTML:

```html live-sample___checkboxes-styled
<fieldset>
  <legend>Fruit preferences</legend>

  <p>
    <label>
      <input type="checkbox" name="fruit" value="cherry" />
      I like cherry
    </label>
  </p>
  <p>
    <label>
      <input type="checkbox" name="fruit" value="banana" disabled />
      I can't like banana
    </label>
  </p>
  <p>
    <label>
      <input type="checkbox" name="fruit" value="strawberry" />
      I like strawberry
    </label>
  </p>
</fieldset>
```

Let's style these with a custom checkbox design. We'll start by removing the original checkbox styles:

```css live-sample___checkboxes-styled
input[type="checkbox"] {
  appearance: none;
}
```

We can then use the [:checked](../web-css/Web-CSS-Reference-Selectors--checked--8db3775ace.md) and [:disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:disabled) pseudo-classes to change the appearance of our custom checkboxes as their state changes:

```css live-sample___checkboxes-styled
input[type="checkbox"] {
  position: relative;
  width: 1em;
  height: 1em;
  border: 1px solid gray;
  /* Adjusts the position of the checkboxes on the text baseline */
  vertical-align: -2px;
  /* Set here so that Windows' High-Contrast Mode can override */
  color: green;
}

input[type="checkbox"]::before {
  content: "✔";
  position: absolute;
  font-size: 1.2em;
  right: -1px;
  top: -0.3em;
  visibility: hidden;
}

input[type="checkbox"]:checked::before {
  /* Use `visibility` instead of `display` to avoid recalculating layout */
  visibility: visible;
}

input[type="checkbox"]:disabled {
  border-color: black;
  background: #dddddd;
  color: gray;
}
```

You'll find out more about such pseudo-classes and more in the [next article](Learn_web_development-Extensions-Forms-UI_pseudo-classes--e698237db2.md); the above ones do the following:

- `:checked` — the checkbox (or radio button) is in a checked state — the user has clicked/activated it.
- `:disabled` — the checkbox (or radio button) is in a disabled state — it cannot be interacted with.

You can see the live result:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Advanced_form_styling)

We've also created a couple of other examples to give you more ideas:

- [Styled radio buttons](https://mdn.github.io/learning-area/html/forms/custom-radio-styles/index.html): Custom radio button styling.
- [Toggle switch example](https://mdn.github.io/learning-area/html/forms/toggle-switch-example/): A checkbox styled to look like a toggle switch.

## What can be done about the "ugly" elements?

Now let's turn our attention to the "ugly" controls — the ones that are really hard to thoroughly style. In short, these are drop-down boxes, complex control types like [`color`](../web-html/Web-HTML-Reference-Elements-input-color--1d5881e49e.md) and [`datetime-local`](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), and feedback—oriented controls like [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) and [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md).

The problem is that these elements have very different default looks across browsers, and while you can style them in some ways, some parts of their internals are impossible to style.

If you are prepared to live with some differences in look and feel, you can use some simple styling to improve things significantly. This includes consistent sizing and styling of properties like `background-color`, and usage of `appearance` to remove some system-level styling.

Take the following example, which shows a number of the "ugly" form features in action:

```html hidden live-sample___ugly-styling
<div class="controls">
  <div>
    <label for="select">Select box:</label>
    <div class="select-wrapper">
      <select id="select" name="select">
        <option>Banana</option>
        <option>Cherry</option>
        <option>Lemon</option>
      </select>
    </div>
  </div>
  <div>
    <label for="myFruit">"Favorite fruit?" datalist:</label>
    <input type="text" name="myFruit" id="myFruit" list="mySuggestion" />
    <datalist id="mySuggestion">
      <option>Apple</option>
      <option>Banana</option>
      <option>Blackberry</option>
      <option>Blueberry</option>
      <option>Lemon</option>
      <option>Lychee</option>
      <option>Peach</option>
      <option>Pear</option>
    </datalist>
  </div>
  <div>
    <label for="date1">Datetime local: </label>
    <input id="date1" name="date1" type="datetime-local" />
  </div>
  <div>
    <label for="range">Range: </label>
    <input id="range" name="range" type="range" />
  </div>
  <div>
    <label for="color">Color: </label>
    <input id="color" name="color" type="color" />
  </div>
  <div>
    <label for="file">File picker: </label>
    <input id="file" name="file" type="file" multiple />
    <ul id="file-list"></ul>
  </div>
  <div>
    <label for="progress">Progress: </label>
    <progress max="100" value="75" id="progress">75/100</progress>
  </div>
  <div>
    <label for="meter">Meter: </label>
    <meter
      id="meter"
      min="0"
      max="100"
      value="75"
      low="33"
      high="66"
      optimum="50">
      75
    </meter>
  </div>
  <div><button type="button">Submit?</button></div>
</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Advanced_form_styling)

You can also press the **Play** button to run the example in MDN Playground and edit the source code.

This example has the following CSS applied to it:

```css live-sample___ugly-styling
body {
  font-family: "Josefin Sans", sans-serif;
  margin: 20px auto;
  max-width: 400px;
}

.controls > div {
  margin-bottom: 20px;
}

select {
  appearance: none;
  width: 100%;
  height: 100%;
}

.select-wrapper {
  position: relative;
}

.select-wrapper::after {
  content: "▼";
  font-size: 1rem;
  top: 6px;
  right: 10px;
  position: absolute;
}

button,
label,
input,
select,
progress,
meter {
  display: block;
  font-family: inherit;
  font-size: 100%;
  margin: 0;
  box-sizing: border-box;
  width: 100%;
  padding: 5px;
  height: 30px;
}

input[type="text"],
input[type="datetime-local"],
input[type="color"],
select {
  box-shadow: inset 1px 1px 3px #cccccc;
  border-radius: 5px;
}

label {
  margin-bottom: 5px;
}

button {
  width: 60%;
  margin: 0 auto;
}
```

We've added some JavaScript to the page that lists the files selected by the file picker, below the control itself. This is a simplified version of the example found on the [`<input type="file">`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) reference page:

```js live-sample___ugly-styling
const fileInput = document.querySelector("#file");
const fileList = document.querySelector("#file-list");

fileInput.addEventListener("change", updateFileList);

function updateFileList() {
  while (fileList.firstChild) {
    fileList.removeChild(fileList.firstChild);
  }

  const curFiles = fileInput.files;

  if (!(curFiles.length === 0)) {
    for (const file of curFiles) {
      const listItem = document.createElement("li");
      listItem.textContent = `File name: ${file.name}; file size: ${returnFileSize(file.size)}.`;
      fileList.appendChild(listItem);
    }
  }
}

function returnFileSize(number) {
  if (number < 1e3) {
    return `${number} bytes`;
  } else if (number >= 1e3 && number < 1e6) {
    return `${(number / 1e3).toFixed(1)} KB`;
  }
  return `${(number / 1e6).toFixed(1)} MB`;
}
```

### "Global" styles

In the previous example, we've done fairly well at getting our ugly controls to look uniform across modern browsers.

We applied some global normalizing CSS to all the controls and their labels, to get them to size in the same way, adopt their parent font, etc., as mentioned in the previous article:

```css
button,
label,
input,
select,
progress,
meter {
  display: block;
  font-family: inherit;
  font-size: 100%;
  margin: 0;
  box-sizing: border-box;
  width: 100%;
  padding: 5px;
  height: 30px;
}
```

We also added some uniform shadow and rounded corners to the controls where it makes sense:

```css
input[type="text"],
input[type="datetime-local"],
input[type="color"],
select {
  box-shadow: inset 1px 1px 3px #cccccc;
  border-radius: 5px;
}
```

On other controls like range types, progress bars, and meters, they just add an ugly box around the control area, so it doesn't make sense.

Let's talk about some specifics of each of these types of control, highlighting difficulties along the way.

### Selects and datalists

Some browsers now support [Customizable select elements](Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md), a set of HTML and CSS features that together enable full customization of `<select>` elements and their contents just like any regular DOM elements. In supporting browsers and codebases, you no longer need to worry about the legacy techniques described below for `<select>` elements.

Styling datalists and selects (in browsers that don't support customizable selects) allows an acceptable level of customization, provided you don't want to vary the look and feel too much from the defaults. We've managed to get the boxes looking pretty uniform and consistent. The datalist-invoking control is an `<input type="text">` anyway, so we knew this wouldn't be a problem.

Two things are slightly more problematic. First of all, the select's "arrow" icon that indicates it is a dropdown differs across browsers. It also tends to change if you increase the size of the select box or resize it in an ugly fashion. To fix this in our example, we first used our old friend `appearance: none` to get rid of the icon altogether:

```css
select {
  appearance: none;
}
```

We then created our own icon using generated content. We put an extra wrapper around the control, because [::before](../web-css/Web-CSS-Reference-Selectors--before--6ca277e890.md)/[::after](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md) don't work on `<select>` elements (their content is fully controlled by the browser):

```html
<label for="select">Select a fruit</label>
<div class="select-wrapper">
  <select id="select" name="select">
    <option>Banana</option>
    <option>Cherry</option>
    <option>Lemon</option>
  </select>
</div>
```

We then use generated content to generate a little down arrow, and put it in the right place using positioning:

```css
.select-wrapper {
  position: relative;
}

.select-wrapper::after {
  content: "▼";
  font-size: 1rem;
  top: 6px;
  right: 10px;
  position: absolute;
}
```

The second, slightly more important issue is that you don't have control over the box that appears containing the options when you click on the `<select>` box to open it. You can inherit the font set on the parent, but you won't be able to set things like spacing and colors. The same is true for the autocomplete list that appears with [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md).

If you really need full control over the option styling, you'll have to either use a library to generate a custom control or build your own. In the case of `<select>`, you could also use the `multiple` attribute, which makes all the options appear on the page, sidestepping this particular problem:

```html
<label for="select">Select fruits</label>
<select id="select" name="select" multiple>
  …
</select>
```

Of course, this might also not fit in with the design you are going for, but it's worth noting!

### Date input types

The date/time input types ([`datetime-local`](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), [`time`](../web-html/Web-HTML-Reference-Elements-input-time--377fc4fbeb.md), [`week`](../web-html/Web-HTML-Reference-Elements-input-week--0fe8b03d83.md), [`month`](../web-html/Web-HTML-Reference-Elements-input-month--aac761fc8f.md)) all have the same major associated issue. The actual containing box is as easy to style as any text input, and what we've got in this demo looks fine.

However, the internal parts of the control (e.g., the popup calendar that you use to pick a date, the spinner that you can use to increment/decrement values) are not stylable at all, and you can't get rid of them using `appearance: none;`. If you really need full control over the styling, you'll have to either use a library to generate a custom control or build your own.

> [!NOTE]
> [`<input type="number">`](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) has a spinner too, and its internal parts are no easier to style. If you want to remove the spinner, use [`<input type="text">`](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md) with [`inputmode="numeric"`](../web-html/Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md) set to display a numeric keypad on devices with touch keyboards and a [`pattern`](../web-html/Web-HTML-Reference-Attributes-pattern--3d919a1cda.md) attribute that limits input values to a number. See also [`<input type="number">` > Accessibility](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md).

### Range input types

[`<input type="range">`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md) is annoying to style. You can use something like the following to remove the default slider track completely and replace it with a custom style (a thin red track, in this case):

```css
input[type="range"] {
  appearance: none;
  background: red;
  height: 2px;
  padding: 0;
  outline: 1px solid transparent;
}
```

However, it is very difficult to customize the style of the range control's drag handle — to get full control over range styling, you'll need to use some complex CSS code, including multiple non-standard, browser-specific pseudo-elements. Check out [Styling Cross-Browser Compatible Range Inputs with CSS](https://css-tricks.com/styling-cross-browser-compatible-range-inputs-css/) on CSS tricks for a detailed write-up of what's needed.

### Color input types

Input controls of type color are not too bad. In supporting browsers, they tend to give you a block of solid color with a small border.

You can remove the border, just leaving the block of color, using something like this:

```css
input[type="color"] {
  border: 0;
  padding: 0;
}
```

However, a custom solution is the only way to get anything significantly different.

### File input types

Inputs of type file are generally OK — it is fairly easy to create something that fits in OK with the rest of the page. The output line that is part of the control will inherit the parent font if you tell the input to do so, and you can style the custom list of file names and sizes in any way you want.

The button you press to open the file picker can be styled with the [::file-selector-button](https://developer.mozilla.org/en-US/docs/Web/CSS/::file-selector-button) pseudo-element, which accepts the same properties as any other button:

```html live-sample___file-selector-button
<label for="avatar">Choose a profile picture</label>
<input id="avatar" name="avatar" type="file" />
```

```css live-sample___file-selector-button
input[type="file"]::file-selector-button {
  border: 1px solid darkgrey;
  border-radius: 5px;
  background: linear-gradient(to bottom, #eeeeee, #cccccc);
  padding: 0.25em 0.75em;
  font: inherit;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Advanced_form_styling)

You can't style the text beside the button — the "no file chosen" message — or the displayed filename once chosen. The browser generates that text and doesn't expose it to CSS. To work around this problem, use the control's label and the fact that clicking the label activates the control.

You can hide the actual form input using something like this:

```css
input[type="file"] {
  height: 0;
  padding: 0;
  opacity: 0;
}
```

And then style the label to act like a button, which, when pressed, will open the file picker as expected:

```css
label[for="file"] {
  box-shadow: 1px 1px 3px #cccccc;
  background: linear-gradient(to bottom, #eeeeee, #cccccc);
  border: 1px solid darkgrey;
  border-radius: 5px;
  text-align: center;
  line-height: 1.5;
}

label[for="file"]:hover {
  background: linear-gradient(to bottom, white, #dddddd);
}

label[for="file"]:active {
  box-shadow: inset 1px 1px 3px #cccccc;
}
```

You can see the result of the above CSS styling in the live example below.

```html hidden live-sample___styled-file-picker
<div class="controls">
  <div>
    <label for="file">Choose a file to upload</label>
    <input id="file" name="file" type="file" multiple />
    <ul id="file-list"></ul>
  </div>
  <div><button type="button">Submit?</button></div>
</div>
```

```css hidden live-sample___styled-file-picker
@import "https://fonts.googleapis.com/css2?family=Josefin+Sans:ital,wght@0,100..700;1,100..700&display=swap";

body {
  font-family: "Josefin Sans", sans-serif;
  margin: 20px auto;
  max-width: 400px;
}

.controls > div {
  margin-bottom: 20px;
}

button,
label,
input {
  display: block;
  font-family: inherit;
  font-size: 100%;
  margin: 0;
  box-sizing: border-box;
  width: 100%;
  padding: 5px;
  height: 30px;
}

input[type="file"] {
  height: 0;
  padding: 0;
  opacity: 0;
}

label[for="file"] {
  box-shadow: 1px 1px 3px #cccccc;
  background: linear-gradient(to bottom, #eeeeee, #cccccc);
  border: 1px solid darkgrey;
  border-radius: 5px;
  text-align: center;
  line-height: 1.5;
}

label[for="file"]:hover {
  background: linear-gradient(to bottom, white, #dddddd);
}

label[for="file"]:active {
  box-shadow: inset 1px 1px 3px #cccccc;
}

button {
  width: 60%;
  margin: 0 auto;
}
```

```js hidden live-sample___styled-file-picker
const fileInput = document.querySelector("#file");
const fileList = document.querySelector("#file-list");

fileInput.addEventListener("change", updateFileList);

function updateFileList() {
  while (fileList.firstChild) {
    fileList.removeChild(fileList.firstChild);
  }

  let curFiles = fileInput.files;

  if (!(curFiles.length === 0)) {
    for (const file of curFiles) {
      const listItem = document.createElement("li");
      listItem.textContent = `File name: ${file.name}; file size: ${returnFileSize(file.size)}.`;
      fileList.appendChild(listItem);
    }
  }
}

function returnFileSize(number) {
  if (number < 1e3) {
    return `${number} bytes`;
  } else if (number >= 1e3 && number < 1e6) {
    return `${(number / 1e3).toFixed(1)} KB`;
  }
  return `${(number / 1e6).toFixed(1)} MB`;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Advanced_form_styling)

You can also press the **Play** button to run the example in MDN Playground and check out the full source code.

### Meters and progress bars

[`<meter>`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) and [`<progress>`](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) are possibly the worst of the lot. As you saw in the earlier example, we can set them to the desired width relatively accurately. But beyond that, they are really difficult to style. They don't handle height settings consistently between each other and between browsers, you can color the background but not the foreground bar, and setting `appearance: none` on them makes things worse, not better.

It is easier to create your own custom solution to control the styling for these features, or use a third-party solution such as [progressbar.js](https://kimmobrunfeldt.github.io/progressbar.js/#examples).

## Summary

Styling HTML forms presents some challenges; there are however ways to get around many of them. There are no clean, universal solutions, but modern browsers offer new possibilities. For now, the best solution is to learn more about how different browsers support CSS when applied to HTML form controls.

In the next article, we will explore creating [fully-customized `<select>` elements](Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) using the dedicated, modern HTML and CSS features available for this purpose.

[MDN PreviousMenuNext — Learn_web_development/Extensions/Forms/Styling_web_forms](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Advanced_form_styling)

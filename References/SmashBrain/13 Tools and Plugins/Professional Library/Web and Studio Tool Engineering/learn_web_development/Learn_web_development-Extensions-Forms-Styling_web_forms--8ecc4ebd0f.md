---
title: MDN — Styling web forms
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Styling_web_forms
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a53997fb7c815c457421cbd572895ae6ed01c54c7c31e38e3c2802f2d61d6af2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2212
---

# MDN — Styling web forms

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [CSS styling basics](Learn_web_development-Core-Styling_basics--fe237d2fbc.md) · [Web fonts](Learn_web_development-Core-Text_styling-Web_fonts--a6cb462abe.md) · [Advanced form styling](Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md) · [Customizable select elements](Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [How to build custom form controls](Learn_web_development-Extensions-Forms-How_to_build_custom_form_c--a240e4c175.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Styling_web_forms) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/styling_web_forms/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/styling_web_forms/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Extensions/Forms/Other_form_controls](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Styling_web_forms)

In the previous few articles, we showed how to create web forms in HTML. Now, we'll show how to style them in [CSS](../web-css/Web-CSS--2f6ea8623d.md).

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        A basic understanding of
        <a href="Learn_web_development-Core-Structuring_content--5f44fc4322.md">HTML</a> and
        <a href="Learn_web_development-Core-Styling_basics--fe237d2fbc.md">CSS Styling basics</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>
        To understand the issues behind styling forms, and learn some of the
        basic styling techniques that will be useful to you.
      </td>
    </tr>
  </tbody>
</table>

## Challenges in styling form widgets

### History

In 1995, [the HTML 2 specification](https://datatracker.ietf.org/doc/html/rfc1866) introduced form controls (a.k.a. "form widgets", or "form elements"). But CSS wasn't released until late 1996, and wasn't supported by most browsers until years afterward; so, in the interim, browsers relied on the underlying operating system to render form widgets.

Even with CSS available, browser vendors were reluctant at first to make form elements stylable, because users were so accustomed to the looks of their respective browsers. But things have changed, and forms widgets are now mostly stylable, with a few exceptions.

### Types of widgets

#### Easy-to-style

1. [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)
2. [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) and [legend](../web-html/Web-HTML-Reference-Elements-legend--d0798a6b1c.md)
3. Single-line text [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)s (e.g., type text, url, email), except for [`<input type="search">`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md).
4. Multi-line [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
5. Buttons (both [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md))
6. [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md)
7. [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md)

#### Harder-to-style

- Checkboxes and radio buttons
- [`<input type="search">`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md)

The article [Advanced form styling](Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md) shows how to style these.

#### Having internals can't be styled in CSS alone

- [`<input type="color">`](../web-html/Web-HTML-Reference-Elements-input-color--1d5881e49e.md)
- Date-related controls such as [`<input type="datetime-local">`](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md)
- [`<input type="range">`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md)
- [`<input type="file">`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md)
  > [!NOTE]
  > The button that opens the file picker can be styled with [::file-selector-button](https://developer.mozilla.org/en-US/docs/Web/CSS/::file-selector-button). The text beside it, which names the selected file, cannot.
- Elements involved in creating dropdown widgets, including [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md), [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md) and [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md).
  > [!NOTE]
  > Some browsers now support [Customizable select elements](Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md), a set of HTML and CSS features that together enable full customization of `<select>` elements and their contents just like any regular DOM elements.
- [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) and [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md)

For example, the date picker calendar, and the button on \<select> that displays an options list when clicked, can't be styled using CSS alone.

The articles [Advanced form styling](Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md) and [How to build custom form controls](Learn_web_development-Extensions-Forms-How_to_build_custom_form_c--a240e4c175.md) describe how to style these.

> [!NOTE]
> Some proprietary CSS pseudo-elements, such as [::-moz-range-track](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-range-track), are capable of styling such internal components, but these aren't consistent across browsers, so aren't very reliable. We will mention these later.

## Styling simple form widgets

The "easy-to-style" widgets in the previous section may be styled using techniques from the articles [Your first form](Learn_web_development-Extensions-Forms-Your_first_form--9e46b7c0ea.md) and [CSS building blocks](Learn_web_development-Core-Styling_basics--fe237d2fbc.md). There are also special selectors — [UI pseudo-classes](Learn_web_development-Extensions-Forms-UI_pseudo-classes--e698237db2.md) — that enable styling based on the current state of the UI.

We'll walk through an example at the end of this article — but first, here are some special aspects of form styling that are worth knowing about.

### Fonts and text

CSS font and text features can be used easily with any widget (and yes, you can use [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) with form widgets). However, browser behavior is often inconsistent. By default, some widgets do not inherit [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family) and [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) from their parents. Many browsers use the system's default appearance instead. To make your forms' appearance consistent with the rest of your content, you can add the following rules to your stylesheet:

```css
button,
input,
select,
textarea {
  font-family: inherit;
  font-size: 100%;
}
```

The [inherit](../web-css/Web-CSS-Reference-Values-inherit--3446314b8e.md) property value causes the property value to match the computed value of the property of its parent element; inheriting the value of the parent.

The screenshots below show the difference. On the left is the default rendering of an `<input type="text">`, `<input type="date">`, [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), `<input type="submit">`, and a `<button>` in Chrome on macOS, with the platform's default font style in use. On the right are the same elements, with our above style rule applied.

[Source image: Form controls with default and inherited font families. By default, some types are serif and others are sans serif. Inheriting should change the fonts of all to the parent's font family - in this case a paragraph. Oddly, input of type submit does not inherit from the parent paragraph.](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Styling_web_forms/forms_fontfamily.png)

The defaults differed in a number of ways. Inheriting should change their fonts to that of the parent's font family — in this case, the default serif font of the parent container. They all do, with a strange exception — `<input type="submit">` does not inherit from the parent paragraph in Chrome. Rather, it uses the [font-family: system-ui](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family#Values). This is another reason to use `<button>` elements over their equivalent input types!

There's a lot of debate as to whether forms look better using the system default styles, or customized styles designed to match your content. This decision is yours to make, as the designer of your site, or web application.

### Box sizing

All text fields have complete support for every property related to the CSS box model, such as [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md), [padding](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md), [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md), and [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md). As before, however, browsers rely on the system default styles when displaying these widgets. It's up to you to define how you wish to blend them into your content. If you want to keep the native look and feel of the widgets, you'll face a little difficulty if you want to give them a consistent size.

**This is because each widget has its own rules for border, padding, and margin.** To give the same size to several different widgets, you can use the [box-sizing](../web-css/Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md) property along with some consistent values for other properties:

```css
input,
textarea,
select,
button {
  width: 150px;
  padding: 0;
  margin: 0;
  box-sizing: border-box;
}
```

In the screenshot below, the left column shows the default rendering of an `<input type="radio">`, `<input type="checkbox">`, `<input type="range">`, `<input type="text">`, `<input type="date">`, [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), `<input type="submit">`, and [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md). The right column on the other hand shows the same elements with our above rule applied to them. Notice how this lets us ensure that all of the elements occupy the same amount of space, despite the platform's default rules for each kind of widget.

[Source image: box model properties effect most input types.](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Styling_web_forms/boxmodel_formcontrols1.png)

What may not be apparent via the screenshot is that the radio and checkbox controls still look the same, but they are centered in the 150px of horizontal space provided by the [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) property. Other browsers may not center the widgets, but they do adhere to the space allotted.

### Legend placement

The [legend](../web-html/Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element is okay to style, but it can be a bit tricky to control the placement of it. By default, it is always positioned over the top border of its [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) parent, near the top left corner. To position it somewhere else, for example inside the fieldset somewhere, or near the bottom left corner, you need to rely on the positioning.

Take the following example:

```html hidden live-sample___positioned-legend
<form>
  <fieldset>
    <legend>Choose all the vegetables you like to eat</legend>
    <ul>
      <li>
        <label for="carrots">Carrots</label>
        <input
          type="checkbox"
          checked
          id="carrots"
          name="carrots"
          value="carrots" />
      </li>
      <li>
        <label for="peas">Peas</label>
        <input type="checkbox" id="peas" name="peas" value="peas" />
      </li>
      <li>
        <label for="cabbage">Cabbage</label>
        <input type="checkbox" id="cabbage" name="cabbage" value="cabbage" />
      </li>
      <li>
        <label for="cauliflower">Cauliflower</label>
        <input
          type="checkbox"
          id="cauliflower"
          name="cauliflower"
          value="cauliflower" />
      </li>
      <li>
        <label for="broccoli">Broccoli</label>
        <input type="checkbox" id="broccoli" name="broccoli" value="broccoli" />
      </li>
    </ul>
  </fieldset>
  <fieldset>
    <legend>What is your favorite meal?</legend>
    <ul>
      <li>
        <label for="soup">Soup</label>
        <input type="radio" checked id="soup" name="meal" value="soup" />
      </li>
      <li>
        <label for="curry">Curry</label>
        <input type="radio" id="curry" name="meal" value="curry" />
      </li>
      <li>
        <label for="pizza">Pizza</label>
        <input type="radio" id="pizza" name="meal" value="pizza" />
      </li>
      <li>
        <label for="tacos">Tacos</label>
        <input type="radio" id="tacos" name="meal" value="tacos" />
      </li>
      <li>
        <label for="bolognese">Bolognese</label>
        <input type="radio" id="bolognese" name="meal" value="bolognese" />
      </li>
    </ul>
  </fieldset>
</form>
```

```css hidden live-sample___positioned-legend
form {
  width: 500px;
  margin: 0 auto;
}

fieldset {
  position: relative;
  margin-bottom: 20px;
}

legend {
  position: absolute;
  color: white;
  background-color: black;
  padding: 3px;
  bottom: 0;
  right: 0;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Styling_web_forms)

To position the legend in this manner, we used the following CSS (other declarations removed for brevity):

```css
fieldset {
  position: relative;
}

legend {
  position: absolute;
  bottom: 0;
  right: 0;
}
```

The `<fieldset>` needs to be positioned too, so that the `<legend>` is positioned relative to it (otherwise the `<legend>` would be positioned relative to the `<body>`).

The [legend](../web-html/Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element is very important for accessibility — it will be spoken by assistive technologies as part of the label of each form element inside the fieldset — but using a technique like the one above is fine. The legend contents will still be spoken in the same way; it is just the visual position that has changed.

> [!NOTE]
> You could also use the [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property to help you with positioning your `<legend>`. However, when you position it with for example a `transform: translateY();`, it moves but leaves an ugly gap in the `<fieldset>` border, which is not easy to get rid of.

## A specific styling example

Let's look at a concrete example of how to style an HTML form. We will build a fancy-looking "postcard" contact form; [see here for the finished version](https://mdn.github.io/learning-area/html/forms/postcard-example/).

If you want to follow along with this example, make a local copy of our [postcard-start.html file](https://github.com/mdn/learning-area/blob/main/html/forms/postcard-example/postcard-start.html), and follow the below instructions.

### The HTML

The HTML is only slightly more involved than the example we used in [Your first form](Learn_web_development-Extensions-Forms-Your_first_form--9e46b7c0ea.md); it just has a few extra IDs and a heading.

```html
<form>
  <h1>to: Mozilla</h1>

  <div id="from">
    <label for="name">from:</label>
    <input type="text" id="name" name="user_name" />
  </div>

  <div id="reply">
    <label for="mail">reply:</label>
    <input type="email" id="mail" name="user_email" />
  </div>

  <div id="message">
    <label for="msg">Your message:</label>
    <textarea id="msg" name="user_message"></textarea>
  </div>

  <div class="button">
    <button type="submit">Send your message</button>
  </div>
</form>
```

Add the above code into the body of your HTML.

### Organizing your assets

This is where the fun begins! Before we start coding, we need three additional assets:

1. [The postcard background](https://github.com/mdn/learning-area/blob/main/html/forms/postcard-example/background.jpg) — download this image and save it in the same directory as your working HTML file.
2. A typewriter font: [The "Veteran Typewriter" font from dafont.com](https://www.dafont.com/veteran-typewriter.font) — download the ZIP file, extract it, and copy the TTF file into the same directory as above.
3. A hand-drawn font: [The "Journal" font from dafont.com](https://www.dafont.com/journal.font) — download the ZIP file, extract it, and copy the TTF file into the same directory as above.

Your fonts need some more processing before you start:

1. Go to the [Transfonter Webfont generator](https://transfonter.org/).
2. Press the "Add fonts" button and upload both your TTF files.
3. Once they are uploaded, press the "Convert" button to generate a webfont kit.
4. Download the kit to your computer using the "Download" link.
5. Unzip the provided zip file.
6. Inside the unzipped contents you will find some font files (at the time of writing, two `.woff` files and two `.woff2` files; they might vary in the future.) Copy these files into a directory called `fonts` inside the same directory as before. We are using two different files for each font to maximize browser compatibility; see our [Web fonts](Learn_web_development-Core-Text_styling-Web_fonts--a6cb462abe.md) article for a lot more information.

### The CSS

Now we can dig into the CSS for the example. Add all the code blocks shown below inside the provided [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element, one after another.

#### Overall layout

First, we prepare by defining our [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) rules, and all the basic styles set on the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) and [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) elements.

Find the `@font-face` blocks inside your downloaded webfont kit, in the `stylesheet.css` file and replace the below `@font-face` blocks with them. Update the paths to the font files, and make sure the Journal and Veteran Typewriter `font-family` names are set to `handwriting` and `typewriter`, respectively. Your Transfonter output may be slightly different from ours, but that's OK, as long as you make the requested changes.

```css
@font-face {
  font-family: "handwriting";
  src:
    url("fonts/Journal.woff2") format("woff2"),
    url("fonts/Journal.woff") format("woff");
  font-weight: normal;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: "typewriter";
  src:
    url("fonts/VeteranTypewriter.woff2") format("woff2"),
    url("fonts/VeteranTypewriter.woff") format("woff");
  font-weight: normal;
  font-style: normal;
  font-display: swap;
}

body {
  font: 1.3rem sans-serif;
  padding: 0.5em;
  margin: 0;
  background: #222222;
}

form {
  position: relative;
  width: 740px;
  height: 498px;
  margin: 0 auto;
  padding: 1em;
  box-sizing: border-box;
  background: white url("background.jpg");

  /* we create our grid */
  display: grid;
  gap: 20px;
  grid-template-columns: repeat(2, 1fr);
  grid-template-rows: 10em 1em 1em 1em;
}
```

Notice that we've used some [CSS grid](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) and [Flexbox](../web-css/Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) to lay out the form. Using this we can easily position our elements, including the title and all the form elements:

```css
h1 {
  font:
    1em "typewriter",
    monospace;
  align-self: end;
}

#message {
  grid-row: 1 / 5;
}

#from,
#reply {
  display: flex;
}
```

#### Labels and controls

Now we can start working on the form elements themselves. First, let's ensure that the [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md)s are given the right font:

```css
label {
  font:
    0.8em "typewriter",
    sans-serif;
}
```

The text fields require some common rules. In other words, we remove their [borders](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md) and [backgrounds](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md), and redefine their [padding](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md) and [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md):

```css
input,
textarea {
  font:
    1.4em/1.5em "handwriting",
    cursive,
    sans-serif;
  border: none;
  padding: 0 10px;
  margin: 0;
  width: 80%;
  background: none;
}
```

When one of these fields gains focus, we highlight them with a light gray, transparent, background (it is always important to have focus style, for usability and keyboard accessibility):

```css
input:focus,
textarea:focus {
  background: rgb(0 0 0 / 10%);
  border-radius: 5px;
}
```

Now that our text fields are complete, we need to adjust the display of the single and multiple-line text fields to match, since they won't typically look the same using the defaults.

#### Tweaking the text areas

[textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements default to being rendered as an inline-block element. The two important things here are the [resize](../web-css/Web-CSS-Reference-Properties-resize--3ee7927915.md) and [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) properties. While our design is a fixed-size design, and we could use the `resize` property to prevent users from resizing our multi-line text field, it is best to not prevent users from resizing a textarea if they so choose. The [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) property is used to make the field render more consistently across browsers. Some browsers default to the value `auto`, while some default to the value `scroll`. In our case, it's better to be sure everyone will use `auto`:

```css
textarea {
  display: block;

  padding: 10px;
  margin: 10px 0 0 -10px;
  width: 100%;
  height: 90%;

  border-right: 1px solid;

  /* resize  : none; */
  overflow: auto;
}
```

#### Styling the submit button

The [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element is really convenient to style with CSS; you can do whatever you want, even using [pseudo-elements](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md):

```css
button {
  padding: 5px;
  font: bold 0.6em sans-serif;
  border: 2px solid #333333;
  border-radius: 5px;
  background: none;
  cursor: pointer;
  transform: rotate(-1.5deg);
}

button::after {
  content: " >>>";
}

button:hover,
button:focus {
  background: black;
  color: white;
}
```

### The final result

And voilà! Your form should now look something like this:

[Source image: The final look and layout of the form after applying all styling and tweaking to it as described above](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Styling_web_forms/updated-form-screenshot.jpg)

> [!NOTE]
> If your example does not work quite as you expected and you want to check it against our version, you can find it on GitHub — see it [running live](https://mdn.github.io/learning-area/html/forms/postcard-example/) (also see [the source code](https://github.com/mdn/learning-area/tree/main/html/forms/postcard-example)).

## Summary

As you can see, as long as we want to build forms with just text fields and buttons, it's easy to style them using CSS. [In the next article](Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md), we will see how to handle form widgets which fall into the "bad" and "ugly" categories.

[MDN PreviousMenuNext — Learn_web_development/Extensions/Forms/Other_form_controls](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Styling_web_forms)

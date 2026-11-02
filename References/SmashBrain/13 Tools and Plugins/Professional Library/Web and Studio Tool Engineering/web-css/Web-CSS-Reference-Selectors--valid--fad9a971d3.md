---
title: MDN — `:valid` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:valid
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f30d8860c1aa96960601e9c78ed92cb377f50991b73bc435a0915183590bcb21
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 344
---

# MDN — `:valid` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState](../web-api/Web-API-ValidityState--8e18cc259e.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`:invalid` CSS pseudo-class](Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [`:optional` CSS pseudo-class](Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:valid) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_valid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_valid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.valid`

## Reference text

The **`:valid`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) represents any [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) or other [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element whose contents [validate](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) successfully. This allows you to easily make valid fields adopt an appearance that helps the user confirm that their data is formatted properly.

[MDN InteractiveExample — CSS Demo: :valid](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:valid)

```css interactive-example
label {
  display: block;
  margin-top: 1em;
}

input:valid {
  background-color: ivory;
  border: none;
  outline: 2px solid deepskyblue;
  border-radius: 5px;
  accent-color: gold;
}
```

```html interactive-example
<label for="email">Email Address:</label>
<input id="email" name="email" type="email" value="na@me@example.com" />

<label for="secret">Secret Code: (lower case letters)</label>
<input id="secret" name="secret" type="text" value="test" pattern="[a-z]+" />

<label for="age">Your age: (18+)</label>
<input id="age" name="age" type="number" value="5" min="18" />

<label
  ><input name="tos" type="checkbox" required checked /> - Do you agree to
  ToS?</label
>
```

## Syntax

```css
:valid {
  /* ... */
}
```

## Accessibility

The color green is commonly used to indicate valid input. People who have certain types of color blindness will be unable to determine the input's state unless it is accompanied by an additional indicator that does not rely on color to convey meaning. Typically, descriptive text and/or an icon are used.

- [MDN Understanding WCAG, Guideline 1.4 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.4.1 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-without-color.html)

## Examples

### Indicating valid and invalid form fields

In this example, we include extra `<span>` elements to generate content that indicates valid or invalid data:

```html
<fieldset>
  <legend>Contact information</legend>
  <p>Required fields are labeled with "required".</p>
  <div>
    <label for="fname">First name: </label>
    <input id="fname" name="fname" type="text" required />
    <span></span>
  </div>
  <div>
    <label for="lname">Last name: </label>
    <input id="lname" name="lname" type="text" required />
    <span></span>
  </div>
  <div>
    <label for="email"> Email address (include if you want a response): </label>
    <input id="email" name="email" type="email" />
    <span></span>
  </div>
</fieldset>
```

To provide these indicators, we use the following CSS:

```css hidden
body {
  font-family: sans-serif;
  margin: 20px auto;
  max-width: 460px;
}

fieldset {
  padding: 10px 30px 0;
}

legend {
  color: white;
  background: black;
  padding: 5px 10px;
}

fieldset > div {
  margin-bottom: 20px;
  display: flex;
  flex-flow: row wrap;
}

label,
input {
  display: block;
  font-family: inherit;
  margin: 0;
  box-sizing: border-box;
  width: 100%;
  padding: 5px;
  height: 30px;
}

input {
  box-shadow: inset 1px 1px 3px #cccccc;
  border-radius: 5px;
}

input:hover,
input:focus {
  background-color: #eeeeee;
}

input:required + span::after {
  font-size: 0.7rem;
  position: absolute;
  content: "required";
  color: white;
  background-color: black;
  padding: 5px 10px;
  top: -26px;
  left: -70px;
}
```

```css
input + span {
  position: relative;
}

input + span::before {
  position: absolute;
  right: -20px;
  top: 5px;
}

input:invalid {
  border: 2px solid red;
}

input:invalid + span::before {
  content: "✖";
  color: red;
}

input:valid + span::before {
  content: "✓";
  color: green;
}
```

We set the `<span>`s to `position: relative` so that we can position the generated content relative to them. We then absolutely position different generated content depending on whether the form's data is valid or invalid — a green check or a red cross, respectively. To add a bit of extra urgency to the invalid data, we've also given the inputs a thick red border when invalid.

> [!NOTE]
> We've used `::before` to add these labels, as we were already using `::after` for the "required" labels.

You can try it below:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:valid)

Notice how the required text inputs are invalid when empty, but valid when they have something filled in. The email input on the other hand is valid when empty, as it is not required, but invalid when it contains something that is not a proper email address.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:valid)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:valid)

## See also

- Other validation-related pseudo-classes: [:required](Web-CSS-Reference-Selectors--required--e7e4df0149.md), [:optional](Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md), [:invalid](Web-CSS-Reference-Selectors--invalid--297d200ea7.md)
- [Form data validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- Accessing the [validity state](../web-api/Web-API-ValidityState--8e18cc259e.md) from JavaScript

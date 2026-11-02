---
title: MDN — `:invalid` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:invalid
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f3dff90f09973420f11a79255f0234d19927f4be3916440f89980d95e17f21f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 331
---

# MDN — `:invalid` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState](../web-api/Web-API-ValidityState--8e18cc259e.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`box-shadow` CSS property](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) · [`:optional` CSS pseudo-class](Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:invalid) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_invalid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_invalid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.invalid`

## Reference text

The **`:invalid`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) represents any [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md), [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md), [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) or other [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element whose contents fail to [validate](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md).

This pseudo-class is useful for highlighting field errors for the user.

[MDN InteractiveExample — CSS Demo: :invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:invalid)

```css interactive-example
label {
  display: block;
  margin-top: 1em;
}

input:invalid {
  background-color: ivory;
  border: none;
  outline: 2px solid red;
  border-radius: 5px;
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
:invalid {
  /* ... */
}
```

## Accessibility

The color red is commonly used to indicate invalid input. People who have certain types of color blindness will be unable to determine the input's state unless it is accompanied by an additional indicator that does not rely on color to convey meaning. Typically, descriptive text and/or an icon are used.

- [MDN Understanding WCAG, Guideline 1.4 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.4.1 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-without-color.html)

## Examples

### Coloring elements to show validation

#### HTML

```html
<form>
  <div class="field">
    <label for="url_input">Enter a URL:</label>
    <input type="url" id="url_input" />
  </div>

  <div class="field">
    <label for="email_input">Enter an email address:</label>
    <input type="email" id="email_input" required />
  </div>
</form>
```

#### CSS

```css
label {
  display: block;
  margin: 1px;
  padding: 1px;
}

.field {
  margin: 1px;
  padding: 1px;
}

input:invalid {
  background-color: #ffdddd;
}

form:invalid {
  border: 5px solid #ffdddd;
}

input:valid {
  background-color: #ddffdd;
}

form:valid {
  border: 5px solid #ddffdd;
}

input:required {
  border-color: maroon;
  border-width: 3px;
}

input:required:invalid {
  border-color: #c00000;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:invalid)

### Showing sections in stages

In this example we use `:invalid` along with `~`, the [subsequent-sibling combinator](Web-CSS-Reference-Selectors-Subsequent-sibling_combinator--f76bfa303c.md), to make a form appear in stages, so the form initially shows the first item to complete, and when the user completes each item the form displays the next one. When the whole form is complete the user can submit it.

#### HTML

```html
<form>
  <fieldset>
    <legend>Personal Information</legend>
    <label for="form-name">Name</label><br />
    <input type="text" name="name" id="form-name" required />
  </fieldset>

  <fieldset>
    <legend>Contact Information</legend>
    <label for="form-email">Email Address</label><br />
    <input type="email" name="email" id="form-email" required />
  </fieldset>

  <fieldset>
    <legend>Message</legend>
    <label for="form-message">Message</label><br />
    <textarea name="message" id="form-message" required></textarea>
  </fieldset>

  <button type="submit" name="send">Submit</button>
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

#### CSS

```css
/* Hide the fieldset after an invalid fieldset */
fieldset:invalid ~ fieldset {
  display: none;
}

/* Dim and disable the button while the form is invalid */
form:invalid button {
  opacity: 0.3;
  pointer-events: none;
}

input,
textarea {
  box-sizing: border-box;
  width: 100%;
  font-family: monospace;
  padding: 0.25em 0.5em;
}

button {
  width: 100%;
  border: thin solid darkgrey;
  font-size: 1.25em;
  background-color: darkgrey;
  color: white;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:invalid)

## Notes

### Radio buttons

If any one of the radio buttons in a group is `required`, the `:invalid` pseudo-class is applied to all of them if none of the buttons in the group is selected. (Grouped radio buttons share the same value for their `name` attribute.)

### Gecko defaults

By default, Gecko does not apply a style to the `:invalid` pseudo-class. However, it does apply a style (a red "glow" using the [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) property) to the [:user-invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid) pseudo-class, which applies in a subset of cases for `:invalid`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:invalid)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:invalid)

## See also

- Other validation-related pseudo-classes: [:required](Web-CSS-Reference-Selectors--required--e7e4df0149.md), [:optional](Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md), [:valid](Web-CSS-Reference-Selectors--valid--fad9a971d3.md)
- Related Mozilla pseudo-classes: [:user-invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid), [:-moz-submit-invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-submit-invalid)
- [Form data validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- Accessing the [validity state](../web-api/Web-API-ValidityState--8e18cc259e.md) from JavaScript

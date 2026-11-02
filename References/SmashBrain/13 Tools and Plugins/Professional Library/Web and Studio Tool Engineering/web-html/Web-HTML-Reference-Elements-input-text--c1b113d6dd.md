---
title: MDN — `<input type="text">` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/text
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7c13142d571b69c301c56d2fc9ee56fccb3e6e1feddfa674d4db0007e475fbe3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2234
---

# MDN — `<input type="text">` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [How to structure a web form](../learn_web_development/Learn_web_development-Extensions-Forms-How_to_structure_a_web_for--78bab7b535.md) · [Your first form](../learn_web_development/Learn_web_development-Extensions-Forms-Your_first_form--9e46b7c0ea.md) · [Element: input event](../web-api/Web-API-Element-input_event--250b05ab6d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/text) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/text/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/text/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.input.type_text`

## Reference text

[input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements of type **`text`** create basic single-line text fields.

[MDN InteractiveExample — HTML Demo: &lt;input type=&quot;text&quot;&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/text)

```html interactive-example
<label for="name">Name (4 to 8 characters):</label>

<input
  type="text"
  id="name"
  name="name"
  required
  minlength="4"
  maxlength="8"
  size="10" />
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

The [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute is a string that contains the current value of the text entered into the text field. You can retrieve this using the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) `value` property in JavaScript.

```js
let theText = myTextInput.value;
```

If no validation constraints are in place for the input (see [Validation](#validation) for more details), the value may be an empty string (`""`).

## Additional attributes

In addition to the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) and the attributes that operate on all [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements regardless of their type, text inputs support the following attributes.

### `list`

The values of the list attribute is the [id](https://developer.mozilla.org/en-US/docs/Web/API/Element/id) of a [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) element located in the same document. The [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) provides a list of predefined values to suggest to the user for this input. Any values in the list that are not compatible with the [`type`](Web-HTML-Reference-Elements-input--468e218f3a.md) are not included in the suggested options. The values provided are suggestions, not requirements: users can select from this predefined list or provide a different value.

### `maxlength`

The maximum string length (measured in [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md)) that the user can enter into the `text` input. This must be an integer value of 0 or higher. If no `maxlength` is specified, or an invalid value is specified, the `text` input has no maximum length. This value must also be greater than or equal to the value of `minlength`.

The input will fail [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md) if the length of the text value of the field is greater than `maxlength` [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md) long. Constraint validation is only applied when the value is changed by the user.

### `minlength`

The minimum string length (measured in [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md)) that the user can enter into the `text` input. This must be a non-negative integer value smaller than or equal to the value specified by `maxlength`. If no `minlength` is specified, or an invalid value is specified, the `text` input has no minimum length.

The input will fail [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md) if the length of the text entered into the field is fewer than `minlength` [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md) long. Constraint validation is only applied when the value is changed by the user.

### `pattern`

The `pattern` attribute, when specified, is a regular expression that the input's [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) must match for the value to pass [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md). It must be a valid JavaScript regular expression, as used by the [RegExp](../web-javascript/Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) type, and as documented in our [guide on regular expressions](../web-javascript/Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md); the `'u'` flag is specified when compiling the regular expression so that the pattern is treated as a sequence of Unicode code points, instead of as [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII). No forward slashes should be specified around the pattern text.

If the specified pattern is not specified or is invalid, no regular expression is applied and this attribute is ignored completely.

> [!NOTE]
> Use the [`title`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute to specify text that most browsers will display as a tooltip to explain what the requirements are to match the pattern. You should also include other explanatory text nearby.

See [Specifying a pattern](#specifying_a_pattern) for further details and an example.

### `placeholder`

The `placeholder` attribute is a string that provides a brief hint to the user as to what kind of information is expected in the field. It should be a word or short phrase that demonstrates the expected type of data, rather than an explanatory message. The text _must not_ include carriage returns or line feeds.

If the control's content has one directionality ([LTR](https://developer.mozilla.org/en-US/docs/Glossary/LTR) or [RTL](https://developer.mozilla.org/en-US/docs/Glossary/RTL)) but needs to present the placeholder in the opposite directionality, you can use Unicode bidirectional algorithm formatting characters to override directionality within the placeholder; see [How to use Unicode controls for bidi text](https://www.w3.org/International/questions/qa-bidi-unicode-controls) for more information.

> [!NOTE]
> Avoid using the `placeholder` attribute if you can. It is not as semantically useful as other ways to explain your form, and can cause unexpected technical issues with your content. See [`<input>` accessibility concerns](Web-HTML-Reference-Elements-input--468e218f3a.md) for more information.

### `readonly`

A Boolean attribute which, if present, means this field cannot be edited by the user. Its `value` can, however, still be changed by JavaScript code directly setting the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) `value` property.

> [!NOTE]
> Because a read-only field cannot have a value, `required` does not have any effect on inputs with the `readonly` attribute also specified.

### `size`

The `size` attribute is a numeric value indicating how many characters wide the input field should be. The value must be a number greater than zero, and the default value is 20. Since character widths vary, this may or may not be exact and should not be relied upon to be so; the resulting input may be narrower or wider than the specified number of characters, depending on the characters and the font ([font](../web-css/Web-CSS-Reference-Properties-font--e07e78ca0d.md) settings in use).

This does _not_ set a limit on how many characters the user can enter into the field. It only specifies approximately how many can be seen at a time. To set an upper limit on the length of the input data, use the [`maxlength`](#maxlength) attribute.

### `spellcheck`

The [`spellcheck`](Web-HTML-Reference-Global_attributes-spellcheck--d42e0e4764.md) global attribute is used to indicate whether to enable spell-checking for an element. It can be used on any editable content, but here we consider specifics related to the use of `spellcheck` on [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements. The permitted values for `spellcheck` are:

- `false`
  - : Disable spell-checking for this element.
- `true`
  - : Enable spell-checking for this element.
- `""` (empty string) or no value
  - : Follow the element's default behavior for spell-checking. This may be based upon a parent's `spellcheck` setting or other factors.

An input field can have spell-checking enabled if it doesn't have the [readonly](#readonly) attribute set and is not disabled.

The value returned by reading `spellcheck` may not reflect the actual state of spell-checking within a control, if the [user agent's](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) preferences override the setting.

## Using text inputs

`<input>` elements of type `text` create basic, single-line inputs. You should use them anywhere you want the user to enter a single-line value and there isn't a more specific input type available for collecting that value (for example, if it's a [date](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), [URL](Web-HTML-Reference-Elements-input-url--05e02f204a.md), [email](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md), or [search term](Web-HTML-Reference-Elements-input-search--99eaf97e4b.md), you've got better options available).

### Basic example

```html
<div>
  <label for="uname">Choose a username: </label>
  <input type="text" id="uname" name="name" />
</div>
```

This renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/text)

If this input is included in a form and submitted, the data name/value pair sent to the server will be `name=Chris` (if "Chris" was entered as the input value before submission). You must remember to include [`name`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute on the [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element, otherwise the text field's value won't be included with the submitted data.

### Setting placeholders

You can provide a useful placeholder inside your text input that can provide a hint as to what to enter by including using the [`placeholder`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute. Look at the following example:

```html
<div>
  <label for="uname">Choose a username: </label>
  <input
    type="text"
    id="uname"
    name="name"
    placeholder="Lower case, all one word" />
</div>
```

You can see how the placeholder is rendered below:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/text)

The placeholder is typically rendered in a lighter color than the element's foreground color, and automatically vanishes when the user begins to enter text into the field (or whenever the field has a value set programmatically by setting its `value` attribute).

### Physical input element size

The physical size of the input box can be controlled using the [`size`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute. With it, you can specify the number of characters the text input can display at a time. This affects the width of the element, letting you specify the width in terms of characters rather than pixels. In this example, for instance, the input is 30 characters wide:

```html
<div>
  <label for="uname">Choose a username: </label>
  <input
    type="text"
    id="uname"
    name="name"
    placeholder="Lower case, all one word"
    size="30" />
</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/text)

## Validation

`<input>` elements of type `text` have no automatic validation applied to them (since a basic text input needs to be capable of accepting any arbitrary string), but there are some client-side validation options available, which we'll discuss below.

> [!NOTE]
> HTML form validation is _not_ a substitute for server-scripts that ensure the entered data is in the proper format. It's far too easy for someone to make adjustments to the HTML that allow them to bypass the validation, or to remove it entirely. It's also possible for someone to bypass your HTML entirely and submit the data directly to your server. If your server-side code fails to validate the data it receives, disaster could strike when improperly-formatted data (or data which is too large, is of the wrong type, and so forth) is entered into your database.

### A note on styling

There are useful pseudo-classes available for styling form elements to help the user see when their values are valid or invalid. These are [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) and [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md). In this section, we'll use the following CSS, which will place a check (tick) mark next to inputs containing valid values, and a cross (X) next to inputs containing invalid values.

```css
div {
  margin-bottom: 10px;
  position: relative;
}

input + span {
  padding-right: 30px;
}

input:invalid + span::after {
  position: absolute;
  content: "✖";
  padding-left: 5px;
}

input:valid + span::after {
  position: absolute;
  content: "✓";
  padding-left: 5px;
}
```

The technique also requires a [span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element to be placed after the form element, which acts as a holder for the icons. This was necessary because some input types on some browsers don't display icons placed directly after them very well.

### Making input required

You can use the [`required`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute as an easy way of making entering a value required before form submission is allowed:

```html
<form>
  <div>
    <label for="uname">Choose a username: </label>
    <input type="text" id="uname" name="name" required />
    <span class="validity"></span>
  </div>
  <div>
    <button>Submit</button>
  </div>
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

```css hidden
div {
  margin-bottom: 10px;
  position: relative;
}
input + span {
  padding-right: 30px;
}
input:invalid + span::after {
  position: absolute;
  content: "✖";
  padding-left: 5px;
}
input:valid + span::after {
  position: absolute;
  content: "✓";
  padding-left: 5px;
}
```

This renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/text)

If you try to submit the form with no username entered into it, the browser will show an error message.

### Input value length

You can specify a minimum length (in characters) for the entered value using the [`minlength`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute; similarly, use [`maxlength`](Web-HTML-Reference-Elements-input--468e218f3a.md) to set the maximum length of the entered value, in characters.

The example below requires that the entered value be 4–8 characters in length.

```html
<form>
  <div>
    <label for="uname">Choose a username: </label>
    <input
      type="text"
      id="uname"
      name="name"
      required
      size="10"
      placeholder="Username"
      minlength="4"
      maxlength="8" />
    <span class="validity"></span>
  </div>
  <div>
    <button>Submit</button>
  </div>
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

```css hidden
div {
  margin-bottom: 10px;
  position: relative;
}
input + span {
  padding-right: 30px;
}
input:invalid + span::after {
  position: absolute;
  content: "✖";
  padding-left: 5px;
}
input:valid + span::after {
  position: absolute;
  content: "✓";
  padding-left: 5px;
}
```

This renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/text)

If you try to submit the form with less than 4 characters, you'll be given an appropriate error message (which differs between browsers). If you try to enter more than 8 characters, the browser won't let you.

> [!NOTE]
> If you specify a `minlength` but do not specify `required`, the input is considered valid, since the user is not required to specify a value.

### Specifying a pattern

You can use the [`pattern`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute to specify a regular expression that the inputted value must match in order to be considered valid (see [Validating against a regular expression](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) for a crash course on using regular expressions to validate inputs).

The example below restricts the value to 4-8 characters and requires that it contain only lower-case letters.

```html
<form>
  <div>
    <label for="uname">Choose a username: </label>
    <input
      type="text"
      id="uname"
      name="name"
      required
      size="45"
      pattern="[a-z]{4,8}" />
    <span class="validity"></span>
    <p>Usernames must be lowercase and 4-8 characters in length.</p>
  </div>
  <div>
    <button>Submit</button>
  </div>
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

```css hidden
div {
  margin-bottom: 10px;
  position: relative;
}

p {
  font-size: 80%;
  color: #999999;
}

input + span {
  padding-right: 30px;
}

input:invalid + span::after {
  position: absolute;
  content: "✖";
  padding-left: 5px;
}

input:valid + span::after {
  position: absolute;
  content: "✓";
  padding-left: 5px;
}
```

This renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/text)

## Examples

You can see good examples of text inputs used in context in our [Your first HTML form](../learn_web_development/Learn_web_development-Extensions-Forms-Your_first_form--9e46b7c0ea.md) and [How to structure an HTML form](../learn_web_development/Learn_web_development-Extensions-Forms-How_to_structure_a_web_for--78bab7b535.md) articles.

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <td><strong><a href="#value">Value</a></strong></td>
      <td>
        A string representing the text contained in
        the text field.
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
      <td><strong>Supported Common Attributes</strong></td>
      <td>
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>autocomplete</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>list</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>maxlength</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>minlength</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>pattern</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>placeholder</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>readonly</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>required</code></a> and
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>size</code></a>
      </td>
    </tr>
    <tr>
      <td><strong>IDL attributes</strong></td>
      <td><a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>list</code></a>, <code>value</code></td>
    </tr>
    <tr>
      <td><strong>DOM interface</strong></td>
      <td><p>[HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md)</p></td>
    </tr>
    <tr>
      <td><strong>Implicit ARIA Role</strong></td>
      <td>
        with no <code>list</code> attribute:
        <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md">textbox</a></code><br />
        with <code>list</code> attribute: <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md">combobox</a></code>
      </td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/text)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/text)

## See also

- [HTML Forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md)
- [input](Web-HTML-Reference-Elements-input--468e218f3a.md) and the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) interface it's based upon.
- [`<input type="search">`](Web-HTML-Reference-Elements-input-search--99eaf97e4b.md)
- [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md): Multi-line text input

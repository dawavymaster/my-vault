---
title: MDN — `<input type="password">` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 301e5d4f5a2c53ac580d0753f57763bbb8a18dbca10034dec1703fd9a0b6161c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2363
---

# MDN — `<input type="password">` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md) · [Element: input event](../web-api/Web-API-Element-input_event--250b05ab6d.md) · [HTMLElement: change event](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: selectionDirection property](../web-api/Web-API-HTMLInputElement-selectionDirection--e99af37dd6.md) · [HTMLInputElement: selectionEnd property](../web-api/Web-API-HTMLInputElement-selectionEnd--2c0e0bb21a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/password/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/password/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.input.type_password`

## Reference text

`<input>` elements of type **`password`** provide a way for the user to securely enter a password.

The element is presented as a one-line plain text editor control in which the text is obscured so that it cannot be read, usually by replacing each character with a symbol such as the asterisk ("\*") or a dot ("•").
This character will vary depending on the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) and operating system.

[MDN InteractiveExample — HTML Demo: &lt;input type=&quot;password&quot;&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password)

```html interactive-example
<div>
  <label for="username">Username:</label>
  <input type="text" id="username" name="username" />
</div>

<div>
  <label for="pass">Password (8 characters minimum):</label>
  <input type="password" id="pass" name="password" minlength="8" required />
</div>

<input type="submit" value="Sign in" />
```

```css interactive-example
label {
  display: block;
}

input[type="submit"],
label {
  margin-top: 1rem;
}
```

## Value

The [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute contains a string whose value is the current contents of the text editing control being used to enter the password. If the user hasn't entered anything yet, this value is an empty string (`""`). If the [`required`](Web-HTML-Reference-Elements-input--468e218f3a.md) property is specified, then the password edit box must contain a value other than an empty string to be valid.

If the [`pattern`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute is specified, the content of a `password` control is only considered valid if the value passes validation; see [Validation](#validation) for more information.

> [!NOTE]
> The line feed (U+000A) and carriage return (U+000D) characters are not permitted in a `password` value. When setting the value of a password control, line feed and carriage return characters are stripped out of the value.

## Additional attributes

In addition to the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md), and the attributes that operate on all [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements regardless of their type, password field inputs support the following attributes.

> [!NOTE]
> The [`autocorrect`](Web-HTML-Reference-Global_attributes-autocorrect--fae471d592.md) global attribute can be added to password inputs, but the stored state is always `off`.

### maxlength

The maximum string length (measured in [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md)) that the user can enter into the password field. This must be an integer value of 0 or higher. If no `maxlength` is specified, or an invalid value is specified, the password field has no maximum length. This value must also be greater than or equal to the value of `minlength`.

The input will fail [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md) if the length of the text entered into the field is greater than `maxlength` [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md) long. Constraint validation is only applied when the value is changed by the user.

### minlength

The minimum string length (measured in [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md)) that the user can enter into the password entry field. This must be a non-negative integer value smaller than or equal to the value specified by `maxlength`. If no `minlength` is specified, or an invalid value is specified, the password input has no minimum length.

The input will fail [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md) if the length of the text entered into the field is fewer than `minlength` [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md) long. Constraint validation is only applied when the value is changed by the user.

### pattern

The `pattern` attribute, when specified, is a regular expression that the input's [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) must match for the value to pass [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md). It must be a valid JavaScript regular expression, as used by the [RegExp](../web-javascript/Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) type, and as documented in our [guide on regular expressions](../web-javascript/Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md); the `'u'` flag is specified when compiling the regular expression, so that the pattern is treated as a sequence of Unicode code points, instead of as [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII). No forward slashes should be specified around the pattern text.

If the specified pattern is not specified or is invalid, no regular expression is applied and this attribute is ignored completely.

> [!NOTE]
> Use the [`title`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute to specify text that most browsers will display as a tooltip to explain what the requirements are to match the pattern. You should also include other explanatory text nearby.

Use of a pattern is strongly recommended for password inputs, in order to help ensure that valid passwords using a wide assortment of character classes are selected and used by your users. With a pattern, you can mandate case rules, require the use of some number of digits and/or punctuation characters, and so forth. See the section [Validation](#validation) for details and an example.

### placeholder

The `placeholder` attribute is a string that provides a brief hint to the user as to what kind of information is expected in the field. It should be a word or short phrase that demonstrates the expected type of data, rather than an explanatory message. The text _must not_ include carriage returns or line feeds.

If the control's content has one directionality ([LTR](https://developer.mozilla.org/en-US/docs/Glossary/LTR) or [RTL](https://developer.mozilla.org/en-US/docs/Glossary/RTL)) but needs to present the placeholder in the opposite directionality, you can use Unicode bidirectional algorithm formatting characters to override directionality within the placeholder; see [How to use Unicode controls for bidi text](https://www.w3.org/International/questions/qa-bidi-unicode-controls) for more information.

> [!NOTE]
> Avoid using the `placeholder` attribute if you can. It is not as semantically useful as other ways to explain your form, and can cause unexpected technical issues with your content. See [`<input>` labels](Web-HTML-Reference-Elements-input--468e218f3a.md) for more information.

### readonly

A Boolean attribute which, if present, means this field cannot be edited by the user. Its `value` can, however, still be changed from JavaScript code that directly sets the value of the [HTMLInputElement.value](../web-api/Web-API-HTMLInputElement--598ee3757d.md) property.

> [!NOTE]
> Because a read-only field cannot have a value, `required` does not have any effect on inputs with the `readonly` attribute also specified.

### size

The `size` attribute is a numeric value indicating how many characters wide the input field should be. The value must be a number greater than zero, and the default value is 20. Since character widths vary, this may or may not be exact and should not be relied upon to be so; the resulting input may be narrower or wider than the specified number of characters, depending on the characters and the font ([font](../web-css/Web-CSS-Reference-Properties-font--e07e78ca0d.md) settings in use).

This does _not_ set a limit on how many characters the user can enter into the field. It only specifies approximately how many can be seen at a time. To set an upper limit on the length of the input data, use the [`maxlength`](#maxlength) attribute.

## Using password inputs

Password input boxes generally work just like other textual input boxes; the main difference is the obscuring of the content to prevent people near the user from reading the password.

The precise behavior of the entry process may vary from browser to browser.
Some browsers display the typed character for a moment before obscuring it, while others allow the user to toggle the display of plain-text on and off.
Both approaches help a user check that they entered the intended password, which can be particularly difficult on mobile devices.

> [!NOTE]
> Any forms involving sensitive information like passwords (such as login forms) should be served over HTTPS.
> Many browsers now implement mechanisms to warn against insecure login forms.

### A basic password input

Here we see the most basic password input, with a label established using the [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) element.

```html
<label for="userPassword">Password: </label>
<input id="userPassword" type="password" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password)

### Allowing autocomplete

To allow the user's password manager to automatically enter the password, specify the [`autocomplete`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute. For passwords, this should typically be one of the following:

- `on`
  - : Allow the browser or a password manager to automatically fill out the password field. This isn't as informative as using either `current-password` or `new-password`.
- `off`
  - : Don't allow the browser or password manager to automatically fill out the password field. Note that some software ignores this value, since it's typically harmful to users' ability to maintain safe password practices.
- `current-password`
  - : Allow the browser or password manager to enter the current password for the site. This provides more information than `on` does, since it lets the browser or password manager automatically enter currently-known password for the site in the field, but not to suggest a new one.
- `new-password`
  - : Allow the browser or password manager to automatically enter a new password for the site; this is used on "change your password" and "new user" forms, on the field asking the user for a new password. The new password may be generated in a variety of ways, depending on the password manager in use. It may fill in a new suggested password, or it might show the user an interface for creating one.

```html
<label for="userPassword">Password:</label>
<input id="userPassword" type="password" autocomplete="current-password" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password)

### Making the password mandatory

To tell the user's browser that the password field must have a valid value before the form can be submitted, specify the Boolean [`required`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute.

```html
<label for="userPassword">Password: </label>
<input id="userPassword" type="password" required />
<input type="submit" value="Submit" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password)

### Specifying an input mode

If your recommended (or required) password syntax rules would benefit from an alternate text entry interface than the standard keyboard, you can use the [`inputmode`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute to request a specific one. The most obvious use case for this is if the password is required to be numeric (such as a PIN). Mobile devices with virtual keyboards, for example, may opt to switch to a numeric keypad layout instead of a full keyboard, to make entering the password easier. If the PIN is for one-time use, set the [`autocomplete`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute to either `off` or `one-time-code` to suggest that it's not saved.

```html
<label for="pin">PIN: </label>
<input id="pin" type="password" inputmode="numeric" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password)

### Setting length requirements

As usual, you can use the [`minlength`](Web-HTML-Reference-Elements-input--468e218f3a.md) and [`maxlength`](Web-HTML-Reference-Elements-input--468e218f3a.md) attributes to establish minimum and maximum acceptable lengths for the password. This example expands on the previous one by specifying that the user's PIN must be at least four and no more than eight digits. The [`size`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute is used to ensure that the password entry control is eight characters wide.

```html
<label for="pin">PIN:</label>
<input
  id="pin"
  type="password"
  inputmode="numeric"
  minlength="4"
  maxlength="8"
  size="8" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password)

### Selecting text

As with other textual entry controls, you can use the [select()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select) method to select all the text in the password field.

#### HTML

```html
<label for="userPassword">Password: </label>
<input id="userPassword" type="password" size="12" />
<button id="selectAll">Select All</button>
```

#### JavaScript

```js
document.getElementById("selectAll").onclick = () => {
  document.getElementById("userPassword").select();
};
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password)

You can also use [selectionStart](../web-api/Web-API-HTMLInputElement-selectionStart--9c31c7552d.md) and [selectionEnd](../web-api/Web-API-HTMLInputElement-selectionEnd--2c0e0bb21a.md) to get (or set) what range of characters in the control are currently selected, and [selectionDirection](../web-api/Web-API-HTMLInputElement-selectionDirection--e99af37dd6.md) to know which direction selection occurred in (or will be extended in, depending on your platform; see its documentation for an explanation). However, given that the text is obscured, the usefulness of these is somewhat limited.

## Validation

If your application has character set restrictions or any other requirement for the actual content of the entered password, you can use the [`pattern`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute to establish a regular expression to be used to automatically ensure that your passwords meet those requirements.

In this example, only values consisting of at least four and no more than eight hexadecimal digits are valid.

```html
<label for="hexId">Hex ID: </label>
<input
  id="hexId"
  type="password"
  pattern="[0-9a-fA-F]{4,8}"
  title="Enter an ID consisting of 4-8 hexadecimal digits"
  autocomplete="new-password" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password)

## Examples

### Requesting a Social Security number

This example only accepts input which matches the format for a [valid United States Social Security Number](https://en.wikipedia.org/wiki/Social_Security_number#Structure). These numbers, used for tax and identification purposes in the US, are in the form "123-45-6789". Assorted rules for what values are permitted in each group exist as well.

#### HTML

```html
<label for="ssn">SSN:</label>
<input
  type="password"
  id="ssn"
  inputmode="numeric"
  minlength="9"
  maxlength="12"
  pattern="(?!000)([0-6]\d{2}|7([0-6]\d|7[012]))([ -])?(?!00)\d\d\3(?!0000)\d{4}"
  required
  autocomplete="off" />
<br />
<label for="ssn">Value:</label>
<span id="current"></span>
```

This uses a [`pattern`](Web-HTML-Reference-Elements-input--468e218f3a.md) which limits the entered value to strings representing legal Social Security numbers. Obviously, this regexp doesn't guarantee a valid SSN (since we don't have access to the Social Security Administration's database), but it does ensure the number could be one; it generally avoids values that cannot be valid. In addition, it allows the three groups of digits to be separated by a space, a dash ("-"), or nothing.

The [`inputmode`](Web-HTML-Reference-Elements-input--468e218f3a.md) is set to `numeric` to encourage devices with virtual keyboards to switch to a numeric keypad layout for easier entry. The [`minlength`](Web-HTML-Reference-Elements-input--468e218f3a.md) and [`maxlength`](Web-HTML-Reference-Elements-input--468e218f3a.md) attributes are set to 9 and 12, respectively, to require that the value be at least nine and no more than 12 characters (the former without separating characters between the groups of digits and the latter with them). The [`required`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute is used to indicate that this control must have a value. Finally, [`autocomplete`](Web-HTML-Reference-Elements-input--468e218f3a.md) is set to `off` to avoid password managers and session restore features trying to set its value, since this isn't a password at all.

#### JavaScript

The JavaScript displays the entered SSN onscreen so you can see it. This defeats the purpose of a password field, but it helps experiment with the `pattern`.

```js
const ssn = document.getElementById("ssn");
const current = document.getElementById("current");

ssn.oninput = (event) => {
  current.textContent = ssn.value;
};
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <td><strong><a href="#value">Value</a></strong></td>
      <td>
        A string representing a password, or empty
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
         <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>inputmode</code></a>,
         <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>maxlength</code></a>,
         <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>minlength</code></a>,
         <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>pattern</code></a>,
         <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>placeholder</code></a>,
         <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>readonly</code></a>,
         <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>required</code></a>, and
         <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>size</code></a>
      </td>
    </tr>
    <tr>
      <td><strong>IDL attributes</strong></td>
      <td>
        <code>selectionStart</code>, <code>selectionEnd</code>,
        <code>selectionDirection</code>, and <code>value</code>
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/password)

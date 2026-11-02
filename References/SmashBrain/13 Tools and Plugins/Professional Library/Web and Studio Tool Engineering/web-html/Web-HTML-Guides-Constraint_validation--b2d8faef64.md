---
title: MDN — Using HTML form validation and the Constraint Validation API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e61f0fb39d10960cac0018094b334443d409f7ab4431f006e01600b8d6cde005
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2222
---

# MDN — Using HTML form validation and the Constraint Validation API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML5](../glossary/Glossary-HTML5--80aff6ae5b.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [HTMLButtonElement](../web-api/Web-API-HTMLButtonElement--784a9da456.md) · [HTMLFormElement](../web-api/Web-API-HTMLFormElement--4e7136926f.md) · [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/guides/constraint_validation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/guides/constraint_validation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The creation of web forms has always been a complex task. While marking up the form itself is easy, checking whether each field has a valid and coherent value is more difficult, and informing the user about the problem may become a headache. [HTML5](../glossary/Glossary-HTML5--80aff6ae5b.md) introduced new mechanisms for forms: it added new semantic types for the [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element and _constraint validation_ to ease the work of checking the form content on the client side. Basic, usual constraints can be checked, without the need for JavaScript, by setting new attributes; more complex constraints can be tested using the Constraint Validation API.

For a basic introduction to these concepts, with examples, see the [Form validation tutorial](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md).

> [!NOTE]
> HTML Constraint validation doesn't remove the need for validation on the _server side_. Even though far fewer invalid form requests are to be expected, invalid ones can still be sent in many ways:
>
> - By modifying HTML via the browser's developer tools.
> - By hand-crafting an HTTP request without using the form.
> - By programmatically writing content into the form (certain constraint validations are _only run_ for user input, and not if you set the value of a form field using JavaScript).
>
> Therefore, you should always validate form data on the server side, consistent with what is done on the client side.

## Intrinsic and basic constraints

In HTML, basic constraints are declared in two ways:

- By choosing the most semantically appropriate value for the [`type`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute of the [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element, e.g., choosing the `email` type automatically creates a constraint that checks whether the value is a valid email address.
- By setting values on validation-related attributes, allowing basic constraints to be described without the need for JavaScript.

### Semantic input types

The intrinsic constraints for the [`type`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute are:

| Input type                                                                    | Constraint description                                                                                                                                                           | Associated violation                                                                    |
| ----------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| [`<input type="URL">`](Web-HTML-Reference-Elements-input-url--05e02f204a.md)     | The value must be an absolute [URL](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md), as defined in the [URL Living Standard](https://url.spec.whatwg.org/). | **[TypeMismatch](../web-api/Web-API-ValidityState-typeMismatch--837df3063e.md)** constraint violation |
| [`<input type="email">`](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) | The value must be a syntactically valid email address, which generally has the format `username@hostname.tld` but can also be local such as `username@hostname`.                 | **[TypeMismatch](../web-api/Web-API-ValidityState-typeMismatch--837df3063e.md)** constraint violation |

For the `email` input type, if the [`multiple`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute is set, several values can be set as a comma-separated list. If any of the values in the list do not satisfy the condition described here, the **Type mismatch** constraint violation is triggered.

Note that most input types don't have intrinsic constraints, as some are barred from constraint validation or have a sanitization algorithm transforming incorrect values to a correct default.

### Validation-related attributes

In addition to the `type` attribute described above, the following attributes are used to describe basic constraints:

<table class="standard-table">
  <thead>
    <tr>
      <th scope="col">Attribute</th>
      <th scope="col">Input types supporting the attribute</th>
      <th scope="col">Possible values</th>
      <th scope="col">Constraint description</th>
      <th scope="col">Associated violation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <code
          ><a href="Web-HTML-Reference-Attributes-pattern--3d919a1cda.md">pattern</a></code
        >
      </td>
      <td>
        <code>text</code>, <code>search</code>, <code>url</code>,
        <code>tel</code>, <code>email</code>, <code>password</code>
      </td>
      <td>
        A
        <a href="../web-javascript/Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md"
          >JavaScript regular expression</a
        >
        (compiled with the [global](../web-javascript/Web-JavaScript-Reference-Global_Objects-RegExp-global--e12960b6d6.md), [ignoreCase](../web-javascript/Web-JavaScript-Reference-Global_Objects-RegExp-ignoreCase--aefd98e481.md), and
        [multiline](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/multiline) flags <em>disabled</em>)
      </td>
      <td>The value must match the pattern.</td>
      <td>
        <a href="../web-api/Web-API-ValidityState-patternMismatch--a9bb9e3ff6.md"
          ><strong><code>patternMismatch</code></strong></a
        >
        constraint violation
      </td>
    </tr>
    <tr>
      <td rowspan="3">
        <code><a href="Web-HTML-Reference-Attributes-min--120cfcf429.md">min</a></code>
      </td>
      <td><code>range</code>, <code>number</code></td>
      <td>A valid number</td>
      <td rowspan="3">The value must be greater than or equal to the value.</td>
      <td rowspan="3">
        <strong
          ><code
            ><a href="../web-api/Web-API-ValidityState-rangeUnderflow--bd20a08f38.md"
              >rangeUnderflow</a
            ></code
          ></strong
        >
        constraint violation
      </td>
    </tr>
    <tr>
      <td><code>date</code>, <code>month</code>, <code>week</code></td>
      <td>A valid date</td>
    </tr>
    <tr>
      <td>
        <code>datetime-local</code>, <code>time</code>
      </td>
      <td>A valid date and time</td>
    </tr>
    <tr>
      <td rowspan="3">
        <code><a href="Web-HTML-Reference-Attributes-max--2f82ad3f6b.md">max</a></code>
      </td>
      <td><code>range</code>, <code>number</code></td>
      <td>A valid number</td>
      <td rowspan="3">The value must be less than or equal to the value</td>
      <td rowspan="3">
        <strong
          ><code
            ><a href="../web-api/Web-API-ValidityState-rangeOverflow--63f4356292.md"
              >rangeOverflow</a
            ></code
          ></strong
        >
        constraint violation
      </td>
    </tr>
    <tr>
      <td><code>date</code>, <code>month</code>, <code>week</code></td>
      <td>A valid date</td>
    </tr>
    <tr>
      <td>
        <code>datetime-local</code>, <code>time</code>
      </td>
      <td>A valid date and time</td>
    </tr>
    <tr>
      <td>
        <code
          ><a href="Web-HTML-Reference-Attributes-required--f011ed4fd1.md">required</a></code
        >
      </td>
      <td>
        <code>text</code>, <code>search</code>, <code>url</code>,
        <code>tel</code>, <code>email</code>, <code>password</code>,
        <code>date</code>, <code>datetime-local</code>,
        <code>month</code>, <code>week</code>, <code>time</code>,
        <code>number</code>, <code>checkbox</code>, <code>radio</code>,
        <code>file</code>; also on the [select](Web-HTML-Reference-Elements-select--5496a62684.md) and
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements
      </td>
      <td>
        <em>none</em> as it is a Boolean attribute: its presence means
        <em>true</em>, its absence means <em>false</em>
      </td>
      <td>There must be a value (if set).</td>
      <td>
        <strong
          ><code
            ><a href="../web-api/Web-API-ValidityState-valueMissing--3b9c8bfbd9.md"
              >valueMissing</a
            ></code
          ></strong
        >
        constraint violation
      </td>
    </tr>
    <tr>
      <td rowspan="5">
        <code><a href="Web-HTML-Reference-Attributes-step--2df54bf0ca.md">step</a></code>
      </td>
      <td><code>date</code></td>
      <td>An integer number of days</td>
      <td rowspan="5">
        Unless the step is set to the <code>any</code> literal, the value must
        be <strong>min</strong> + an integral multiple of the step.
      </td>
      <td rowspan="5">
        <strong
          ><code
            ><a href="../web-api/Web-API-ValidityState-stepMismatch--1258246799.md"
              >stepMismatch</a
            ></code
          ></strong
        >
        constraint violation
      </td>
    </tr>
    <tr>
      <td><code>month</code></td>
      <td>An integer number of months</td>
    </tr>
    <tr>
      <td><code>week</code></td>
      <td>An integer number of weeks</td>
    </tr>
    <tr>
      <td>
        <code>datetime-local</code>, <code>time</code>
      </td>
      <td>An integer number of seconds</td>
    </tr>
    <tr>
      <td><code>range</code>, <code>number</code></td>
      <td>An integer</td>
    </tr>
    <tr>
      <td>
        <code
          ><a href="Web-HTML-Reference-Attributes-minlength--2526621378.md"
            >minlength</a
          ></code
        >
      </td>
      <td>
        <code>text</code>, <code>search</code>, <code>url</code>,
        <code>tel</code>, <code>email</code>, <code>password</code>; also on the
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element
      </td>
      <td>An integer length</td>
      <td>
        The number of characters (code points) must not be less than the value
        of the attribute, if non-empty. All newlines are normalized to a single
        character (as opposed to CRLF pairs) for
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).
      </td>
      <td>
        <strong
          ><code
            ><a href="../web-api/Web-API-ValidityState-tooShort--e32da61840.md"
              >tooShort</a
            ></code
          ></strong
        >
        constraint violation
      </td>
    </tr>
    <tr>
      <td>
        <code
          ><a href="Web-HTML-Reference-Attributes-maxlength--e0dcd23d93.md"
            >maxlength</a
          ></code
        >
      </td>
      <td>
        <code>text</code>, <code>search</code>, <code>url</code>,
        <code>tel</code>, <code>email</code>, <code>password</code>; also on the
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element
      </td>
      <td>An integer length</td>
      <td>
        The number of characters (code points) must not exceed the value of the
        attribute.
      </td>
      <td>
        <strong
          ><code
            ><a href="../web-api/Web-API-ValidityState-tooLong--0a966e0bda.md"
              >tooLong</a
            ></code
          ></strong
        >
        constraint violation
      </td>
    </tr>
  </tbody>
</table>

## Constraint validation process

Constraint validation is done through the Constraint Validation API either on a single form element or at the form level, on the [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element itself. The constraint validation is done in the following ways:

- By a call to the `checkValidity()` or `reportValidity()` method of a form-associated DOM interface, ([`HTMLInputElement`](../web-api/Web-API-HTMLInputElement--598ee3757d.md), [`HTMLSelectElement`](../web-api/Web-API-HTMLSelectElement--eeb1de120f.md), [`HTMLButtonElement`](../web-api/Web-API-HTMLButtonElement--784a9da456.md), [`HTMLOutputElement`](../web-api/Web-API-HTMLOutputElement--2103df8635.md) or [`HTMLTextAreaElement`](../web-api/Web-API-HTMLTextAreaElement--4cfc5eabc3.md)), which evaluates the constraints only on this element, allowing a script to get this information. The `checkValidity()` method returns a Boolean indicating whether the element's value passes its constraints. (This is typically done by the user-agent when determining which of the CSS pseudo-classes, [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) or [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md), applies.) In contrast, the `reportValidity()` method reports any constraint failures to the user.
- By a call to the `checkValidity()` or `reportValidity()` method on the [`HTMLFormElement`](../web-api/Web-API-HTMLFormElement--4e7136926f.md) interface.
- By submitting the form itself.

Calling `checkValidity()` is called _statically_ validating the constraints, while calling `reportValidity()` or submitting the form is called _interactively_ validating the constraints.

> [!NOTE]
>
> - If the [`novalidate`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute is set on the [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element, interactive validation of the constraints doesn't happen.
> - Calling the `submit()` method on the [`HTMLFormElement`](../web-api/Web-API-HTMLFormElement--4e7136926f.md) interface doesn't trigger a constraint validation. In other words, this method sends the form data to the server even if it doesn't satisfy the constraints. Call the `click()` method on a submit button instead.
> - The `minlength` and `maxlength` constraints are only checked on user-provided input. They are not checked if a value is set programmatically, even when explicitly calling `checkValidity()` or `reportValidity()`.

## Complex constraints using the Constraint Validation API

Using JavaScript and the Constraint API, it is possible to implement more complex constraints, for example, constraints combining several fields, or constraints involving complex calculations.

Basically, the idea is to trigger JavaScript on some form field event (like **onchange**) to calculate whether the constraint is violated, and then to use the method `field.setCustomValidity()` to set the result of the validation: an empty string means the constraint is satisfied, and any other string means there is an error and this string is the error message to display to the user.

### Constraint combining several fields: Postal code validation

The postal code format varies from one country to another. Many countries allow an optional prefix with the country code (like `D-` in Germany, `F-` in France, and `CH-` in Switzerland). Some countries use only a fixed number of digits in postal codes, while others, like the UK, have more complex formats that allow letters at some specific positions.

> [!NOTE]
> This is not a comprehensive postal code validation library, but rather a demonstration of the key concepts.

As an example, we will add a script checking the constraint validation for a form:

```html
<form>
  <label for="postal-code">Postal Code: </label>
  <input type="text" id="postal-code" />
  <label for="country">Country: </label>
  <select id="country">
    <option value="ch">Switzerland</option>
    <option value="fr">France</option>
    <option value="de">Germany</option>
    <option value="nl">The Netherlands</option>
  </select>
  <input type="submit" value="Validate" />
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

This displays the following form:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation)

First, we write a function checking the constraint itself:

```js
const countrySelect = document.getElementById("country");
const postalCodeField = document.getElementById("postal-code");

function checkPostalCode() {
  // For each country, defines the pattern that the postal code has to follow
  const constraints = {
    ch: [
      "^(CH-)?\\d{4}$",
      "Swiss postal codes must have exactly 4 digits: e.g. CH-1950 or 1950",
    ],
    fr: [
      "^(F-)?\\d{5}$",
      "French postal codes must have exactly 5 digits: e.g. F-75012 or 75012",
    ],
    de: [
      "^(D-)?\\d{5}$",
      "German postal codes must have exactly 5 digits: e.g. D-12345 or 12345",
    ],
    nl: [
      "^(NL-)?\\d{4}\\s*([A-RT-Z][A-Z]|S[BCE-RT-Z])$",
      "Dutch postal codes must have exactly 4 digits, followed by 2 letters except SA, SD and SS",
    ],
  };

  // Read the country id
  const country = countrySelect.value;

  // Build the constraint checker
  const constraint = new RegExp(constraints[country][0], "");
  console.log(constraint);

  // Check it!
  if (constraint.test(postalCodeField.value)) {
    // The postal code follows the constraint, we use the ConstraintAPI to tell it
    postalCodeField.setCustomValidity("");
  } else {
    // The postal code doesn't follow the constraint, we use the ConstraintAPI to
    // give a message about the format required for this country
    postalCodeField.setCustomValidity(constraints[country][1]);
  }
}
```

Then we link it to the `change` event for the [select](Web-HTML-Reference-Elements-select--5496a62684.md) and the `input` event for the [input](Web-HTML-Reference-Elements-input--468e218f3a.md):

```js
countrySelect.addEventListener("change", checkPostalCode);
postalCodeField.addEventListener("input", checkPostalCode);
```

### Limiting the size of a file before its upload

Another common constraint is to limit the size of a file to be uploaded. Checking this on the client side before the file is transmitted to the server requires combining the Constraint Validation API, and especially the `field.setCustomValidity()` method, with another JavaScript API, here the File API.

Here is the HTML part:

```html
<label for="fs">Select a file smaller than 75 kB: </label>
<input type="file" id="fs" />
```

This displays:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation)

The JavaScript reads the file selected, uses the `File.size()` method to get its size, compares it to the (hard coded) limit, and calls the Constraint API to inform the browser if there is a violation:

```js
const fs = document.getElementById("fs");

function checkFileSize() {
  const files = fs.files;

  // If there is (at least) one file selected
  if (files.length > 0) {
    if (files[0].size > 75 * 1000) {
      // Check the constraint
      fs.setCustomValidity("The selected file must not be larger than 75 kB");
      fs.reportValidity();
      return;
    }
  }
  // No custom constraint violation
  fs.setCustomValidity("");
}
```

Finally, we hook the method with the correct event:

```js
fs.addEventListener("change", checkFileSize);
```

## Visual styling of constraint validation

Apart from setting constraints, web developers want to control what messages are displayed to the users and how they are styled.

### Controlling the look of elements

The look of elements can be controlled via CSS pseudo-classes.

#### :required and :optional CSS pseudo-classes

The [:required](../web-css/Web-CSS-Reference-Selectors--required--e7e4df0149.md) and [:optional](../web-css/Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md) [pseudo-classes](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) allow writing selectors that match form elements that have the [`required`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, or that don't have it.

#### :placeholder-shown CSS pseudo-class

See [:placeholder-shown](https://developer.mozilla.org/en-US/docs/Web/CSS/:placeholder-shown).

#### :valid :invalid CSS pseudo-classes

The [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) and [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) [pseudo-classes](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) are used to represent \<input> elements whose content validates and fails to validate respectively according to the input's type setting. These classes allow the user to style valid or invalid form elements to make it easier to identify elements that are either formatted correctly or incorrectly.

### Controlling the text of constraint violation

The following items can help with controlling the text of a constraint violation:

- The `setCustomValidity(message)` method on the following elements:
  - [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md). Note: Setting a custom validity message on fieldset elements will not prevent form submission in most browsers.
  - [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
  - [output](Web-HTML-Reference-Elements-output--98bf6df187.md)
  - [select](Web-HTML-Reference-Elements-select--5496a62684.md)
  - Submit buttons (created with either a [button](Web-HTML-Reference-Elements-button--7f37a65258.md) element with the `submit` type, or an `input` element with the [submit](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) type). Other types of buttons do not participate in constraint validation.
  - [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)

- The [`ValidityState`](../web-api/Web-API-ValidityState--8e18cc259e.md) interface describes the object returned by the `validity` property of the element types listed above. It represents various ways that an entered value can be invalid. Together, they help explain why an element's value fails to validate, if it's not valid.

---
title: MDN — `pattern` HTML attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/pattern
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4c97d2050b96cbd9cac02711a9c18f5365cc9871fab020f800f071b295e0e245
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 842
---

# MDN — `pattern` HTML attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState](../web-api/Web-API-ValidityState--8e18cc259e.md) · [ValidityState: patternMismatch property](../web-api/Web-API-ValidityState-patternMismatch--a9bb9e3ff6.md) · [ValidityState: tooLong property](../web-api/Web-API-ValidityState-tooLong--0a966e0bda.md) · [ValidityState: tooShort property](../web-api/Web-API-ValidityState-tooShort--e32da61840.md) · [ValidityState: typeMismatch property](../web-api/Web-API-ValidityState-typeMismatch--837df3063e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/pattern) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/pattern/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/pattern/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.elements.input.pattern`

## Reference text

The **`pattern`** attribute specifies a [regular expression](../web-javascript/Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md) the form control's value should match. If a non-`null` value doesn't conform to the constraints set by the `pattern` value, the [ValidityState](../web-api/Web-API-ValidityState--8e18cc259e.md) object's read-only [patternMismatch](../web-api/Web-API-ValidityState-patternMismatch--a9bb9e3ff6.md) property will be true.

[MDN InteractiveExample — HTML Demo: pattern](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/pattern)

```html interactive-example
<label for="username">Username: (3-16 characters)</label>
<input
  id="username"
  name="username"
  type="text"
  value="Sasha"
  pattern="\w{3,16}"
  required />

<label for="pin">PIN: (4 digits)</label>
<input id="pin" name="pin" type="password" pattern="\d{4,4}" required />
```

```css interactive-example
label {
  display: block;
  margin-top: 1em;
}

input:valid {
  background-color: palegreen;
}

input:invalid {
  background-color: lightpink;
}
```

## Overview

The `pattern` attribute is an attribute of the [text](Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), [tel](Web-HTML-Reference-Elements-input-tel--6ea42513f0.md), [email](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md), [url](Web-HTML-Reference-Elements-input-url--05e02f204a.md), [password](Web-HTML-Reference-Elements-input-password--27217395f4.md), and [search](Web-HTML-Reference-Elements-input-search--99eaf97e4b.md) input types.

The `pattern` attribute, when specified, is a regular expression which the input's [`value`](Web-HTML-Reference-Elements-input--468e218f3a.md) must match for the value to pass [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md). It must be a valid JavaScript regular expression, as used by the [RegExp](../web-javascript/Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) type, and as documented in our [guide on regular expressions](../web-javascript/Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md).

The pattern's regular expression is compiled with the [`'v'` flag](../web-javascript/Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md). This makes the regular expression [unicode-aware](../web-javascript/Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md), and also changes how character classes are interpreted. This allows character class set intersection and subtraction operations, and in addition to `]` and `\`, the following characters must be escaped using a `\` backslash if they represent literal characters: `(`, `)`, `[`, `{`, `}`, `/`, `-`, `|`. Before mid-2023, the `'u'` flag was specified instead; if you're updating older code, read the [`unicodeSets`](../web-javascript/Web-JavaScript-Reference-Global_Objects-RegExp-unicodeSets--59d1db916b.md) reference.

The pattern's regular expression must match the entire input's `value`, rather than matching a substring - as if a `^(?:` were implied at the start of the pattern and `)$` at the end.

No forward slashes should be specified around the pattern text. No regular expression is applied if the attribute value is absent, an empty string, or invalid.

Some of the input types supporting the pattern attribute, notably the [email](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) and [url](Web-HTML-Reference-Elements-input-url--05e02f204a.md) input types, have expected value syntaxes that must be matched. If the pattern attribute isn't present, and the value doesn't match the expected syntax for that value type, the [ValidityState](../web-api/Web-API-ValidityState--8e18cc259e.md) object's read-only [typeMismatch](../web-api/Web-API-ValidityState-typeMismatch--837df3063e.md) property will be true.

### Constraint validation

If the input's value is not the empty string and the value does not match the entire regular expression, there is a constraint violation reported by the [ValidityState](../web-api/Web-API-ValidityState--8e18cc259e.md) object's [patternMismatch](../web-api/Web-API-ValidityState-patternMismatch--a9bb9e3ff6.md) property being `true`.

> [!NOTE]
> If the `pattern` attribute is specified with no value, its value is implicitly the empty string. Thus, **any non-empty** input `value` will result in constraint violation.

### Usability and accessibility considerations

When including a `pattern`, provide a description of the pattern in visible text near the control. Additionally, include a [`title`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute which gives a description of the pattern. User agents may use the title contents during constraint validation to tell the user that the pattern is not matched. Some browsers show a tooltip with title contents, improving usability for sighted users. Additionally, assistive technology may read the title aloud when the control gains focus, but this should not be relied upon for accessibility.

Only relying on the `title` attribute for the visual display of text content is discouraged, as many user agents do not expose the attribute in an accessible manner. Although some browsers show a tooltip when an element with a title is hovered, that leaves out keyboard-only and touch-only users. This is one of the several reasons you must include information informing users how to fill out the control to match the requirements.

While `title`s are used by some browsers to populate error messaging, because browsers sometimes also show the title as text on hover, it therefore shows in non-error situations, so be careful not to word titles as if an error has occurred.

## Examples

### Matching a phone number

Given the following:

```html
<p>
  <label>
    Enter your phone number in the format (123) - 456 - 7890 (<input
      name="tel1"
      type="tel"
      pattern="[0-9]{3}"
      placeholder="###"
      aria-label="3-digit area code"
      size="2" />) -
    <input
      name="tel2"
      type="tel"
      pattern="[0-9]{3}"
      placeholder="###"
      aria-label="3-digit prefix"
      size="2" />
    -
    <input
      name="tel3"
      type="tel"
      pattern="[0-9]{4}"
      placeholder="####"
      aria-label="4-digit number"
      size="3" />
  </label>
</p>
```

Here we have 3 sections for a north American phone number with an implicit label encompassing all three components of the phone number, expecting 3-digits, 3-digits and 4-digits respectively, as defined by the `pattern` attribute set on each.

If the values are too long or too short, or contain characters that aren't digits, the `patternMismatch` will be true. When `true`, the element matches the [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-classes.

```css
input:invalid {
  border: red solid 3px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/pattern)

If we had used [`minlength`](Web-HTML-Reference-Attributes-minlength--2526621378.md) and [`maxlength`](Web-HTML-Reference-Attributes-maxlength--e0dcd23d93.md) attributes instead, we may have seen [validityState.tooLong](../web-api/Web-API-ValidityState-tooLong--0a966e0bda.md) or [validityState.tooShort](../web-api/Web-API-ValidityState-tooShort--e32da61840.md) being true.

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
      pattern="[a-z]{4,8}"
      title="4 to 8 lowercase letters" />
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/pattern)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/pattern)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/pattern)

## See also

- [Constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Forms: Data form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [Regular Expressions](../web-javascript/Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md)

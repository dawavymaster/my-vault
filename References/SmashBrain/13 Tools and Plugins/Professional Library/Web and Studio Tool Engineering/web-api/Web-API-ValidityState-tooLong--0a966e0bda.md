---
title: 'MDN — ValidityState: tooLong property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/tooLong
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9e70bf0f02bd0c1d9a7e303d934c5b217ca5c437f6b2b280870fd54826ba402b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 216
---

# MDN — ValidityState: tooLong property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [`:invalid` CSS pseudo-class](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [Using HTML form validation and the Constraint Validation API](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) · [`maxlength` HTML attribute](../web-html/Web-HTML-Reference-Attributes-maxlength--e0dcd23d93.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/tooLong) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/toolong/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/validitystate/toolong/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ValidityState.tooLong`

## Reference text

The read-only **`tooLong`** property of the [`ValidityState`](Web-API-ValidityState--8e18cc259e.md) interface indicates if the value of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) or [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), after having been edited by the user, exceeds the maximum code-unit length established by the element's [`maxlength`](../web-html/Web-HTML-Reference-Attributes-maxlength--e0dcd23d93.md) attribute.

## Value

A boolean that is `true` if the `ValidityState` does not conform to the constraints.

## Examples

### Textarea with too long character count

The following example checks the validity of a [textarea element](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).
A constraint has been added using the [`maxlength` attribute](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md) so the textarea expects a maximum of 10 characters.
If there are too many characters in the textarea (which is true below), the element fails constraint validation, and the styles matching [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) CSS pseudo-class are applied.

When editing the textarea, the browser will not allow the user to add characters that would fail constraint validation of maximum character count, so at first, only deleting characters is allowed.
Newline characters are normalized and count as a single character in the maximum length calculation.

```css
textarea:invalid {
  outline: red solid 3px;
}
```

```css hidden
body {
  margin: 0.5rem;
}
textarea {
  width: 75%;
}
pre {
  padding: 1rem;
  height: 2rem;
  background-color: lightgrey;
  outline: 1px solid grey;
}
```

```html
<pre id="log">Validation logged here...</pre>
<textarea name="story" id="userText" maxlength="10" rows="5">
It was a dark and


stormy night...
</textarea>
```

```js
const userInput = document.getElementById("userText");
const logElement = document.getElementById("log");

function log(text) {
  logElement.innerText = text;
}

userInput.addEventListener("input", () => {
  userInput.reportValidity();
  if (userInput.validity.tooLong) {
    log("Too many characters in the textarea.");
  } else {
    log("Input is valid…");
  }
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/tooLong)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/tooLong)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ValidityState/tooLong)

## See also

- [Constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Forms: Data form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)

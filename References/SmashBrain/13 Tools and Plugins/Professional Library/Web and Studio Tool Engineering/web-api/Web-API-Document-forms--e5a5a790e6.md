---
title: 'MDN — Document: forms property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/forms
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 44851a74a680da7420a2695652cd7a6899ca48a0b585b6897f67dfc0a8f428bf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — Document: forms property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Document](Web-API-Document--50ea3a2869.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [HTMLFormElement: elements property](Web-API-HTMLFormElement-elements--332b002d7b.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/forms) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/forms/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/forms/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Document.forms`

## Reference text

The **`forms`** read-only property of the [Document](Web-API-Document--50ea3a2869.md) interface returns an [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) listing all the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) elements contained in the document.

> [!NOTE]
> Similarly, you can access a list of a form's component user input elements using the [HTMLFormElement.elements](Web-API-HTMLFormElement-elements--332b002d7b.md) property.

You can also access named `<form>` elements as properties of the `document` object.
For example, `document["login-form"]` and `document.forms["login-form"]` can both be used to access the form named `login-form`.

> [!WARNING]
> Relying on the `document["form-name"]` pattern is dangerous and discouraged because it can lead to unexpected conflicts with existing or future APIs in the browser.
> For example, if a browser introduces a built-in `document["login-form"]` property in the future, your code may no longer be able to access the form element.
> To avoid such conflicts, always use `document.forms` to access named forms.

## Value

An [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) object listing all of the document's forms.
Each item in the collection is a [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) representing a single `<form>` element.

If the document has no forms, the returned collection is empty, with a length of zero.

## Examples

### Getting form information

```html
<form id="robby">
  <input type="button" value="robby's form" />
</form>

<form id="dave">
  <input type="button" value="dave's form" />
</form>

<form id="paul">
  <input type="button" value="paul's form" />
</form>
```

```js
document.querySelectorAll("input[type=button]").forEach((button, i) => {
  button.addEventListener("click", (event) => {
    console.log(document.forms[i].id);
  });
});
```

### Getting an element from within a form

```js
const selectForm = document.forms[index];
const selectFormElement = document.forms[index].elements[index];
```

### Named form access

```html
<form name="login">
  <input name="email" type="email" />
  <input name="password" type="password" />
  <button type="submit">Log in</button>
</form>
```

```js
const loginForm = document.forms.login; // Or document.forms['login']
loginForm.elements.email.placeholder = "test@example.com";
loginForm.elements.password.placeholder = "password";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/forms)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/forms)

## See also

- [HTML forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md)
- [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) and the [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) interface

---
title: 'MDN — PasswordCredential: PasswordCredential() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PasswordCredential/PasswordCredential
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd16a20b3d09876bd4876c8df5bbc347033e9ed1f784c7bba513e5bca4e18668
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
upstream_status:
- experimental
---

# MDN — PasswordCredential: PasswordCredential() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PasswordCredential/PasswordCredential) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/passwordcredential/passwordcredential/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/passwordcredential/passwordcredential/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.PasswordCredential.PasswordCredential`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PasswordCredential/PasswordCredential)*[secure context required]*

The **`PasswordCredential()`** constructor creates a new [PasswordCredential](Web-API-PasswordCredential-PasswordCredential--f4f95f930f.md) object.

## Syntax

```js-nolint
new PasswordCredential(data)
new PasswordCredential(form)
```

### Parameters

Either of the following:

- `data`
  - : An object with the following properties:
    - `iconURL` *[optional]*
      - : A string representing the URL of an icon or avatar to be associated with the credential.
    - `id`
      - : A string representing the username portion of the username/password combination.
    - `name` *[optional]*
      - : A string representing a human-understandable name associated with the credential, intended to help the user select this credential in a user interface.
    - `origin`
      - : A string representing the credential's origin. [PasswordCredential](Web-API-PasswordCredential-PasswordCredential--f4f95f930f.md) objects are origin-bound, which means that they will only be usable on the specified origin they were intended to be used on.
    - `password`
      - : A string representing the credential password.

- `form`
  - : A reference to an [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) with appropriate input fields.
    The form should, at the very least, contain an id and password.
    It could also require a CSRF token.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if one of the `id`, `origin` or `password` option is empty.

## Examples

This example shows how to set up an [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) to capture data which we'll use to create a [PasswordCredential](Web-API-PasswordCredential-PasswordCredential--f4f95f930f.md) object.

Starting with the form element.

```html
<form id="form" method="post">
  <label for="id">Username:</label>
  <input type="text" name="id" autocomplete="username" />
  <label for="password">Password:</label>
  <input type="password" name="password" autocomplete="current-password" />
  <input type="hidden" name="csrf_token" value="*****" />
</form>
```

Then, a reference to this form element, using it to create a [PasswordCredential](Web-API-PasswordCredential-PasswordCredential--f4f95f930f.md) object, and storing it in the browser's password system.

```js
const form = document.querySelector("#form");
const creds = new PasswordCredential(form);
// Store the credentials.
navigator.credentials.store(creds).then((creds) => {
  // Do something with the credentials if you need to.
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PasswordCredential/PasswordCredential)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PasswordCredential/PasswordCredential)

---
title: MDN — PasswordCredentialInit
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PasswordCredentialInit
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c7ddc12ef57df0e0c6aee7b109caf8efc91bf47ea1967e5e3c4c9ff1bc001079
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 314
---

# MDN — PasswordCredentialInit

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CredentialsContainer: create() method](Web-API-CredentialsContainer-create--c385dff349.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [PasswordCredential: PasswordCredential() constructor](Web-API-PasswordCredential-PasswordCredential--f4f95f930f.md) · [`autocomplete` HTML attribute](../web-html/Web-HTML-Reference-Attributes-autocomplete--34152da029.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PasswordCredentialInit) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/passwordcredentialinit/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/passwordcredentialinit/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- spec-urls: `https://w3c.github.io/webappsec-credential-management/#typedefdef-passwordcredentialinit`

## Reference text

The **`PasswordCredentialInit`** dictionary represents the object passed to [CredentialsContainer.create()](Web-API-CredentialsContainer-create--c385dff349.md) as the value of the `password` option, when creating a password credential.

## Initialization from a form

Instead of passing this dictionary directly, a website can pass an [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md), and the implementation of `create()` will populate the credential's data from the values of the form's submittable elements, based on the value of the element's [`autocomplete`](../web-html/Web-HTML-Reference-Attributes-autocomplete--34152da029.md) attribute.

| `autocomplete` value                     | Credential property targeted |
| ---------------------------------------- | ---------------------------- |
| `"username"`                             | `id`                         |
| `"name"` or `"nickname"`                 | `name`                       |
| `"new-password"` or `"current-password"` | `password`                   |
| `"photo"`                                | `iconURL`                    |

If the form contains both `"new-password"` and `"current-password"` elements, the value for `"new-password"` will be used.

The `origin` property is set to the origin of the document the [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) is contained within.

## Instance properties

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

## Examples

### Creating a password credential from an object literal

This example constructs an object literal to initialize a password credential.

```js
const credInit = {
  id: "serpent1234", // "username" in a typical username/password pair
  name: "Serpentina", // display name for credential
  origin: "https://example.org",
  password: "the last visible dog",
};

const makeCredential = document.querySelector("#make-credential");

makeCredential.addEventListener("click", async () => {
  const cred = await navigator.credentials.create({
    password: credInit,
  });
  console.log(cred.name);
  // Serpentina
  console.log(cred.id);
  // serpent1234
  console.log(cred.password);
  // the last visible dog
});
```

### Creating a password credential from a form

This example uses a form to initialize a password credential.

#### HTML

The HTML declares a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) containing three submittable elements, representing the user ID, user's display name, and password.

```html
<form>
  <div>
    <label for="displayname">Enter your display name: </label>
    <input
      type="text"
      name="displayname"
      id="displayname"
      autocomplete="name" />
  </div>
  <div>
    <label for="username">Enter your username: </label>
    <input type="text" name="username" id="username" autocomplete="username" />
  </div>
  <div>
    <label for="password">Enter your password: </label>
    <input
      type="password"
      name="password"
      id="password"
      autocomplete="new-password" />
  </div>
</form>

<button id="make-credential">Make credential</button>

<pre id="log"></pre>
```

```css hidden
form {
  display: table;
}

div {
  display: table-row;
}

label,
input {
  display: table-cell;
  margin-bottom: 10px;
}

label {
  padding-right: 10px;
}

#log {
  height: 60px;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

The JavaScript passes the form into `create()`, and logs some of the values of the resulting credential.

The promise returned by `create()` will reject if the form does not contain values for the mandatory credential properties.

```js
const makeCredential = document.querySelector("#make-credential");
const formCreds = document.querySelector("form");

makeCredential.addEventListener("click", async () => {
  try {
    const credential = await navigator.credentials.create({
      password: formCreds,
    });
    log(
      `New credential:\ndisplay name: ${credential.name}, username: ${credential.id}, password: ${credential.password}`,
    );
  } catch (e) {
    if (e.name === "TypeError") {
      log("Error creating credential\nMake sure you filled in all the fields");
    }
  }
});

const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = text;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PasswordCredentialInit)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PasswordCredentialInit)

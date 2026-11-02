---
title: 'MDN — ContactsManager: getProperties() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager/getProperties
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 79d7216f4086046323448455ef6d8ff589e961df5a58a53e34bf50ae194a74b8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
upstream_status:
- experimental
---

# MDN — ContactsManager: getProperties() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ContactsManager](Web-API-ContactsManager--6d0b53922c.md) · [ContactsManager: select() method](Web-API-ContactsManager-select--921dd3bb24.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager/getProperties) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contactsmanager/getproperties/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contactsmanager/getproperties/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ContactsManager.getProperties`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager/getProperties)

The **`getProperties()`** method of the
[ContactsManager](Web-API-ContactsManager--6d0b53922c.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves
with an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [strings](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) indicating which contact
properties are available.

## Syntax

```js-nolint
getProperties()
```

### Parameters

None.

### Return value

Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [strings](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) naming the contact properties that can be returned by the current system.

Properties can include the following:

- `'name'`: The contact's name.
- `'tel'`: The telephone number(s) of the contact.
- `'email'`: The email address of the contact.
- `'address'`: The contact's postal address.
- `'icon'`: The avatar of the contact.

### Exceptions

No exceptions are thrown.

## Examples

### Verify Property Support

The following asynchronous function uses the `getProperties()` method to check
whether the current system supports the `icon` property.

```js
async function checkProperties() {
  const supportedProperties = await navigator.contacts.getProperties();
  if (!supportedProperties.includes("icon")) {
    console.log("Your system does not support getting icons.");
  }
}
```

### Select Using Only Supported Properties

The following example is similar to one for the [select()](Web-API-ContactsManager-select--921dd3bb24.md) method. Instead of hard-coding the properties passed to `select()`, it uses `getProperties()` to ensure that only supported properties are passed. Otherwise, `select()` might throw a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md). `handleResults()` is a developer defined function.

```js
const supportedProperties = await navigator.contacts.getProperties();

async function getContacts() {
  try {
    const contacts = await navigator.contacts.select(supportedProperties);
    handleResults(contacts);
  } catch (ex) {
    // Handle any errors here.
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager/getProperties)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager/getProperties)

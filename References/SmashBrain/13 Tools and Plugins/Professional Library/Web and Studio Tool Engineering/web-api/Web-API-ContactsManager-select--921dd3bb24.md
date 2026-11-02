---
title: 'MDN — ContactsManager: select() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager/select
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4f4bebff3f2ea074aae2052af1a323c8349ad6c89a9817f4ea455d55a4c589c6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 382
upstream_status:
- experimental
---

# MDN — ContactsManager: select() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [ContactAddress](Web-API-ContactAddress--105f45a180.md) · [ContactsManager](Web-API-ContactsManager--6d0b53922c.md) · [ContactsManager: getProperties() method](Web-API-ContactsManager-getProperties--d05ecf05df.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager/select) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contactsmanager/select/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contactsmanager/select/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ContactsManager.select`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager/select)

The **`select()`** method of the
[ContactsManager](Web-API-ContactsManager--6d0b53922c.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which, when
resolved, presents the user with a contact picker which allows them to select contact(s)
they wish to share. This method requires a user gesture for the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) to
resolve.

## Syntax

```js-nolint
select(properties)
select(properties, options)
```

### Parameters

- `properties`
  - : An array of [strings](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) defining what information to retrieve
    from a contact. Allowed values are as follows:
    - `'name'`: The contact's name.
    - `'tel'`: The telephone number(s) of the contact.
    - `'email'`: The email address of the contact.
    - `'address'`: The contact's postal address.
    - `'icon'`: The avatar of the contact.

- `options` *[optional]*
  - : Options are as follows:
    - `multiple`
      - : A Boolean that allows multiple contacts to be selected. The default is `false`.

### Return value

Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an array of objects containing contact information. Each object represents a single contact and may contain the following properties:

- `address`
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [ContactAddress](Web-API-ContactAddress--105f45a180.md) objects, each containing specifics of a unique physical address.
- `email`
  - : An array of strings containing email addresses.
- `icon`
  - : An array of [Blob](Web-API-Blob--ebae84163e.md) objects containing images of an individual.
- `name`
  - : An array of strings, each containing a unique name of an individual.
- `tel`
  - : An array of strings, each containing a unique phone number of an individual.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the browsing context is not top-level, if the contact picker shows a flag that denotes an already existing contact picker since only one picker can exist at any time, or if launching a contact picker failed.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the method is not triggered by [user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Returned if `properties` is empty, or if any of the specified properties are not
    supported.

## Security

[Transient activation](https://developer.mozilla.org/en-US/docs/Glossary/Transient%20activation) is required. The user has to interact with the page or a UI element in order for this feature to work.

## Examples

### Basic Example

The following example sets an array of properties to be retrieved for each contact, as
well as setting an options object to allow for multiple contacts to be selected.

An asynchronous function is then defined which uses the `select()` method to
present the user with a contact picker interface and handle the chosen results.
`handleResults()` is a developer defined function.

```js
const props = ["name", "email", "tel", "address", "icon"];
const opts = { multiple: true };

async function getContacts() {
  try {
    const contacts = await navigator.contacts.select(props, opts);
    handleResults(contacts);
  } catch (ex) {
    // Handle any errors here.
  }
}
```

### Select Using Only Supported Properties

The following example uses [getProperties()](Web-API-ContactsManager-getProperties--d05ecf05df.md) to ensure that only supported properties are passed. Otherwise, `select()` might throw a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md). `handleResults()` is a developer defined function.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager/select)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager/select)

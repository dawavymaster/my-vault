---
title: MDN — ContactsManager
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3a96a6bd5a76415a7c611c412969c1773157415346f69978f943dfe0df4688d3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
upstream_status:
- experimental
---

# MDN — ContactsManager

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Contact Picker API](Web-API-Contact_Picker_API--709f2d0c0e.md) · [ContactsManager: getProperties() method](Web-API-ContactsManager-getProperties--d05ecf05df.md) · [ContactsManager: select() method](Web-API-ContactsManager-select--921dd3bb24.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contactsmanager/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contactsmanager/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ContactsManager`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager)

The **`ContactsManager`** interface of the [Contact Picker API](Web-API-Contact_Picker_API--709f2d0c0e.md) allows users to select entries from their contact list and share limited details of the selected entries with a website or application.

The `ContactsManager` is available through the global [navigator.contacts](https://developer.mozilla.org/en-US/docs/Web/API/navigator/contacts) property.

## Instance methods

- [select()](Web-API-ContactsManager-select--921dd3bb24.md) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which, when resolved, presents the user with a contact picker which allows them to select contact(s) they wish to share.
- [getProperties()](Web-API-ContactsManager-getProperties--d05ecf05df.md) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves with an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [strings](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) indicating which contact properties are available.

## Examples

### Feature Detection

The following code checks whether the Contact Picker API is supported.

```js
const supported = "contacts" in navigator && "ContactsManager" in window;
```

### Checking for Supported Properties

The following asynchronous function uses the `getProperties` method to check for supported properties.

```js
async function checkProperties() {
  const supportedProperties = await navigator.contacts.getProperties();
  if (supportedProperties.includes("name")) {
    // run code for name support
  }
  if (supportedProperties.includes("email")) {
    // run code for email support
  }
  if (supportedProperties.includes("tel")) {
    // run code for telephone number support
  }
  if (supportedProperties.includes("address")) {
    // run code for address support
  }
  if (supportedProperties.includes("icon")) {
    // run code for avatar support
  }
}
```

### Selecting Contacts

The following example sets an array of properties to be retrieved for each contact, as well as setting an options object to allow for multiple contacts to be selected.

An asynchronous function is then defined which uses the `select()` method to present the user with a contact picker interface and handle the chosen results.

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

`handleResults()` is a developer defined function.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContactsManager)

## See also

- [A Contact Picker for the Web](https://developer.chrome.com/docs/capabilities/web-apis/contact-picker)
- [Contact Picker API live demo](https://mdn.github.io/dom-examples/contact-picker/)

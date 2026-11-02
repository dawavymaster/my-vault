---
title: MDN — Contact Picker API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Contact_Picker_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e8ace9bc48a32f88d0331b295faef0ac28ef682c90c783fdb6e979412d5e7b90
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 381
upstream_status:
- experimental
---

# MDN — Contact Picker API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ContactAddress](Web-API-ContactAddress--105f45a180.md) · [ContactsManager](Web-API-ContactsManager--6d0b53922c.md) · [ContactsManager: select() method](Web-API-ContactsManager-select--921dd3bb24.md) · [Web Workers API](Web-API-Web_Workers_API--375311b38e.md) · [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Contact_Picker_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contact_picker_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contact_picker_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.ContactsManager`

## Reference text

*[secure context required]*[MDN DefaultAPISidebar — Contact Picker API](https://developer.mozilla.org/en-US/docs/Web/API/Contact_Picker_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Contact_Picker_API)

The Contact Picker API allows users to select entries from their contact list and share limited details of the selected entries with a website or application.

> [!NOTE]
> This API is _not available_ in [Web Workers](Web-API-Web_Workers_API--375311b38e.md) (not exposed via [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)).

## Contact Picker API Concepts and Usage

Access to contacts has long been a feature available within native applications. The Contacts Picker API brings that functionality to web applications.

Use cases include selecting contacts to message via an email or chat application, selecting a contact's phone number for use with voice over IP (VOIP), or for discovering contacts who have already joined a social platform. User agents can also offer a consistent experience with other applications on a user's device.

When calling the [select](Web-API-ContactsManager-select--921dd3bb24.md) method of the [ContactsManager](Web-API-ContactsManager--6d0b53922c.md) interface, the user is presented with a contact picker, whereby they can then select contact information to share with the web application. User interaction is required before permission to display the contact picker is granted and access to contacts is not persistent; the user must grant access every time a request is made by the application.

This API is only available from a secure top-level browsing context and very carefully considers the sensitivity and privacy of contact data. The onus is on the user for choosing data to share and only allows specific data for selected contacts, with no access to any data for other contacts.

## Interfaces

- [ContactAddress](Web-API-ContactAddress--105f45a180.md)
  - : Represents a physical address.
- [ContactsManager](Web-API-ContactsManager--6d0b53922c.md)
  - : Provides a way for users to select and share limited details of contacts with a web application.
- [Navigator.contacts](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/contacts)
  - : Returns a [ContactsManager](Web-API-ContactsManager--6d0b53922c.md) object instance, from which all other functionality can be accessed.

## Examples

### Feature Detection

The following code checks whether the Contact Picker API is supported.

```js
const supported = "contacts" in navigator;
```

### Checking for Supported Properties

The following asynchronous function uses the `getProperties()` method to check for supported properties.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Contact_Picker_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Contact_Picker_API)

## See also

- [A Contact Picker for the Web](https://developer.chrome.com/docs/capabilities/web-apis/contact-picker)
- [Contact Picker API live demo](https://mdn.github.io/dom-examples/contact-picker/)

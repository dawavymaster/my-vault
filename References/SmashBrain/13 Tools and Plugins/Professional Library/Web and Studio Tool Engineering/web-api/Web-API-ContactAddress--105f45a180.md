---
title: MDN — ContactAddress
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ba867a758cc01c15e08615251c8ea30f6372325b5ba37e07ecc53ad1c4de471a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 321
upstream_status:
- experimental
---

# MDN — ContactAddress

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Contact Picker API](Web-API-Contact_Picker_API--709f2d0c0e.md) · [ContactsManager: select() method](Web-API-ContactsManager-select--921dd3bb24.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contactaddress/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contactaddress/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ContactAddress`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress)

The **`ContactAddress`** interface of the [Contact Picker API](Web-API-Contact_Picker_API--709f2d0c0e.md) represents a physical address. Instances of this interface are retrieved from the `address` property of the objects returned by [ContactsManager.select()](Web-API-ContactsManager-select--921dd3bb24.md).

It may be useful to refer to the Universal Postal Union website's [Addressing S42 standard](https://www.upu.int/en/Postal-Solutions/Programmes-Services/Addressing-Solutions#addressing-s42-standard) materials, which provide information about international standards for postal addresses.

## Instance properties

- [ContactAddress.addressLine](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress/addressLine) *[read-only]* *[experimental]*
  - : An array of strings providing each line of the address not included among the other properties. The exact size and content varies by country or location and can include, for example, a street name, house number, apartment number, rural delivery route, descriptive instructions, or post office box number.
- [ContactAddress.country](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress/country) *[read-only]* *[experimental]*
  - : A string specifying the country in which the address is located, using the [ISO-3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) standard. The string is always given in its canonical upper-case form. Some examples of valid `country` values: `"US"`, `"GB"`, `"CN"`, or `"JP"`.
- [ContactAddress.city](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress/city) *[read-only]* *[experimental]*
  - : A string which contains the city or town portion of the address.
- [ContactAddress.dependentLocality](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress/dependentLocality) *[read-only]* *[experimental]*
  - : A string giving the dependent locality or sublocality within a city, for example, a neighborhood, borough, district, or UK dependent locality.
- [ContactAddress.organization](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress/organization) *[read-only]* *[experimental]*
  - : A string specifying the name of the organization, firm, company, or institution at the address.
- [ContactAddress.phone](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress/phone) *[read-only]* *[experimental]*
  - : A string specifying the telephone number of the recipient or contact person.
- [ContactAddress.postalCode](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress/postalCode) *[read-only]* *[experimental]*
  - : A string specifying a code used by a jurisdiction for mail routing, for example, the ZIP code in the United States or the PIN code in India.
- [ContactAddress.recipient](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress/recipient) *[read-only]* *[experimental]*
  - : A string giving the name of the recipient, purchaser, or contact person at the address.
- [ContactAddress.region](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress/region) *[read-only]* *[experimental]*
  - : A string containing the top level administrative subdivision of the country, for example a state, province, oblast, or prefecture.
- [ContactAddress.sortingCode](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress/sortingCode) *[read-only]* *[experimental]*
  - : A string providing a postal sorting code such as is used in France.

## Instance methods

- [ContactAddress.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `ContactAddress` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Examples

The following example prompts the user to select contacts, then prints the first returned address to the console.

```js
const props = ["address"];
const opts = { multiple: true };

async function getContacts() {
  try {
    const contacts = await navigator.contacts.select(props, opts);
    const contactAddress = contacts[0].address[0];
    console.log(contactAddress);
  } catch (ex) {
    // Handle any errors here.
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContactAddress)

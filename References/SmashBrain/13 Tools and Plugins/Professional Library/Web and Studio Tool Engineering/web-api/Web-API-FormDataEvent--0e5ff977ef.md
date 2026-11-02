---
title: MDN — FormDataEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/FormDataEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 99d3961e6571ac55dfed2c0f91ba07e967c0717a17fd4c2eb8b07e160db18746
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — FormDataEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [FormData](Web-API-FormData--8065b9d797.md) · [FormData: FormData() constructor](Web-API-FormData-FormData--d6f850a92d.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [Window: fetch() method](Web-API-Window-fetch--920006feb5.md) · [Using FormData Objects](Web-API-XMLHttpRequest_API-Using_FormData_Objects--0ed3fab177.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/FormDataEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/formdataevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/formdataevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.FormDataEvent`

## Reference text

The **`FormDataEvent`** interface represents a [`formdata` event](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/formdata_event) — such an event is fired on an [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) object after the entry list representing the form's data is constructed. This happens when the form is submitted, but can also be triggered by the invocation of a [FormData()](Web-API-FormData-FormData--d6f850a92d.md) constructor.

This allows a [FormData](Web-API-FormData--8065b9d797.md) object to be quickly obtained in response to a `formdata` event firing, rather than needing to put it together yourself when you wish to submit form data via a method like [fetch()](Web-API-Window-fetch--920006feb5.md) (see [Using FormData objects](Web-API-XMLHttpRequest_API-Using_FormData_Objects--0ed3fab177.md)).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FormDataEvent)

## Constructor

- [FormDataEvent()](https://developer.mozilla.org/en-US/docs/Web/API/FormDataEvent/FormDataEvent)
  - : Creates a new `FormDataEvent` object instance.

## Instance properties

_Inherits properties from its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

- [FormDataEvent.formData](https://developer.mozilla.org/en-US/docs/Web/API/FormDataEvent/formData) *[read-only]*
  - : Contains the [FormData](Web-API-FormData--8065b9d797.md) object representing the data contained in the form when the event was fired.

## Instance methods

_Inherits methods from its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

## Examples

```js
// grab reference to form

const formElem = document.querySelector("form");

// submit handler

formElem.addEventListener("submit", (e) => {
  // on form submission, prevent default
  e.preventDefault();

  console.log(form.querySelector('input[name="field1"]')); // FOO
  console.log(form.querySelector('input[name="field2"]')); // BAR

  // construct a FormData object, which fires the formdata event
  const formData = new FormData(formElem);
  // formdata gets modified by the formdata event
  console.log(formData.get("field1")); // foo
  console.log(formData.get("field2")); // bar
});

// formdata handler to retrieve data

formElem.addEventListener("formdata", (e) => {
  console.log("formdata fired");

  // modifies the form data
  const formData = e.formData;
  formData.set("field1", formData.get("field1").toLowerCase());
  formData.set("field2", formData.get("field2").toLowerCase());
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FormDataEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/FormDataEvent)

## See also

- [fetch()](Web-API-Window-fetch--920006feb5.md)
- [FormData](Web-API-FormData--8065b9d797.md)
- [Using FormData objects](Web-API-XMLHttpRequest_API-Using_FormData_Objects--0ed3fab177.md)
- [Form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md)

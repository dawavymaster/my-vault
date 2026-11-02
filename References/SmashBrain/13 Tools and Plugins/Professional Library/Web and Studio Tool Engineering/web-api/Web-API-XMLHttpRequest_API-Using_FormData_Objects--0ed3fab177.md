---
title: MDN — Using FormData Objects
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/Using_FormData_Objects
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bc5f7bc71ab408cb68093e8cf07c068dc89bc5e11a94d0b209dd61adc1f1b288
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 758
---

# MDN — Using FormData Objects

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Blob: Blob() constructor](Web-API-Blob-Blob--34c1986954.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [Using the Fetch API](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md) · [File](Web-API-File--8e419181af.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/Using_FormData_Objects) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest_api/using_formdata_objects/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest_api/using_formdata_objects/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — XMLHttpRequest API](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest_API/Using_FormData_Objects)

The [`FormData`](Web-API-FormData--8065b9d797.md) object lets you compile a set of key/value pairs to send using the [Fetch](Web-API-Fetch_API--d5bc7c93f8.md) or [XMLHttpRequest](Web-API-XMLHttpRequest_API--9fcd726342.md) API. It is primarily intended for use in sending form data, but can be used independently from forms in order to transmit keyed data. The transmitted data is in the same format that the form's [submit()](Web-API-HTMLFormElement-submit--d8d2b23d62.md) method would use to send the data if the form's encoding type were set to `multipart/form-data`.

## Creating a `FormData` object from scratch

You can build a `FormData` object yourself, instantiating it then appending fields to it by calling its [append()](Web-API-FormData-append--d9f080dcad.md) method, like this:

```js
const send = document.querySelector("#send");

send.addEventListener("click", async () => {
  const formData = new FormData();
  formData.append("username", "Groucho");
  formData.append("accountNum", 123456);

  // A file <input> element
  const avatar = document.querySelector("#avatar");
  formData.append("avatar", avatar.files[0]);

  // JavaScript file-like object
  const content = '<q id="a"><span id="b">hey!</span></q>';
  const blob = new Blob([content], { type: "text/xml" });
  formData.append("webmasterFile", blob);

  const response = await fetch("http://example.org/post", {
    method: "POST",
    body: formData,
  });
  console.log(await response.json());
});
```

> [!NOTE]
> The fields `"avatar"` and `"webmasterFile"` both contain a file. The number assigned to the field `"accountNum"` is immediately converted into a string by the [`FormData.append()`](Web-API-FormData-append--d9f080dcad.md) method (the field's value can be a [Blob](Web-API-Blob--ebae84163e.md), [File](Web-API-File--8e419181af.md), or a string. If the value is neither a `Blob` nor a `File`, the value is converted to a string).

This example builds a `FormData` instance containing values for fields named `"username"`, `"accountNum"`, `"avatar"` and `"webmasterFile"`, then uses [fetch()](Web-API-Window-fetch--920006feb5.md) to send the form's data. The field `"webmasterFile"` is a [Blob](Web-API-Blob--ebae84163e.md). A `Blob` object represents a file-like object of immutable, raw data. Blobs represent data that isn't necessarily in a JavaScript-native format. The [File](Web-API-File--8e419181af.md) interface is based on `Blob`, inheriting blob functionality and expanding it to support files on the user's system. In order to build a `Blob` you can invoke [the `Blob()` constructor](Web-API-Blob-Blob--34c1986954.md).

## Retrieving a `FormData` object from an HTML form

To construct a `FormData` object that contains the data from an existing [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md), specify that form element when creating the `FormData` object:

> [!NOTE]
> `FormData` will only use input fields that use the `name` attribute.

```js
const formData = new FormData(someFormElement);
```

For example:

```js
const send = document.querySelector("#send");

send.addEventListener("click", async () => {
  // A <form> element
  const userInfo = document.querySelector("#user-info");
  const formData = new FormData(userInfo);

  const response = await fetch("http://example.org/post", {
    method: "POST",
    body: formData,
  });
  console.log(await response.json());
});
```

You can also append additional data to the `FormData` object between retrieving it from a form and sending it, like this:

```js
const send = document.querySelector("#send");

send.addEventListener("click", async () => {
  const userInfo = document.querySelector("#user-info");
  const formData = new FormData(userInfo);
  formData.append("serialnumber", 12345);

  const response = await fetch("http://example.org/post", {
    method: "POST",
    body: formData,
  });
  console.log(await response.json());
});
```

This lets you augment the form's data before sending it along, to include additional information that's not necessarily user-editable.

## Sending files using a `FormData` object

You can also send files using `FormData`. Include an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element of type `file` in your [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md):

```html
<form enctype="multipart/form-data" method="post" name="fileinfo" id="fileinfo">
  <p>
    <label
      >Your email address:
      <input
        type="email"
        autocomplete="on"
        name="userid"
        placeholder="email"
        required
        size="32"
        maxlength="64" />
    </label>
  </p>
  <p>
    <label
      >Custom file label:
      <input type="text" name="file-label" size="12" maxlength="32" />
    </label>
  </p>
  <p>
    <label
      >File to stash:
      <input type="file" name="file" required />
    </label>
  </p>
  <p>
    <input type="submit" value="Stash the file!" />
  </p>
</form>
```

Then you can send it using code like the following:

```js
const form = document.querySelector("#fileinfo");

form.addEventListener("submit", async (event) => {
  const formData = new FormData(form);

  formData.append("CustomField", "This is some extra data");

  const response = await fetch("stash.php", {
    method: "POST",
    body: formData,
  });
  event.preventDefault();
});
```

> [!NOTE]
> If you pass in a reference to the form, the [request HTTP method](../web-http/Web-HTTP-Reference-Methods--8deb07e25e.md) specified in the form will be used over the method specified in the `open()` call.

> [!WARNING]
> When using `FormData` to submit POST requests using [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) or the [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) with the `multipart/form-data` content type (e.g., when uploading files and blobs to the server), _do not_ explicitly set the [`Content-Type`](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header on the request. Doing so will prevent the browser from being able to set the `Content-Type` header with the boundary expression it will use to delimit form fields in the request body.

You can also append a [File](Web-API-File--8e419181af.md) or [Blob](Web-API-Blob--ebae84163e.md) directly to the [FormData](Web-API-FormData--8065b9d797.md) object, like this:

```js
data.append("myfile", myBlob, "filename.txt");
```

When using the [append()](Web-API-FormData-append--d9f080dcad.md) method it is possible to use the third optional parameter to pass a filename inside the `Content-Disposition` header that is sent to the server. When no filename is specified (or the parameter isn't supported), the name "blob" is used.

## Using a `formdata` event

The [`formdata` event](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/formdata_event), more recent than the [FormData](Web-API-FormData--8065b9d797.md) object, is fired on an [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) object after the entry list representing the form's data is constructed. This happens when the form is submitted, but can also be triggered by the invocation of a [FormData()](Web-API-FormData-FormData--d6f850a92d.md) constructor.

This allows a [FormData](Web-API-FormData--8065b9d797.md) object to be quickly obtained in response to a `formdata` event firing, rather than needing to put it together yourself.

For example, in the JavaScript we can reference a form:

```js
const formElem = document.querySelector("form");
```

In our [`submit` event](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md) handler we use [`preventDefault`](Web-API-Event-preventDefault--09dc14c50e.md) to stop the default form submission, then invoke a [FormData()](Web-API-FormData-FormData--d6f850a92d.md) constructor to trigger the `formdata` event:

```js
formElem.addEventListener("submit", (e) => {
  // on form submission, prevent default
  e.preventDefault();

  // construct a FormData object, which fires the formdata event
  new FormData(formElem);
});
```

When the `formdata` event fires we can access the [FormData](Web-API-FormData--8065b9d797.md) object using [FormDataEvent.formData](https://developer.mozilla.org/en-US/docs/Web/API/FormDataEvent/formData), then do what we like with it (below we post it to the server using [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)).

```js
formElem.addEventListener("formdata", (e) => {
  console.log("formdata fired");

  // Get the form data from the event object
  const data = e.formData;
  for (const value of data.values()) {
    console.log(value);
  }

  // Submit the data via fetch()
  fetch("/formHandler", {
    method: "POST",
    body: data,
  });
});
```

## Gotchas

The `FormData` object doesn't include data from the fields that are disabled or the fieldsets that are disabled.

## See also

- [Using the Fetch API](Web-API-Fetch_API-Using_Fetch--4d07fe6327.md)
- [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md)
- [Blob](Web-API-Blob--ebae84163e.md)
- [Typed Arrays](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md)

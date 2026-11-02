---
title: MDN — Sending forms through JavaScript
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Sending_forms_through_JavaScript
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 60c1279ca4414255514f4e09b94c44330b784374c9e5c5ead7100c1df14f3de7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 605
---

# MDN — Sending forms through JavaScript

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Submit button](../glossary/Glossary-Submit_button--ce9ed6e1c8.md) · [Sending form data](Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md) · [Blob](../web-api/Web-API-Blob--ebae84163e.md) · [Event: preventDefault() method](../web-api/Web-API-Event-preventDefault--09dc14c50e.md) · [File](../web-api/Web-API-File--8e419181af.md) · [FormData](../web-api/Web-API-FormData--8065b9d797.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Sending_forms_through_JavaScript) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/sending_forms_through_javascript/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/sending_forms_through_javascript/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

When a user submits an HTML form, for example by clicking the [submit button](../glossary/Glossary-Submit_button--ce9ed6e1c8.md), the browser makes an [HTTP](../web-http/Web-HTTP--b32a60486b.md) request to send the data in the form. But instead of this declarative approach, web apps sometimes use JavaScript APIs such as [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) to send data programmatically to an endpoint that expects a form submission. This article explains why this is an important use case and how to do it.

## Why use JavaScript to submit form data?

Standard HTML form submission, as described in our article on [sending form data](Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md), loads the URL where the data was sent, which means the browser window navigates with a full page load.

However, many web apps, especially [progressive web apps](https://developer.mozilla.org/en-US/docs/Glossary/progressive%20web%20apps) and [single-page apps](https://developer.mozilla.org/en-US/docs/Glossary/SPA), use JavaScript APIs to request data from the server and update the relevant parts of the page, avoiding the overhead of a full page load.

For this reason, when these web apps want to submit form data, they use HTML forms only to collect input from the user, but not for data submission. When the user tries to send the data, the application takes control and sends the data using a JavaScript API such as [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md).

## The problem with JavaScript form submission

If the server endpoint to which the web app sends the form data is under the web app developer's control, then they can send the form data in any way they choose: for example, as a JSON object.

However, if the server endpoint is expecting a form submission, the web app must encode the data in a particular way. For example, if the data is just textual, it is made of URL-encoded lists of key/value pairs and sent with a [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) of `application/x-www-form-urlencoded`. If the form includes binary data, it must be sent using the `multipart/form-data` content type.

The [FormData](../web-api/Web-API-FormData--8065b9d797.md) interface takes care of the process of encoding data in this way, and in the rest of this article we'll provide a quick introduction to `FormData`. For more details, see our guide to [Using FormData objects](../web-api/Web-API-XMLHttpRequest_API-Using_FormData_Objects--0ed3fab177.md).

## Building a `FormData` object manually

You can populate a `FormData` object by calling the object's [append()](../web-api/Web-API-FormData-append--d9f080dcad.md) method for each field you want to add, passing in the field's name and value. The value can be a string, for text fields, or a [Blob](../web-api/Web-API-Blob--ebae84163e.md), for binary fields, including [File](../web-api/Web-API-File--8e419181af.md) objects.

In the following example we send data as a form submission when the user clicks a button:

```js
async function sendData(data) {
  // Construct a FormData instance
  const formData = new FormData();

  // Add a text field
  formData.append("name", "Pomegranate");

  // Add a file
  const selection = await window.showOpenFilePicker();
  if (selection.length > 0) {
    const file = await selection[0].getFile();
    formData.append("file", file);
  }

  try {
    const response = await fetch("https://example.org/post", {
      method: "POST",
      // Set the FormData instance as the request body
      body: formData,
    });
    console.log(await response.json());
  } catch (e) {
    console.error(e);
  }
}

const send = document.querySelector("#send");
send.addEventListener("click", sendData);
```

1. We first construct a new, empty, `FormData` object.

2. Next, we call `append()` twice, to add two items to the `FormData` object: a text field and a file.

3. Finally, we make a [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request using the `fetch()` API, setting the `FormData` object as the request body.

Note that we don't have to set the [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header: the correct header is automatically set when we pass a `FormData` object into `fetch()`.

## Associating a `FormData` object and a `<form>`

If the data you're submitting is really coming from a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md), you can populate the `FormData` instance by passing the form into the `FormData` constructor.

Suppose our HTML declares a `<form>` element:

```html
<form id="userinfo">
  <p>
    <label for="username">Enter your name:</label>
    <input type="text" id="username" name="username" value="Dominic" />
  </p>
  <p>
    <label for="avatar">Select an avatar</label>
    <input type="file" id="avatar" name="avatar" required />
  </p>
  <input type="submit" value="Submit" />
</form>
```

The form includes a text input, a file input, and a submit button.

The JavaScript is as follows:

```js
const form = document.querySelector("#userinfo");

async function sendData() {
  // Associate the FormData object with the form element
  const formData = new FormData(form);

  try {
    const response = await fetch("https://example.org/post", {
      method: "POST",
      // Set the FormData instance as the request body
      body: formData,
    });
    console.log(await response.json());
  } catch (e) {
    console.error(e);
  }
}

// Take over form submission
form.addEventListener("submit", (event) => {
  event.preventDefault();
  sendData();
});
```

We add a submit event handler for the form element. This first calls [preventDefault()](../web-api/Web-API-Event-preventDefault--09dc14c50e.md) to prevent the browser's built-in form submission, so we can take over. Then we call `sendData()`, which retrieves the form element and passes it into the `FormData` constructor.

After that, we send the `FormData` instance as an HTTP `POST` request, using `fetch()`.

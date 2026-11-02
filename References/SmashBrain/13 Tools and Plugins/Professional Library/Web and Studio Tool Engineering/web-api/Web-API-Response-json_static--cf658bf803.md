---
title: 'MDN — Response: json() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Response/json_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c0e7dcf49158c0b8ad04ad714eb7498de9d8c004970c7dd824ab9e99a879fa4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 448
---

# MDN — Response: json() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Headers](Web-API-Headers--e883701e06.md) · [Response](Web-API-Response--3be930f95e.md) · [Response: Response() constructor](Web-API-Response-Response--9d25c8b52d.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) · [Content-Type header](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Response/json_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/json_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/response/json_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.Response.json_static`

## Reference text

*[worker availability: see upstream page]*

The **`json()`** static method of the [Response](Web-API-Response--3be930f95e.md) interface returns a `Response` that contains the provided JSON data as body, and a [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header which is set to `application/json`.
The response status, status message, and additional headers can also be set.

The method makes it easy to create `Response` objects for returning JSON encoded data.
[Service workers](Web-API-Service_Worker_API--dd1581f80f.md), for example, intercept fetch requests made by a browser, and might use `json()` to construct a `Response` from cached JSON data to return to the main thread.
The `json()` method can also be used in server code to return JSON data for [single page applications](https://developer.mozilla.org/en-US/docs/Glossary/SPA), and any other applications where a JSON response is expected.

## Syntax

```js-nolint
Response.json(data)
Response.json(data, options)
```

### Parameters

- `data`
  - : The JSON data to be used as the response body.
- `options` *[optional]*
  - : An options object containing settings for the response, including the status code, status text, and headers.
    This is the same as the options parameter of the [Response()](Web-API-Response-Response--9d25c8b52d.md) constructor.
    - `status`
      - : The status code for the response, such as `200`.
    - `statusText`
      - : The status message associated with the status code.
        For a status of `200` this might be `OK`.
    - `headers`
      - : Any headers you want to add to your response, contained within a [Headers](Web-API-Headers--e883701e06.md) object or object literal of [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) key/value pairs (see [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) for a reference).

### Return value

A [Response](Web-API-Response--3be930f95e.md) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `data` cannot be converted to a JSON string.
    This might happen if the data is a JavaScript object that has method, or that has a circular reference, or if the passed object is `undefined`.

## Examples

### Response with JSON data

This live example shows how you can create a JSON response object, and logs the newly created object for inspection (the logging code is hidden as it is not relevant).

```html hidden
<pre id="log"></pre>
```

```js hidden
const logElement = document.getElementById("log");
function log(text) {
  logElement.innerText += `${text}\n`;
}

async function logResponse(response) {
  const responseText = await response.text();
  log(`body: ${responseText}`);
  response.headers.forEach((header) => log(`header: ${header}`));
  log(`status: ${response.status}`);
  log(`statusText: ${response.statusText}`);
  log(`type: ${response.type}`);
  log(`url: ${response.url}`);
  log(`ok: ${response.ok}`);
  log(`redirected: ${response.redirected}`);
  log(`bodyUsed: ${response.bodyUsed}`);
}
```

The code below creates a `Response` object with JSON body `{ my: "data" }` and header set to `application/json`.

```js
const jsonResponse = Response.json({ my: "data" });
logResponse(jsonResponse);
```

The object has the following properties.
Note the body and header are set as expected, and that the default status is set to `200`.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/json_static)

### Response with JSON data and options

This example shows how you can create a JSON response object with `status` and `statusText` options.

```html hidden
<pre id="log"></pre>
```

```js hidden
const logElement = document.getElementById("log");
function log(text) {
  logElement.innerText += `${text}\n`;
}

async function logResponse(response) {
  const responseText = await response.text();
  log(`body: ${responseText}`);
  response.headers.forEach((header) => log(`header: ${header}`));
  log(`status: ${response.status}`);
  log(`statusText: ${response.statusText}`);
  log(`type: ${response.type}`);
  log(`url: ${response.url}`);
  log(`ok: ${response.ok}`);
  log(`redirected: ${response.redirected}`);
  log(`bodyUsed: ${response.bodyUsed}`);
}
```

The code below creates a `Response` object with JSON body `{ some: "data", more: "information" }` and header set to `application/json`.
It also sets the status to `307` and sets the appropriate status text ("Temporary Redirect").

```js
const jsonResponse = Response.json(
  { some: "data", more: "information" },
  { status: 307, statusText: "Temporary Redirect" },
);
logResponse(jsonResponse);
```

The object has the following properties, which are set as expected.
Note that the `ok` property of the response changed to `false` as the status value is not in the range of 200 to 299.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/json_static)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/json_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Response/json_static)

## See also

- [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

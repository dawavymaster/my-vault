---
title: MDN — PATCH request method
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/PATCH
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 442b755c87e8d570ea3abaddd6f84739f625771d5994a703b78bbb4277512b08
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 549
---

# MDN — PATCH request method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cacheable](../glossary/Glossary-Cacheable--a85b2f5ca1.md) · [Idempotent](../glossary/Glossary-Idempotent--1653046f47.md) · [Safe (HTTP Methods)](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/PATCH) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/methods/patch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/methods/patch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-method`
- spec-urls: `https://www.rfc-editor.org/info/rfc5789/`

## Reference text

The **`PATCH`** HTTP method applies partial modifications to a resource.

`PATCH` is somewhat analogous to the "update" concept found in [CRUD](https://developer.mozilla.org/en-US/docs/Glossary/CRUD) (in general, HTTP is different than [CRUD](https://developer.mozilla.org/en-US/docs/Glossary/CRUD), and the two should not be confused).

In comparison with [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md), a `PATCH` serves as a set of instructions for modifying a resource, whereas `PUT` represents a complete replacement of the resource.
A `PUT` request is always [idempotent](../glossary/Glossary-Idempotent--1653046f47.md) (repeating the same request multiple times results in the resource remaining in the same state), whereas a `PATCH` request may not always be idempotent.
For instance, if a resource includes an auto-incrementing counter, a `PUT` request will overwrite the counter (since it replaces the entire resource), but a `PATCH` request may not.

Like [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md), a `PATCH` request can potentially have side effects on other resources.

A server can advertise support for `PATCH` by adding it to the list in the [Allow](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Allow) or [Access-Control-Allow-Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Methods) (for [CORS](Web-HTTP-Guides-CORS--171fb169f5.md)) response headers.
Another implicit indication that `PATCH` is supported is the [Accept-Patch](Web-HTTP-Reference-Headers-Accept-Patch--ac9a185faf.md) header (usually after an [OPTIONS](Web-HTTP-Reference-Methods-OPTIONS--48ada60a56.md) request on a resource), which lists the media-types the server is able to understand in a `PATCH` request for a resource.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Request has body</th>
      <td>Yes</td>
    </tr>
    <tr>
      <th scope="row">Successful response has body</th>
      <td>May</td>
    </tr>
    <tr>
      <th scope="row">[Safe](../glossary/Glossary-Safe-HTTP--2a462c8c22.md)</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">[Idempotent](../glossary/Glossary-Idempotent--1653046f47.md)</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">[Cacheable](../glossary/Glossary-Cacheable--a85b2f5ca1.md)</th>
      <td>Only if freshness information is included</td>
    </tr>
    <tr>
      <th scope="row">
        Allowed in <a href="../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md">HTML forms</a>
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
PATCH <request-target>["?"<query>] HTTP/1.1
```

- `<request-target>`
  - : Identifies the target resource of the request when combined with the information provided in the [Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host) header.
    This is an absolute path (e.g., `/path/to/file.html`) in requests to an origin server, and an absolute URL in requests to proxies (e.g., `http://www.example.com/path/to/file.html`).
- `<query>` *[optional]*
  - : An optional query component preceded by a question-mark `?`.
    Often used to carry identifying information in the form of `key=value` pairs.

## Examples

### Successfully modifying a resource

Assume there is a resource on the server representing a user with a numeric ID of `123` in the following format:

```json
{
  "firstName": "Example",
  "LastName": "User",
  "userId": 123,
  "signupDate": "2024-09-09T21:48:58Z",
  "status": "active",
  "registeredDevice": {
    "id": 1,
    "name": "personal",
    "manufacturer": {
      "name": "Hardware corp"
    }
  }
}
```

Instead of sending a JSON object to fully overwrite a resource, a `PATCH` modifies only specific parts of the resource.
This request updates the `status` field:

```http
PATCH /users/123 HTTP/1.1
Host: example.com
Content-Type: application/json
Content-Length: 27
Authorization: Bearer ABC123

{
  "status": "suspended"
}
```

The interpretation and authentication of the `PATCH` request depend on the implementation.
Success can be indicated by any of the [successful response status codes](Web-HTTP-Reference-Status--c471266999.md).
In this example, a [204 No Content](Web-HTTP-Reference-Status-204--6772c75135.md) is used as there's no need to transmit a body with additional context about the operation.
An [ETag](Web-HTTP-Reference-Headers-ETag--fa929a4aeb.md) is provided so the caller can perform a [conditional request](Web-HTTP-Guides-Conditional_requests--c7a11c1f9d.md) in future:

```http
HTTP/1.1 204 No Content
Content-Location: /users/123
ETag: "e0023aa4f"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/PATCH)

## Browser compatibility

The browser doesn't use the `PATCH` method for user-initiated actions, so "browser compatibility" doesn't apply.
Developers can set this request method using [`fetch()`](../web-api/Web-API-Window-fetch--920006feb5.md).

## See also

- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md)
- [204](Web-HTTP-Reference-Status-204--6772c75135.md)
- [Allow](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Allow), [Access-Control-Allow-Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Methods) headers
- [Accept-Patch](Web-HTTP-Reference-Headers-Accept-Patch--ac9a185faf.md) – specifies the patch document formats accepted by the server
- [JSON Patch Generator](https://jsoning.com/jsonpatch/)

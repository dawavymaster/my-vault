---
title: MDN — Content-Type header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a945b3ed1f2c90b31effe666ad200161f2bf32372026bf045dcfefc680074f4e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 571
---

# MDN — Content-Type header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Properly configuring server MIME types](../learn_web_development/Learn_web_development-Extensions-Server-side-Configuring_server_M--6e5daa0320.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) · [Media types (MIME types)](Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [Accept header](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Accept-Encoding header](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md) · [Accept-Language header](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Content-Type`

## Reference text

The HTTP **`Content-Type`** [representation header](https://developer.mozilla.org/en-US/docs/Glossary/representation%20header) is used to indicate the original [media type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) of a resource before any content encoding is applied.

In responses, the `Content-Type` header informs the client about the media type of the returned data.
In requests such as [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) or [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md), the client uses the `Content-Type` header to specify the type of content being sent to the server.
If a server implementation or configuration is strict about content type handling, a [415](Web-HTTP-Reference-Status-415--32ffd9dc16.md) client error response may be returned.

The `Content-Type` header differs from [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md) in that `Content-Encoding` helps the recipient understand how to decode data to its original form.

> [!NOTE]
> This value may be ignored if browsers perform [MIME sniffing](Web-HTTP-Guides-MIME_types--58888ec1a1.md) (or content sniffing) on responses.
> To prevent browsers from using MIME sniffing, set the [X-Content-Type-Options](Web-HTTP-Reference-Headers-X-Content-Type-Options--dc4c6eb0e8.md) header value to `nosniff`.
> See [MIME type verification](../web-security/Web-Security-Practical_implementation_guides-MIME_types--69d8c097b1.md) for more details.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Representation header](https://developer.mozilla.org/en-US/docs/Glossary/Representation%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
    </tr>
    <tr>
      <th scope="row">
        [CORS-safelisted response header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20response%20header)
      </th>
      <td>Yes</td>
    </tr>
    <tr>
      <th scope="row">
        [CORS-safelisted request header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header)
      </th>
      <td>
        Yes*
      </td>
    </tr>
  </tbody>
</table>

\* Values can't contain a [CORS-unsafe request header byte](https://fetch.spec.whatwg.org/#cors-unsafe-request-header-byte): `"():<>?@[\]{},`, Delete `0x7F`, and control characters `0x00` to `0x19` except for Tab `0x09`.
It also needs to have a media type of its parsed value (ignoring parameters) of either `application/x-www-form-urlencoded`, `multipart/form-data`, or `text/plain`.

## Syntax

```plain
Content-Type: <media-type>
```

For example:

```http
Content-Type: text/html; charset=utf-8
Content-Type: multipart/form-data; boundary=ExampleBoundaryString
```

## Directives

- `<media-type>`
  - : The [media type](Web-HTTP-Guides-MIME_types--58888ec1a1.md) of the resource or data.
    May contain the following parameters:
    - **`charset`**: Indicates the [character encoding](https://developer.mozilla.org/en-US/docs/Glossary/character%20encoding) standard used.
      The value is case insensitive but lowercase is preferred.
    - **`boundary`**: For multipart entities, the `boundary` parameter is required.
      It is used to demarcate the boundaries of the multiple parts of the message.
      The value consists of 1 to 70 characters (not ending with white space) known to be robust in the context of different systems (e.g., email gateways).
      Often, the header boundary is prepended by two dashes in the request body, and the final boundary has two dashes appended at the end.

## Examples

### Serving assets with correct content type

In the following two example responses, JavaScript and CSS assets are served using `text/javascript` for JavaScript and `text/css` for CSS.
The correct content type for these resources helps the browser handle them more securely and with better performance.
See [Properly configuring server MIME types](../learn_web_development/Learn_web_development-Extensions-Server-side-Configuring_server_M--6e5daa0320.md) for more information.

```http
HTTP/1.1 200
content-encoding: br
content-type: text/javascript; charset=utf-8
vary: Accept-Encoding
date: Fri, 21 Jun 2024 14:02:25 GMT
content-length: 2978

const videoPlayer=document.getElementById...
```

```http
HTTP/3 200
server: nginx
date: Wed, 24 Jul 2024 16:53:02 GMT
content-type: text/css
vary: Accept-Encoding
content-encoding: br

.super-container{clear:both;max-width:100%}...
```

### `Content-Type` in multipart forms

In a [POST](Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request resulting from an HTML form submission, the `Content-Type` of the request is specified by the `enctype` attribute on the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element.

```html
<form action="/foo" method="post" enctype="multipart/form-data">
  <input type="text" name="description" value="Description input value" />
  <input type="file" name="myFile" />
  <button type="submit">Submit</button>
</form>
```

The request looks something like the following example with some headers omitted for brevity.
In the request, a boundary of `ExampleBoundaryString` is used for illustration, but in practice, a browser would create a string more like this `---------------------------1003363413119651595289485765`.

```http
POST /foo HTTP/1.1
Content-Length: 68137
Content-Type: multipart/form-data; boundary=ExampleBoundaryString

--ExampleBoundaryString
Content-Disposition: form-data; name="description"

Description input value
--ExampleBoundaryString
Content-Disposition: form-data; name="myFile"; filename="foo.txt"
Content-Type: text/plain

[content of the file foo.txt chosen by the user]
--ExampleBoundaryString--
```

### `Content-Type` in URL-encoded form submission

When forms don't involve file uploads and are using simpler fields, URL-encoded forms may be more convenient where the form data is included in the request body:

```html
<form action="/submit" method="post">
  <label for="comment">Comment:</label>
  <input type="text" id="comment" name="comment" value="Hello!" />
  <button type="submit">Submit</button>
</form>
```

```http
POST /submit HTTP/1.1
Host: example.com
Content-Type: application/x-www-form-urlencoded
Content-Length: 16

comment=Hello%21
```

### `Content-Type` in a REST API using JSON

Many [REST](https://developer.mozilla.org/en-US/docs/Glossary/REST) APIs use `application/json` as a content type which is convenient for machine-to-machine communication or programmatic interaction.
The following example shows a [201 Created](Web-HTTP-Reference-Status-201--15f471f688.md) response showing the result of a successful request:

```http
HTTP/1.1 201 Created
Content-Type: application/json

{
  "message": "New user created",
  "user": {
    "id": 123,
    "firstName": "Paul",
    "lastName": "Klee",
    "email": "p.klee@example.com"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Type)

## See also

- [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md), [Accept-Encoding](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md), [Accept-Language](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md) headers
- [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md)
- [Content-Encoding](Web-HTTP-Reference-Headers-Content-Encoding--943fa9c90b.md)
- [Content-Disposition](Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md)
- [206 Partial Content](Web-HTTP-Reference-Status-206--32d1cc2235.md)
- [X-Content-Type-Options](Web-HTTP-Reference-Headers-X-Content-Type-Options--dc4c6eb0e8.md)

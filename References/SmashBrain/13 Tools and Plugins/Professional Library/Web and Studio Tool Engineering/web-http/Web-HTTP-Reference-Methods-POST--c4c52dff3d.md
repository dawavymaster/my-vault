---
title: MDN — POST request method
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/POST
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c4fea2fa025496a74dca8f5a55f04f3d6fa373814d7eb29c1babd7eb60810764
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 644
---

# MDN — POST request method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cacheable](../glossary/Glossary-Cacheable--a85b2f5ca1.md) · [Idempotent](../glossary/Glossary-Idempotent--1653046f47.md) · [Percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) · [Safe (HTTP Methods)](../glossary/Glossary-Safe-HTTP--2a462c8c22.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/POST) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/methods/post/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/methods/post/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-method`
- browser-compat: `http.methods.POST`

## Reference text

The **`POST`** HTTP method sends data to the server. The type of the body of the request is indicated by the [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header.

The difference between [PUT](Web-HTTP-Reference-Methods-PUT--e2f7affe00.md) and `POST` is that `PUT` is [idempotent](../glossary/Glossary-Idempotent--1653046f47.md): calling it once is no different from calling it several times successively (there are no _side_ effects).
Successive identical `POST` requests may have additional effects, such as creating the same order several times.

[HTML forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) typically send data using `POST` and this usually results in a change on the server.
For HTML forms the format/encoding of the body content is determined by the [`enctype`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element or the [`formenctype`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute of the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) or [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements.
The encoding may be one of the following:

- `application/x-www-form-urlencoded`: the keys and values are encoded in key-value tuples separated by an ampersand (`&`), with an equals symbol (`=`) between the key and the value (e.g., `first-name=Frida&last-name=Kahlo`).
  Non-alphanumeric characters in both keys and values are [percent-encoded](../glossary/Glossary-Percent-encoding--d7022a533d.md): this is the reason why this type is not suitable to use with binary data and you should use `multipart/form-data` for this purpose instead.
- `multipart/form-data`: each value is sent as a block of data ("body part"), with a user agent-defined delimiter (for example, `boundary="delimiter12345"`) separating each part.
  The keys are described in the [Content-Disposition](Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) header of each part or block of data.
- `text/plain`

When the `POST` request is sent following a [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) call, or for any other reason than an HTML form, the body can be any type.
As described in the HTTP 1.1 specification, `POST` is designed to allow a uniform method to cover the following functions:

- Annotation of existing resources
- Posting a message to a bulletin board, newsgroup, mailing list, or similar group of articles
- Adding a new user through a signup form
- Providing a block of data, such as the result of submitting a form, to a data-handling process
- Extending a database through an append operation

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Request has body</th>
      <td>Yes</td>
    </tr>
    <tr>
      <th scope="row">Successful response has body</th>
      <td>Yes</td>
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
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
POST <request-target>["?"<query>] HTTP/1.1
```

- `<request-target>`
  - : Identifies the target resource of the request when combined with the information provided in the [Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host) header.
    This is an absolute path (e.g., `/path/to/file.html`) in requests to an origin server, and an absolute URL in requests to proxies (e.g., `http://www.example.com/path/to/file.html`).
- `<query>` *[optional]*
  - : An optional query component preceded by a question-mark `?`.
    Often used to carry identifying information in the form of `key=value` pairs.

## Examples

### URL-encoded form submission

A form using `application/x-www-form-urlencoded` content encoding (the default) sends a request where the body contains the form data in `key=value` pairs, with each pair separated by an `&` symbol, as shown below:

```http
POST /test HTTP/1.1
Host: example.com
Content-Type: application/x-www-form-urlencoded
Content-Length: 27

field1=value1&field2=value2
```

### Multipart form submission

The `multipart/form-data` encoding is used when a form includes files or a lot of data.
This request body delineates each part of the form using a boundary string.
An example of a request in this format:

```http
POST /test HTTP/1.1
Host: example.com
Content-Type: multipart/form-data;boundary="delimiter12345"

--delimiter12345
Content-Disposition: form-data; name="field1"

value1
--delimiter12345
Content-Disposition: form-data; name="field2"; filename="example.txt"

value2
--delimiter12345--
```

The [Content-Disposition](Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) header indicates how the form data should be processed, specifying the field `name` and `filename`, if appropriate.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/POST)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/POST)

## See also

- [HTTP request methods](Web-HTTP-Reference-Methods--8deb07e25e.md)
- [HTTP response status codes](Web-HTTP-Reference-Status--c471266999.md)
- [HTTP headers](Web-HTTP-Reference-Headers--37f11ec82c.md)
- [Content-Type](Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header
- [Content-Disposition](Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) header
- [GET](Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) method

---
title: MDN — Content-Location header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Location
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ebf01bfdeff0bbf82b1a1c044541d212ed8620426af95f71b025417071b4fbf5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 388
---

# MDN — Content-Location header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [`<form>` HTML form element](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) · [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) · [Accept header](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Accept-Language header](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md) · [Location header](Web-HTTP-Reference-Headers-Location--03f47bd32f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Location) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-location/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-location/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Content-Location`

## Reference text

The HTTP **`Content-Location`** [representation header](https://developer.mozilla.org/en-US/docs/Glossary/representation%20header) indicates an alternate location for the returned data.
Its main use is to indicate the URL of a resource transmitted as the result of [content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md).

The `Content-Location` header is different from the [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md) header.
`Content-Location` indicates the direct URL to access the resource when [content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) has happened, allowing the client to bypass future content negotiation for this resource.
`Location`, on the other hand, indicates either the target of a `3XX` redirection or the URL of a newly created resource in a [201 Created](Web-HTTP-Reference-Status-201--15f471f688.md) response.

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
  </tbody>
</table>

## Syntax

```http
Content-Location: <url>
```

## Directives

- `<url>`
  - : A URL that can be [absolute](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) or [relative](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) to the request URL.

## Examples

### Requesting data from a server in different formats

Let's say a site's API can return data in [JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON), [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML), or
[CSV](https://en.wikipedia.org/wiki/Comma-separated_values) formats. If the URL for a particular document
is at `https://example.com/documents/foo`, the site could return different
URLs for `Content-Location` depending on the request's
[Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) header:

| Request header                        | Response header                         |
| ------------------------------------- | --------------------------------------- |
| `Accept: application/json, text/json` | `Content-Location: /documents/foo.json` |
| `Accept: application/xml, text/xml`   | `Content-Location: /documents/foo.xml`  |
| `Accept: text/plain, text/*`          | `Content-Location: /documents/foo.txt`  |

These URLs are examples — the site could serve the different filetypes with any URL
patterns it wishes, such as a [query string parameter](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/search): `/documents/foo?format=json`,
`/documents/foo?format=xml`, and so on.

Then the client could remember that the JSON version is available at that particular
URL, skipping content negotiation the next time it requests that document.

The server could also consider other [content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) headers, such
as [Accept-Language](Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md).

### Indicating the URL of a transaction's result

Say you have a
[`<form>`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) for sending
money to another user of a site.

```html
<form action="/send-payment" method="post">
  <p>
    <label>
      Who do you want to send the money to?
      <input type="text" name="recipient" />
    </label>
  </p>

  <p>
    <label>
      How much?
      <input type="number" name="amount" />
    </label>
  </p>

  <button type="submit">Send Money</button>
</form>
```

When the form is submitted, the site generates a receipt for the transaction. The
server could use `Content-Location` to indicate that receipt's URL for future
access.

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Content-Location: /my-receipts/38

<!doctype html>
(Lots of HTML…)

<p>You sent $38.00 to ExampleUser.</p>

(Lots more HTML…)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Location)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Location)

## See also

- [Location](Web-HTTP-Reference-Headers-Location--03f47bd32f.md)

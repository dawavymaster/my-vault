---
title: MDN — Accept-Language header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Language
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dcced61a2cef62a210fa9e8b7ba59497ca85ed23631a883e956ba0bf51c25b4a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 528
---

# MDN — Accept-Language header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [Quality values](../glossary/Glossary-Quality_values--eab633d3e7.md) · [Navigator: languages property](../web-api/Web-API-Navigator-languages--50326bfb6a.md) · [Content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) · [Accept header](Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Accept-Encoding header](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Language) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept-language/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/accept-language/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Accept-Language`

## Reference text

The HTTP **`Accept-Language`** [request header](https://developer.mozilla.org/en-US/docs/Glossary/request%20header) indicates the natural language and locale that the client prefers.
The server uses [content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md) to select one of the proposals and informs the client of the choice with the [Content-Language](Web-HTTP-Reference-Headers-Content-Language--3ea3298af8.md) response header.
Browsers set required values for this header according to their active user interface language.
Users can also configure additional preferred languages through browser settings.

The `Accept-Language` header generally lists the same locales as the [navigator.languages](../web-api/Web-API-Navigator-languages--50326bfb6a.md) property, with decreasing `q` values ([quality values](../glossary/Glossary-Quality_values--eab633d3e7.md)). Some browsers, like Chrome and Safari, add language-only fallback tags in `Accept-Language`. For example, `en-US,en;q=0.9,zh-CN;q=0.8,zh;q=0.7` when `navigator.languages` is `["en-US", "zh-CN"]`. For privacy purposes (reducing [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md)), both `Accept-Language` and `navigator.languages` may not include the full list of user preferences. For example, in Safari (always) and Chrome's incognito mode, only one language is listed.

This header serves as a hint when the server cannot determine the target content language otherwise (for example, use a specific URL that depends on an explicit user decision).
The server should never override an explicit user language choice. The content of `Accept-Language` is often out of a user's control (when traveling, for instance).
A user may also want to visit a page in a language different from the user interface language.

The server may send back a [406 Not Acceptable](Web-HTTP-Reference-Status-406--801ce547bd.md) error code when unable to serve content in a matching language, but this is rarely implemented.
Servers often ignore the `Accept-Language` header in such cases and send a successful response with the most appropriate resource instead for a better user experience.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Request header](https://developer.mozilla.org/en-US/docs/Glossary/Request%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>No</td>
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

\* Values can only be `0-9`, `A-Z`, `a-z`, space, or the characters `*,-.;=`.

## Syntax

```http
Accept-Language: <language>
Accept-Language: *

// Multiple types, weighted with the quality value syntax:
Accept-Language: fr-CH, fr;q=0.9, en;q=0.8, de;q=0.7, *;q=0.5
```

## Directives

- `<language>`
  - : A language tag (which is sometimes referred to as a "locale identifier").
    This consists of a 2-3 letter base language tag that indicates a language, optionally followed by additional subtags separated by `-`.
    The most common extra information is the country or region variant (like `en-US` or `fr-CA`) or the type of alphabet to use (like `sr-Latn`).
    Other variants, like the type of orthography (`de-DE-1996`), are usually not used in the context of this header.
- `*` (wildcard)
  - : Any language not matched by any other language present in the `Accept-Language` field.
- `;q=` (q-factor weighting)
  - : Any value placed in an order of preference expressed using a relative [quality value](https://developer.mozilla.org/en-US/docs/Glossary/Quality%20values) called _weight_.
    The quality value defaults to `1`.

## Examples

### Using Accept-Language headers

The following request has a preference for German using the `de` base language:

```http
Accept-Language: de
```

### Using quality values in Accept-Language

The following request indicates a stronger preference for Danish, but accepts British English and other types of English at a lower priority:

```http
Accept-Language: da, en-gb;q=0.8, en;q=0.7
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Language)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Accept-Language)

## See also

- HTTP [content negotiation](Web-HTTP-Guides-Content_negotiation--115f3a92cb.md)
- A header with the result of the content negotiation: [Content-Language](Web-HTTP-Reference-Headers-Content-Language--3ea3298af8.md)
- Other similar headers: [TE](Web-HTTP-Reference-Headers-TE--84610e6a74.md), [Accept-Encoding](Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md), [Accept](Web-HTTP-Reference-Headers-Accept--9b35a58863.md)

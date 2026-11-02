---
title: MDN — Access-Control-Allow-Origin header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a2223d5f03698218742d2320b39f14200fb76f5e3b13c6da54712f95fdccf220
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 374
---

# MDN — Access-Control-Allow-Origin header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md) · [Reason: Credential is not supported if the CORS header 'Access-Control-Allow-Origin' is '*'](Web-HTTP-Guides-CORS-Errors-CORSNotSupportingCredentials--dc638ca0a2.md) · [Cross-Origin-Resource-Policy (CORP) header](Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md) · [Origin header](Web-HTTP-Reference-Headers-Origin--4fe477d212.md) · [Vary header](Web-HTTP-Reference-Headers-Vary--c428ade074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/access-control-allow-origin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/access-control-allow-origin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Access-Control-Allow-Origin`

## Reference text

The HTTP **`Access-Control-Allow-Origin`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) indicates whether the response can be shared with requesting code from the given [origin](../glossary/Glossary-Origin--63ebd9f4a6.md).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Access-Control-Allow-Origin: *
Access-Control-Allow-Origin: <origin>
Access-Control-Allow-Origin: null
```

## Directives

- `*` (wildcard)
  - : The requesting code from any origin is allowed to access the resource.
    For requests _without credentials_, the literal value `*` can be specified as a wildcard.
    Attempting to use the wildcard with credentials [results in an error](Web-HTTP-Guides-CORS-Errors-CORSNotSupportingCredentials--dc638ca0a2.md).
- `<origin>`
  - : Specifies a single origin. If the server supports clients from multiple origins, it must return the origin for the specific client making the request.
- `null`
  - : Specifies the origin "null".
    > [!NOTE]
    > The value `null` should not be used. It may seem safe to return `Access-Control-Allow-Origin: "null"`; however, the origin of resources that use a non-hierarchical scheme (such as `data:` or `file:`) and sandboxed documents is serialized as `null`.
    > Many browsers will grant such documents access to a response with an `Access-Control-Allow-Origin: null` header, and any origin can create a hostile document with a `null` origin.
    > Therefore, the `null` value for the `Access-Control-Allow-Origin` header should be avoided.

## Examples

A response that tells the browser to allow code from any origin to access a resource will include the following:

```http
Access-Control-Allow-Origin: *
```

A response that tells the browser to allow requesting code from the origin `https://developer.mozilla.org` to access a resource will include the following:

```http
Access-Control-Allow-Origin: https://developer.mozilla.org
```

Limiting the possible `Access-Control-Allow-Origin` values to a set of allowed origins requires code on the server side to check the value of the [Origin](Web-HTTP-Reference-Headers-Origin--4fe477d212.md) request header, compare that to a list of allowed origins, and then if the [Origin](Web-HTTP-Reference-Headers-Origin--4fe477d212.md) value is in the list, set the `Access-Control-Allow-Origin` value to the same value as the [Origin](Web-HTTP-Reference-Headers-Origin--4fe477d212.md) value.

### CORS and caching

Suppose the server sends a response with an `Access-Control-Allow-Origin` value with an explicit origin (rather than the `*` wildcard). In that case, the response should also include a [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md) response header with the value `Origin` — to indicate to browsers that server responses can differ based on the value of the `Origin` request header.

```http
Access-Control-Allow-Origin: https://developer.mozilla.org
Vary: Origin
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin)

## See also

- [Origin](Web-HTTP-Reference-Headers-Origin--4fe477d212.md)
- [Vary](Web-HTTP-Reference-Headers-Vary--c428ade074.md)
- [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md)
- [Cross-Origin-Resource-Policy](Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md)

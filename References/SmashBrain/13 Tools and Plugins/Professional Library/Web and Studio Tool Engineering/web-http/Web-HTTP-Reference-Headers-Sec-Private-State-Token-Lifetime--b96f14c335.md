---
title: MDN — Sec-Private-State-Token-Lifetime header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token-Lifetime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e81753ec0ff1e4662f2fb4b3dbaa5a79daff8f47a57524df6cbde2ea8052ba3e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
upstream_status:
- experimental
---

# MDN — Sec-Private-State-Token-Lifetime header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md) · [Using the Private State Token API](../web-api/Web-API-Private_State_Token_API-Using--6df4178117.md) · [Sec-Private-State-Token header](Web-HTTP-Reference-Headers-Sec-Private-State-Token--3f60b8f82f.md) · [Sec-Private-State-Token-Crypto-Version header](Web-HTTP-Reference-Headers-Sec-Private-State-Token-Crypto-Version--c8285fd1da.md) · [Sec-Redemption-Record header](Web-HTTP-Reference-Headers-Sec-Redemption-Record--31e472e570.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token-Lifetime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-private-state-token-lifetime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-private-state-token-lifetime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-Private-State-Token-Lifetime`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token-Lifetime)

The HTTP **`Sec-Private-State-Token-Lifetime`** [Response Header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20Header) is used by the [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md) during [token redemption](../web-api/Web-API-Private_State_Token_API-Using--6df4178117.md). It is sent by the redeemer server to indicate to the browser how long (in seconds) a redemption record should be cached for. The redemption record itself is sent in a [Sec-Private-State-Token](Web-HTTP-Reference-Headers-Sec-Private-State-Token--3f60b8f82f.md) response header.

If the `Sec-Private-State-Token-Lifetime` header is omitted, the lifetime of the redemption record will be tied to the lifetime of the token verification key that confirmed the redeemed token's issuance.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response Header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20Header)</td>
    </tr>
    <tr>
      <th scope="row">
        [CORS-safelisted request header](https://developer.mozilla.org/en-US/docs/Glossary/CORS-safelisted%20request%20header)
      </th>
      <td>No</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Sec-Private-State-Token-Lifetime: <integer>
```

Servers should ignore this header if it contains any other value.

## Directives

- `<integer>`
  - : An integer specifying the lifetime of the sent redemption record in seconds.

## Examples

```http
Sec-Private-State-Token-Lifetime: 604800
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token-Lifetime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token-Lifetime)

## See also

- [Sec-Private-State-Token](Web-HTTP-Reference-Headers-Sec-Private-State-Token--3f60b8f82f.md)
- [Sec-Private-State-Token-Crypto-Version](Web-HTTP-Reference-Headers-Sec-Private-State-Token-Crypto-Version--c8285fd1da.md)
- [Sec-Redemption-Record](Web-HTTP-Reference-Headers-Sec-Redemption-Record--31e472e570.md)
- [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md)

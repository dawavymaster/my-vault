---
title: MDN — Sec-Private-State-Token header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bc9608ac295b502c5bd6616970d66626e3e276923503fd2874752a660900e2cf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 296
upstream_status:
- experimental
---

# MDN — Sec-Private-State-Token header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md) · [Using the Private State Token API](../web-api/Web-API-Private_State_Token_API-Using--6df4178117.md) · [Sec-Private-State-Token-Crypto-Version header](Web-HTTP-Reference-Headers-Sec-Private-State-Token-Crypto-Version--c8285fd1da.md) · [Sec-Private-State-Token-Lifetime header](Web-HTTP-Reference-Headers-Sec-Private-State-Token-Lifetime--b96f14c335.md) · [Sec-Redemption-Record header](Web-HTTP-Reference-Headers-Sec-Redemption-Record--31e472e570.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-private-state-token/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-private-state-token/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-Private-State-Token`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token)

The HTTP **`Sec-Private-State-Token`** header exists both as a request and a response header. It is used by the [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md) during issuance and redemption requests to transmit request data and response data.

During [token issuance](../web-api/Web-API-Private_State_Token_API-Using--6df4178117.md), the `Sec-Private-State-Token` request header contains a collection of unsigned, blinded nonces required to generate a private state token to the issuer server. A successful response should include a `Sec-Private-State-Token` response header containing blind signatures, which the browser then unblinds and stores along with the original unblinded nonces in a secure token store.

During [token redemption](../web-api/Web-API-Private_State_Token_API-Using--6df4178117.md), the `Sec-Private-State-Token` request header contains a single signed, unblinded token along with associated redemption metadata. A successful response should include a `Sec-Private-State-Token` response header containing a signed redemption record, which is again stored securely by the browser.

Note that a developer wouldn't be expected to generate `Sec-Private-State-Token` request headers — these are created automatically by the browser when invoking private state token `token-request` and `token-redemption` fetch requests.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Fetch Metadata Request Header](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20Metadata%20Request%20Header), [Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
    <tr>
      <th scope="row">[Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden%20request%20header)</th>
      <td>Yes (<code>Sec-</code> prefix)</td>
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
Sec-Private-State-Token: <string>
```

Servers should ignore this header if it contains any other value.

## Directives

- `<string>`
  - : A string containing the required data for private state token issuance and redemption operation requests and responses.

## Examples

Sample request header sent during token issuance:

```http
Sec-Private-State-Token: AEB9WGWUx398Pdr0SFE7NDo…
```

Sample response header:

```http
Sec-Private-State-Token: AEB9WGWUxj1085Cuk2qmt3y…
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token)

## See also

- [Sec-Private-State-Token-Crypto-Version](Web-HTTP-Reference-Headers-Sec-Private-State-Token-Crypto-Version--c8285fd1da.md)
- [Sec-Private-State-Token-Lifetime](Web-HTTP-Reference-Headers-Sec-Private-State-Token-Lifetime--b96f14c335.md)
- [Sec-Redemption-Record](Web-HTTP-Reference-Headers-Sec-Redemption-Record--31e472e570.md)
- [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md)

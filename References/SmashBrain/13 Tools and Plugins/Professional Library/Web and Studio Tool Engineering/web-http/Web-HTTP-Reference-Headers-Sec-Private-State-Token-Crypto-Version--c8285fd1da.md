---
title: MDN — Sec-Private-State-Token-Crypto-Version header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token-Crypto-Version
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b7578edb994d1eff461e9af7d50a22ab91b496bc1c01a9a8d2fbde6a7c5e2a64
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 201
upstream_status:
- experimental
---

# MDN — Sec-Private-State-Token-Crypto-Version header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md) · [Using the Private State Token API](../web-api/Web-API-Private_State_Token_API-Using--6df4178117.md) · [Sec-Private-State-Token header](Web-HTTP-Reference-Headers-Sec-Private-State-Token--3f60b8f82f.md) · [Sec-Private-State-Token-Lifetime header](Web-HTTP-Reference-Headers-Sec-Private-State-Token-Lifetime--b96f14c335.md) · [Sec-Redemption-Record header](Web-HTTP-Reference-Headers-Sec-Redemption-Record--31e472e570.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token-Crypto-Version) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-private-state-token-crypto-version/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-private-state-token-crypto-version/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-Private-State-Token-Crypto-Version`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token-Crypto-Version)

The HTTP **`Sec-Private-State-Token-Crypto-Version`** [Fetch Metadata Request Header](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20Metadata%20Request%20Header) is used by the [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md) during [token issuance](../web-api/Web-API-Private_State_Token_API-Using--6df4178117.md) to indicate to the issuer server which cryptographic protocol version should be used to sign blinded nonces when generating tokens.

At the time of writing, there is only one version supported, but this mechanism makes it possible to support multiple versions in the future.

Note that a developer wouldn't be expected to generate `Sec-Private-State-Token-Crypto-Version` request headers — these are created automatically by the browser when invoking private state token `token-request` fetch requests.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Fetch Metadata Request Header](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20Metadata%20Request%20Header)</td>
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
Sec-Private-State-Token-Crypto-Version: <string>
```

Servers should ignore this header if it contains any other value.

## Directives

- `<string>`
  - : A string containing the cryptographic protocol version that should be used by the issuer server to sign blinded nonces when generating tokens.

## Examples

```http
Sec-Private-State-Token-Crypto-Version: PrivateStateTokenV1VOPRF
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token-Crypto-Version)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Private-State-Token-Crypto-Version)

## See also

- [Sec-Private-State-Token](Web-HTTP-Reference-Headers-Sec-Private-State-Token--3f60b8f82f.md)
- [Sec-Private-State-Token-Lifetime](Web-HTTP-Reference-Headers-Sec-Private-State-Token-Lifetime--b96f14c335.md)
- [Sec-Redemption-Record](Web-HTTP-Reference-Headers-Sec-Redemption-Record--31e472e570.md)
- [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md)

---
title: MDN — Sec-Redemption-Record header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Redemption-Record
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4447d0167e7c27c1fe7ab2e23682de1262aa7915fdb0084048a35ab551c09a42
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
upstream_status:
- experimental
---

# MDN — Sec-Redemption-Record header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md) · [Using the Private State Token API](../web-api/Web-API-Private_State_Token_API-Using--6df4178117.md) · [Sec-Private-State-Token header](Web-HTTP-Reference-Headers-Sec-Private-State-Token--3f60b8f82f.md) · [Sec-Private-State-Token-Crypto-Version header](Web-HTTP-Reference-Headers-Sec-Private-State-Token-Crypto-Version--c8285fd1da.md) · [Sec-Private-State-Token-Lifetime header](Web-HTTP-Reference-Headers-Sec-Private-State-Token-Lifetime--b96f14c335.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Redemption-Record) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-redemption-record/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/sec-redemption-record/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Sec-Redemption-Record`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Redemption-Record)

The HTTP **`Sec-Redemption-Record`** [Fetch Metadata Request Header](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20Metadata%20Request%20Header) is used by the [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md) when [forwarding redemption records](../web-api/Web-API-Private_State_Token_API-Using--6df4178117.md). The header contains a list of issuer and redemption record pairs corresponding to each redemption record.

Note that a developer wouldn't be expected to generate `Sec-Redemption-Record` request headers — these are created automatically by the browser when invoking private state token `send-redemption-record` fetch requests.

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
Sec-Redemption-Record: <string>
```

Servers should ignore this header if it contains any other value.

## Directives

- `<string>`
  - : A string containing issuer and redemption record pairs.

## Examples

```http
Sec-Redemption-Record: "https://redeemer.example";redemption-record="eyJwdWJsaWNfbWV0YWR...
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Redemption-Record)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Redemption-Record)

## See also

- [Sec-Private-State-Token](Web-HTTP-Reference-Headers-Sec-Private-State-Token--3f60b8f82f.md)
- [Sec-Private-State-Token-Crypto-Version](Web-HTTP-Reference-Headers-Sec-Private-State-Token-Crypto-Version--c8285fd1da.md)
- [Sec-Private-State-Token-Lifetime](Web-HTTP-Reference-Headers-Sec-Private-State-Token-Lifetime--b96f14c335.md)
- [Private State Token API](../web-api/Web-API-Private_State_Token_API--728b985d14.md)

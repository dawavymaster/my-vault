---
title: MDN — Private State Token API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Private_State_Token_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b073ff66bb1b35124875012cc0c5b48e6ed1772e0b2a073f0dbe395e105742c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 727
upstream_status:
- experimental
---

# MDN — Private State Token API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [Using the Private State Token API](Web-API-Private_State_Token_API-Using--6df4178117.md) · [Request: Request() constructor](Web-API-Request-Request--407a86aee6.md) · [RequestInit](Web-API-RequestInit--7425107633.md) · [Window: fetch() method](Web-API-Window-fetch--920006feb5.md) · [XMLHttpRequest: setPrivateToken() method](Web-API-XMLHttpRequest-setPrivateToken--82cd880c17.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Private_State_Token_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/private_state_token_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/private_state_token_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.fetch.init_privateToken_parameter`
- spec-urls: `https://wicg.github.io/trust-token-api/`

## Reference text

[MDN DefaultAPISidebar — Private State Token API](https://developer.mozilla.org/en-US/docs/Web/API/Private_State_Token_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Private_State_Token_API)

The **Private State Token API** provides a mechanism for conveying trust in a user's authenticity from one browsing context to another, without sharing the user's identity or allowing their activity across websites to be tracked.

## Concepts and usage

To prevent fraud on the web, websites and services need to establish and convey trust signals that prove a user is who they say they are, and is not a bot pretending to be a human or a malicious third party defrauding a real person or service.

- Trust is established using mechanisms such as [CAPTCHAs](https://en.wikipedia.org/wiki/CAPTCHA), verifying email addresses, or making purchases.
- Trust is traditionally conveyed between different origins using mechanisms such as [third-party cookies](../web-privacy/Web-Privacy-Guides-Third-party_cookies--7440c9be01.md).

Unfortunately, current cookie-based techniques for conveying such information are not secure and can be used for [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) and tracking users, which is problematic for user privacy.

Private state tokens solve this problem, allowing trust signals to be conveyed across origins without passive tracking using the [Privacy Pass protocol](https://privacypass.github.io/) in the background.

> [!NOTE]
> Private state tokens are not a replacement for CAPTCHAs or other trust-establishing mechanisms. Private state tokens provide a way to _convey_ trust in a user, not _establish_ trust in a user.

### How do private state tokens work?

1. When a website has established trust in a user (for example via a CAPTCHA), it can issue a cryptographic token that is stored securely by the user's browser. This website is called an **issuer**.
2. Another website can then verify that the same user is trustworthy by checking if their browser has a token stored that was issued by an issuer that the website trusts. If so, they can redeem that token to get a **redemption record**. This website is called a **redeemer**.
3. The redemption record is then used to give the user access to services as if they were authenticated directly with that site, and can also be forwarded onto other parties to convey trust.

Private state tokens are encrypted, so it isn't possible to identify an individual or connect trusted and untrusted instances to discover user identity.

See [Using the Private State Token API](Web-API-Private_State_Token_API-Using--6df4178117.md) for a guide to using private state tokens.

## Interfaces

The Private State Token API has no distinct interfaces of its own.

### Extensions to other interfaces

- [Document.hasPrivateToken()](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasPrivateToken)
  - : Returns a promise that fulfills with a boolean indicating whether the browser has a private state token stored from a particular issuer.
- [Document.hasRedemptionRecord()](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasRedemptionRecord)
  - : Returns a promise that fulfills with a boolean indicating whether the browser has a redemption record originating from a particular issuer.
- [HTMLIFrameElement.privateToken](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/privateToken)
  - : Mirrors the value of the `<iframe>` `privateToken` attribute.
- [fetch()](Web-API-Window-fetch--920006feb5.md) / [Request()](Web-API-Request-Request--407a86aee6.md), the [`privateToken`](Web-API-RequestInit--7425107633.md) option
  - : An object representing a private state token operation. Fetch calls with the `privateToken` option specified initiate operations such as issuing or redeeming tokens.
- [XMLHttpRequest.setPrivateToken()](Web-API-XMLHttpRequest-setPrivateToken--82cd880c17.md)
  - : Adds private state token information to an `XMLHttpRequest` call, to initiate private state token operations.

## HTML elements

- [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), the [`privateToken`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute
  - : Contains a string representation of an options object representing a private state token operation. IFrames containing this attribute can be used to initiate operations such as issuing or redeeming tokens.

## HTTP headers

- [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md); the [private-state-token-issuance](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/private-state-token-issuance) directive
  - : Controls usage of `token-request` operations.
- [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md); the [private-state-token-redemption](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/private-state-token-redemption) directive
  - : Controls usage of `token-redemption` and `send-redemption-record` operations.
- [Sec-Redemption-Record](../web-http/Web-HTTP-Reference-Headers-Sec-Redemption-Record--31e472e570.md)
  - : A request header that forwards a redemption record to another party to convey trust when a `send-redemption-record` fetch request is made.
- [Sec-Private-State-Token](../web-http/Web-HTTP-Reference-Headers-Sec-Private-State-Token--3f60b8f82f.md)
  - : Exists both as a request and a response header, used during issuance and redemption requests to transmit request data (such as blinded nonces used to generate tokens) and response data (such as tokens and redemption records).
- [Sec-Private-State-Token-Crypto-Version](../web-http/Web-HTTP-Reference-Headers-Sec-Private-State-Token-Crypto-Version--c8285fd1da.md)
  - : A request header sent to an issuer server that states which cryptographic protocol version should be used to sign blinded nonces when generating tokens.
- [Sec-Private-State-Token-Lifetime](../web-http/Web-HTTP-Reference-Headers-Sec-Private-State-Token-Lifetime--b96f14c335.md)
  - : A response header, sent by the redeemer server, to indicate to the browser how long it should cache a particular redemption record for.

## Security considerations

Private state token `token-request` operations are controlled by the [private-state-token-issuance](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/private-state-token-issuance) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) directive, whereas `token-redemption` and `send-redemption-record` operations are controlled by the [private-state-token-redemption](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/private-state-token-redemption) directive.

Specifically, where a defined policy blocks usage, any attempts to initiate private state token operations via fetch requests will fail.

## Examples

See the [Private State Token Demo Issuer](https://privatetokens.dev/) for an example implementation.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Private_State_Token_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Private_State_Token_API)

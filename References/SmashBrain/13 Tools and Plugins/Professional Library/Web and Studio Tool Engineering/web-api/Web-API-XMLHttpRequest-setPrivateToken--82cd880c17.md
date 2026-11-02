---
title: 'MDN — XMLHttpRequest: setPrivateToken() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/setPrivateToken
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7f69032773e6997479fab9bec23a9bdbb1ce59d4ea1e4adbe0abbda5d715fc30
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 370
upstream_status:
- experimental
---

# MDN — XMLHttpRequest: setPrivateToken() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Private State Token API](Web-API-Private_State_Token_API--728b985d14.md) · [Using the Private State Token API](Web-API-Private_State_Token_API-Using--6df4178117.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) · [XMLHttpRequest: send() method](Web-API-XMLHttpRequest-send--52f4080449.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/setPrivateToken) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/setprivatetoken/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequest/setprivatetoken/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XMLHttpRequest.setPrivateToken`

## Reference text

*[worker availability: see upstream page]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/setPrivateToken)

The [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) method **`setPrivateToken()`** adds [private state token](Web-API-Private_State_Token_API-Using--6df4178117.md) information to an `XMLHttpRequest` call, to initiate private state token operations.

## Syntax

```js-nolint
setPrivateToken(privateToken)
```

### Parameters

- `privateToken`
  - : An object containing options for initiating a private state token operation. Possible properties include:
    - `issuers` *[optional]*
      - : An array of strings containing the URLs of issuers that you want to forward redemption records for. This setting is ignored unless `operation` is set to `send-redemption-record`, in which case the `issuers` array must be included.
    - `operation`
      - : A string representing the type of token operation you want to initiate. Possible values are:
        - `token-request`
          - : Initiates a [token request](Web-API-Private_State_Token_API-Using--6df4178117.md) operation.
        - `token-redemption`
          - : Initiates a [token redemption](Web-API-Private_State_Token_API-Using--6df4178117.md) operation.
        - `send-redemption-record`
          - : Initiates a [send redemption record](Web-API-Private_State_Token_API-Using--6df4178117.md) operation.
    - `refreshPolicy` *[optional]*
      - : An enumerated value that specifies the expected behavior when a non-expired redemption record for the current user and site has previously been set. This setting is ignored unless `operation` is set to `token-redemption`. Possible values are:
        - `none`
          - : The previously-set redemption record should be used, and a new one should not be issued. This is the default value.
        - `refresh`
          - : A new redemption record is always issued.
    - `version`
      - : A number indicating the version of the cryptographic protocol you wish to use when generating a token. Currently this is always set to `1`, which is the only version that the specification supports. When specifying the `privateToken` option, this property is mandatory.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the associated `XMLHttpRequest` is not in an opened state, or [send()](Web-API-XMLHttpRequest-send--52f4080449.md) has already been called on it.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if use of [Private State Token API](Web-API-Private_State_Token_API--728b985d14.md) operations is specifically disallowed by a [private-state-token-issuance](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/private-state-token-issuance) or [private-state-token-redemption](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/private-state-token-redemption) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `operation` is set to `send-redemption-record`, and the `issues` array was empty or not set, or one or more of the specified `issuers` are not trustworthy, HTTPS URLs.

## Examples

### Issuing a private token

```js
const hasToken = await Document.hasPrivateToken(`issuer.example`);
if (!hasToken) {
  const request = new XMLHttpRequest();
  request.open(
    "POST",
    "https://issuer.example/.well-known/private-state-token/issuance",
  );
  request.setPrivateToken({
    version: 1,
    operation: "token-request",
  });
  req.send();
}
```

### Redeeming a private token

```js
const request = new XMLHttpRequest();
request.open(
  "POST",
  "https://issuer.example/.well-known/private-state-token/redemption",
);
request.setPrivateToken({
  version: 1,
  operation: "token-redemption",
  refreshPolicy: "none",
});
req.send();
```

### Forwarding a redemption record

```js
const hasRR = await Document.hasRedemptionRecord(`issuer.example`);
if (hasRR) {
  const request = new XMLHttpRequest();
  request.open("POST", "some-resource.example");
  request.setPrivateToken({
    version: 1,
    operation: "send-redemption-record",
    issuers: ["https://issuer.example"],
  });
  req.send();
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/setPrivateToken)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/setPrivateToken)

## See also

- [Private State Token API](Web-API-Private_State_Token_API--728b985d14.md)

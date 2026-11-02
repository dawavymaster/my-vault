---
title: 'MDN — RTCPeerConnection: idpLoginUrl property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/idpLoginUrl
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f0480b9dc4c87907e1ce970c5fe58657ab865c7a759ff2b5101b50e221fb1dac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — RTCPeerConnection: idpLoginUrl property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCError](Web-API-RTCError--bc0954bbcc.md) · [RTCError: errorDetail property](Web-API-RTCError-errorDetail--7d8986af45.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: peerIdentity property](Web-API-RTCPeerConnection-peerIdentity--3c174d6144.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/idpLoginUrl) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/idploginurl/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/idploginurl/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCPeerConnection.idpLoginUrl`

## Reference text

The **`idpLoginUrl`** read-only property of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface returns a string containing the URL endpoint the application can open to log users in to the [identity provider](https://developer.mozilla.org/en-US/docs/Glossary/Identity%20provider) (IdP). This value is `null` until the IdP indicates that login is needed.

When a call to [RTCPeerConnection.getIdentityAssertion()](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getIdentityAssertion) fails because the IdP requires user authentication, the resulting promise is rejected with an [RTCError](Web-API-RTCError--bc0954bbcc.md) whose [errorDetail](Web-API-RTCError-errorDetail--7d8986af45.md) is `"idp-need-login"`. The browser then sets this property to the login URL provided by the IdP. The application can open this URL (for example, in a pop-up window or `<iframe>`) to allow the user to complete the login process before retrying the identity assertion.

## Value

A string containing the IdP login URL, or `null` if no login is needed.

## Examples

### Handling an IdP login requirement

In this example, the application attempts to gather an identity assertion. If the IdP rejects the attempt because the user is not authenticated, the application opens the login URL provided in `idpLoginUrl`.

```js
const pc = new RTCPeerConnection();
pc.setIdentityProvider("login.example.com");

pc.getIdentityAssertion().catch((error) => {
  if (pc.idpLoginUrl) {
    console.log(`IdP login required at: ${pc.idpLoginUrl}`);
    // Open the login page in a popup window
    const loginWindow = window.open(
      pc.idpLoginUrl,
      "idp-login",
      "width=500,height=600",
    );
  } else {
    console.error("Identity assertion failed:", error);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/idpLoginUrl)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/idpLoginUrl)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [RTCPeerConnection.peerIdentity](Web-API-RTCPeerConnection-peerIdentity--3c174d6144.md)
- [RTCPeerConnection.getIdentityAssertion()](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getIdentityAssertion)
- [RTCPeerConnection.setIdentityProvider()](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/setIdentityProvider)
- [RTCIdentityAssertion](https://developer.mozilla.org/en-US/docs/Web/API/RTCIdentityAssertion)

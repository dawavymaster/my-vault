---
title: MDN — Permissions-Policy header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: baa59247b004ddf6c7597b381e2cf5aeebfdd09a87226c999c3f7f888fc9a2d2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2558
upstream_status:
- experimental
---

# MDN — Permissions-Policy header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accelerometer](../web-api/Web-API-Accelerometer--4c43d1cd64.md) · [Audio Output Devices API](../web-api/Web-API-Audio_Output_Devices_API--e523e20b10.md) · [Compute Pressure API](../web-api/Web-API-Compute_Pressure_API--82ba215e4f.md) · [CredentialsContainer: create() method](../web-api/Web-API-CredentialsContainer-create--c385dff349.md) · [CredentialsContainer: get() method](../web-api/Web-API-CredentialsContainer-get--4a6d3e5087.md) · [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/permissions-policy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Permissions-Policy`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy)

The HTTP **`Permissions-Policy`** [response header](https://developer.mozilla.org/en-US/docs/Glossary/response%20header) provides a mechanism to allow and deny the use of browser features in a document or within any [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements in the document.

Violations of a policy can be reported using the [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md).
Reports may be sent to a server indicated by name in a per-directive `report-to` parameter, or otherwise to the server endpoint named `"default"` (the mapping between server endpoint names and URLs is set using the [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP response header).
Reports can also be observed in the page for which the policy is being enforced using a [`ReportingObserver`](../web-api/Web-API-ReportingObserver--8ef4273e0e.md).
The format of the report and additional detail is provided in [PermissionsPolicyViolationReport](../web-api/Web-API-PermissionsPolicyViolationReport--053492e4c7.md).

For more information, see the main [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) article.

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
# Single directive
Permissions-Policy: <directive>=<allowlist>

# Single directive with reporting endpoint
Permissions-Policy: <directive>=<allowlist>;report-to=<endpoint>

# Multiple directives, with and without server reporting endpoints
Permissions-Policy: <directive>=<allowlist>, <directive>=<allowlist>;report-to=<endpoint>, ...
```

The header can be used to set the allowlists for one or more directives, and optionally a per-directive `report-to` parameter indicating the server endpoint to send policy violation reports to.
The entries for each directive are comma separated.

- `<directive>`
  - : The Permissions Policy directive to apply the `allowlist` to. See [Directives](#directives) below for a list of the permitted directive names.
- `<allowlist>`
  - : An allowlist is a list of origins that takes one or more of the following values contained in parentheses, separated by spaces:
    - `*` (wildcard)
      - : The feature will be allowed in this document, and all nested browsing contexts (`<iframe>`s) regardless of their origin.
    - `()` (empty allowlist)
      - : The feature is disabled in top-level and nested browsing contexts. The equivalent for `<iframe>` `allow` attributes is `'none'`.
    - `self`
      - : The feature will be allowed in this document, and in all nested browsing contexts (`<iframe>`s) in the same origin only. The feature is not allowed in cross-origin documents in nested browsing contexts. `self` can be considered shorthand for `https://your-site.example.com`. The equivalent for `<iframe>` `allow` attributes is `self`.
    - `src`
      - : The feature will be allowed in this `<iframe>`, as long as the document loaded into it comes from the same origin as the URL in its [src](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute. This value is only used in the `<iframe>` `allow` attribute, and is the _default_ value for a feature listed without an explicit allowlist value — for example, `allow="geolocation"` is equivalent to `allow="geolocation 'src'"`.
    - `"<origin>"`
      - : The feature is allowed for specific origins (for example, `"https://a.example.com"`). Origins should be separated by spaces. Note that origins in `<iframe>` allow attributes are not quoted.

    The values `*` and `()` may only be used on their own, while `self` and `src` may be used in combination with one or more origins.

    > [!NOTE]
    > Directives have a default allowlist, which applies when the directive is not explicitly listed in a policy; the specific default for each directive is given on its [directive reference page](#directives).
    > See [Default allowlists](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) for how this interacts with the `Permissions-Policy` header and the `<iframe>` `allow` attribute.

- `report-to=<endpoint>` *[optional]*
  - : The `report-to` parameter can be used to indicate the name of a reporting endpoint where reports will be sent if there is a policy violation for the associated directive.
    The endpoint name and its associated URL must be specified in a separate [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP response header.

    If omitted, reports will be send to the [`default` reporting endpoint](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) if one has been defined.
    See [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md) for more information.

Where supported, you can include wildcards in Permissions Policy origins.
This means that instead of having to explicitly specify several different subdomains in an allowlist, you can specify them all in a single origin with a wildcard.

So instead of:

```http
("https://example.com" "https://a.example.com" "https://b.example.com" "https://c.example.com")
```

You can specify:

```http
("https://example.com" "https://*.example.com")
```

> [!NOTE]
> `"https://*.example.com"` does not match `"https://example.com"`.

## Directives

- [accelerometer](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/accelerometer) *[experimental]*
  - : Controls whether the current document is allowed to gather information about the acceleration of the device through the [Accelerometer](../web-api/Web-API-Accelerometer--4c43d1cd64.md) interface.

- [ambient-light-sensor](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/ambient-light-sensor) *[experimental]*
  - : Controls whether the current document is allowed to gather information about the amount of light in the environment around the device through the [AmbientLightSensor](https://developer.mozilla.org/en-US/docs/Web/API/AmbientLightSensor) interface.

- [aria-notify](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/aria-notify) *[experimental]*
  - : Controls whether the current document is allowed to use the [ariaNotify()](../web-api/Web-API-Document-ariaNotify--762028be3a.md) method to fire [screen reader](https://developer.mozilla.org/en-US/docs/Glossary/screen%20reader) announcements.

- [attribution-reporting](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/attribution-reporting) *[deprecated]* [Upstream template: non-standard_inline]
  - : Controls whether the current document is allowed to use the [Attribution Reporting API](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API).

- [autoplay](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/autoplay) *[experimental]*
  - : Controls whether the current document is allowed to autoplay media requested through the [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) interface. When this policy is disabled and there were no user gestures, the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by [HTMLMediaElement.play()](../web-api/Web-API-HTMLMediaElement-play--5fdbed9676.md) will reject with a `NotAllowedError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md). The autoplay attribute on [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) and [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) elements will be ignored.

- [bluetooth](Web-HTTP-Reference-Headers-Permissions-Policy-bluetooth--bb4a6df77b.md) *[experimental]*
  - : Controls whether the use of the [Web Bluetooth API](../web-api/Web-API-Web_Bluetooth_API--c3f3d69690.md) is allowed. When this policy is disabled, the methods of the [Bluetooth](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth) object returned by [Navigator.bluetooth](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/bluetooth) will either return `false` or reject the returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) with a `SecurityError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md).

- [browsing-topics](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/browsing-topics) *[deprecated]* [Upstream template: non-standard_inline]
  - : Controls access to the [Topics API](https://developer.mozilla.org/en-US/docs/Web/API/Topics_API). Where a policy specifically disallows the use of the Topics API, any attempts to call the [Document.browsingTopics()](https://developer.mozilla.org/en-US/docs/Web/API/Document/browsingTopics) method or send a request with a [Sec-Browsing-Topics](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Browsing-Topics) header will fail with a `NotAllowedError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md).

- [camera](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/camera) *[experimental]*
  - : Controls whether the current document is allowed to use video input devices.
    The [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by [getUserMedia()](../web-api/Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) will reject with a `NotAllowedError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) if the permission is not allowed.

- [captured-surface-control](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/captured-surface-control) *[experimental]*
  - : Controls whether or not the document is permitted to use the [Captured Surface Control API](../web-api/Web-API-Screen_Capture_API-Captured_Surface_Control--183add5fbc.md).
    The promise returned by the API's main methods will reject with a `NotAllowedError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) if the permission is not allowed.

- [ch-ua-high-entropy-values](Web-HTTP-Reference-Headers-Permissions-Policy-ch-ua-high-entropy---970d08ec18.md) *[experimental]*
  - : Controls whether or not the document is permitted to use the [NavigatorUAData.getHighEntropyValues()](../web-api/Web-API-NavigatorUAData-getHighEntropyValues--910f372045.md) method to retrieve high-entropy user-agent data.
    If the permission is not allowed, the method will only return the `brands`, `mobile`, and `platform` low-entropy data.

- [compute-pressure](Web-HTTP-Reference-Headers-Permissions-Policy-compute-pressure--a214e2d75d.md) *[experimental]*
  - : Controls access to the [Compute Pressure API](../web-api/Web-API-Compute_Pressure_API--82ba215e4f.md).

- [cross-origin-isolated](Web-HTTP-Reference-Headers-Permissions-Policy-cross-origin-isolat--c95fe23493.md) *[experimental]*
  - : Controls whether the current document can be treated as [cross-origin isolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md).

- [deferred-fetch](Web-HTTP-Reference-Headers-Permissions-Policy-deferred-fetch--4eb54ea8b2.md) *[experimental]*
  - : Controls the allocation of the top-level origin's [`fetchLater()` quota](../web-api/Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md).

- [deferred-fetch-minimal](Web-HTTP-Reference-Headers-Permissions-Policy-deferred-fetch-mini--269d3498c5.md) *[experimental]*
  - : Controls the allocation of the shared cross-origin subframe [`fetchLater()` quota](../web-api/Web-API-Fetch_API-Using_Deferred_Fetch--ed6d5a6e4f.md).

- [display-capture](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/display-capture) *[experimental]*
  - : Controls whether or not the current document is permitted to use the [getDisplayMedia()](../web-api/Web-API-MediaDevices-getDisplayMedia--a364fca208.md) method to capture screen contents. When this policy is disabled, the promise returned by `getDisplayMedia()` will reject with a `NotAllowedError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) if permission is not obtained to capture the display's contents.

- [encrypted-media](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/encrypted-media) *[experimental]*
  - : Controls whether the current document is allowed to use the [Encrypted Media Extensions API](../web-api/Web-API-Encrypted_Media_Extensions_API--d957400f50.md) (EME). When this policy is disabled, the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by [Navigator.requestMediaKeySystemAccess()](../web-api/Web-API-Navigator-requestMediaKeySystemAccess--7017805158.md) will reject with a `SecurityError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md).

- [fullscreen](Web-HTTP-Reference-Headers-Permissions-Policy-fullscreen--65ab8fe66d.md) *[experimental]*
  - : Controls whether the current document is allowed to use [Element.requestFullscreen()](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md). When this policy is disabled, the returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) rejects with a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

- [gamepad](Web-HTTP-Reference-Headers-Permissions-Policy-gamepad--e755a5760c.md) *[experimental]*
  - : Controls whether the current document is allowed to use the [Gamepad API](../web-api/Web-API-Gamepad_API--abac16851f.md).
    When this policy is disabled, calls to [Navigator.getGamepads()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getGamepads) will throw a `SecurityError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md), and the [gamepadconnected](https://developer.mozilla.org/en-US/docs/Web/API/Window/gamepadconnected_event) and [gamepaddisconnected](https://developer.mozilla.org/en-US/docs/Web/API/Window/gamepaddisconnected_event) events will not fire.

- [geolocation](Web-HTTP-Reference-Headers-Permissions-Policy-geolocation--a05f6705c3.md) *[experimental]*
  - : Controls whether the current document is allowed to use the [Geolocation](../web-api/Web-API-Geolocation--5ba49ca31a.md) Interface. When this policy is disabled, calls to [getCurrentPosition()](../web-api/Web-API-Geolocation-getCurrentPosition--47edbb1983.md) and [watchPosition()](../web-api/Web-API-Geolocation-watchPosition--63c89573e8.md) will cause those functions' callbacks to be invoked with a [GeolocationPositionError](../web-api/Web-API-GeolocationPositionError--02a6257f14.md) code of `PERMISSION_DENIED`.

- [gyroscope](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/gyroscope) *[experimental]*
  - : Controls whether the current document is allowed to gather information about the orientation of the device through the [Gyroscope](../web-api/Web-API-Gyroscope--e05d935e5e.md) interface.

- [hid](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/hid) *[experimental]*
  - : Controls whether the current document is allowed to use the [WebHID API](https://developer.mozilla.org/en-US/docs/Web/API/WebHID%20API) to connect to uncommon or exotic human interface devices such as alternative keyboards or gamepads.

- [identity-credentials-get](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/identity-credentials-get) *[experimental]*
  - : Controls whether the current document is allowed to use the [Federated Credential Management API (FedCM)](../web-api/Web-API-FedCM_API--a6e99dbfcf.md).

- [idle-detection](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/idle-detection) *[experimental]*
  - : Controls whether the current document is allowed to use the [Idle Detection API](https://developer.mozilla.org/en-US/docs/Web/API/Idle%20Detection%20API) to detect when users are interacting with their devices, for example to report "available"/"away" status in chat applications.

- [language-detector](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/language-detector) *[experimental]*
  - : Controls access to the language detection functionality of the [Translator and Language Detector APIs](../web-api/Web-API-Translator_and_Language_Detector_APIs--2fcd2ba02a.md).

- [language-model](Web-HTTP-Reference-Headers-Permissions-Policy-language-model--8ea82ab97b.md) *[experimental]*
  - : Controls access to the [Prompt API](../web-api/Web-API-Prompt_API--7c595ca0cc.md).

- [local-fonts](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/local-fonts) *[experimental]*
  - : Controls whether the current document is allowed to gather data on the user's locally-installed fonts via the [Window.queryLocalFonts()](../web-api/Web-API-Window-queryLocalFonts--87f939c3d2.md) method (see also the [Local Font Access API](https://developer.mozilla.org/en-US/docs/Web/API/Local%20Font%20Access%20API)).

- [local-network](Web-HTTP-Reference-Headers-Permissions-Policy-local-network--cacf98fb25.md) *[experimental]*
  - : Controls whether the current document is allowed to make network requests to local addresses.

- [local-network-access](Web-HTTP-Reference-Headers-Permissions-Policy-local-network-acces--bc5fa639a9.md) *[experimental]*
  - : Controls whether the current document is allowed to make network requests to local and loopback addresses. This policy directive is an alias for the more granular `local-network` and `loopback-network` directives.

- [loopback-network](Web-HTTP-Reference-Headers-Permissions-Policy-loopback-network--6360854c26.md) *[experimental]*
  - : Controls whether the current document is allowed to make network requests to loopback addresses.

- [magnetometer](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/magnetometer) *[experimental]*
  - : Controls whether the current document is allowed to gather information about the orientation of the device through the [Magnetometer](../web-api/Web-API-Magnetometer--9039c8a327.md) interface.

- [microphone](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/microphone) *[experimental]*
  - : Controls whether the current document is allowed to use audio input devices. When this policy is disabled, the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by [MediaDevices.getUserMedia()](../web-api/Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) will reject with a `NotAllowedError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md).

- [midi](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/midi) *[experimental]*
  - : Controls whether the current document is allowed to use the [Web MIDI API](../web-api/Web-API-Web_MIDI_API--008dc6a828.md). When this policy is disabled, the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by [Navigator.requestMIDIAccess()](../web-api/Web-API-Navigator-requestMIDIAccess--212f243d11.md) will reject with a `SecurityError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md).

- [on-device-speech-recognition](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/on-device-speech-recognition) *[experimental]*
  - : Controls access to the [on-device speech recognition](../web-api/Web-API-Web_Speech_API-Using_the_Web_Speech_API--c52f7ecb57.md) functionality of the [Web Speech API](../web-api/Web-API-Web_Speech_API--282725be5b.md).

- [otp-credentials](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/otp-credentials) *[experimental]*
  - : Controls whether the current document is allowed to use the [WebOTP API](../web-api/Web-API-WebOTP_API--717a7214b4.md) to request a one-time password (OTP) from a specially-formatted SMS message sent by the app's server, i.e., via [navigator.credentials.get({otp: ..., ...})](../web-api/Web-API-CredentialsContainer-get--4a6d3e5087.md).

- [payment](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/payment) *[experimental]*
  - : Controls whether the current document is allowed to use the [Payment Request API](../web-api/Web-API-Payment_Request_API--129b808d4e.md). When this policy is enabled, the [PaymentRequest()](../web-api/Web-API-PaymentRequest--9879c1710d.md) constructor will throw a `SecurityError` [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md).

- [picture-in-picture](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/picture-in-picture) *[experimental]*
  - : Controls whether the current document is allowed to play a video in a Picture-in-Picture mode via the corresponding API.

- [private-state-token-issuance](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/private-state-token-issuance) *[experimental]*
  - : Controls usage of [private state token](../web-api/Web-API-Private_State_Token_API--728b985d14.md) `token-request` operations.

- [private-state-token-redemption](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/private-state-token-redemption) *[experimental]*
  - : Controls usage of [private state token](../web-api/Web-API-Private_State_Token_API--728b985d14.md) `token-redemption` and `send-redemption-record` operations.

- [publickey-credentials-create](Web-HTTP-Reference-Headers-Permissions-Policy-publickey-credentia--6afe985b19.md) *[experimental]*
  - : Controls whether the current document is allowed to use the [Web Authentication API](../web-api/Web-API-Web_Authentication_API--e5a825c82d.md) to create new asymmetric key credentials, i.e., via [navigator.credentials.create({publicKey: ..., ...})](../web-api/Web-API-CredentialsContainer-create--c385dff349.md).

- [publickey-credentials-get](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/publickey-credentials-get) *[experimental]*
  - : Controls whether the current document is allowed to use the [Web Authentication API](../web-api/Web-API-Web_Authentication_API--e5a825c82d.md) to retrieve already stored public-key credentials, i.e., via [navigator.credentials.get({publicKey: ..., ...})](../web-api/Web-API-CredentialsContainer-get--4a6d3e5087.md).

- [screen-wake-lock](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/screen-wake-lock) *[experimental]*
  - : Controls whether the current document is allowed to use [Screen Wake Lock API](../web-api/Web-API-Screen_Wake_Lock_API--d8c23a22cc.md) to indicate that device should not turn off or dim the screen.

- [serial](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/serial) *[experimental]*
  - : Controls whether the current document is allowed to use the [Web Serial API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Serial%20API) to communicate with serial devices, either directly connected via a serial port, or via USB or Bluetooth devices emulating a serial port.

- [speaker-selection](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/speaker-selection) *[experimental]*
  - : Controls whether the current document is allowed to use the [Audio Output Devices API](../web-api/Web-API-Audio_Output_Devices_API--e523e20b10.md) to list and select speakers.

- [storage-access](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/storage-access) *[experimental]*
  - : Controls whether a document loaded in a third-party context (i.e., embedded in an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)) is allowed to use the [Storage Access API](https://developer.mozilla.org/en-US/docs/Web/API/Storage%20Access%20API) to request access to unpartitioned cookies.

- [translator](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/translator) *[experimental]*
  - : Controls access to the translation functionality of the [Translator and Language Detector APIs](../web-api/Web-API-Translator_and_Language_Detector_APIs--2fcd2ba02a.md).

- [summarizer](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/summarizer) *[experimental]*
  - : Controls access to the [Summarizer API](../web-api/Web-API-Summarizer_API--03f98073c2.md).

- [unload](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/unload) *[experimental]* [Upstream template: non-standard_inline]
  - : Controls whether the current document is allowed to run [`unload`](../web-api/Web-API-Window-unload_event--c3a1465529.md) event handlers.

- [usb](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/usb) *[experimental]*
  - : Controls whether the current document is allowed to use the [WebUSB API](../web-api/Web-API-WebUSB_API--430c33e656.md).

- [web-share](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/web-share) *[experimental]*
  - : Controls whether or not the current document is allowed to use the [Navigator.share()](../web-api/Web-API-Navigator-share--613cd9b4ac.md) of [Web Share API](../web-api/Web-API-Web_Share_API--45f4188d0d.md) to share text, links, images, and other content to arbitrary destinations of user's choice, e.g., mobile apps.

- [window-management](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/window-management) *[experimental]*
  - : Controls whether or not the current document is allowed to use the [Window Management API](../web-api/Web-API-Window_Management_API--c66f2116e7.md) to manage windows on multiple displays.

- [xr-spatial-tracking](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/xr-spatial-tracking) *[experimental]*
  - : Controls whether or not the current document is allowed to use the [WebXR Device API](../web-api/Web-API-WebXR_Device_API--c6e2cceb99.md) to interact with a WebXR session.

## Examples

### Basic usage

#### Permissions-Policy header

To allow all origins access to geolocation, you would do this:

```http
Permissions-Policy: geolocation=*
```

Or to allow access to a subset of origins, you'd do this:

```http
Permissions-Policy: geolocation=(self "https://a.example.com" "https://b.example.com")
```

Several features can be controlled at the same time by sending the header with a comma-separated list of policies, or by sending a separate header for each policy.

For example, the following are equivalent:

```http
Permissions-Policy: picture-in-picture=(), geolocation=(self https://example.com/), camera=*

Permissions-Policy: picture-in-picture=()
Permissions-Policy: geolocation=(self https://example.com/)
Permissions-Policy: camera=*
```

#### iframes

The `Permissions-Policy` header allowlist for a feature defines the superset of origins that are potentially allowed to access the feature.
An `<iframe>`'s `allow` attribute grants a feature to the origins it names, provided they are present in that superset.
Because of this [inheritance behavior](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md), it is a good idea to specify the widest acceptable support for a feature in the HTTP header, and then specify the subset of support you need in each `<iframe>`.

To allow all origins access to geolocation, you would do this:

```html
<iframe src="https://example.com" allow="geolocation *"></iframe>
```

To apply a policy to the current origin and others, you'd do this:

```html
<iframe
  src="https://example.com"
  allow="geolocation 'self' https://a.example.com https://b.example.com"></iframe>
```

This is important: By default, if an `<iframe>` navigates to another origin, the policy is not applied to the origin that the `<iframe>` navigates to. By listing the origin that the `<iframe>` navigates to in the `allow` attribute, the Permissions Policy that was applied to the original `<iframe>` will be applied to the origin the `<iframe>` navigates to.

Several features can be controlled at the same time by including a semi-colon-separated list of policy directives inside the `allow` attribute.

```html
<iframe
  src="https://example.com"
  allow="geolocation 'self' https://a.example.com https://b.example.com; fullscreen 'none'"></iframe>
```

It is worth giving the `src` value a special mention. We mentioned above that using this allowlist value will mean that the associated feature will be allowed in this `<iframe>`, as long as the document loaded into it comes from the same origin as the URL in its [src](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute. This value is the _default_ `allowlist` value for features listed in `allow`, so the following are equivalent:

```html
<iframe src="https://example.com" allow="geolocation 'src'"></iframe>
<iframe src="https://example.com" allow="geolocation"></iframe>
```

### Denying access to powerful features

SecureCorp Inc. wants to disable Microphone (for example [MediaDevices.getUserMedia()](../web-api/Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)) and [Geolocation](../web-api/Web-API-Geolocation--5ba49ca31a.md) APIs in its application. It can do so using the following response header:

```http
Permissions-Policy: microphone=(), geolocation=()
```

By specifying `()` for the origin list, the specified features will be disabled for all browsing contexts (this includes all `<iframe>`s), regardless of their origin.

### Combining HTTP header and `<iframe>` policies

For example, let's say that we wanted to enable geolocation usage on our own origin, and in embedded content coming from our trusted ad network. We could set up the page-wide Permissions Policy like this:

```http
Permissions-Policy: geolocation=(self https://trusted-ad-network.com)
```

Over in our ad `<iframe>`s, we could set access to the `https://trusted-ad-network.com` origin like this:

```html
<iframe src="https://trusted-ad-network.com" allow="geolocation"></iframe>
```

If a different origin ended up getting loaded into `<iframe>`, it would not have access to geolocation:

```html
<iframe src="https://rogue-origin-example.com" allow="geolocation"></iframe>
```

### Reporting violations

This example shows how to configure reporting of `Permissions-Policy` violations to a server endpoint.

The response headers below block geolocation and define the reporting endpoint name for the feature as "geo_endpoint".
The [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP response header is used to define the URL of this endpoint name.

```http
Reporting-Endpoints: geo_endpoint="https://example.com/reports"
Permissions-Policy: geolocation=();report-to=geo_endpoint
```

> [!NOTE]
> To send all violation reports to the same endpoint we might instead define the [`"default"` reporting endpoint](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md):
>
> ```http
> Reporting-Endpoints: default="https://example.com/reports"
> Permissions-Policy: geolocation=()
> ```

A violation occurs when a page attempts to use the blocked feature, for example:

```js
navigator.geolocation.getCurrentPosition(
  () => {},
  () => {},
);
```

The [report payload](../web-api/Web-API-Reporting_API--f9fe17ef41.md) sent to the endpoint might look like this:

```json
[
  {
    "age": 48512,
    "body": {
      "columnNumber": 29,
      "disposition": "enforce",
      "lineNumber": 44,
      "message": "Permissions policy violation: geolocation access has been blocked because of a permissions policy applied to the current document.",
      "featureId": "geolocation",
      "sourceFile": "https://example.com/"
    },
    "type": "permissions-policy-violation",
    "url": "https://example.com/",
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36"
  }
]
```

> [!NOTE]
> Chrome's server-side serialization of violation reports uses `policyId` rather than [`featureId`](../web-api/Web-API-PermissionsPolicyViolationReport--053492e4c7.md) for the feature name in the `body` of a server report.
> The [PermissionsPolicyViolationReport](../web-api/Web-API-PermissionsPolicyViolationReport--053492e4c7.md) returned by a [`ReportingObserver`](../web-api/Web-API-ReportingObserver--8ef4273e0e.md) follows the specification.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy)

## See also

- [Permissions Policy](Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
- [Permissions-Policy-Report-Only](Web-HTTP-Reference-Headers-Permissions-Policy-Report-Only--e4e50edb6d.md)
- [Document.featurePolicy](https://developer.mozilla.org/en-US/docs/Web/API/Document/featurePolicy) and [FeaturePolicy](https://developer.mozilla.org/en-US/docs/Web/API/FeaturePolicy)
- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [Referrer-Policy](Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md)
- [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [PermissionsPolicyViolationReport](../web-api/Web-API-PermissionsPolicyViolationReport--053492e4c7.md)
- [ReportingObserver](../web-api/Web-API-ReportingObserver--8ef4273e0e.md)
- [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md)

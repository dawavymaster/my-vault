---
title: MDN — MediaKeys
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaKeys
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5a049d134737dae9e45be0257e4ebd8d9abbf3d9b99f5d1a1f81765c3a9085a5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
---

# MDN — MediaKeys

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Encrypted Media Extensions API](Web-API-Encrypted_Media_Extensions_API--d957400f50.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [MediaKeySession](Web-API-MediaKeySession--9148eb06a1.md) · [MediaKeys: getStatusForPolicy() method](Web-API-MediaKeys-getStatusForPolicy--d63c62585a.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeys) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediakeys/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediakeys/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaKeys`

## Reference text

*[secure context required]*

The **`MediaKeys`** interface of [Encrypted Media Extensions API](Web-API-Encrypted_Media_Extensions_API--d957400f50.md) represents a set of keys that an associated [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) can use for decryption of media data during playback.

## Instance properties

None.

## Instance methods

- [MediaKeys.createSession()](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeys/createSession)
  - : Returns a new [MediaKeySession](Web-API-MediaKeySession--9148eb06a1.md) object, which represents a context for message exchange with a content decryption module (CDM).
- [MediaKeys.getStatusForPolicy()](Web-API-MediaKeys-getStatusForPolicy--d63c62585a.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a status string indicating whether the CDM would allow the presentation of encrypted media data using the keys, based on specified policy requirements.
- [MediaKeys.setServerCertificate()](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeys/setServerCertificate)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) to a server certificate to be used to encrypt messages to the license server.

## Examples

### Check if keys are usable with HDCP restriction

This example shows how `getStatusForPolicy()` can be used to check if keys can decrypt a particular video format in a setup that has a minimum HDCP version of `2.2`.
For more information, see the [MediaKeys: getStatusForPolicy() method](Web-API-MediaKeys-getStatusForPolicy--d63c62585a.md) documentation.

#### HTML

```html
<pre id="log"></pre>
```

```css hidden
#log {
  height: 100px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
const config = [
  {
    videoCapabilities: [
      {
        contentType: 'video/mp4; codecs="avc1.640028"',
        encryptionScheme: "cenc",
        robustness: "SW_SECURE_DECODE", // Widevine L3
      },
    ],
  },
];

getMediaStatus(config);

async function getMediaStatus(config) {
  try {
    const mediaKeySystemAccess = await navigator.requestMediaKeySystemAccess(
      "com.widevine.alpha",
      config,
    );
    const mediaKeys = await mediaKeySystemAccess.createMediaKeys();
    const mediaStatus = await mediaKeys.getStatusForPolicy({
      minHdcpVersion: "2.2",
    });
    log(mediaStatus);

    // Get the content or fallback to an alternative if the
    // keys are not usable
    if (mediaStatus === "usable") {
      console.log("HDCP 2.2 can be enforced.");
      // Fetch the high resolution protected content
    } else {
      log("HDCP 2.2 cannot be enforced");
      // Fallback other content, get license, etc.
    }
  } catch (error) {
    log(error);
  }
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeys)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeys)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeys)

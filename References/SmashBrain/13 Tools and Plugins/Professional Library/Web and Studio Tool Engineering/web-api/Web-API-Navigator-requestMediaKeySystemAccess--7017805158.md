---
title: 'MDN — Navigator: requestMediaKeySystemAccess() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/requestMediaKeySystemAccess
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 973b761aea77b8de1de13c7d59bda6817698266eb608aa9006de2b26a3d932bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 788
---

# MDN — Navigator: requestMediaKeySystemAccess() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Encrypted Media Extensions API](Web-API-Encrypted_Media_Extensions_API--d957400f50.md) · [MediaCapabilities: decodingInfo() method](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md) · [MediaKeySystemAccess: getConfiguration() method](Web-API-MediaKeySystemAccess-getConfiguration--41db7d3b08.md) · [MediaKeys](Web-API-MediaKeys--5f869065bd.md) · [Media Capture and Streams API (Media Stream)](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/requestMediaKeySystemAccess) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/requestmediakeysystemaccess/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/requestmediakeysystemaccess/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigator.requestMediaKeySystemAccess`

## Reference text

*[secure context required]*

The **`requestMediaKeySystemAccess()`** method of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which delivers a [MediaKeySystemAccess](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySystemAccess) object that can be used to access a particular media key system, which can in turn be used to create keys for decrypting a media stream.

This method is part of the [Encrypted Media Extensions API](Web-API-Encrypted_Media_Extensions_API--d957400f50.md), which brings support for encrypted media and DRM-protected video to the web.

This method may have user-visible effects such as asking for permission to access one or more system resources.
Consider that when deciding when to call `requestMediaKeySystemAccess()`; you don't want those requests to happen at inconvenient times.
As a general rule, this function should be called only when it's about time to create and use a [MediaKeys](Web-API-MediaKeys--5f869065bd.md) object by calling the returned [MediaKeySystemAccess](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySystemAccess) object's [createMediaKeys()](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySystemAccess/createMediaKeys) method.

## Syntax

```js-nolint
requestMediaKeySystemAccess(keySystem, supportedConfigurations)
```

### Parameters

- `keySystem`
  - : A string identifying the key system.
    For example `com.example.some-system` or `org.w3.clearkey`.
- `supportedConfigurations`
  - : A non-empty [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects conforming to the object returned by [MediaKeySystemAccess.getConfiguration](Web-API-MediaKeySystemAccess-getConfiguration--41db7d3b08.md).
    The first element with a satisfiable configuration will be used.

    Each object may have the following properties:

    > [!NOTE]
    > Either `videoCapabilities` or `audioCapabilities` may be empty, but not both!
    - `label` *[optional]*
      - : An optional label for the configuration, which defaults to `""`.
        This label is preserved for configurations fetched using [MediaKeySystemAccess.getConfiguration](Web-API-MediaKeySystemAccess-getConfiguration--41db7d3b08.md)
    - `initDataTypes`
      - : An array of strings that indicate the data type names for the supported initialization data formats (defaults to an empty array).
        These names are names like `"cenc"`, `"keyids"` and `"webm"` that are defined in the [Encrypted Media Extensions Initialization Data Format Registry](https://w3c.github.io/encrypted-media/format-registry/initdata/).
    - `audioCapabilities`
      - : An array of supported audio capabilities.
        If the array is empty the content type does not support audio capabilities.

        Each object in the array has the following properties:
        - `contentType`
          - : A string indicating the media MIME-type of the media resource, such as `"audio/mp4;codecs=\"mp4a.40.2\"`.
            Note that the empty string is invalid, and that if the MIME-type definition includes parameters, such as `codecs`, these must also be included.
        - `encryptionScheme`
          - : The encryption scheme associated with the content type, such as `cenc`, `cbcs`, `cbcs-1-9`.
            This value should be set by an application (it defaults to `null`, indicating that any encryption scheme may be used).
        - `robustness`
          - : The robustness level associated with the content type.
            The empty string indicates that any ability to decrypt and decode the content type is acceptable.

    - `videoCapabilities`
      - : An array of supported video capabilities.
        The objects in the array have the same form as those in `audioCapabilities`.

    - `distinctiveIdentifier`
      - : A string indicating whether the implementation may use "distinctive identifiers" (or distinctive permanent identifiers) for any operations associated with any object created from this configuration.
        The allowed values are:
        - `required`
          - : The returned object must support this feature.
        - `optional`
          - : The returned object may support this feature.
            This is the default
        - `not-allowed`
          - : The returned object must not support or use this feature.

    - `persistentState`
      - : A string indicating whether the returned object must be able to persist session data or any other type of state.
        The values are the same as for `distinctiveIdentifier` and have the same meaning: `required`, `optional` (default), `not-allowed`.
        Only "temporary" sessions may be created when persistent state is not allowed.

    - `sessionTypes`
      - : An array of strings indicating the session types that must be supported.
        Permitted values include:
        - `temporary`
          - : A session for which the license, key(s) and record of or data related to the session are not persisted.
            The application does not need to manage such storage.
            Implementations must support this option, and it is the default.
        - `persistent-license`
          - : A session for which the license (and potentially other data related to the session) will be persisted.
            A record of the license and associated keys persists even if the license is destroyed, providing an attestation that the license and key(s) it contains are no longer usable by the client.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [MediaKeySystemAccess](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySystemAccess) object representing the media key system configuration described by `keySystem` and `supportedConfigurations`.

### Exceptions

In case of an error, the returned [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is rejected with a [DOMException](Web-API-DOMException--e2b088cb9e.md) whose name indicates what kind of error occurred.

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Either the specified `keySystem` isn't supported by the platform or the browser, or none of the configurations specified by `supportedConfigurations` can be satisfied (if, for example, none of the `codecs` specified in `contentType` are available).
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Use of this feature was blocked by [`Permissions-Policy: encrypted-media`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/encrypted-media).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Either `keySystem` is an empty string or the `supportedConfigurations` array is empty.

## Examples

The example below shows how you might use `requestMediaKeySystemAccess()`, specifying a key system and configuration.

```js
const clearKeyOptions = [
  {
    initDataTypes: ["keyids", "webm"],
    audioCapabilities: [
      { contentType: 'audio/webm; codecs="opus"' },
      { contentType: 'audio/webm; codecs="vorbis"' },
    ],
    videoCapabilities: [
      { contentType: 'video/webm; codecs="vp9"' },
      { contentType: 'video/webm; codecs="vp8"' },
    ],
  },
];

navigator
  .requestMediaKeySystemAccess("org.w3.clearkey", clearKeyOptions)
  .then((keySystemAccess) => {
    /* use the access to get create keys */
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/requestMediaKeySystemAccess)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/requestMediaKeySystemAccess)

## See also

- [Encrypted Media Extensions API](Web-API-Encrypted_Media_Extensions_API--d957400f50.md)
- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [MediaCapabilities.decodingInfo()](Web-API-MediaCapabilities-decodingInfo--a26f7112f0.md)

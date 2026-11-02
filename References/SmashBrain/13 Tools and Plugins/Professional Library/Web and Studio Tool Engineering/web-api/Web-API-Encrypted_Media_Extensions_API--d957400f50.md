---
title: MDN — Encrypted Media Extensions API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Encrypted_Media_Extensions_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 15087201bf609dc4783b8e957efc4162a76fa34646fbec4f85414072b77c61ab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 227
---

# MDN — Encrypted Media Extensions API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: setMediaKeys() method](Web-API-HTMLMediaElement-setMediaKeys--6460098336.md) · [MediaKeySession](Web-API-MediaKeySession--9148eb06a1.md) · [MediaKeyStatusMap](Web-API-MediaKeyStatusMap--dde16f7f72.md) · [MediaKeys](Web-API-MediaKeys--5f869065bd.md) · [Navigator: requestMediaKeySystemAccess() method](Web-API-Navigator-requestMediaKeySystemAccess--7017805158.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Encrypted_Media_Extensions_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/encrypted_media_extensions_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/encrypted_media_extensions_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Navigator.requestMediaKeySystemAccess`

## Reference text

[MDN DefaultAPISidebar — Encrypted Media Extensions](https://developer.mozilla.org/en-US/docs/Web/API/Encrypted_Media_Extensions_API) *[secure context required]*

The **Encrypted Media Extensions API** provides interfaces for controlling the playback of content which is subject to a digital restrictions management scheme.

Access to this API is provided through [Navigator.requestMediaKeySystemAccess()](Web-API-Navigator-requestMediaKeySystemAccess--7017805158.md).

## Interfaces

- [MediaEncryptedEvent](https://developer.mozilla.org/en-US/docs/Web/API/MediaEncryptedEvent)
  - : Represents a specific [encrypted](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/encrypted_event) event thrown when a [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) encounters some initialization data.
- [MediaKeyMessageEvent](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeyMessageEvent)
  - : Contains the content and related data when the content decryption module (CDM) generates a message for the session.
- [MediaKeys](Web-API-MediaKeys--5f869065bd.md)
  - : Represents a set of keys that an associated [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) can use for decryption of media data during playback.
- [MediaKeySession](Web-API-MediaKeySession--9148eb06a1.md)
  - : Represents a context for message exchange with a content decryption module (CDM).
- [MediaKeyStatusMap](Web-API-MediaKeyStatusMap--dde16f7f72.md)
  - : A read-only map of media key statuses by key IDs.
- [MediaKeySystemAccess](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySystemAccess)
  - : Provides access to a key system for decryption and/or a content protection provider.

### Extensions to other interfaces

The Encrypted Media Extensions API extends the following APIs, adding the listed features.

#### HTMLMediaElement

- [HTMLMediaElement.mediaKeys](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/mediaKeys) *[read-only]*
  - : Provides a [MediaKeys](Web-API-MediaKeys--5f869065bd.md) object that represents the set of keys that the element can use for decryption of media data during playback.
- [HTMLMediaElement.setMediaKeys()](Web-API-HTMLMediaElement-setMediaKeys--6460098336.md)
  - : Sets the [MediaKeys](Web-API-MediaKeys--5f869065bd.md) that will be used to decrypt media during playback.
- [`encrypted` event](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/encrypted_event)
  - : Event that is fired on a [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) when initialization data is encountered in the media, indicating that it is encrypted.

#### Navigator

- [Navigator.requestMediaKeySystemAccess()](Web-API-Navigator-requestMediaKeySystemAccess--7017805158.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills to a [MediaKeySystemAccess](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySystemAccess) object that can be used to access a particular media key system, which can in turn be used to create keys for decrypting a media stream.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Encrypted_Media_Extensions_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Encrypted_Media_Extensions_API)

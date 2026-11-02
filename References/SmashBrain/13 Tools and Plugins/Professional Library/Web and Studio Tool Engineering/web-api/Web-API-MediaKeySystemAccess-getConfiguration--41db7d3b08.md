---
title: 'MDN — MediaKeySystemAccess: getConfiguration() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySystemAccess/getConfiguration
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c99259d7fc77e52c13edf5645cfa4a77dad3cfed47d8057ede3c51021ee9b82
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 222
---

# MDN — MediaKeySystemAccess: getConfiguration() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Navigator: requestMediaKeySystemAccess() method](Web-API-Navigator-requestMediaKeySystemAccess--7017805158.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySystemAccess/getConfiguration) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediakeysystemaccess/getconfiguration/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediakeysystemaccess/getconfiguration/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaKeySystemAccess.getConfiguration`

## Reference text

*[secure context required]*

The **`getConfiguration()`** method of the [MediaKeySystemAccess](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySystemAccess) interface returns an object with the supported combination of the following configuration options:

- `label` *[read-only]*
  - : A string identifying the configuration, preserved as-is from the configuration passed to [Navigator.requestMediaKeySystemAccess()](Web-API-Navigator-requestMediaKeySystemAccess--7017805158.md).
    Defaults to the empty string (`""`).
- `initDataTypes` *[read-only]*
  - : Returns a list of supported initialization data type names. An initialization data type is a string indicating the format of the initialization data.
- `audioCapabilities` *[read-only]*
  - : Returns a list of supported audio type and capability pairs.
- `videoCapabilities` *[read-only]*
  - : Returns a list of supported video type and capability pairs.
- `distinctiveIdentifier` *[read-only]*
  - : Indicates whether a persistent distinctive identifier is required.
- `persistentState` *[read-only]*
  - : Indicates whether the ability to persist state is required.
- `sessionTypes` *[read-only]*
  - : An array of strings indicating the session types that are supported by the configuration.

    Permitted values include:
    - `temporary`
      - : A session for which the license, key(s) and record of or data related to the session are not persisted.
        The application does not need to manage such storage.
        Implementations must support this option, and it is the default.
    - `persistent-license`
      - : A session for which the license (and potentially other data related to the session) will be persisted.
        A record of the license and associated keys persists even if the license is destroyed, providing an attestation that the license and key(s) it contains are no longer usable by the client.

## Syntax

```js-nolint
getConfiguration()
```

### Parameters

None.

### Return value

An object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySystemAccess/getConfiguration)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySystemAccess/getConfiguration)

---
title: MDN — Effective connection type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Effective_connection_type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de9f803af209a5aa69d15a76bb913ee10ba716adcd4bd3cce0f16e271a2e5d7c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 203
---

# MDN — Effective connection type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NetworkInformation](../web-api/Web-API-NetworkInformation--a8f1df2dfa.md) · [Network Information API](../web-api/Web-API-Network_Information_API--ac59281c5a.md) · [ECT header](../web-http/Web-HTTP-Reference-Headers-ECT--51aa6916a0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Effective_connection_type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/effective_connection_type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/effective_connection_type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Effective connection type** (ECT) refers to the measured network performance, returning a cellular connection type, like 3G, even if the actual connection is tethered broadband or Wi-Fi, based on the time between the browser requesting a page and effective type of the connection.

The values of `slow-2g`, `2g`, `3g`, and `4g` are determined using observed round-trip times and downlink values.

| ECT       | Minimum [RTT](https://developer.mozilla.org/en-US/docs/Glossary/Round%20Trip%20Time) | Maximum downlink | Explanation                                                                                              |
| --------- | ---------------------------------------------- | ---------------- | -------------------------------------------------------------------------------------------------------- |
| `slow-2g` | 2000ms                                         | 50 Kbps          | The network is suited for small transfers only such as text-only pages.                                  |
| `2g`      | 1400ms                                         | 70 Kbps          | The network is suited for transfers of small images.                                                     |
| `3g`      | 270ms                                          | 700 Kbps         | The network is suited for transfers of large assets such as high resolution images, audio, and SD video. |
| `4g`      | 0ms                                            | ∞                | The network is suited for HD video, real-time video, etc.                                                |

[effectiveType](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/effectiveType) is a property of the [Network Information API](../web-api/Web-API-Network_Information_API--ac59281c5a.md), exposed to JavaScript via the [navigator.connection](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/connection) object. To see your effective connection type, open the console of the developer tools of a supporting browser and enter the following:

```js
navigator.connection.effectiveType;
```

## See also

- [Network Information API](../web-api/Web-API-Network_Information_API--ac59281c5a.md)
- [NetworkInformation](../web-api/Web-API-NetworkInformation--a8f1df2dfa.md)
- [NetworkInformation.effectiveType](https://developer.mozilla.org/en-US/docs/Web/API/NetworkInformation/effectiveType)
- [ECT](../web-http/Web-HTTP-Reference-Headers-ECT--51aa6916a0.md)

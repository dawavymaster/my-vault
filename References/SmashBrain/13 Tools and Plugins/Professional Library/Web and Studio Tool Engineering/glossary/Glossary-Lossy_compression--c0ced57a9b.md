---
title: MDN — Lossy compression
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Lossy_compression
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 73cd77221acd14b95fee59371366ce2aa3c538e8f8d0cace9203298785077b9b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — Lossy compression

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Common media types](../web-http/Web-HTTP-Guides-MIME_types-Common_types--b7bec2afb7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Lossy_compression) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/lossy_compression/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/lossy_compression/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Lossy compression**, or irreversible compression, is a data-compression method that uses inexact approximations and partial-data discarding to represent content. In simpler terms: lossy compression causes data from the initial file to be lost, possibly causing degradation in quality. The process of such compression is irreversible; once lossy compression of the content has been performed, the content cannot be restored to its original state. Therefore, content that has undergone lossy compression should generally not be further edited.

Lossy compression is widely used in image formats such as [JPEG](https://developer.mozilla.org/en-US/docs/Glossary/JPEG), [WebP](https://developer.mozilla.org/en-US/docs/Glossary/WebP), and audio and video formats such as [MP3, MP4, H.264 and others](../web-http/Web-HTTP-Guides-MIME_types-Common_types--b7bec2afb7.md).
Compression methods such as [WebP](https://developer.mozilla.org/en-US/docs/Glossary/WebP) are capable of [both lossy and lossless compression](https://developers.google.com/speed/webp/docs/compression) depending on the compression level or the options you want to use during encoding.

[Source image: Lossy compression image](https://developer.mozilla.org/en-US/docs/Glossary/Lossy_compression/2019-11-18.png)

Although there is no obvious difference in quality between the two images above, the size of the second image has been significantly reduced using lossy compression.

## See also

- Related glossary terms:
  - [Lossless compression](https://developer.mozilla.org/en-US/docs/Glossary/Lossless%20compression)

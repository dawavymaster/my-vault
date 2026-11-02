---
title: 'MDN — ChapterInformation: artwork property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ChapterInformation/artwork
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c3890744ee158b2ba06e205d496fadd6e643e7e1588ee1cbec7c4bd02d851c06
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
upstream_status:
- experimental
---

# MDN — ChapterInformation: artwork property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ChapterInformation](Web-API-ChapterInformation--9f6f9efba5.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ChapterInformation/artwork) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/chapterinformation/artwork/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/chapterinformation/artwork/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ChapterInformation.artwork`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ChapterInformation/artwork)

The **`artwork`** read-only property of the
[ChapterInformation](Web-API-ChapterInformation--9f6f9efba5.md) interface returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects representing images associated with the chapter.

## Value

An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects. Each object contains the following properties:

- `src`
  - : A string representing the URL from which the user agent fetches the image's data.
- `sizes`
  - : A string representing one or more sizes for the resource. Its value can be the keyword `any` (representing a scalable vector format such as SVG), or a space-separated list of tokens in the format `<width in pixels>x<height in pixels>` or `<width in pixels>X<height in pixels>`. If multiple sizes are provided, the user agent can load the size most appropriate for the current context, provided those sizes are available in the linked resource.
- `type`
  - : A string representing a [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) hint that allows the user agent to ignore image types that it doesn't support. However, the user agent may still use MIME-type sniffing after downloading the image to determine its type.

## Examples

See the main [ChapterInformation](Web-API-ChapterInformation--9f6f9efba5.md) page for an example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ChapterInformation/artwork)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ChapterInformation/artwork)

## See also

- [ChapterInformation](Web-API-ChapterInformation--9f6f9efba5.md)

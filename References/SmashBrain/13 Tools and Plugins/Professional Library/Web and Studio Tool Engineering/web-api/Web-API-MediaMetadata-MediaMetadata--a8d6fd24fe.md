---
title: 'MDN — MediaMetadata: MediaMetadata() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaMetadata/MediaMetadata
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 692d6ffc255972662ff903ce79c0e81e471b132eee65faeefd74880649301f92
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 268
---

# MDN — MediaMetadata: MediaMetadata() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ChapterInformation](Web-API-ChapterInformation--9f6f9efba5.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaMetadata/MediaMetadata) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediametadata/mediametadata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediametadata/mediametadata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.MediaMetadata.MediaMetadata`

## Reference text

The **`MediaMetadata()`** constructor creates a new
[MediaMetadata](Web-API-MediaMetadata-MediaMetadata--a8d6fd24fe.md) object.

## Syntax

```js-nolint
new MediaMetadata()
new MediaMetadata(metadata)
```

### Parameters

- `metadata` *[optional]*
  - : The metadata parameters are as follows:
    - `album` *[optional]*
      - : The name of the album, or collection, containing the media to be played. It defaults to the empty string (`""`).
    - `artist` *[optional]*
      - : The name of the artist, group, or creator, of the media to be played. It defaults to the empty string (`""`).
    - `artwork` *[optional]*
      - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects that represent images associated with the playing media that defaults to be an empty array. The object structure is:
        - `src`
          - : The URL from which the user agent fetches the image's data.
        - `sizes` *[optional]*
          - : Specifies the resource in multiple sizes so the user agent doesn't have to scale a single image. It defaults to the empty string (`""`).
        - `type` *[optional]*
          - : The [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) hint for the user agent that allows it to ignore images of types that it doesn't support. However, the user agent may still use MIME type sniffing after downloading the image to determine its type. It defaults to the empty string (`""`).
    - `chapterInfo` *[optional]*
      - : An array of [ChapterInformation](Web-API-ChapterInformation--9f6f9efba5.md) object instances representing the chapter information metadata associated with the media. The object structure is:
        - `artwork` *[optional]*
          - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of `artwork` objects (see above) representing images associated with the chapter. If omitted, `artwork` defaults to an empty array.
        - `startTime` *[optional]*
          - : A number representing the chapter's start time in seconds. If omitted, `startTime` defaults to `0`.
        - `title` *[optional]*
          - : A string representing the title of the chapter. If omitted, `title` defaults to the empty string (`""`).
    - `title` *[optional]*
      - : The title of the media to be played. It defaults to the empty string (`""`).

## Example

The following example creates a new [MediaMetadata](Web-API-MediaMetadata-MediaMetadata--a8d6fd24fe.md) object using the
correct format of metadata.

```js
if ("mediaSession" in navigator) {
  navigator.mediaSession.metadata = new MediaMetadata({
    title: "Unforgettable",
    artist: "Nat King Cole",
    album: "The Ultimate Collection (Remastered)",
    artwork: [
      {
        src: "https://dummyimage.com/96x96",
        sizes: "96x96",
        type: "image/png",
      },
      {
        src: "https://dummyimage.com/128x128",
        sizes: "128x128",
        type: "image/png",
      },
      {
        src: "https://dummyimage.com/192x192",
        sizes: "192x192",
        type: "image/png",
      },
      {
        src: "https://dummyimage.com/256x256",
        sizes: "256x256",
        type: "image/png",
      },
      {
        src: "https://dummyimage.com/384x384",
        sizes: "384x384",
        type: "image/png",
      },
      {
        src: "https://dummyimage.com/512x512",
        sizes: "512x512",
        type: "image/png",
      },
    ],
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaMetadata/MediaMetadata)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaMetadata/MediaMetadata)

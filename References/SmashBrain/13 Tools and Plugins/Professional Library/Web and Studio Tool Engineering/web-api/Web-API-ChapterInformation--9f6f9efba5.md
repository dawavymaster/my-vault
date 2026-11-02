---
title: MDN — ChapterInformation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ChapterInformation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c3e90f6d8aabf705b8a8ff6d0d33dfe0d2d8125a2286212135f40c0f11e54fce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 160
upstream_status:
- experimental
---

# MDN — ChapterInformation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ChapterInformation: artwork property](Web-API-ChapterInformation-artwork--42788e14da.md) · [MediaMetadata: MediaMetadata() constructor](Web-API-MediaMetadata-MediaMetadata--a8d6fd24fe.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ChapterInformation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/chapterinformation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/chapterinformation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ChapterInformation`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ChapterInformation)

The **`ChapterInformation`** interface of the [Media Session API](https://developer.mozilla.org/en-US/docs/Web/API/Media%20Session%20API) represents the metadata for an individual chapter of a media resource (i.e., a video or audio file).

The chapter information for a given media resource is set when it is first created, via the `chapterInfo` property of the [MediaMetadata()](Web-API-MediaMetadata-MediaMetadata--a8d6fd24fe.md) constructor's initialization object. The property takes an array of `ChapterInformation` objects as its value.

You can access the chapter information for an existing [MediaMetadata](Web-API-MediaMetadata-MediaMetadata--a8d6fd24fe.md) object via its [chapterInfo](https://developer.mozilla.org/en-US/docs/Web/API/MediaMetadata/chapterInfo) property. This returns an array of `ChapterInformation` objects.

## Instance properties

- [ChapterInformation.artwork](Web-API-ChapterInformation-artwork--42788e14da.md) *[read-only]* *[experimental]*
  - : Returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of objects representing images associated with the chapter.
- [ChapterInformation.startTime](https://developer.mozilla.org/en-US/docs/Web/API/ChapterInformation/startTime) *[read-only]* *[experimental]*
  - : Returns a number, in seconds, representing the start time of the chapter.
- [ChapterInformation.title](https://developer.mozilla.org/en-US/docs/Web/API/ChapterInformation/title) *[read-only]* *[experimental]*
  - : Returns a string representing the title of the chapter.

## Examples

The sample code below from [Video / Media Session Sample](https://googlechrome.github.io/samples/media-session/video.html) shows a typical structure for the `ChapterInformation` object:

```js
const BASE_URL = "https://storage.googleapis.com/media-session/";

const metadata = {
  // …
  chapterInfo: [
    {
      title: "Chapter 1",
      startTime: 0,
      artwork: [
        {
          src: `${BASE_URL}sintel/chapter1-128.png`,
          sizes: "128x128",
          type: "image/png",
        },
        {
          src: `${BASE_URL}sintel/chapter1-512.png`,
          sizes: "512x512",
          type: "image/png",
        },
      ],
    },
    {
      title: "Chapter 2",
      startTime: 37,
      artwork: [
        {
          src: `${BASE_URL}sintel/chapter2-128.png`,
          sizes: "128x128",
          type: "image/png",
        },
        {
          src: `${BASE_URL}sintel/chapter2-512.png`,
          sizes: "512x512",
          type: "image/png",
        },
      ],
    },
  ],
};
```

The following snippet shows how it can be used inside Media Session code (the above object property is part of the `playlist` object referenced below):

```js
function updateMetadata() {
  const track = playlist[index];

  log(`Playing ${track.title} track...`);
  navigator.mediaSession.metadata = new MediaMetadata({
    title: track.title,
    artist: track.artist,
    artwork: track.artwork,
    chapterInfo: track.chapterInfo,
  });

  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ChapterInformation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ChapterInformation)

## See also

- [MediaMetadata](Web-API-MediaMetadata-MediaMetadata--a8d6fd24fe.md)

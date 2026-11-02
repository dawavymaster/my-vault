---
title: 'MDN — Navigator: mediaSession property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/mediaSession
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fe1a60025a719d36db950af5d255ddf797199c075233a16f88bc7381d7eaee5d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — Navigator: mediaSession property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaSession](Web-API-MediaSession--5062a79fa9.md) · [MediaSession: setActionHandler() method](Web-API-MediaSession-setActionHandler--a353f1496b.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/mediaSession) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/mediasession/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/mediasession/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Navigator.mediaSession`

## Reference text

The **`mediaSession`** read-only property of the [Navigator](Web-API-Navigator--b2cd0cceb8.md)
interface returns a [MediaSession](Web-API-MediaSession--5062a79fa9.md)
object that can be used to share with the browser metadata and other information about
the current playback state of media being handled by a document.

This
information may, in turn, be shared with the device and/or operating system in order to
a device's standard media control user experience to describe and control the playback
of the media.

In addition, the `MediaSession` interface provides the
[setActionHandler()](Web-API-MediaSession-setActionHandler--a353f1496b.md) method, which lets
you receive events when the user engages device controls such as either onscreen or
physical play, pause, seek, and other similar controls. An internet radio app, for
example, can use `setActionHandler()` to let the media controls on a keyboard
or elsewhere on the user's device be used to control the app's media playback.

## Value

A [MediaSession](Web-API-MediaSession--5062a79fa9.md) object the current document can use to share information
about media it's playing and its current playback status. This information can include
typical metadata such as the title, artist, and album name of the song being played as
well as potentially one or more images containing things like album art, artist photos,
and so forth.

## Examples

In this example, metadata is submitted to the `mediaSession` object. Note
that the code begins by ensuring that the `navigator.mediaSession` property
is available before attempting to use it.

```js
if ("mediaSession" in navigator) {
  navigator.mediaSession.metadata = new MediaMetadata({
    title: "Podcast Episode Title",
    artist: "Podcast Host",
    album: "Podcast Name",
    artwork: [{ src: "podcast.jpg" }],
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/mediaSession)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/mediaSession)

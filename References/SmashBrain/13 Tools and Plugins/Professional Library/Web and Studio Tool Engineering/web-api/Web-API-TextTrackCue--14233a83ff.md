---
title: MDN — TextTrackCue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f41c425d08a0a2c5bb98ed2865e2b89102dd38af821e2d2862361757c00bfe0b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — TextTrackCue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataCue](Web-API-DataCue--6f0ed76b00.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [TextTrack](Web-API-TextTrack--1961cb5b31.md) · [VTTCue](Web-API-VTTCue--0e2a0fd6af.md) · [WebVTT API](Web-API-WebVTT_API--99a8487691.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/texttrackcue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/texttrackcue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TextTrackCue`

## Reference text

The **`TextTrackCue`** interface of the [WebVTT API](Web-API-WebVTT_API--99a8487691.md) is the abstract base class for the various derived cue types, such as [VTTCue](Web-API-VTTCue--0e2a0fd6af.md) and [DataCue](Web-API-DataCue--6f0ed76b00.md); you will work with these derived types rather than the base class.

These cues represent strings of text presented for some duration of time during the performance of a [TextTrack](Web-API-TextTrack--1961cb5b31.md). The cue includes the start time (the time at which the text will be displayed) and the end time (the time at which it will be removed from the display), as well as other information.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue)

## Instance properties

_This interface also inherits properties from [EventTarget](Web-API-EventTarget--2559768534.md)._

- [TextTrackCue.track](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/track) *[read-only]*
  - : The [TextTrack](Web-API-TextTrack--1961cb5b31.md) that this cue belongs to, or `null` if it doesn't belong to any.
- [TextTrackCue.id](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/id)
  - : A string that identifies the cue.
- [TextTrackCue.startTime](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/startTime)
  - : A `double` that represents the video time that the cue will start being displayed, in seconds.
- [TextTrackCue.endTime](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/endTime)
  - : A `double` that represents the video time that the cue will stop being displayed, in seconds.
- [TextTrackCue.pauseOnExit](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/pauseOnExit)
  - : A `boolean` for whether the video will pause when this cue stops being displayed.

## Events

- [enter](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/enter_event)
  - : Fired when a cue becomes active.
- [exit](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/exit_event)
  - : Fired when the cue has stopped being active.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue)

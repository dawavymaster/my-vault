---
title: 'MDN — AudioTrack: kind property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/kind
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 597063da35c182ec23514fe69591d7166627951f98aced0a1bd5d0f55719ad3d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
---

# MDN — AudioTrack: kind property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/kind) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotrack/kind/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotrack/kind/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AudioTrack.kind`

## Reference text

The **`kind`** property contains a
string indicating the category of audio contained in the
**[AudioTrack](Web-API-AudioTrack--a3e9960ca3.md)**.

The `kind` can be used
to determine the scenarios in which specific tracks should be enabled or disabled. See
[Audio track kind strings](#audio_track_kind_strings) for a list of the kinds available for audio tracks.

## Value

A string specifying the type of content the media represents. The
string is one of those found in [Audio track kind strings](#audio_track_kind_strings) below.

## Audio track kind strings

The kinds available for audio tracks are:

- `"alternative"`
  - : A potential alternative to the main track, such as a different audio take or a
    version of the soundtrack with only the music and no dialogue.
- `"descriptions"`
  - : An audio track providing audible descriptions of the action depicted in a video
    track.
- `"main"`
  - : The primary audio track.
- `"main-desc"`
  - : The primary audio track with audio descriptions mixed into it.
- `"translation"`
  - : A translated version of the primary audio track.
- `"commentary"`
  - : An audio track containing a commentary. This might be used to contain the director's
    commentary track on a movie, for example.
- `""` (empty string)
  - : The track doesn't have an explicit kind, or the kind provided by the track's
    metadata isn't recognized by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/kind)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/kind)

---
title: 'MDN — TextTrack: mode property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/mode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 86e7570298cd46eeedc6244253d8841eb19af96a097a98922ecd7f20bd14d302
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 642
---

# MDN — TextTrack: mode property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLTrackElement](Web-API-HTMLTrackElement--37ddd98d59.md) · [TextTrack](Web-API-TextTrack--1961cb5b31.md) · [TextTrackList](Web-API-TextTrackList--d1e432799f.md) · [VTTCue](Web-API-VTTCue--0e2a0fd6af.md) · [WebVTT API](Web-API-WebVTT_API--99a8487691.md) · [Window: load event](Web-API-Window-load_event--2e859ee927.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/mode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/texttrack/mode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/texttrack/mode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.TextTrack.mode`

## Reference text

The [TextTrack](Web-API-TextTrack--1961cb5b31.md) interface's
**`mode`** property is a string specifying and controlling the
text track's mode: `disabled`, `hidden`, or
`showing`. You can read this value to determine the current mode,
and you can change this value to switch modes.

Safari additionally requires the **`default`**
boolean attribute to be set to true when implementing your own video player controls in
order for the subtitles cues to be shown.

## Value

A string which indicates the track's current mode. One of:

- `disabled`
  - : The text track is currently disabled. While the track's presence is exposed in the
    DOM, the user agent is otherwise ignoring it. No cues are active, no events are being
    fired, and the user agent won't attempt to obtain the track's cues. This is the
    default value, unless the text track has the [`default`](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md)
    Boolean attribute is specified, in which case the default is `showing`.
- `hidden`
  - : The text track is currently active but the cues aren't being displayed. If the user
    agent hasn't tried to obtain the track's cues yet, it will do so soon (thereby
    populating the track's [TextTrack.cues](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/cues) property). The user agent is
    keeping a list of the active cues (in the track's [activeCues](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/activeCues)
    property) and events are being fired at the corresponding times, even
    though the text isn't being displayed.
- `showing`
  - : The text track is currently enabled and is visible. If the track's cues list hasn't
    been obtained yet, it will be soon. The [activeCues](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/activeCues)
    list is being maintained and events are firing at the appropriate
    times; the track's text is also being drawn appropriately based on the styling and the
    track's [kind](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/kind). This is the default value if the text
    track's [`default`](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) Boolean attribute is specified.

## Usage notes

The default `mode` is `disabled`, unless the
[`default`](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) Boolean attribute is specified, in which case the
default `mode` is `showing`. When a text track is loaded in the
`disabled` state, the corresponding WebVTT file is not loaded until the state
changes to either `showing` or `hidden`. This way, the resource
fetch and memory usage are avoided unless the cues are actually needed.

However, that means that if you wish to perform any actions involving the track's cues
while handling, for example, the [load](Web-API-Window-load_event--2e859ee927.md) event—in order to process some aspect
of the cues upon page load—and the track mode was initially `disabled`,
you'll have to change the `mode` to either `hidden` or
`showing` in order to trigger loading of the cues.

When the mode is `showing`, text tracks are performed. The exact appearance
and manner of that performance varies depending on each text track's
[kind](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/kind). In general:

- Tracks whose `kind` is `"subtitles"` or
  `"captions"` are rendered with the cues overlaid over the top of the video.
- Tracks whose `kind` is `"descriptions"` are presented in a
  non-visual form (for example, the text might be spoken to describe the action in the
  video).
- Tracks whose `kind` is `"chapters"` are used by the user agent
  or the website or web app to construct and present an interface for navigating the
  named chapters, where each cue in the list represents a chapter in the media. The user
  can then navigate to the desired chapter, which begins at the cue's start position and
  ends at the cue's end position.

## Example

In this example, we configure the text track's cues so that every time a cue is
finished, the video automatically pauses playback. This is done by setting the
[pauseOnExit](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/pauseOnExit) property on each cue to
`true`. However, to ensure that the track's cues are available, we first set
`mode` to `showing`.

```js
let trackElem = document.querySelector("track");
let track = trackElem.track;

track.mode = "showing";

for (const cue of track.cues) {
  cue.pauseOnExit = true;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/mode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/mode)

## See also

- [WebVTT](Web-API-WebVTT_API--99a8487691.md)
- [TextTrack](Web-API-TextTrack--1961cb5b31.md)
- [TextTrackList](Web-API-TextTrackList--d1e432799f.md)
- [TextTrackCueList](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCueList)
- [VTTCue](Web-API-VTTCue--0e2a0fd6af.md)
- [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md)
- [HTMLTrackElement](Web-API-HTMLTrackElement--37ddd98d59.md)

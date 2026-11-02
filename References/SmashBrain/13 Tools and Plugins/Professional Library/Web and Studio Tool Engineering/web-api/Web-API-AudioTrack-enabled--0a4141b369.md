---
title: 'MDN — AudioTrack: enabled property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/enabled
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 25e4a7b366469ed82ed950879e7ea0040cdfc4c7549f0bcc9b0b1f40ae251e94
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 233
---

# MDN — AudioTrack: enabled property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) · [AudioTrack: kind property](Web-API-AudioTrack-kind--b88cab6b86.md) · [HTMLMediaElement: audioTracks property](Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) · [Array.prototype.forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/enabled) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotrack/enabled/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiotrack/enabled/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AudioTrack.enabled`

## Reference text

The **[AudioTrack](Web-API-AudioTrack--a3e9960ca3.md)** property
**`enabled`** specifies whether or not the described audio
track is currently enabled for use. If the track is disabled by setting
`enabled` to `false`, the track is muted and does not produce
audio.

## Value

The `enabled` property is a Boolean whose value is `true` if the
track is enabled; enabled tracks produce audio while the media is playing. Setting
`enabled` to `false` effectively mutes the audio track, preventing
it from contributing to the media's audio performance.

## Example

This example switches between the main and commentary audio tracks of a media element.

```js
function swapCommentaryMain() {
  const videoElem = document.getElementById("main-video");
  let audioTrackMain;
  let audioTrackCommentary;

  videoElem.audioTracks.forEach((track) => {
    if (track.kind === "main") {
      audioTrackMain = track;
    } else if (track.kind === "commentary") {
      audioTrackCommentary = track;
    }
  });

  if (audioTrackMain && audioTrackCommentary) {
    const commentaryEnabled = audioTrackCommentary.enabled;
    audioTrackCommentary.enabled = audioTrackMain.enabled;
    audioTrackMain.enabled = commentaryEnabled;
  }
}
```

The `swapCommentaryMain()` function above finds within the audio tracks of
the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element `"main-video"` the audio tracks whose
[kind](Web-API-AudioTrack-kind--b88cab6b86.md) values are `"main"` and
`"commentary"`. These represent the primary audio track and the commentary
track.

> [!NOTE]
> This example assumes that there is only one of each kind of
> track in the video, but this is not necessarily the case.

The element's audio tracks are then scanned through using the JavaScript
[forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md) method (although the
[audioTracks](Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md) property of a media element
isn't actually a JavaScript array, it can be accessed like one for the most part).

The scan looks for the tracks whose [kind](Web-API-AudioTrack-kind--b88cab6b86.md) values are
`"main"` and `"commentary"` and remembers those
[AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) objects. Once those have been found, the values of the two
tracks' `enabled` properties are exchanged, which results in swapping which
of the two tracks is currently active.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/enabled)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioTrack/enabled)

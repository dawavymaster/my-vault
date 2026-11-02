---
title: 'MDN — MediaStreamTrack: enabled property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/enabled
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3d5215c5a57468ca23934212a34a0f39ab81ee68179f1c276b4ad2bcbe9b6bc3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 372
---

# MDN — MediaStreamTrack: enabled property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [Media Capture and Streams API (Media Stream)](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/enabled) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/enabled/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrack/enabled/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MediaStreamTrack.enabled`

## Reference text

The **`enabled`** property of the
[MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) interface is a Boolean value which is
`true` if the track is allowed to render the source stream or
`false` if it is not. This can be used to intentionally mute a
track.

When enabled, a track's data is output from the source to the
destination; otherwise, empty frames are output.

In the case of audio, a disabled track generates frames of silence (that is, frames in
which every sample's value is 0). For video tracks, every frame is filled entirely with
black pixels.

The value of `enabled`, in essence, represents what a typical user would
consider the muting state for a track, whereas the [muted](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/muted)
property indicates a state in which the track is temporarily unable to output
data, such as a scenario in which frames have been lost in transit.

> [!NOTE]
> If the track has been disconnected, the value of this property
> can be changed, but has no effect.

## Value

When `true`, `enabled` indicates that the track is permitted to
render its actual media to the output. When `enabled` is set to
`false`, the track only generates empty frames.

Empty audio frames have every sample's value set to 0. Empty video frames have every
pixel set to black.

> [!NOTE]
> When implementing a mute/unmute feature, you should use the
> `enabled` property.

## Usage notes

If the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) represents the video input from a camera,
disabling the track by setting `enabled` to `false` also updates
device activity indicators to show that the camera is not currently recording or
streaming. For example, the green "in use" light next to the camera in iMac and MacBook
computers turns off while the track is muted in this way.

## Example

This example demonstrates a [click](Web-API-Element-click_event--d744aafd10.md) event handler for a pause button.

```js
pauseButton.onclick = (evt) => {
  const newState = !myAudioTrack.enabled;

  pauseButton.innerHTML = newState ? "&#x25B6;&#xFE0F;" : "&#x23F8;&#xFE0F;";
  myAudioTrack.enabled = newState;
};
```

This creates a variable, `newState`, which is the opposite of the current
value of `enabled`, then uses that to select either the Emoji character for
the "play" icon or the character for the "pause" icon as the new
[innerHTML](Web-API-Element-innerHTML--b180a10802.md) of the pause button's element.

Finally, the new value of `enabled` is saved, making the change take effect.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/enabled)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/enabled)

## See also

- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [MediaStream](Web-API-MediaStream--61019d13ad.md)
- [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)
- [WebRTC](Web-API-WebRTC_API--69874c4967.md)

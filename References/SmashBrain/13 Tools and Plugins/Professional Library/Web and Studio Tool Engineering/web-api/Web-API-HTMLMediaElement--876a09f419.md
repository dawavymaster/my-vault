---
title: MDN — HTMLMediaElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 58974af75c058e65dcca0235725a5dea6ff088817f562bf9d4431d8d5f81ce18
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1815
---

# MDN — HTMLMediaElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) · [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) · [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [Element](Web-API-Element--269bf6482f.md) · [EventTarget](Web-API-EventTarget--2559768534.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLMediaElement`

## Reference text

The **`HTMLMediaElement`** interface adds to [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) the properties and methods needed to support basic media-related capabilities that are common to audio and video.

The [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) and [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) elements both inherit this interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement)

## Instance properties

_This interface also inherits properties from its ancestors [HTMLElement](Web-API-HTMLElement--e83df8ee38.md), [Element](Web-API-Element--269bf6482f.md), [Node](Web-API-Node--b814dc1657.md), and [EventTarget](Web-API-EventTarget--2559768534.md)._

- [HTMLMediaElement.audioTracks](Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md) *[read-only]*
  - : An [AudioTrackList](Web-API-AudioTrackList--514ca408b2.md) that lists the [AudioTrack](Web-API-AudioTrack--a3e9960ca3.md) objects contained in the element.
- [HTMLMediaElement.autoplay](Web-API-HTMLMediaElement-autoplay--16fd6d4458.md)
  - : A boolean value that reflects the [`autoplay`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) HTML attribute, indicating whether playback should automatically begin as soon as enough media is available to do so without interruption.

    > [!NOTE]
    > Automatically playing audio when the user doesn't expect or desire it is a poor user experience and should be avoided in most cases, though there are exceptions. See the [Autoplay guide for media and Web Audio APIs](../web-media/Web-Media-Guides-Autoplay--d16546448c.md) for more information. Keep in mind that browsers may ignore autoplay requests, so you should ensure that your code isn't dependent on autoplay working.

- [HTMLMediaElement.buffered](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/buffered) *[read-only]*
  - : Returns a [TimeRanges](Web-API-TimeRanges--cc32094c79.md) object that indicates the ranges of the media source that the browser has buffered (if any) at the moment the `buffered` property is accessed.
- [HTMLMediaElement.controls](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/controls)
  - : A boolean that reflects the [`controls`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) HTML attribute, indicating whether user interface items for controlling the resource should be displayed.
- [HTMLMediaElement.controlsList](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/controlsList)
  - : Returns a [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) that helps the user agent select what controls to show on the media element whenever the user agent shows its own set of controls. The `DOMTokenList` takes one or more of three possible values: `nodownload`, `nofullscreen`, and `noremoteplayback`.
- [HTMLMediaElement.crossOrigin](Web-API-HTMLMediaElement-crossOrigin--ad21c3d74f.md)
  - : A string indicating the [CORS setting](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) for this media element.
- [HTMLMediaElement.currentSrc](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/currentSrc) *[read-only]*
  - : Returns a string with the absolute URL of the chosen media resource.
- [HTMLMediaElement.currentTime](Web-API-HTMLMediaElement-currentTime--ffa3b45bb6.md)
  - : A double-precision floating-point value indicating the current playback time in seconds; if the media has not started to play and has not been seeked, this value is the media's initial playback time. Setting this value seeks the media to the new time. The time is specified relative to the media's timeline.
- [HTMLMediaElement.defaultMuted](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/defaultMuted)
  - : A boolean that reflects the [`muted`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) HTML attribute, which indicates whether the media element's audio output should be muted by default.
- [HTMLMediaElement.defaultPlaybackRate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/defaultPlaybackRate)
  - : A `double` indicating the default playback rate for the media.
- [HTMLMediaElement.disableRemotePlayback](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/disableRemotePlayback)
  - : A boolean that sets or returns the remote playback state, indicating whether the media element is allowed to have a remote playback UI.
- [HTMLMediaElement.duration](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/duration) *[read-only]*
  - : A read-only double-precision floating-point value indicating the total duration of the media in seconds. If no media data is available, the returned value is `NaN`. If the media is of indefinite length (such as streamed live media, a WebRTC call's media, or similar), the value is `Infinity`.
- [HTMLMediaElement.ended](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/ended) *[read-only]*
  - : Returns a boolean that indicates whether the media element has finished playing.
- [HTMLMediaElement.error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/error) *[read-only]*
  - : Returns a [MediaError](Web-API-MediaError--97da2be093.md) object for the most recent error, or `null` if there has not been an error.
- [HTMLMediaElement.loading](Web-API-HTMLMediaElement-loading--61ba2caaf6.md) *[experimental]*
  - : A string indicating whether the browser should load the media immediately (`eager`) or when it is needed (`lazy`). See [`<video loading>`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [`<audio loading>`](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) HTML attributes for more information.
- [HTMLMediaElement.loop](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loop)
  - : A boolean that reflects the [`loop`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) HTML attribute, which indicates whether the media element should start over when it reaches the end.
- [HTMLMediaElement.mediaKeys](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/mediaKeys) *[read-only]* *[secure context required]*
  - : Returns a [MediaKeys](Web-API-MediaKeys--5f869065bd.md) object, that is a set of keys that the element can use for decryption of media data during playback. If no key is available, it can be `null`.
- [HTMLMediaElement.muted](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/muted)
  - : A boolean that determines whether audio is muted. `true` if the audio is muted and `false` otherwise.
- [HTMLMediaElement.networkState](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/networkState) *[read-only]*
  - : Returns a `unsigned short` (enumeration) indicating the current state of fetching the media over the network.
- [HTMLMediaElement.paused](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/paused) *[read-only]*
  - : Returns a boolean that indicates whether the media element is paused.
- [HTMLMediaElement.playbackRate](Web-API-HTMLMediaElement-playbackRate--4cc036f21f.md)
  - : A `double` that indicates the rate at which the media is being played back.
- [HTMLMediaElement.played](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/played) *[read-only]*
  - : Returns a [TimeRanges](Web-API-TimeRanges--cc32094c79.md) object that contains the ranges of the media source that the browser has played, if any.
- [HTMLMediaElement.preload](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/preload)
  - : A string that reflects the [`preload`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) HTML attribute, indicating what data should be preloaded, if any. Possible values are: `none`, `metadata`, `auto`.
- [HTMLMediaElement.preservesPitch](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/preservesPitch)
  - : A boolean value that determines if the pitch of the sound will be preserved. If set to `false`, the pitch will adjust to the speed of the audio.
- [HTMLMediaElement.readyState](Web-API-HTMLMediaElement-readyState--7d8b248341.md) *[read-only]*
  - : Returns a `unsigned short` (enumeration) indicating the readiness state of the media.
- [HTMLMediaElement.remote](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/remote) *[read-only]*
  - : Return a [RemotePlayback](Web-API-RemotePlayback--4e4241661e.md) object instance associated with the media element.
- [HTMLMediaElement.seekable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seekable) *[read-only]*
  - : Returns a [TimeRanges](Web-API-TimeRanges--cc32094c79.md) object that contains the time ranges that the user is able to seek to, if any.
- [HTMLMediaElement.seeking](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeking) *[read-only]*
  - : Returns a boolean that indicates whether the media is in the process of seeking to a new position.
- [HTMLMediaElement.sinkId](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/sinkId) *[read-only]* *[secure context required]*
  - : Returns a string that is the unique ID of the audio device delivering output, or an empty string if the user agent default audio device is being used.
- [HTMLMediaElement.src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/src)
  - : A string that reflects the [`src`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) HTML attribute, which contains the URL of a media resource to use.
- [HTMLMediaElement.srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md)
  - : An object which serves as the source of the media associated with the `HTMLMediaElement`, or `null` if not assigned.
- [HTMLMediaElement.textTracks](Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md) *[read-only]*
  - : Returns a [TextTrackList](Web-API-TextTrackList--d1e432799f.md) object containing the list of [TextTrack](Web-API-TextTrack--1961cb5b31.md) objects contained in the element.
- [HTMLMediaElement.videoTracks](Web-API-HTMLMediaElement-videoTracks--b93a668a4e.md) *[read-only]*
  - : Returns a [VideoTrackList](Web-API-VideoTrackList--b7f71f800b.md) object containing the list of [VideoTrack](Web-API-VideoTrack--fd8cdf2478.md) objects contained in the element.
- [HTMLMediaElement.volume](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/volume)
  - : A `double` indicating the audio volume, from 0.0 (silent) to 1.0 (loudest).

## Obsolete properties

These properties are obsolete and should not be used, even if a browser still supports them.

- [HTMLMediaElement.controller](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/controller) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : A [MediaController](https://developer.mozilla.org/en-US/docs/Web/API/MediaController) object that represents the media controller assigned to the element, or `null` if none is assigned.
- [HTMLMediaElement.mediaGroup](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/mediaGroup) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : A string that reflects the `mediagroup` HTML attribute, which indicates the name of the group of elements it belongs to. A group of media elements shares a common [MediaController](https://developer.mozilla.org/en-US/docs/Web/API/MediaController).
- `HTMLMediaElement.mozAudioCaptured` *[read-only]* [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Returns a boolean. Related to audio stream capture.
- `HTMLMediaElement.mozFragmentEnd` *[read-only]* [Upstream template: Non-standard_Inline] *[deprecated]*
  - : A `double` that provides access to the fragment end time if the media element has a fragment URI for `currentSrc`, otherwise it is equal to the media duration.

## Instance methods

_This interface also inherits methods from its ancestors [HTMLElement](Web-API-HTMLElement--e83df8ee38.md), [Element](Web-API-Element--269bf6482f.md), [Node](Web-API-Node--b814dc1657.md), and [EventTarget](Web-API-EventTarget--2559768534.md)._

- [HTMLMediaElement.addTextTrack()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/addTextTrack)
  - : Adds a new [TextTrack](Web-API-TextTrack--1961cb5b31.md) object (such as a track for subtitles) to a media element. This is a programmatic interface only and does not affect the DOM.
- [HTMLMediaElement.captureStream()](Web-API-HTMLMediaElement-captureStream--3e74a9fdd3.md)
  - : Returns [MediaStream](Web-API-MediaStream--61019d13ad.md), captures a stream of the media content.
- [HTMLMediaElement.canPlayType()](Web-API-HTMLMediaElement-canPlayType--b37bc35454.md)
  - : Given a string specifying a MIME media type (potentially with the [`codecs` parameter](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md) included), `canPlayType()` returns the string `probably` if the media should be playable, `maybe` if there's not enough information to determine whether the media will play or not, or an empty string if the media cannot be played.
- [HTMLMediaElement.fastSeek()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/fastSeek)
  - : Quickly seeks to the given time with low precision.
- [HTMLMediaElement.getStartDate()](Web-API-HTMLMediaElement-getStartDate--29ac2fb7d8.md)
  - : Returns a [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object representing the real-world date and time corresponding to the beginning of the media. For live streams, this is the time the broadcast began on the server, which may be before the user started watching.
- [HTMLMediaElement.load()](Web-API-HTMLMediaElement-load--3313760f5b.md)
  - : Resets the media to the beginning and selects the best available source from the sources provided using the [`src`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) attribute or the [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element.
- [HTMLMediaElement.pause()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/pause)
  - : Pauses the media playback.
- [HTMLMediaElement.play()](Web-API-HTMLMediaElement-play--5fdbed9676.md)
  - : Begins playback of the media.
- [HTMLMediaElement.seekToNextFrame()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seekToNextFrame) *[deprecated]* [Upstream template: non-standard_inline]
  - : Seeks to the next frame in the media. This non-standard, experimental method makes it possible to manually drive reading and rendering of media at a custom speed, or to move through the media frame-by-frame to perform filtering or other operations.
- [HTMLMediaElement.setMediaKeys()](Web-API-HTMLMediaElement-setMediaKeys--6460098336.md) *[secure context required]*
  - : Returns [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). Sets the [MediaKeys](Web-API-MediaKeys--5f869065bd.md) keys to use when decrypting media during playback.
- [HTMLMediaElement.setSinkId()](Web-API-HTMLMediaElement-setSinkId--cb612b38fc.md) *[secure context required]*
  - : Sets the ID of the audio device to use for output and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). This only works when the application is authorized to use the specified device.

## Obsolete methods

_These methods are obsolete and should not be used, even if a browser still supports them._

- [HTMLMediaElement.mozCaptureStream()](Web-API-HTMLMediaElement-captureStream--3e74a9fdd3.md) [Upstream template: Non-standard_Inline]
  - : The Firefox-prefixed equivalent of [HTMLMediaElement.captureStream()](Web-API-HTMLMediaElement-captureStream--3e74a9fdd3.md). See its [browser compatibility](Web-API-HTMLMediaElement-captureStream--3e74a9fdd3.md) for details.
- `HTMLMediaElement.mozCaptureStreamUntilEnded()` [Upstream template: Non-standard_Inline] *[deprecated]*
  - : A non-standard, deprecated, method to capture the steam until it ended.
- `HTMLMediaElement.mozGetMetadata()` [Upstream template: Non-standard_Inline] *[deprecated]*
  - : Returns [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md), which contains properties that represent metadata from the playing media resource as `{key: value}` pairs. A separate copy of the data is returned each time the method is called. This method must be called after the [`loadedmetadata`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadedmetadata_event) event fires.

## Events

_Inherits events from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)_.

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [abort](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/abort_event)
  - : Fired when the resource was not fully loaded, but not as the result of an error.
- [canplay](Web-API-HTMLMediaElement-canplay_event--f6a0d264ab.md)
  - : Fired when the user agent can play the media, but estimates that **not** enough data has been loaded to play the media up to its end without having to stop for further buffering of content.
- [canplaythrough](Web-API-HTMLMediaElement-canplaythrough_event--534907153e.md)
  - : Fired when the user agent can play the media, and estimates that enough data has been loaded to play the media up to its end without having to stop for further buffering of content.
- [durationchange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/durationchange_event)
  - : Fired when the duration property has been updated.
- [emptied](Web-API-HTMLMediaElement-emptied_event--cf3901fa21.md)
  - : Fired when the media has become empty; for example, when the media has already been loaded (or partially loaded), and the [HTMLMediaElement.load()](Web-API-HTMLMediaElement-load--3313760f5b.md) method is called to reload it.
- [encrypted](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/encrypted_event)
  - : Fired when initialization data is found in the media that indicates the media is encrypted.
- [ended](Web-API-HTMLMediaElement-ended_event--ad97f45207.md)
  - : Fired when playback stops when end of the media (\<audio> or \<video>) is reached or because no further data is available.
- [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/error_event)
  - : Fired when the resource could not be loaded due to an error.
- [loadeddata](Web-API-HTMLMediaElement-loadeddata_event--a66056d103.md)
  - : Fired when the first frame of the media has finished loading.
- [loadedmetadata](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadedmetadata_event)
  - : Fired when the metadata has been loaded.
- [loadstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadstart_event)
  - : Fired when the browser has started to load a resource.
- [pause](Web-API-HTMLMediaElement-pause_event--860dcc798f.md)
  - : Fired when a request to pause play is handled and the activity has entered its paused state, most commonly occurring when the media's [HTMLMediaElement.pause()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/pause) method is called.
- [play](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play_event)
  - : Fired when the `paused` property is changed from `true` to `false`, as a result of the [HTMLMediaElement.play()](Web-API-HTMLMediaElement-play--5fdbed9676.md) method, or the `autoplay` attribute.
- [playing](Web-API-HTMLMediaElement-playing_event--35065d55ac.md)
  - : Fired when playback is ready to start after having been paused or delayed due to lack of data.
- [progress](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/progress_event)
  - : Fired periodically as the browser loads a resource.
- [ratechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/ratechange_event)
  - : Fired when the playback rate has changed.
- [seeked](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeked_event)
  - : Fired when a seek operation completes.
- [seeking](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeking_event)
  - : Fired when a seek operation begins.
- [stalled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/stalled_event)
  - : Fired when the user agent is trying to fetch media data, but data is unexpectedly not forthcoming.
- [suspend](Web-API-HTMLMediaElement-suspend_event--cb78db597b.md)
  - : Fired when the media data loading has been suspended.
- [timeupdate](Web-API-HTMLMediaElement-timeupdate_event--f8a9417a17.md)
  - : Fired when the time indicated by the [currentTime](Web-API-HTMLMediaElement-currentTime--ffa3b45bb6.md) property has been updated.
- [volumechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/volumechange_event)
  - : Fired when the volume has changed.
- [waiting](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/waiting_event)
  - : Fired when playback has stopped because of a temporary lack of data.
- [waitingforkey](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/waitingforkey_event)
  - : Fired when playback is first blocked while waiting for a key.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement)

## See also

### References

- [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) HTML elements
- [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) and [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) interfaces, derived from `HTMLMediaElement`

### Guides

- [Web media technologies](../web-media/Web-Media--0e501cba06.md)
- Learning area: [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md)
- [Media type and format guide](../web-media/Web-Media-Guides-Formats--8b53da79ac.md)
- [Handling media support issues in web content](../web-media/Web-Media-Guides-Formats-Support_issues--262faeab6a.md)

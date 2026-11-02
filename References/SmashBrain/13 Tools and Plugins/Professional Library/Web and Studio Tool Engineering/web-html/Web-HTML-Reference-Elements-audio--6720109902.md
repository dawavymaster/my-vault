---
title: MDN — `<audio>` HTML embed audio element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/audio
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e6dcd37f79fff18a79df9867fddd4839c9e1e4a59e56535efa1c44c5c0bdb587
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3138
---

# MDN — `<audio>` HTML embed audio element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) · [AudioTrackList](../web-api/Web-API-AudioTrackList--514ca408b2.md) · [AudioTrackList: addtrack event](../web-api/Web-API-AudioTrackList-addtrack_event--546625d418.md) · [AudioTrackList: removetrack event](../web-api/Web-API-AudioTrackList-removetrack_event--e83cbc84b4.md) · [EventTarget: addEventListener() method](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/audio) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/audio/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/audio/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.audio`

## Reference text

The **`<audio>`** [HTML](Web-HTML--861c0fcac6.md) element is used to embed sound content in documents. It may contain one or more audio sources, represented using the `src` attribute or the [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element: the browser will choose the most suitable one.
It can also be the destination for streamed media, using a [MediaStream](../web-api/Web-API-MediaStream--61019d13ad.md).

[MDN InteractiveExample — HTML Demo: &lt;audio&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/audio)

```html interactive-example
<figure>
  <figcaption>Listen to the T-Rex:</figcaption>
  <audio controls src="/shared-assets/audio/t-rex-roar.mp3"></audio>
  <a href="/shared-assets/audio/t-rex-roar.mp3"> Download audio </a>
</figure>
```

```css interactive-example
figure {
  margin: 0;
}
```

The above example shows basic usage of the `<audio>` element.
In a similar manner to the [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element, we include a path to the media we want to embed inside the `src` attribute; we can include other attributes to specify information such as whether we want it to autoplay and loop, whether we want to show the browser's default audio controls, etc.

The content inside the opening and closing `<audio></audio>` tags is shown as a fallback in browsers that don't support the element.

## Attributes

This element's attributes include the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `autoplay`
  - : A Boolean attribute: if specified, the audio will automatically begin playback as soon as it can do so, without waiting for the entire audio file to finish downloading.

    > [!NOTE]
    > Sites that automatically play audio (or videos with an audio track) can be an unpleasant experience for users, so should be avoided when possible.
    > If you must offer autoplay functionality, you should make it opt-in (requiring a user to specifically enable it).
    > However, this can be useful when creating media elements whose source will be set at a later time, under user control.
    > See our [autoplay guide](../web-media/Web-Media-Guides-Autoplay--d16546448c.md) for additional information about how to properly use autoplay.

    > [!NOTE]
    > Audio with the [`loading="lazy"`](#loading) attribute set will not start downloading and autoplaying until the controls for the media are near or within the viewport. Lazy-loaded audio without the `controls` attribute will not autoplay.

- `controls`
  - : If this attribute is present, the browser will offer controls to allow the user to control audio playback, including volume, seeking, and pause/resume playback.

- `controlslist`
  - : The [`controlslist`](https://wicg.github.io/controls-list/explainer.html) attribute, when specified, helps the browser select what controls to show for the `audio` element whenever the browser shows its own set of controls (that is, when the `controls` attribute is specified).

    The allowed values are `nodownload`, `nofullscreen` and `noremoteplayback`.

- [`crossorigin`](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md)
  - : This [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute indicates whether to use CORS to fetch the related audio file. [CORS-enabled resources](Web-HTML-How_to-CORS_enabled_image--c7544e165a.md) can be reused in the [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element without being _tainted_. The allowed values are:
    - `anonymous`
      - : Sends a cross-origin request without a credential. In other words, it sends the `Origin:` HTTP header without a cookie, X.509 certificate, or performing HTTP Basic authentication. If the server does not give credentials to the origin site (by not setting the `Access-Control-Allow-Origin:` HTTP header), the resource will be _tainted_, and its usage restricted.
    - `use-credentials`
      - : Sends a cross-origin request with a credential. In other words, it sends the `Origin:` HTTP header with a cookie, a certificate, or performing HTTP Basic authentication. If the server does not give credentials to the origin site (through `Access-Control-Allow-Credentials:` HTTP header), the resource will be _tainted_ and its usage restricted.

    When not present, the resource is fetched without a CORS request (i.e., without sending the `Origin:` HTTP header), preventing its non-tainted use in [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) elements. If invalid, it is handled as if the enumerated keyword **anonymous** was used. See [CORS settings attributes](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) for additional information.

- `disableremoteplayback`
  - : A Boolean attribute used to disable the capability of remote playback in devices that are attached using wired (HDMI, DVI, etc.) and wireless technologies (Miracast, Chromecast, DLNA, AirPlay, etc.). See the proposed [Remote Playback API specification](https://w3c.github.io/remote-playback/#the-disableremoteplayback-attribute) for more information.

    In Safari, you can use [`x-webkit-airplay="deny"`](https://developer.apple.com/library/archive/documentation/AudioVideo/Conceptual/AirPlayGuide/OptingInorOutofAirPlay/OptingInorOutofAirPlay.html) as a fallback.

- `loading` *[experimental]*
  - : Indicates how the browser should load the audio:
    - `eager`
      - : Loads the audio immediately, regardless of whether or not the audio is currently within the visible viewport (this is the default value).
    - `lazy`
      - : Defers loading the audio until the controls reach a calculated distance from the viewport, as defined by the browser.

        > [!NOTE]
        > In order for audio elements to intersect visibly with the viewport, they need to be visible. Browsers use the `controls` attribute to make audio elements visible, so it's needed for lazy loading. Lazy-loaded audio without the `controls` attribute will not load.

        Lazy loading avoids the network and storage bandwidth required to handle the audio until it's reasonably certain that it will be needed. This improves the performance in most typical use cases.

        Lazy-loaded audio located in the visual viewport may not yet be downloaded when the Window [load](../web-api/Web-API-Window-load_event--2e859ee927.md) event is fired. This is because the event is fired based on eager-loaded audio only — lazy-loaded audio is not considered even if it is located within the visual viewport upon initial page load.

        Loading is only deferred when JavaScript is enabled. This is an anti-tracking measure, because if a user agent supported lazy loading when scripting is disabled, it would still be possible for a site to track a user's approximate scroll position throughout a session, by strategically placing audio in a page's markup such that a server can track how many audio requests are made and when.

        > [!NOTE]
        > The `loading="lazy"` attribute also impacts the [`autoplay`](#autoplay) attribute as described in that section of this page.

- `loop`
  - : A Boolean attribute: if specified, the audio player will automatically seek back to the start upon reaching the end of the audio.

- `muted`
  - : A Boolean attribute that indicates the default audio mute setting contained in the audio. If set, the audio will be initially silenced. Its default value is `false`, meaning the audio will be heard when the audio is played.

    > [!NOTE]
    > To unmute, setting `muted="false"` will not work; the audio will be muted if the attribute is present at all. To unmute, the attribute must be removed entirely.

- `preload`
  - : This [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute is intended to provide a hint to the browser about what the author thinks will lead to the best user experience. It may have one of the following values:
    - `none`: Indicates that the audio should not be preloaded.
    - `metadata`: Indicates that only audio metadata (e.g., length) is fetched.
    - `auto`: Indicates that the whole audio file can be downloaded, even if the user is not expected to use it.
    - _empty string_: A synonym of the `auto` value.

    The default value is different for each browser. The spec advises it to be set to `metadata`.

    > [!NOTE]
    >
    > - Audio with the [`loading="lazy"`](#loading) attribute set will only apply the `preload` behavior once the audio controls are near or within the viewport.
    > - The `autoplay` attribute has precedence over `preload`. If `autoplay` is specified, the browser would obviously need to start downloading the audio for playback.
    > - The browser is not forced by the specification to follow the value of this attribute; it is a mere hint.

- `src`
  - : The URL of the audio to embed. This is subject to [HTTP access controls](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md). This is optional; you may instead use the [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element within the audio block to specify the audio to embed.

## Events

- [audioprocess](https://developer.mozilla.org/en-US/docs/Web/API/ScriptProcessorNode/audioprocess_event) *[deprecated]*
  - : The input buffer of a [ScriptProcessorNode](https://developer.mozilla.org/en-US/docs/Web/API/ScriptProcessorNode) is ready to be processed.
- [canplay](../web-api/Web-API-HTMLMediaElement-canplay_event--f6a0d264ab.md)
  - : The browser can play the media, but estimates that not enough data has been loaded to play the media up to its end without having to stop for further buffering of content.
- [canplaythrough](../web-api/Web-API-HTMLMediaElement-canplaythrough_event--534907153e.md)
  - : The browser estimates it can play the media up to its end without stopping for content buffering.
- [complete](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/complete_event)
  - : The rendering of an [OfflineAudioContext](../web-api/Web-API-OfflineAudioContext--b8fbe2c823.md) is terminated.
- [durationchange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/durationchange_event)
  - : The `duration` attribute has been updated.
- [emptied](../web-api/Web-API-HTMLMediaElement-emptied_event--cf3901fa21.md)
  - : The media has become empty; for example, this event is sent if the media has already been loaded (or partially loaded), and the [HTMLMediaElement.load](../web-api/Web-API-HTMLMediaElement-load--3313760f5b.md) method is called to reload it.
- [ended](../web-api/Web-API-HTMLMediaElement-ended_event--ad97f45207.md)
  - : Playback has stopped because the end of the media was reached.
- [loadeddata](../web-api/Web-API-HTMLMediaElement-loadeddata_event--a66056d103.md)
  - : The first frame of the media has finished loading.
- [loadedmetadata](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadedmetadata_event)
  - : The metadata has been loaded.
- [loadstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadstart_event)
  - : Fired when the browser has started to load the resource.
- [pause](../web-api/Web-API-HTMLMediaElement-pause_event--860dcc798f.md)
  - : Playback has been paused.
- [play](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play_event)
  - : Playback has begun.
- [playing](../web-api/Web-API-HTMLMediaElement-playing_event--35065d55ac.md)
  - : Playback is ready to start after having been paused or delayed due to lack of data.
- [ratechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/ratechange_event)
  - : The playback rate has changed.
- [seeked](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeked_event)
  - : A _seek_ operation completed.
- [seeking](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeking_event)
  - : A _seek_ operation began.
- [stalled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/stalled_event)
  - : The user agent is trying to fetch media data, but data is unexpectedly not forthcoming.
- [suspend](../web-api/Web-API-HTMLMediaElement-suspend_event--cb78db597b.md)
  - : Media data loading has been suspended.
- [timeupdate](../web-api/Web-API-HTMLMediaElement-timeupdate_event--f8a9417a17.md)
  - : The time indicated by the `currentTime` attribute has been updated.
- [volumechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/volumechange_event)
  - : The volume has changed.
- [waiting](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/waiting_event)
  - : Playback has stopped because of a temporary lack of data.

## Usage notes

Browsers don't all support the same [file types](../web-media/Web-Media-Guides-Formats-Containers--f23ef7381e.md) and [audio codecs](../web-media/Web-Media-Guides-Formats-Audio_codecs--ceafd7535a.md); you can provide multiple sources inside nested [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) elements, and the browser will then use the first one it understands:

```html
<audio controls>
  <source src="myAudio.mp3" type="audio/mpeg" />
  <source src="myAudio.ogg" type="audio/ogg" />
  <p>
    Download <a href="myAudio.mp3" download="myAudio.mp3">MP3</a> or
    <a href="myAudio.ogg" download="myAudio.ogg">OGG</a> audio.
  </p>
</audio>
```

The audio source can be set to any valid [URL](../web-uri/Web-URI--bf798014c0.md), including HTTP(S) URLs and [Data URLs](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md). When using HTTP(S) URLs, be aware that the browser's caching behavior will affect how often the file is requested from the server. Data URLs embed the audio data directly in the HTML, which can be useful for small audio files but isn't recommended for larger files as it increases the HTML file size.

When using [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) elements, the browser attempts to load each source sequentially. If a source fails (e.g., due to an invalid URL or unsupported format), the next source is attempted, and so on. An `error` event fires on the `<audio>` element after all sources have failed; `error` events are not fired on each individual `<source>` element.

You can also use the [Web Audio API](../web-api/Web-API-Web_Audio_API--17f4cae730.md) to directly generate and manipulate audio streams from JavaScript code rather than streaming pre-existing audio files. You can set the [`srcObject`](../web-api/Web-API-HTMLMediaElement-srcObject--9aec70883e.md) in JavaScript to a [MediaStream](../web-api/Web-API-MediaStream--61019d13ad.md) object. This is commonly used for live audio streams or real-time audio processing.

```js
const audioElement = document.querySelector("audio");
navigator.mediaDevices
  .getUserMedia({ audio: true })
  .then((stream) => {
    audioElement.srcObject = stream;
  })
  .catch((error) => {
    console.error("Error accessing the microphone", error);
  });
```

Note that `MediaStream` sources have limitations: they are not seekable and only support a limited set of codecs.

We offer a substantive and thorough [guide to media file types](../web-media/Web-Media-Guides-Formats--8b53da79ac.md) and the [audio codecs that can be used within them](../web-media/Web-Media-Guides-Formats-Audio_codecs--ceafd7535a.md). Also available is [a guide to the codecs supported for video](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md).

Other usage notes:

- If you don't specify the `controls` attribute, the audio player won't include the browser's default controls. You can, however, create your own custom controls using JavaScript and the [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) API.
- To allow precise control over your audio content, `HTMLMediaElement`s fire many different [events](../web-api/Web-API-HTMLMediaElement--876a09f419.md). This also provides a way to monitor the audio's fetching process so you can watch for errors or detect when enough is available to begin to play or manipulate it.
- `<audio>` elements can't have subtitles or captions associated with them in the same way that `<video>` elements can. See [WebVTT and Audio](https://www.iandevlin.com/blog/2015/12/html5/webvtt-and-audio/) by Ian Devlin for some useful information and workarounds.
- To test the fallback content on browsers that support the element, you can replace `<audio>` with a non-existing element like `<notanaudio>`.

A good general source of information on using HTML `<audio>` is the [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) beginner's tutorial.

### Styling with CSS

The `<audio>` element has no intrinsic visual output of its own unless the `controls` attribute is specified, in which case the browser's default controls are shown.

The default controls have a [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) value of `inline` by default, and it is often a good idea to set the value to `block` to improve control over positioning and layout, unless you want it to sit within a text block or similar.

You can style the default controls with properties that affect the block as a single unit, so for example you can give it a [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md) and [border-radius](../web-css/Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md), [padding](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md), [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md), etc. You can't however style the individual components inside the audio player (e.g., change the button size or icons, change the font, etc.), and the controls are different across the different browsers.

To get a consistent look and feel across browsers, you'll need to create custom controls; these can be marked up and styled in whatever way you want, and then JavaScript can be used along with the [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) API to wire up their functionality.

[Video player styling basics](../web-media/Web-Media-Guides-Audio_and_video_delivery-Video_player_styling_ba--a4f9434913.md) provides some useful styling techniques — it is written in the context of `<video>`, but much of it is equally applicable to `<audio>`.

### Detecting addition and removal of tracks

You can detect when tracks are added to and removed from an `<audio>` element using the [addtrack](../web-api/Web-API-AudioTrackList-addtrack_event--546625d418.md) and [removetrack](../web-api/Web-API-AudioTrackList-removetrack_event--e83cbc84b4.md) events. However, these events aren't sent directly to the `<audio>` element itself. Instead, they're sent to the track list object within the `<audio>` element's [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) that corresponds to the type of track that was added to the element:

- [HTMLMediaElement.audioTracks](../web-api/Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md)
  - : An [AudioTrackList](../web-api/Web-API-AudioTrackList--514ca408b2.md) containing all of the media element's audio tracks. You can add a listener for `addtrack` to this object to be alerted when new audio tracks are added to the element.
- [HTMLMediaElement.videoTracks](../web-api/Web-API-HTMLMediaElement-videoTracks--b93a668a4e.md)
  - : Add an `addtrack` listener to this [VideoTrackList](../web-api/Web-API-VideoTrackList--b7f71f800b.md) object to be informed when video tracks are added to the element.
- [HTMLMediaElement.textTracks](../web-api/Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md)
  - : Add an `addtrack` event listener to this [TextTrackList](../web-api/Web-API-TextTrackList--d1e432799f.md) to be notified when new text tracks are added to the element.

> [!NOTE]
> Even though it's an `<audio>` element, it still has video and text track lists, and can in fact be used to present video, although the user interface implications can be odd.

For example, to detect when audio tracks are added to or removed from an `<audio>` element, you can use code like this:

```js
const elem = document.querySelector("audio");

elem.audioTrackList.onaddtrack = (event) => {
  trackEditor.addTrack(event.track);
};

elem.audioTrackList.onremovetrack = (event) => {
  trackEditor.removeTrack(event.track);
};
```

This code watches for audio tracks to be added to and removed from the element, and calls a hypothetical function on a track editor to register and remove the track from the editor's list of available tracks.

You can also use [addEventListener()](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) to listen for the [addtrack](../web-api/Web-API-AudioTrackList-addtrack_event--546625d418.md) and [removetrack](../web-api/Web-API-AudioTrackList-removetrack_event--e83cbc84b4.md) events.

## Accessibility

Audio with spoken dialog should provide both captions and transcripts that accurately describe its content. Captions, which are specified using [WebVTT](../web-api/Web-API-WebVTT_API--99a8487691.md), allow people who are hearing impaired to understand an audio recording's content as the recording is being played, while transcripts allow people who need additional time to be able to review the recording's content at a pace and format that is comfortable for them.

If automatic captioning services are used, it is important to review the generated content to ensure it accurately represents the source audio.

The `<audio>` element doesn't directly support WebVTT. You will have to find a library or framework that provides the capability for you, or write the code to display captions yourself. One option is to play your audio using a [video](Web-HTML-Reference-Elements-video--d2898f71cf.md) element, which does support WebVTT.

In addition to spoken dialog, subtitles and transcripts should also identify music and sound effects that communicate important information. This includes emotion and tone. For example, in the WebVTT below, note the use of square brackets to provide tone and emotional insight to the viewer; this can help establish the mood otherwise provided using music, nonverbal sounds and crucial sound effects, and so forth.

<!-- cSpell:ignore switchwatch Swisswatch -->

```plain
1
00:00:00 --> 00:00:45
[Energetic techno music]

2
00:00:46 --> 00:00:51
Welcome to the Time Keeper's podcast! In this episode we're discussing which Swisswatch is a wrist switchwatch?

16
00:00:52 --> 00:01:02
[Laughing] Sorry! I mean, which wristwatch is a Swiss wristwatch?
```

Also it's a good practice to provide some content (such as the direct download link) as a fallback for viewers who use a browser in which the `<audio>` element is not supported:

```html
<audio controls>
  <source src="myAudio.mp3" type="audio/mpeg" />
  <source src="myAudio.ogg" type="audio/ogg" />
  <p>
    Download <a href="myAudio.mp3">MP3</a> or
    <a href="myAudio.ogg" download="myAudio.ogg">OGG</a> audio.
  </p>
</audio>
```

- [Web Video Text Tracks Format (WebVTT)](../web-api/Web-API-WebVTT_API--99a8487691.md)
- [WebAIM: Captions, Transcripts, and Audio Descriptions](https://webaim.org/techniques/captions/)
- [MDN Understanding WCAG, Guideline 1.2 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.2.1 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-av-only-alt.html)
- [Understanding Success Criterion 1.2.2 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-captions.html)

## Examples

### Basic usage

The following example shows basic usage of the `<audio>` element to play an OGG file. It will autoplay due to the `autoplay` attribute—if the page has permission to do so—and also includes fallback content.

```html
<!-- Basic audio playback -->
<audio src="AudioTest.ogg" autoplay>
  <a href="AudioTest.ogg" download="AudioTest.ogg">Download OGG audio</a>.
</audio>
```

For details on when autoplay works, how to get permission to use autoplay, and how and when it's appropriate to use autoplay, see our [autoplay guide](../web-media/Web-Media-Guides-Autoplay--d16546448c.md).

### \<audio> element with \<source> element

This example specifies which audio track to embed using the `src` attribute on a nested `<source>` element rather than directly on the `<audio>` element. It is always useful to include the file's MIME type inside the `type` attribute, as the browser is able to instantly tell if it can play that file, and not waste time on it if not.

```html
<audio controls>
  <source src="foo.wav" type="audio/wav" />
  <a href="foo.wav" download="foo.wav">Download WAV audio</a>.
</audio>
```

### \<audio> with multiple \<source> elements

This example includes multiple `<source>` elements. The browser tries to load the first source element (Opus) if it is able to play it; if not it falls back to the second (Vorbis) and finally back to MP3:

```html
<audio controls>
  <source src="foo.opus" type="audio/ogg; codecs=opus" />
  <source src="foo.ogg" type="audio/ogg; codecs=vorbis" />
  <source src="foo.mp3" type="audio/mpeg" />
</audio>
```

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >, phrasing content, embedded content. If it has a
        <a href="#controls"><code>controls</code></a> attribute: interactive
        content and palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        If the element has a <a href="#src"><code>src</code></a>
        attribute: zero or more [track](Web-HTML-Reference-Elements-track--87c55428c6.md) elements
        followed by transparent content that contains no
        <code>&lt;audio&gt;</code> or [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
        media elements.<br />Else: zero or more [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md)
        elements followed by zero or more [track](Web-HTML-Reference-Elements-track--87c55428c6.md)
        elements followed by transparent content that contains no
        <code>&lt;audio&gt;</code> or [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
        media elements.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>Any element that accepts embedded content.</td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role"
          >No corresponding role</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md"><code>application</code></a></td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLAudioElement](../web-api/Web-API-HTMLAudioElement--ba4bf9c28f.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/audio)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/audio)

## See also

- [Web media technologies](../web-media/Web-Media--0e501cba06.md)
  - [Media container formats (file types)](../web-media/Web-Media-Guides-Formats-Containers--f23ef7381e.md)
  - [Guide to audio codecs used on the web](../web-media/Web-Media-Guides-Formats-Audio_codecs--ceafd7535a.md)

- [Web Audio API](../web-api/Web-API-Web_Audio_API--17f4cae730.md)
- [HTMLAudioElement](../web-api/Web-API-HTMLAudioElement--ba4bf9c28f.md)
- [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md)
- [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
- [Learning area: HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md)
- [Cross-browser audio basics](../web-media/Web-Media-Guides-Audio_and_video_delivery-Cross-browser_audio_bas--3bc0f87ba1.md)

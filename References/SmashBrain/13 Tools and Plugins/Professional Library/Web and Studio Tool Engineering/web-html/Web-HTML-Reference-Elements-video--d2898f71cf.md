---
title: MDN — `<video>` HTML video embed element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/video
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c29f9e36521aac546066dbd10dd12e0bea5bb24c5b375da8e15df44922827a0e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3384
---

# MDN — `<video>` HTML video embed element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) · [AudioTrackList](../web-api/Web-API-AudioTrackList--514ca408b2.md) · [Manipulating video using canvas](../web-api/Web-API-Canvas_API-Manipulating_video_using_canvas--28e0ba356e.md) · [EventTarget: addEventListener() method](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/video) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/video/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/video/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.video`

## Reference text

The **`<video>`** [HTML](Web-HTML--861c0fcac6.md) element embeds a media player which supports video playback into the document. You can use `<video>` for audio content as well, but the [audio](Web-HTML-Reference-Elements-audio--6720109902.md) element may provide a more appropriate user experience.

[MDN InteractiveExample — HTML Demo: &lt;video&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/video)

```html interactive-example
<video controls width="250">
  <source src="/shared-assets/videos/flower.webm" type="video/webm" />

  <source src="/shared-assets/videos/flower.mp4" type="video/mp4" />

  Download the
  <a href="/shared-assets/videos/flower.webm">WEBM</a>
  or
  <a href="/shared-assets/videos/flower.mp4">MP4</a>
  video.
</video>
```

The above example shows how to use the `<video>` element. Similar to the [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element, we include a path to the media we want to display inside the `src` attribute; we can include other attributes to specify information such as video width and height, whether we want it to autoplay and loop, or to show the browser's default video controls, and so on.

The content inside the opening and closing `<video></video>` tags is shown as a fallback in browsers that don't support the element.

## Attributes

Like all other HTML elements, this element supports the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `autoplay`
  - : A Boolean attribute; if specified, the video automatically begins to play back as soon as it can without stopping to finish loading the data.

    > [!NOTE]
    > Modern browsers block audio (or videos with an unmuted audio track) from autoplaying, as sites that automatically play audio can be an unpleasant experience for users. See our [autoplay guide](../web-media/Web-Media-Guides-Autoplay--d16546448c.md) for additional information about how to properly use autoplay.

    To disable video autoplay, `autoplay="false"` will not work; the video will autoplay if the attribute is there in the `<video>` tag at all. To remove autoplay, the attribute needs to be removed altogether.

    > [!NOTE]
    > Videos with the [`loading="lazy"`](#loading) attribute set will not start downloading and autoplaying until the element is near or within the viewport.

- `controls`
  - : If this attribute is present, the browser will offer controls to allow the user to control video playback, including volume, seeking, and pause/resume playback.
- `controlslist`
  - : The [`controlslist`](https://wicg.github.io/controls-list/explainer.html) attribute, when specified, helps the browser select what controls to show for the `video` element whenever the browser shows its own set of controls (that is, when the `controls` attribute is specified).

    The allowed values are `nodownload`, `nofullscreen` and `noremoteplayback`.

    Use the [`disablepictureinpicture`](#disablepictureinpicture) attribute if you want to disable the Picture-In-Picture mode (and the control).

- [`crossorigin`](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md)
  - : This [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute indicates whether to use CORS to fetch the related video. [CORS-enabled resources](Web-HTML-How_to-CORS_enabled_image--c7544e165a.md) can be reused in the [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element without being _tainted_. The allowed values are:
    - `anonymous`
      - : Sends a cross-origin request without a credential. In other words, it sends the `Origin:` HTTP header without a cookie, X.509 certificate, or performing HTTP Basic authentication. If the server does not give credentials to the origin site (by not setting the `Access-Control-Allow-Origin:` HTTP header), the resource will be _tainted_, and its usage restricted.
    - `use-credentials`
      - : Sends a cross-origin request with a credential. In other words, it sends the `Origin:` HTTP header with a cookie, a certificate, or performing HTTP Basic authentication. If the server does not give credentials to the origin site (through `Access-Control-Allow-Credentials:` HTTP header), the resource will be _tainted_ and its usage restricted.

    When not present, the resource is fetched without a CORS request (i.e., without sending the `Origin:` HTTP header), preventing its non-tainted use in [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) elements. If invalid, it is handled as if the enumerated keyword `anonymous` was used. See [CORS settings attributes](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) for additional information.

- `disablepictureinpicture`
  - : Prevents the browser from suggesting a Picture-in-Picture context menu or to request Picture-in-Picture automatically in some cases.
- `disableremoteplayback`
  - : A Boolean attribute used to disable the capability of remote playback in devices that are attached using wired (HDMI, DVI, etc.) and wireless technologies (Miracast, Chromecast, DLNA, AirPlay, etc.).

    In Safari, you can use [`x-webkit-airplay="deny"`](https://developer.apple.com/library/archive/documentation/AudioVideo/Conceptual/AirPlayGuide/OptingInorOutofAirPlay/OptingInorOutofAirPlay.html) as a fallback.

- `height`
  - : The height of the video's display area, in [CSS pixels](https://drafts.csswg.org/css-values/#px) (absolute values only; [no percentages](https://html.spec.whatwg.org/multipage/embedded-content.html#dimension-attributes)).

- `loading` *[experimental]*
  - : Indicates how the browser should load the video (including any poster image):
    - `eager`
      - : Loads the video immediately, regardless of whether or not the video is currently within the visible viewport (this is the default value).
    - `lazy`
      - : Defers loading the video until it reaches a calculated distance from the viewport, as defined by the browser.

        Lazy loading avoids the network and storage bandwidth required to handle the video until it's reasonably certain that it will be needed. This improves the performance in most typical use cases.

        While explicit [`width`](#width) and [`height`](#height) attributes are recommended for all videos to avoid layout shift, they are especially important for lazy-loaded ones. Lazy-loaded videos will never be loaded if they do not intersect a visible part of an element, even if loading them would change that, because unloaded videos have a `width` and `height` of `0`. It creates an even more disruptive user experience when the content visible in the viewport reflows in the middle of reading it.

        Lazy-loaded videos located in the visual viewport may not yet be visible when the Window [load](../web-api/Web-API-Window-load_event--2e859ee927.md) event is fired. This is because the event is fired based on eager-loaded videos — lazy-loaded videos are not considered even if they are located within the visual viewport upon initial page load.

        Loading is only deferred when JavaScript is enabled. This is an anti-tracking measure, because if a user agent supported lazy loading when scripting is disabled, it would still be possible for a site to track a user's approximate scroll position throughout a session, by strategically placing videos in a page's markup such that a server can track how many videos are requested and when.

        > [!NOTE]
        > The `loading="lazy"` attribute also impacts the [`autoplay`](#autoplay), [`poster`](#poster), and [`preload`](#preload) attributes, as described in each of those sections of the page.

- `loop`
  - : A Boolean attribute; if specified, the browser will automatically seek back to the start upon reaching the end of the video.

- `muted`
  - : A Boolean attribute that indicates the default audio mute setting contained in the video. If set, the audio will be initially silenced. Its default value is `false`, meaning the audio will be heard when the video is played.

    > [!NOTE]
    > To unmute, setting `muted="false"` will not work; the audio will be muted if the attribute is present at all. To unmute, the attribute must be removed entirely.

- `playsinline`
  - : A Boolean attribute indicating that the video is to be played "inline", that is, within the element's playback area. Note that the absence of this attribute _does not_ imply that the video will always be played in fullscreen.

- `poster`
  - : A URL for an image to be shown while the video is downloading. If this attribute isn't specified, nothing is displayed until the first frame is available, then the first frame is shown as the poster frame.

    > [!NOTE]
    > Videos with the [`loading="lazy"`](#loading) attribute set will only download the `poster` resource once the video is near or within the viewport.

- `preload`
  - : This [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute is intended to provide a hint to the browser about what the author thinks will lead to the best user experience regarding what content is loaded before the video is played. It may have one of the following values:
    - `none`: Indicates that the video should not be preloaded.
    - `metadata`: Indicates that only video metadata (e.g., length) is fetched.
    - `auto`: Indicates that the whole video file can be downloaded, even if the user is not expected to use it.
    - _empty string_: A synonym of the `auto` value.

    The default value is different for each browser. The spec advises it to be set to `metadata`.

    > [!NOTE]
    >
    > - Videos with the [`loading="lazy"`](#loading) attribute set will only apply the `preload` behavior once the video is near or within the viewport.
    > - The `autoplay` attribute has precedence over `preload`. If `autoplay` is specified, the browser would obviously need to start downloading the video for playback.
    > - The specification does not force the browser to follow the value of this attribute; it is a mere hint.

- `src`
  - : The URL of the video to embed. This is optional; you may instead use the [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element within the video block to specify the video to embed.
- `width`
  - : The width of the video's display area, in [CSS pixels](https://drafts.csswg.org/css-values/#px) (absolute values only; [no percentages](https://html.spec.whatwg.org/multipage/embedded-content.html#dimension-attributes)).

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
  - : The media has become empty; for example, this event is sent if the media has already been loaded (or partially loaded), and the [`load()`](../web-api/Web-API-HTMLMediaElement-load--3313760f5b.md) method is called to reload it.
- [ended](../web-api/Web-API-HTMLMediaElement-ended_event--ad97f45207.md)
  - : Playback has stopped because the end of the media was reached.
- [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/error_event)
  - : An error occurred while fetching the media data, or the type of the resource is not a supported media format.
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
- [progress](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/progress_event)
  - : Fired periodically as the browser loads a resource.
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

Browsers don't all support the same video formats; you can provide multiple sources inside nested [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) elements, and the browser will then use the first one it understands.

```html
<video controls>
  <source src="myVideo.webm" type="video/webm" />
  <source src="myVideo.mp4" type="video/mp4" />
  <p>
    Your browser doesn't support HTML video. Here is a
    <a href="myVideo.mp4" download="myVideo.mp4">link to the video</a> instead.
  </p>
</video>
```

When using [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) elements, the browser attempts to load each source sequentially. If a source fails (e.g., due to an invalid URL or unsupported format), the next source is attempted, and so on. An `error` event fires on the `<video>` element after all sources have failed; `error` events are not fired on each individual `<source>` element.

We offer a substantive and thorough [guide to media file types](../web-media/Web-Media-Guides-Formats--8b53da79ac.md) and the [guide to the codecs supported for video](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md). Also available is a guide to [audio codecs that can be used with them](../web-media/Web-Media-Guides-Formats-Audio_codecs--ceafd7535a.md).

Other usage notes:

- If you don't specify the `controls` attribute, the video won't include the browser's default controls; you can create your own custom controls using JavaScript and the [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) API. See [Creating a cross-browser video player](../web-media/Web-Media-Guides-Audio_and_video_delivery-cross_browser_video_pla--48c5e189ab.md) for more details.
- To allow precise control over your video (and audio) content, `HTMLMediaElement`s fire many different [events](../web-api/Web-API-HTMLMediaElement--876a09f419.md). In addition to providing controllability, these events let you monitor the progress of both download and playback of the media, as well as the playback state and position.
- You can use the [object-position](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md) property to adjust the positioning of the video within the element's frame, and the [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md) property to control how the video's size is adjusted to fit within the frame.
- To show subtitles/captions along with your video, you can use some JavaScript along with the [track](Web-HTML-Reference-Elements-track--87c55428c6.md) element and the [WebVTT](../web-api/Web-API-WebVTT_API--99a8487691.md) format. See [Adding captions and subtitles to HTML video](../web-media/Web-Media-Guides-Audio_and_video_delivery-Adding_captions_and_sub--698b0cb690.md) for more information.
- You can play audio files using a `<video>` element. This can be useful if, for example, you need to perform audio with a [WebVTT](../web-api/Web-API-WebVTT_API--99a8487691.md) transcript, since the [audio](Web-HTML-Reference-Elements-audio--6720109902.md) element doesn't allow captions using WebVTT.
- To test the fallback content on browsers that support the element, you can replace `<video>` with a non-existing element like `<notavideo>`.

A good general source of information on using HTML `<video>` is the [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) beginner's tutorial.

### Styling with CSS

The `<video>` element is a replaced element — its [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) value is `inline` by default — but its default width and height in the viewport is defined by the video being embedded.

There are no special considerations for styling `<video>`; a common strategy is to give it a `display` value of `block` to make it easier to position, size, etc., and then provide styling and layout information as required. [Video player styling basics](../web-media/Web-Media-Guides-Audio_and_video_delivery-Video_player_styling_ba--a4f9434913.md) provides some useful styling techniques.

### Adding subtitles and other timed text tracks

Timed text tracks for subtitles, closed captions, chapter headings, and so on, can be added declaratively by nesting the [track](Web-HTML-Reference-Elements-track--87c55428c6.md) element.
The tracks are specified in [Web Video Text Tracks File Format (WebVTT)](../web-api/Web-API-WebVTT_API-Web_Video_Text_Tracks_Format--e570744809.md) (`.vtt` files).

For example, the HTML below includes the file "captions.vtt", which will be used to overlay closed captions on the video if captions are enabled by the user.

```html
<video controls src="video.webm">
  <track default kind="captions" src="captions.vtt" />
</video>
```

Timed text tracks can also be added programmatically using the [WebVTT API](../web-api/Web-API-WebVTT_API--99a8487691.md).

### Detecting track addition and removal

You can detect when tracks are added to and removed from a `<video>` element using the [addtrack](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/addtrack_event) and [removetrack](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/removetrack_event) events. However, these events aren't sent directly to the `<video>` element itself.
Instead, they're sent to the track list object within the `<video>` element's [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) that corresponds to the type of track that was added to the element:

- [HTMLMediaElement.audioTracks](../web-api/Web-API-HTMLMediaElement-audioTracks--41cb1c393f.md)
  - : An [AudioTrackList](../web-api/Web-API-AudioTrackList--514ca408b2.md) containing all of the media element's audio tracks.
    Add a listener for `addtrack` to this object to be notified when new audio tracks are added to the element.
- [HTMLMediaElement.videoTracks](../web-api/Web-API-HTMLMediaElement-videoTracks--b93a668a4e.md)
  - : A [VideoTrackList](../web-api/Web-API-VideoTrackList--b7f71f800b.md) containing all of the media element's video tracks.
    Add an `addtrack` listener to this object to be notified when video tracks are added to the element.
- [HTMLMediaElement.textTracks](../web-api/Web-API-HTMLMediaElement-textTracks--fafe7dbec8.md)
  - : A [TextTrackList](../web-api/Web-API-TextTrackList--d1e432799f.md) containing all of the media element's text tracks (which are used for subtitles, closed captions, and so on).
    Add an `addtrack` listener to this object to be notified when text tracks are added to the element.

For example, to detect when audio tracks are added to or removed from a `<video>` element, you can use code like this:

```js
const elem = document.querySelector("video");

elem.audioTracks.onaddtrack = (event) => {
  trackEditor.addTrack(event.track);
};

elem.audioTracks.onremovetrack = (event) => {
  trackEditor.removeTrack(event.track);
};
```

This code watches for audio tracks to be added to and removed from the element, and calls a hypothetical function on a track editor to register and remove the track from the editor's list of available tracks.

You can also use [addEventListener()](../web-api/Web-API-EventTarget-addEventListener--62919e8c7d.md) to listen for the [addtrack](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/addtrack_event) and [removetrack](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackList/removetrack_event) events.

### Server support for video

If the MIME type for the video is not set correctly on the server, the video may not show or show a gray box containing an X (if JavaScript is enabled).

If you use Apache Web Server to serve WebM videos, you can fix this problem by adding the video file type extensions to the `video/webm` MIME type (the most common WebM file extension is `.webm`). To do this, edit the `mime.types` file in `/etc/apache` or use the `AddType` configuration directive in `httpd.conf`:

```plain
AddType video/webm .webm
```

Your web host may provide an easy interface to MIME type configuration changes for new technologies until a global update naturally occurs.

## Accessibility

Videos should provide both captions and transcripts that accurately describe their content (see [Adding captions and subtitles to HTML video](../web-media/Web-Media-Guides-Audio_and_video_delivery-Adding_captions_and_sub--698b0cb690.md) for more information on how to implement these). Captions allow people who are experiencing hearing loss to understand a video's audio content as the video is being played, while transcripts allow people who need additional time to be able to review audio content at a pace and format that is comfortable for them.

It's worth noting that while you can caption audio-only media, you can only do so when playing audio in a `<video>` element since the video region of the element is used to present the captions. This is one of the special scenarios in which it's useful to play audio in a video element.

If automatic captioning services are used, it is important to review the generated content to ensure it accurately represents the source video.

In addition to spoken dialog, subtitles and transcripts should also identify music and sound effects that communicate important information. This includes emotion and tone:

```plain
14
00:03:14 --> 00:03:18
[Dramatic rock music]

15
00:03:19 --> 00:03:21
[whispering] What's that off in the distance?

16
00:03:22 --> 00:03:24
It's… it's a…

16 00:03:25 --> 00:03:32
[Loud thumping]
[Dishes clattering]
```

Captions should not obstruct the main subject of the video. They can be positioned using [the `align` VTT cue setting](../web-api/Web-API-WebVTT_API-Web_Video_Text_Tracks_Format--e570744809.md).

- [Web Video Text Tracks Format (WebVTT)](../web-api/Web-API-WebVTT_API--99a8487691.md)
- [WebAIM: Captions, Transcripts, and Audio Descriptions](https://webaim.org/techniques/captions/)
- [MDN Understanding WCAG, Guideline 1.2 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.2.1 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-av-only-alt.html)
- [Understanding Success Criterion 1.2.2 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/media-equiv-captions.html)

## Examples

### Single source

This example plays a video when activated, providing the user with the browser's default video controls to control playback.

#### HTML

```html
<!-- Basic video example -->
<!-- 'Big Buck Bunny' licensed under CC 3.0 by the Blender foundation. Hosted by archive.org -->
<!-- Poster from peach.blender.org -->
<video
  controls
  src="https://archive.org/download/BigBuckBunny_124/Content/big_buck_bunny_720p_surround.mp4"
  poster="https://peach.blender.org/wp-content/uploads/title_anouncement.jpg?x11217"
  width="620">
  Sorry, your browser doesn't support embedded videos, but don't worry, you can
  <a href="https://archive.org/details/BigBuckBunny_124">download it</a>
  and watch it with your favorite video player!
</video>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/video)

Until the video starts playing, the image provided in the `poster` attribute is displayed in its place. If the browser doesn't support video playback, it displays the fallback text.

### Multiple sources

This example builds on the last one, offering three different sources for the media; this allows the video to be watched regardless of which video codecs are supported by the browser.

#### HTML

```html
<!-- Using multiple sources as fallbacks for a video tag -->
<!-- 'Elephants Dream' by Orange Open Movie Project Studio, licensed under CC-3.0, hosted by archive.org -->
<!-- Poster hosted by Wikimedia -->
<video
  width="620"
  controls
  poster="https://upload.wikimedia.org/wikipedia/commons/e/e8/Elephants_Dream_s5_both.jpg">
  <source
    src="https://archive.org/download/ElephantsDream/ed_hd.avi"
    type="video/avi" />
  <source
    src="https://archive.org/download/ElephantsDream/ed_1024_512kb.mp4"
    type="video/mp4" />

  Sorry, your browser doesn't support embedded videos, but don't worry, you can
  <a
    href="https://archive.org/download/ElephantsDream/ed_1024_512kb.mp4"
    download="ed_1024_512kb.mp4">
    download the MP4
  </a>
  and watch it with your favorite video player!
</video>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/video)

First AVI is tried. If that can't be played, [MP4](../web-media/Web-Media-Guides-Formats-Containers--f23ef7381e.md) is tried. A fallback message is displayed if the video element isn't supported, but not if all sources fail.

Some media file types let you provide more specific information using the [`codecs`](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md) parameter as part of the file's type string. For example, `video/webm; codecs="vp8, vorbis"` says that the file is a [WebM](../web-media/Web-Media-Guides-Formats-Containers--f23ef7381e.md) video using [VP8](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md) for its video and [Vorbis](../web-media/Web-Media-Guides-Formats-Audio_codecs--ceafd7535a.md) for audio.

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>, phrasing content, embedded content. If it has a <a href="#controls"><code>controls</code></a> attribute: interactive content and palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <p>
          If the element has a <a href="#src"><code>src</code></a>
          attribute: zero or more [track](Web-HTML-Reference-Elements-track--87c55428c6.md) elements, followed by transparent content that contains no media elements–that is no [audio](Web-HTML-Reference-Elements-audio--6720109902.md) or <code>&lt;video&gt;</code>.
        </p>
        <p>
          Else: zero or more [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) elements, followed by zero or more [track](Web-HTML-Reference-Elements-track--87c55428c6.md) elements, followed by transparent content that contains no media elements–that is no [audio](Web-HTML-Reference-Elements-audio--6720109902.md) or <code>&lt;video&gt;</code>.
        </p>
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
      <td>[HTMLVideoElement](../web-api/Web-API-HTMLVideoElement--58d89a788e.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/video)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/video)

## See also

- [Guide to media types and formats on the web](../web-media/Web-Media-Guides-Formats--8b53da79ac.md)
  - [Media container formats (file types)](../web-media/Web-Media-Guides-Formats-Containers--f23ef7381e.md)
  - [Web video codec guide](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md)
  - [Web audio codec guide](../web-media/Web-Media-Guides-Formats-Audio_codecs--ceafd7535a.md)

- Positioning and sizing the picture within its frame: [object-position](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md) and [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md)
- [audio](Web-HTML-Reference-Elements-audio--6720109902.md)
- [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md)
- [Manipulating video using canvas](../web-api/Web-API-Canvas_API-Manipulating_video_using_canvas--28e0ba356e.md)
- [Configuring servers for Ogg media](../web-media/Web-Media-Guides-Formats-Configuring_servers_for_Ogg_media--f5bc6373c4.md)

---
title: MDN — Media technologies on the web
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Media
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b8a1506961900005a07257489135092ff8ef6e97483996aee9bc4b84e1cae44d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1326
---

# MDN — Media technologies on the web

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessible multimedia](../learn_web_development/Learn_web_development-Core-Accessibility-Multimedia--a0d186a973.md) · [Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md) · [HTMLAudioElement](../web-api/Web-API-HTMLAudioElement--ba4bf9c28f.md) · [HTMLSourceElement](../web-api/Web-API-HTMLSourceElement--5a9cd9fa8c.md) · [HTMLTrackElement](../web-api/Web-API-HTMLTrackElement--37ddd98d59.md) · [HTMLVideoElement](../web-api/Web-API-HTMLVideoElement--58d89a788e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Media) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/media/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/media/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

Over the years, the web's ability to present, create, and manage audio, video, and other media has matured.
There are now a large number of APIs, as well as HTML elements, DOM interfaces, and other features that make it possible to work with media in exciting and immersive ways.
This article lists guides and references for various features you may use when incorporating media into your projects.

## Guides

The [Media guides](https://developer.mozilla.org/en-US/docs/Web/Media/Guides) are resources that help you understand, transform, and optimize media on the web, including audio, video, and images using modern web technologies.

- [Audio and Video Delivery](Web-Media-Guides-Audio_and_video_delivery--071474aeeb.md)
  - : We can deliver audio and video on the web in a number of ways, ranging from 'static' media files to adaptive live streams. This article is intended as a starting point for exploring the various delivery mechanisms of web-based media and compatibility with popular browsers.
- [Audio and Video manipulation](Web-Media-Guides-Audio_and_video_manipulation--60d9086375.md)
  - : Having native audio and video in the browser means we can use these data streams with technologies such as [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), [WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md) or [Web Audio API](../web-api/Web-API-Web_Audio_API--17f4cae730.md) to modify audio and video directly, for example adding reverb/compression effects to audio, or grayscale/sepia filters to video.
- [Autoplay guide for media and Web Audio APIs](Web-Media-Guides-Autoplay--d16546448c.md)
  - : Unexpected automatic playback of media or audio can be an unwelcome surprise to users. While autoplay serves a purpose, it should be used carefully. To give users control over this, many browsers now provide forms of autoplay blocking. This article is a guide to autoplay, with tips on when and how to use it and how to work with browsers to handle autoplay blocking gracefully.
- [DASH Adaptive Streaming for HTML 5 Video](../web-api/Web-API-Media_Source_Extensions_API-DASH_Adaptive_Streaming--ebff37e7ee.md)
  - : Dynamic Adaptive Streaming over HTTP (DASH) is an adaptive streaming protocol. This means that it allows for a video stream to switch between bit rates on the basis of network performance, in order to keep a video playing.
- [Streaming audio and video](Web-Media-Guides-Streaming--6179d7d102.md)
  - : A guide which covers how to stream audio and video, as well as techniques and technologies you can take advantage of to ensure the best possible quality and/or performance of your streams.
- [Media types and formats on the web](Web-Media-Guides-Formats--8b53da79ac.md)
  - : A guide to the file types and codecs available for images, audio, and video media on the web. This includes recommendations for what formats to use for what kinds of content, best practices including how to provide fallbacks and how to prioritize media types, and also includes general browser support information for each media container and codec.
- [Using images in HTML](Web-Media-Guides-Images--c8e1e00668.md)
  - : A guide to adding images to websites that are responsive, accessible, and performant.

## References

### HTML

The following HTML elements are used for including media on a page.

- [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)
  - : The `<audio>` element is used to play audio. These can be used invisibly as a destination for more complex media, or with visible controls for user-controlled playback of audio files. Accessible from JavaScript as [HTMLAudioElement](../web-api/Web-API-HTMLAudioElement--ba4bf9c28f.md) objects.
- [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)
  - : The `<video>` element is used to play video content. It can be used to present video files, or as a destination for streamed video content. `<video>` can also be used as a way to link media APIs with other HTML and DOM technologies, including [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) (for frame grabbing and manipulation), for example. It is accessible from JavaScript as [HTMLVideoElement](../web-api/Web-API-HTMLVideoElement--58d89a788e.md) objects.
- [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md)
  - : The HTML `<track>` element can be placed within an [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element to provide a reference to a [WebVTT](../web-api/Web-API-WebVTT_API--99a8487691.md) format subtitle or caption track to be used when playing the media. Accessible from JavaScript as [HTMLTrackElement](../web-api/Web-API-HTMLTrackElement--37ddd98d59.md) objects.
- [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md)
  - : The HTML `<source>` element is used within an [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element to specify source media to present. Multiple sources can be used to provide the media in different formats, sizes, or resolutions. Accessible from JavaScript as [HTMLSourceElement](../web-api/Web-API-HTMLSourceElement--5a9cd9fa8c.md) objects.

### APIs

- [Media Capabilities API](../web-api/Web-API-Media_Capabilities_API--05799603ea.md)
  - : The Media Capabilities API lets you determine the encoding and decoding capabilities of the device your app or site is running on. This lets you make real-time decisions about what formats to use and when.
- [Media Capture and Streams API](../web-api/Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
  - : A reference for the API which makes it possible to stream, record, and manipulate media both locally and across a network. This includes using local cameras and microphones to capture video, audio, and still images.
- [Media Session API](../web-api/Web-API-Media_Session_API--22e15a4862.md)
  - : The Media Session API provides a way to customize media notifications. It does this by providing metadata for display by the user agent for the media your web app is playing. It also provides action handlers that the browser can use to access platform media keys such as hardware keys found on keyboards, headsets, remote controls, and software keys found in notification areas and on lock screens of mobile devices.
- [MediaStream Recording API](../web-api/Web-API-MediaStream_Recording_API--de99f33d53.md)
  - : The MediaStream Recording API lets you capture media streams to process or filter the data or record it to disk.
- [Web Audio API](../web-api/Web-API-Web_Audio_API--17f4cae730.md)
  - : The Web Audio API lets you generate, filter, and manipulate sound data both in real-time and on pre-recorded material, then send that audio to a destination such as an `<audio>` element, a media stream, or to disk.
- [WebRTC](../web-api/Web-API-WebRTC_API--69874c4967.md)
  - : WebRTC (Web Real-Time Communication) makes it possible to stream live audio and video, as well as transfer arbitrary data, between two peers over the Internet, without requiring an intermediary.

## Related topics

Related topics which may be of interest, since they can be used in tandem with media APIs in interesting ways.

- [Accessible multimedia](../learn_web_development/Learn_web_development-Core-Accessibility-Multimedia--a0d186a973.md)
  - : In this guide, we cover ways web designers and developers can create content that is accessible to people with different capabilities. This ranges from using the [`alt`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute on [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) elements to captions to tagging media for screen readers.
- [Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md)
  - : The Canvas API lets you draw into a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), manipulating and changing the contents of an image. This can be used with media in many ways, including by setting a `<canvas>` element as the destination for video playback or camera capture so that you can capture and manipulate video frames.
- [WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md)
  - : WebGL provides an OpenGL ES compatible API on top of the existing Canvas API, making it possible to do powerful 3D graphics on the Web. Through a canvas, this can be used to add 3D imagery to media content.
- [WebXR](../web-api/Web-API-WebXR_Device_API--c6e2cceb99.md)
  - : WebXR, which has replaced the now-obsolete WebVR API, is a technology that provides support for creating virtual reality (VR) and augmented reality (AR) content. The mixed reality content can then be displayed on the device's screen or using goggles or a headset.
- [WebVR](https://developer.mozilla.org/en-US/docs/Web/API/WebVR_API) *[deprecated]*
  - : The Web Virtual Reality API supports virtual reality (VR) devices such as the Oculus Rift or the HTC Vive, making it possible for developers to translate position and movement of the user into movement within a 3D scene which is then presented on the device. WebVR has been replaced by WebXR, and is due to be removed from browsers soon.
- [Web Audio spatialization basics](../web-api/Web-API-Web_Audio_API-Web_audio_spatialization_basics--cd4fc8c4e1.md)
  - : In 3D environments, which may either be 3D scenes rendered to the screen or a mixed reality experience experienced using a headset, it's important for audio to be performed so that it sounds like it's coming from the direction of its source. This guide covers how to accomplish this.

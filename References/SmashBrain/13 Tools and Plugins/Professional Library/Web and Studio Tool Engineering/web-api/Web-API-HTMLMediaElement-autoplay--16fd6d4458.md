---
title: 'MDN — HTMLMediaElement: autoplay property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/autoplay
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 036d2c688dc12d0f2ac39a93e7df044b52127c95f19fac9be37d9cb8c6923d35
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
---

# MDN — HTMLMediaElement: autoplay property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) · [Autoplay guide for media and Web Audio APIs](../web-media/Web-Media-Guides-Autoplay--d16546448c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/autoplay) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/autoplay/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/autoplay/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLMediaElement.autoplay`

## Reference text

The **`HTMLMediaElement.autoplay`**
property reflects the [`autoplay`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) HTML attribute, indicating
whether playback should automatically begin as soon as enough media is available to do
so without interruption.

A media element whose source is a [MediaStream](Web-API-MediaStream--61019d13ad.md) and whose
`autoplay` property is `true` will begin playback when it becomes
active (that is, when [MediaStream.active](https://developer.mozilla.org/en-US/docs/Web/API/MediaStream/active) becomes `true`).

> [!NOTE]
> Sites which automatically play audio (or videos with an audio
> track) can be an unpleasant experience for users, so it should be avoided when
> possible. If you must offer autoplay functionality, you should make it opt-in
> (requiring a user to specifically enable it). However, autoplay can be useful when
> creating media elements whose source will be set at a later time, under user control.

For a much more in-depth look at autoplay, autoplay blocking, and how to respond when
autoplay is blocked by the user's browser, see our article [Autoplay guide for media and Web Audio APIs](../web-media/Web-Media-Guides-Autoplay--d16546448c.md).

## Value

A boolean value which is `true` if the media element will
begin playback as soon as enough content has loaded to allow it to do so without
interruption.

> [!NOTE]
> Some browsers offer users the ability to override
> `autoplay` in order to prevent disruptive audio or video from playing
> without permission or in the background. Do not rely on `autoplay` actually
> starting playback and instead use [play](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play_event)
> event.

## Examples

```html
<video id="video" controls>
  <source
    src="https://player.vimeo.com/external/250688977.sd.mp4?s=d14b1f1a971dde13c79d6e436b88a6a928dfe26b&profile_id=165" />
</video>
```

```js
// Disable autoplay (recommended)
// false is the default value
document.querySelector("#video").autoplay = false;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/autoplay)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/autoplay)

## See also

- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md): Interface used to define the `HTMLMediaElement.autoplay` property
- [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

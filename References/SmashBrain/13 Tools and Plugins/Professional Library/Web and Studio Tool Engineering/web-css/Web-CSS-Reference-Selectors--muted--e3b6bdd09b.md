---
title: MDN — `:muted` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:muted
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8265caf87d7cd06329221caa1115c79424ad95f36a2c14267a14da51b1df8309
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 200
---

# MDN — `:muted` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) · [`:stalled` CSS pseudo-class](Web-CSS-Reference-Selectors--stalled--b3d27382f5.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:muted) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_muted/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_muted/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.muted`

## Reference text

The **`:muted`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) selector represents an element that is capable of making sound, such as [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), but is muted (forced silent).

Muted is different from [:volume-locked](https://developer.mozilla.org/en-US/docs/Web/CSS/:volume-locked) in that the page author has control over whether a media element can be muted or un-muted.
User agents may set media `muted` value according to use preferences (e.g., remembering the last set value across sessions, on a per-site basis, or otherwise).
An element that is `:volume-locked` cannot be muted, un-muted, or have its volume changed via JavaScript because of an operating system or user agent preference.

## Syntax

```css
:muted {
  /* ... */
}
```

## Examples

### HTML

The `muted` attribute is added to the [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element so that the sound is muted, this works the same for [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) elements.

```html
<!-- 'Big Buck Bunny' licensed under CC 3.0 by the Blender foundation. Hosted by archive.org -->
<!-- Poster from peach.blender.org -->
<video
  controls
  muted
  src="https://archive.org/download/BigBuckBunny_124/Content/big_buck_bunny_720p_surround.mp4"
  poster="https://peach.blender.org/wp-content/uploads/title_anouncement.jpg?x11217"
  width="620">
  Sorry, your browser doesn't support embedded videos, but don't worry, you can
  <a href="https://archive.org/details/BigBuckBunny_124">download it</a>
  and watch it with your favorite video player!
</video>
```

### CSS

If the `<video>` element is `muted` then a red outline is drawn around it, when it is not muted then it has a green outline. Try toggling the mute icon in the controls to see the state change.

```css hidden
video {
  margin: 5px;
}
```

```css
video:muted {
  outline: 5px solid red;
}

video:not(:muted) {
  outline: 5px solid green;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:muted)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:muted)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:muted)

## See also

- [:buffering](https://developer.mozilla.org/en-US/docs/Web/CSS/:buffering)
- [:paused](https://developer.mozilla.org/en-US/docs/Web/CSS/:paused)
- [:playing](https://developer.mozilla.org/en-US/docs/Web/CSS/:playing)
- [:seeking](https://developer.mozilla.org/en-US/docs/Web/CSS/:seeking)
- [:stalled](Web-CSS-Reference-Selectors--stalled--b3d27382f5.md)
- [:volume-locked](https://developer.mozilla.org/en-US/docs/Web/CSS/:volume-locked)
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md)
- [`muted`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/muted) property of [HTMLMediaElement](../web-api/Web-API-HTMLMediaElement--876a09f419.md) objects

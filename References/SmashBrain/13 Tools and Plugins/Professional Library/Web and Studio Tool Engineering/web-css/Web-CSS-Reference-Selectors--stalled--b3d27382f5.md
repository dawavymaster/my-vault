---
title: MDN — `:stalled` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:stalled
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 07dd26273440a9b2d16739b502a62729dc6e9c55a8e6d414abd70840d4e47874
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
---

# MDN — `:stalled` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) · [`:muted` CSS pseudo-class](Web-CSS-Reference-Selectors--muted--e3b6bdd09b.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:stalled) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_stalled/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_stalled/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.stalled`

## Reference text

The **`:stalled`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) selector represents an element that is playable, such as [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), when playback is stalled.
A resource is considered to be stalled if the user has requested playback of a specific position in the media resource, but it has failed to receive any data for some amount of time.
This is different from [:buffering](https://developer.mozilla.org/en-US/docs/Web/CSS/:buffering) in that the media element is unexpectedly not loading data when stalled (e.g., due to a network error) for around 3 seconds (the exact time is [user agent dependent](https://html.spec.whatwg.org/multipage/media.html#stall-timeout)).

> [!NOTE]
> Like with the [:buffering](https://developer.mozilla.org/en-US/docs/Web/CSS/:buffering) pseudo-class, the element is still considered to be "playing" when it is "stalled".
> If `:stalled` matches an element, [:playing](https://developer.mozilla.org/en-US/docs/Web/CSS/:playing) will also match that element.

## Syntax

```css
:stalled {
  /* ... */
}
```

## Examples

### CSS

```css
:stalled {
  outline: 5px solid red;
}

audio:stalled {
  background-color: red;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:stalled)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:stalled)

## See also

- [:buffering](https://developer.mozilla.org/en-US/docs/Web/CSS/:buffering)
- [:muted](Web-CSS-Reference-Selectors--muted--e3b6bdd09b.md)
- [:paused](https://developer.mozilla.org/en-US/docs/Web/CSS/:paused)
- [:playing](https://developer.mozilla.org/en-US/docs/Web/CSS/:playing)
- [:seeking](https://developer.mozilla.org/en-US/docs/Web/CSS/:seeking)
- [:volume-locked](https://developer.mozilla.org/en-US/docs/Web/CSS/:volume-locked)
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md)
- [`stalled`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/stalled_event) event

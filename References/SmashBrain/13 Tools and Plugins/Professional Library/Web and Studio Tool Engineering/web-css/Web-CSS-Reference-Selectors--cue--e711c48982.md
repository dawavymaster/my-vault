---
title: MDN — `::cue` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::cue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6d7ac71748e77d7b1f9832a88071c1913edf82fa10283ca03d0904dd3356622f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — `::cue` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebVTT API](../web-api/Web-API-WebVTT_API--99a8487691.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background` CSS property](Web-CSS-Reference-Properties-background--4ffa7cb394.md) · [`background-attachment` CSS property](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md) · [`background-clip` CSS property](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::cue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_cue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_cue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.cue`

## Reference text

The **`::cue`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) matches [WebVTT](../web-api/Web-API-WebVTT_API--99a8487691.md) cues within a selected element.
This can be used to [style captions and other cues](../web-api/Web-API-WebVTT_API--99a8487691.md) in media with VTT tracks.

[MDN InteractiveExample — CSS Demo: ::cue](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::cue)

```css interactive-example
video {
  width: 100%;
}

video::cue {
  font-size: 1rem;
  color: yellow;
}

::cue(u) {
  color: red;
}
```

```html interactive-example
<video controls src="/shared-assets/videos/friday.mp4">
  <track
    default
    kind="captions"
    srclang="en"
    src="/shared-assets/misc/friday.vtt" />
  Sorry, your browser doesn't support embedded videos.
</video>
```

The properties are applied to the entire set of cues as if they were a single unit. The only exception is that `background` and its longhand properties apply to each cue individually, to avoid creating boxes and obscuring unexpectedly large areas of the media.

In the example above, the `::cue(u)` selector selects all the [`<u>`](../web-html/Web-HTML-Reference-Elements-u--6762a6c094.md) elements inside [the cue text](https://github.com/mdn/shared-assets/blob/main/misc/friday.vtt).

## Syntax

```css-nolint
::cue | ::cue(<selector>) {
  /* ... */
}
```

## Permitted properties

Rules whose selectors include this element may only use the following CSS properties:

- [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md)
- [background-attachment](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md)
- [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)
- [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin)
- [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md)
- [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md)
- [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md)
- [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md)
- [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family)
- [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)
- [font-stretch](https://developer.mozilla.org/en-US/docs/Web/CSS/font-stretch)
- [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style)
- [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md)
- [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight)
- [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md)
- [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)
- [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md)
- [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md)
- [outline-style](Web-CSS-Reference-Properties-outline-style--90654d8de8.md)
- [outline-width](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-width)
- [ruby-position](Web-CSS-Reference-Properties-ruby-position--161278f66a.md)
- [text-combine-upright](Web-CSS-Reference-Properties-text-combine-upright--fc1e237a01.md)
- [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md)
- [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md)
- [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md)
- [text-decoration-style](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md)
- [text-decoration-thickness](Web-CSS-Reference-Properties-text-decoration-thickness--465694ba61.md)
- [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)
- [visibility](Web-CSS-Reference-Properties-visibility--1a31c14c53.md)
- [white-space](Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md)

## Examples

### Styling WebVTT cues as white-on-black

The following CSS sets the cue style so that the text is white and the background is a translucent black box.

```css
::cue {
  color: white;
  background-color: rgb(0 0 0 / 60%);
}
```

### Styling WebVTT internal node objects

Cue text can include _internal node objects_ as the tags (similar to HTML elements) `<c>`, `<i>`, `<b>`, `<u>`, `<ruby>`, `<rt>`, `<v>`, and `<lang>`.
The `::cue()` selector can be used to apply styles to content inside these tags to customize how the WebVTT track is displayed.
Consider the following cue text that uses the `<u>` tag to underline some text:

```plain
00:00:01.500 --> 00:00:02.999 line:80%
Tell me, is the <u>lord of the universe</u> in?
```

The following CSS rule customizes the text inside the `<u>` tag with a color and a [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md):

```css
::cue(u) {
  color: red;
  text-decoration: wavy overline lime;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::cue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::cue)

## See also

- [Web Video Tracks Format (WebVTT)](../web-api/Web-API-WebVTT_API--99a8487691.md)
- [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)

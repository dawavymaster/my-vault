---
title: MDN — `update` CSS media feature
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/update
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa83a4345747ab00a38c7f7ab3288d2a39d6cae3786f3b35dd929182521d8b63
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — `update` CSS media feature

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [`@media` CSS at-rule](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/update) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/update/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/update/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-media-feature`
- browser-compat: `css.at-rules.media.update`

## Reference text

The **`update`** [CSS](Web-CSS--2f6ea8623d.md) [media feature](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) can be used to test how frequently (if at all) the output device is able to modify the appearance of content once rendered.

## Syntax

- `none`
  - : Once it has been rendered, the layout can no longer be updated. Example: documents printed on paper.
- `slow`
  - : The layout may change dynamically according to the usual rules of CSS, but the output device is not able to render or display changes quickly enough for them to be perceived as a smooth animation. Examples: e-book readers or severely underpowered devices.
- `fast`
  - : The layout may change dynamically according to the usual rules of CSS, and the output device is not unusually constrained in speed, so regularly-updating things like [CSS Animations](Web-CSS-Guides-Animations--e40e6db0ad.md) can be used. Example: computer screens.

## Examples

### HTML

```html
<p>
  If this text animates for you, your browser supports `update` and you are
  using a fast-updating device.
</p>
```

### CSS

```css
@keyframes jiggle {
  from {
    transform: translateY(0);
  }

  to {
    transform: translateY(25px);
  }
}

@media (update: fast) {
  p {
    animation: 1s jiggle linear alternate infinite;
  }
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/update)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/update)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/update)

## See also

- [Using Media Queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)

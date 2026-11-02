---
title: MDN — Overview of scroll anchoring
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll_anchoring/Overview
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fecc17de57db62282e1911cc949ddbdee3899fa43b197d8c2fc16baf63cde7ed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 623
---

# MDN — Overview of scroll anchoring

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS scroll anchoring](Web-CSS-Guides-Scroll_anchoring--dd77b62b61.md) · [`@supports` CSS at-rule](Web-CSS-Reference-At-rules--supports--839e2c398e.md) · [`bottom` CSS property](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`left` CSS property](Web-CSS-Reference-Properties-left--07d3f9e195.md) · [`margin` CSS property](Web-CSS-Reference-Properties-margin--6cbf8101cb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll_anchoring/Overview) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/scroll_anchoring/overview/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/scroll_anchoring/overview/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `css.properties.overflow-anchor`

## Reference text

As a user of the web, you are probably familiar with the problem that scroll anchoring solves. You browse to a long page on a slow connection and begin to scroll to read the content; while you are busy reading, the part of the page you are looking at suddenly jumps. This has happened because large images or some other elements have just loaded further up in the content.

Scroll anchoring is a browser feature that aims to solve this problem of content jumping, which happens if content loads in after the user has already scrolled to a new part of the document.

## How does it work?

Scroll anchoring adjusts the scroll position to compensate for the changes outside of the viewport. This means that the point in the document the user is looking at remains in the viewport, which may mean their scroll position actually changes in terms of how _far_ they have moved through the document.

## How do I turn on scroll anchoring?

You don't! The feature is enabled by default in supporting browsers. In most cases anchored scrolling is exactly what you want — content jumping is a poor experience for anyone.

## What if I need to debug it?

If your page is not behaving well with scroll anchoring enabled, it is probably because some `scroll` event listener is not handling the extra scrolling to compensate for the anchor node movement.

You can check whether disabling scroll anchoring fixes the issue in Firefox by changing `layout.css.scroll-anchoring.enabled` to `false` in `about:config`. You can also check what node Firefox is using as the anchor using the `layout.css.scroll-anchoring.highlight` switch. That will show a purple overlay on top of the anchor node.

If a node doesn't seem to be an appropriate anchor, you can exclude it using [overflow-anchor](Web-CSS-Reference-Properties-overflow-anchor--c8d366d171.md), as described below.

## What if I need to disable it?

The [CSS scroll anchoring module](Web-CSS-Guides-Scroll_anchoring--dd77b62b61.md) provides the [overflow-anchor](Web-CSS-Reference-Properties-overflow-anchor--c8d366d171.md) property, which can be used to disable scroll anchoring on all or part of the document. It's essentially a way to opt out of the behavior.

The only possible values are `auto` or `none`:

- `auto` is the initial value; as long as the user's browser supports scroll anchoring, the behavior will happen, and they should see fewer content jumps.
- `none` means that you have explicitly opted the document, or part of the document, out of scroll anchoring.

To opt out the entire document, you can set it on the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element:

```css
body {
  overflow-anchor: none;
}
```

To opt out of scroll anchoring for a section of the document, set `overflow-anchor: none` on the section's container element:

```css
.container {
  overflow-anchor: none;
}
```

If opting out of scroll anchoring on the document or a section thereof, a descendant of an opted-out area cannot be opted back in. For example, if you opt out the entire document, you can't set `overflow-anchor: auto` on a descendant node to turn scroll anchoring back on for a subsection.

### Suppression triggers

There are some _suppression triggers_, which disable scroll anchoring in places where it might be problematic. If any of the triggers happen on the anchor node, or an ancestor of it, anchoring is suppressed.

These suppression triggers are changes to the computed value of any of the following properties:

- [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md), [left](Web-CSS-Reference-Properties-left--07d3f9e195.md), [right](Web-CSS-Reference-Properties-right--3a0610df33.md), or [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md)
- [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) or [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md)
- Any [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) or [height](Web-CSS-Reference-Properties-height--40f535d07f.md)-related properties
- [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) and the individual transform properties [translate](https://developer.mozilla.org/en-US/docs/Web/CSS/translate), [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale), and [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate)

Additionally, [position](Web-CSS-Reference-Properties-position--eb23718820.md) changes anywhere inside the [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) also disable scroll anchoring.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll_anchoring/Overview)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll_anchoring/Overview)

To conditionally apply styles based on whether scroll anchoring can be disabled, use [`@supports` feature queries](Web-CSS-Reference-At-rules--supports--839e2c398e.md) to test support for the `overflow-anchor` property.

## See also

- [Original scroll anchoring explainer](https://github.com/WICG/ScrollAnchoring/blob/master/explainer.md) via WICG (2016)
- [Scroll anchoring for web developers](https://blog.chromium.org/2017/04/scroll-anchoring-for-web-developers.html) via Chromium (2017)

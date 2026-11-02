---
title: MDN — `device-posture` CSS media feature
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/device-posture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fb73b41c093ac9ce3fa9a54234ab837c38231e567b9278008de818d330c543fb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 260
upstream_status:
- experimental
---

# MDN — `device-posture` CSS media feature

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Device Posture API](../web-api/Web-API-Device_Posture_API--aad80d5b5a.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [`@media` CSS at-rule](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`orientation` CSS media feature](Web-CSS-Reference-At-rules--media-orientation--ef8f98c5d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/device-posture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/device-posture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@media/device-posture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-media-feature`
- browser-compat: `css.at-rules.media.device-posture`

## Reference text

[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/device-posture)

The **`device-posture`** [CSS](Web-CSS--2f6ea8623d.md) [media feature](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) can be used to detect the device's [current posture](../web-api/Web-API-Device_Posture_API--aad80d5b5a.md), that is, whether the viewport is in a flat (`continuous`) or folded state (`folded`).

## Syntax

The `device-posture` feature is specified as a keyword value chosen from the list below:

- `continuous`
  - : Indicates a flat screen state. Foldable devices are `continuous` while they are flat; either fully opened or fully closed. Non-foldable devices are considered flat and therefore always `continuous` — this includes seamless curved displays and standard desktop, laptop, tablet, and mobile screens.
- `folded`
  - : Indicates a folded screen state. Foldable devices are `folded` while used in a book or laptop posture.

## Examples

In this example, the `device-posture` media feature detects when a device is in a folded posture, adding a margin based on its [`orientation`](Web-CSS-Reference-At-rules--media-orientation--ef8f98c5d3.md) to create a larger gutter between the application's two panels for easier reading.

```css
@media (device-posture: folded) and (orientation: landscape) {
  .list-view {
    margin-inline-end: 60px;
  }
}

@media (device-posture: folded) and (orientation: portrait) {
  .list-view {
    margin-block-end: 60px;
  }
}
```

To see the above code in action, view the [Device Posture API demo](https://mdn.github.io/dom-examples/device-posture-api/) on a foldable device if possible. Current browser developer tools enable emulating foldable devices, but don't include emulation of partially folded devices — only fully open or closed devices — so they will always return `continuous`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/device-posture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/device-posture)

## See also

- [DevicePosture](https://developer.mozilla.org/en-US/docs/Web/API/DevicePosture)
- [Device Posture API](../web-api/Web-API-Device_Posture_API--aad80d5b5a.md)
- [Using Media Queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)

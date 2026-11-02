---
title: MDN — `:xr-overlay` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:xr-overlay
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd011025c5136c8ae5f89e2fc7a80ebb8658f0f98a99fdee3f47af191a91dce2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 285
upstream_status:
- experimental
---

# MDN — `:xr-overlay` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fundamentals of WebXR](../web-api/Web-API-WebXR_Device_API-Fundamentals--58881974ba.md) · [XRSession: domOverlayState property](../web-api/Web-API-XRSession-domOverlayState--c704bc3abe.md) · [XRWebGLLayer](../web-api/Web-API-XRWebGLLayer--c38ddd4e9c.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) · [WebXR DOM overlays](Web-CSS-Guides-WebXR_DOM_overlays--d61a88ec57.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:xr-overlay) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_xr-overlay/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_xr-overlay/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.xr-overlay`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:xr-overlay)

The **`:xr-overlay`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), defined in the [WebXR DOM overlays](Web-CSS-Guides-WebXR_DOM_overlays--d61a88ec57.md) module, matches the DOM overlay element when a web page is being viewed in an immersive AR or VR environment.

## Syntax

```css
:xr-overlay {
  /* ... */
}
```

## Description

The `:xr-overlay` pseudo-class matches the overlay element for the duration of an immersive session using a DOM overlay.

The overlay element is a [backdrop root](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md). Any [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) effects on the DOM overlay element or its descendants do not modify the AR camera image (if applicable) or the rendered content drawn to the immersive session's [XRWebGLLayer](../web-api/Web-API-XRWebGLLayer--c38ddd4e9c.md).

The overlay element itself is a [stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) due to its fixed [position](Web-CSS-Reference-Properties-position--eb23718820.md). The stacking contexts for ancestors of the overlay element, if any, do not paint to the immersive session's display.

> [!NOTE]
> On a multi-display system, the stacking contexts for ancestors or sibling trees of the overlay element may be displayed on separate displays.

## Examples

### Basic usage

In this example, we define the overlay to be semi-transparent black, enabling content behind the overlay to be partially visible. To ensure enough contrast between content and its background, we set the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) to `white`.

```css
:xr-overlay {
  background-color: rgb(0 0 0 / 0.5);
  color: white;
}
```

### Targeting an overlay's contents

In this example, we use the `:xr-overlay` selector to style the [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements within an XR DOM overlay.

```css
:xr-overlay button {
  background-color: white;
  color: black;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:xr-overlay)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:xr-overlay)

## See also

- [:modal](Web-CSS-Reference-Selectors--modal--6e58cb8d67.md)
- [:fullscreen](Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md)
- [:picture-in-picture](Web-CSS-Reference-Selectors--picture-in-picture--f99195ccd2.md)
- [CSS pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)
- [WebXR DOM overlays](Web-CSS-Guides-WebXR_DOM_overlays--d61a88ec57.md) module
- [WebXR device API fundamentals](../web-api/Web-API-WebXR_Device_API-Fundamentals--58881974ba.md)
- [XRSession.domOverlayState](../web-api/Web-API-XRSession-domOverlayState--c704bc3abe.md)

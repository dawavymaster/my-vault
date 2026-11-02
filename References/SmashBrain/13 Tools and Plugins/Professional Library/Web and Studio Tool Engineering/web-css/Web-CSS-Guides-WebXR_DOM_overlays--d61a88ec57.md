---
title: MDN — WebXR DOM overlays
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/WebXR_DOM_overlays
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fbda5d5b48cd605d2588673bda696684ff08550ba304d7de127fb91b312d22b7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 232
---

# MDN — WebXR DOM overlays

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSOM view API](../web-api/Web-API-CSSOM_view_API--f7773632ba.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: beforexrselect event](../web-api/Web-API-Element-beforexrselect_event--9651f67f9e.md) · [WebXR Device API](../web-api/Web-API-WebXR_Device_API--c6e2cceb99.md) · [Fundamentals of WebXR](../web-api/Web-API-WebXR_Device_API-Fundamentals--58881974ba.md) · [XRSession](../web-api/Web-API-XRSession--dbffcc4638.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/WebXR_DOM_overlays) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/webxr_dom_overlays/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/webxr_dom_overlays/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://immersive-web.github.io/dom-overlays`

## Reference text

The **WebXR DOM overlays** module, an immersive web specification, expands the [WebXR Device API](../web-api/Web-API-WebXR_Device_API--c6e2cceb99.md) to allow HTML content — such as text and controls — to be displayed during an immersive virtual reality (VR) or augmented reality (AR) session.

In a typical WebXR session, content is rendered to a WebGL canvas superimposed on the real-world camera feed (in AR) or displayed as the full immersive view (in VR), with the device tracking the user's position and orientation.
The DOM overlay renders a single DOM element and its descendants as a transparent-background 2D rectangle on top of this view, enabling interactive, stylable elements such as menus and dialogs to appear within the immersive experience.

The [:xr-overlay](Web-CSS-Reference-Selectors--xr-overlay--f7384f314c.md) pseudo-class matches the DOM overlay element when a web page is being viewed in an immersive AR or VR environment, allowing it to be styled appropriately for its underlying content.

## Reference

### Pseudo-classes

- [:xr-overlay](Web-CSS-Reference-Selectors--xr-overlay--f7384f314c.md)

### Events

- [Element](../web-api/Web-API-Element--269bf6482f.md) events
  - [beforexrselect](../web-api/Web-API-Element-beforexrselect_event--9651f67f9e.md)

### Interfaces

- [XRSession](../web-api/Web-API-XRSession--dbffcc4638.md)
  - [domOverlayState](../web-api/Web-API-XRSession-domOverlayState--c704bc3abe.md) property

## Guides

- [Fundamentals of WebXR](../web-api/Web-API-WebXR_Device_API-Fundamentals--58881974ba.md)
  - : Introduction to WebXR device API fundamentals.

## Related concepts

- [CSS pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)
  - [:modal](Web-CSS-Reference-Selectors--modal--6e58cb8d67.md)
  - [:fullscreen](Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md)
  - [:picture-in-picture](Web-CSS-Reference-Selectors--picture-in-picture--f99195ccd2.md)

- [WebXR Device API](../web-api/Web-API-WebXR_Device_API--c6e2cceb99.md)
  - [XRWebGLLayer](../web-api/Web-API-XRWebGLLayer--c38ddd4e9c.md) interface

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/WebXR_DOM_overlays)

## See also

- [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md)
- [CSSOM view module](Web-CSS-Guides-CSSOM_view--bb376b7a69.md)
- [CSSOM View API](../web-api/Web-API-CSSOM_view_API--f7773632ba.md)

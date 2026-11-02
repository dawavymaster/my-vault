---
title: 'MDN — Navigator: xr property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/xr
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 772c940436fa217ddeca053a2a4e3628764c2c93dc9a951c793ed0bacc1222b6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
upstream_status:
- experimental
---

# MDN — Navigator: xr property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Canvas API](Web-API-Canvas_API--69725bfffc.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Window](Web-API-Window--0813be973f.md) · [XRSystem](Web-API-XRSystem--a9c08ad487.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/xr) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/xr/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/xr/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Navigator.xr`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/xr)

The read-only **`xr`** property
provided by the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface returns an [XRSystem](Web-API-XRSystem--a9c08ad487.md) object
which can be used to access the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md).

## Value

The [XRSystem](Web-API-XRSystem--a9c08ad487.md) object used to interface with the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) in the current
context. This can be used to present augmented and/or virtual reality imagery to the
user.

## Examples

Each [Window](Web-API-Window--0813be973f.md) has its own instance of [Navigator](Web-API-Navigator--b2cd0cceb8.md), which can
be accessed as [window.navigator](https://developer.mozilla.org/en-US/docs/Web/API/Window/navigator) or as
[navigator](https://developer.mozilla.org/en-US/docs/Web/API/Window/navigator). At the same time, a new
[XRSystem](Web-API-XRSystem--a9c08ad487.md) instance is also created and attached to
the `navigator` instance as `navigator.xr`. If
the `xr` property exists, you can use it to access the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md).

To determine if WebXR is available, you can do something like this:

```js
if ("xr" in window.navigator) {
  /* WebXR can be used! */
} else {
  /* WebXR isn't available */
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/xr)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/xr)

## See also

- [WebGL API](Web-API-WebGL_API--9deccaa3de.md): 2D and 3D accelerated
  graphics for the web
- [Canvas API](Web-API-Canvas_API--69725bfffc.md): 2D graphics API

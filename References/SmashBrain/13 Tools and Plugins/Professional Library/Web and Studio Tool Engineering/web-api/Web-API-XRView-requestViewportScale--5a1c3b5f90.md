---
title: 'MDN — XRView: requestViewportScale() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRView/requestViewportScale
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d0cf62d03122ea655bf3e229178ac3397acd633f7b694d37738dc6dc53581dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
upstream_status:
- experimental
---

# MDN — XRView: requestViewportScale() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRView](Web-API-XRView--69bbf910d9.md) · [XRWebGLLayer: framebuffer property](Web-API-XRWebGLLayer-framebuffer--e32985e6ba.md) · [XRWebGLLayer: getViewport() method](Web-API-XRWebGLLayer-getViewport--d88b51099c.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRView/requestViewportScale) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrview/requestviewportscale/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrview/requestviewportscale/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XRView.requestViewportScale`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRView/requestViewportScale)*[secure context required]*

The **`requestViewportScale()`** method of the [XRView](Web-API-XRView--69bbf910d9.md) interface requests that the user agent sets the requested viewport scale for this viewport to the given value. This is used for dynamic viewport scaling which allows rendering to a subset of the WebXR viewport using a scale factor that can be changed every animation frame.

## Syntax

```js-nolint
requestViewportScale(scale)
```

### Parameters

- `scale`
  - : A number greater than 0.0 and less than or equal to 1.0 representing the scale factor.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Dynamic viewport scaling

Dynamic viewport scaling allows applications to only use a subset of the available [framebuffer](Web-API-XRWebGLLayer-framebuffer--e32985e6ba.md). The feature may not be available on all systems since it depends on driver support, so you might want to ensure that `requestViewportScale()` exists before calling it.

The `scale` parameter can be a number greater than 0.0 and less than or equal to 1.0.

Alternatively, you can use the [XRView.recommendedViewportScale](https://developer.mozilla.org/en-US/docs/Web/API/XRView/recommendedViewportScale) property which contains the user agent's recommended value based on internal heuristics. If the user agent doesn't provide a recommended viewport scale, its value is `null` and the call to `requestViewportScale()` is ignored.

## Examples

The following example shows how to request and apply a new viewport scale. The call to [XRWebGLLayer.getViewport()](Web-API-XRWebGLLayer-getViewport--d88b51099c.md) applies the change and returns the updated viewport.

```js
for (const view of pose.views) {
  if (view.requestViewportScale) {
    view.requestViewportScale(0.8);
    // or use view.requestViewportScale(view.recommendedViewportScale);
  }
  const viewport = glLayer.getViewport(view);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRView/requestViewportScale)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRView/requestViewportScale)

## See also

- [XRView.recommendedViewportScale](https://developer.mozilla.org/en-US/docs/Web/API/XRView/recommendedViewportScale)

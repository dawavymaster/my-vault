---
title: MDN — XRDepthInformation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRDepthInformation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f531313d97c423c793aac9cc7143aa438f93b9e1acf096d6473063654046f02
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
upstream_status:
- experimental
---

# MDN — XRDepthInformation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRDepthInformation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrdepthinformation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrdepthinformation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRDepthInformation`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRDepthInformation)

The **`XRDepthInformation`** interface contains information about the distance from the user's device to the real-world geometry in the user's environment.

This interface is the parent of:

- [XRCPUDepthInformation](https://developer.mozilla.org/en-US/docs/Web/API/XRCPUDepthInformation)
  - : Depth information from the CPU (returned by [XRFrame.getDepthInformation()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getDepthInformation)).
- [XRWebGLDepthInformation](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLDepthInformation)
  - : Depth information from WebGL (returned by [XRWebGLBinding.getDepthInformation()](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getDepthInformation)).

You will usually interact with these child interfaces. However, `XRDepthInformation` provides some useful properties that are inherited:

## Instance properties

- [XRDepthInformation.height](https://developer.mozilla.org/en-US/docs/Web/API/XRDepthInformation/height) *[read-only]* *[experimental]*
  - : Contains the height of the depth buffer (number of rows).
- [XRDepthInformation.normDepthBufferFromNormView](https://developer.mozilla.org/en-US/docs/Web/API/XRDepthInformation/normDepthBufferFromNormView) *[read-only]* *[experimental]*
  - : An [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) that needs to be applied when indexing into the depth buffer. The transformation that the matrix represents changes the coordinate system from normalized view coordinates to normalized depth-buffer coordinates that can then be scaled by depth buffer's `width` and `height` to obtain the absolute depth-buffer coordinates.
- [XRDepthInformation.rawValueToMeters](https://developer.mozilla.org/en-US/docs/Web/API/XRDepthInformation/rawValueToMeters) *[read-only]* *[experimental]*
  - : Contains the scale factor by which the raw depth values must be multiplied in order to get the depths in meters.
- [XRDepthInformation.width](https://developer.mozilla.org/en-US/docs/Web/API/XRDepthInformation/width) *[read-only]* *[experimental]*
  - : Contains the width of the depth buffer (number of columns).

## Instance methods

None.

## Examples

See [XRCPUDepthInformation](https://developer.mozilla.org/en-US/docs/Web/API/XRCPUDepthInformation) and [XRWebGLDepthInformation](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLDepthInformation) for code examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRDepthInformation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRDepthInformation)

## See also

- [XRCPUDepthInformation](https://developer.mozilla.org/en-US/docs/Web/API/XRCPUDepthInformation)
- [XRWebGLDepthInformation](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLDepthInformation)
- [XRFrame.getDepthInformation()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getDepthInformation)

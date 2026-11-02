---
title: MDN — XRFrame
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRFrame
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 406bb3f0af083acb64fa477c8ce53b9b7cd9d135a046b7bd22f5a0fd93288e5d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 311
upstream_status:
- experimental
---

# MDN — XRFrame

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Spaces and reference spaces: Spatial tracking in WebXR](Web-API-WebXR_Device_API-Spatial_tracking--66283e8004.md) · [XRFrame: getViewerPose() method](Web-API-XRFrame-getViewerPose--df6a05107d.md) · [XRHand](Web-API-XRHand--e58bc36363.md) · [XRHitTestResult](Web-API-XRHitTestResult--2481dd3d40.md) · [XRLightProbe](Web-API-XRLightProbe--8ac77d5c05.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrframe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrframe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRFrame`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame)

A [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) **`XRFrame`** object is passed into the [requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) callback function and provides access to the information needed in order to render a single frame of animation for an [XRSession](Web-API-XRSession--dbffcc4638.md) describing a VR or AR scene. Events which communicate the tracking state of objects also provide an `XRFrame` reference as part of their structure.

In addition to providing a reference to the [XRSession](Web-API-XRSession--dbffcc4638.md) for which this frame is to be rendered, the [getViewerPose()](Web-API-XRFrame-getViewerPose--df6a05107d.md) method is provided to obtain the [XRViewerPose](Web-API-XRViewerPose--271fc75230.md) describing the viewer's position and orientation in space, and [getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getPose) can be used to create an [XRPose](Web-API-XRPose--a42b32179b.md) describing the relative position of one [XRSpace](Web-API-XRSpace--ea67420025.md) relative to another.

## Instance properties

- [session](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/session) *[read-only]* *[experimental]*
  - : The [XRSession](Web-API-XRSession--dbffcc4638.md) that for which this `XRFrame` describes the tracking details for all objects. The information about a specific object can be obtained by calling one of the methods on the object.
- [trackedAnchors](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/trackedAnchors) *[read-only]* *[experimental]*
  - : An [XRAnchorSet](https://developer.mozilla.org/en-US/docs/Web/API/XRAnchorSet) containing all anchors still tracked in the frame.

## Instance methods

- [createAnchor()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/createAnchor) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to a free-floating [XRAnchor](https://developer.mozilla.org/en-US/docs/Web/API/XRAnchor) object.
- [fillJointRadii()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/fillJointRadii) *[experimental]*
  - : Populates a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) with radii for a list of hand joint spaces. Returns `true` if successful for all spaces.
- [fillPoses()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/fillPoses) *[experimental]*
  - : Populates a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) with the matrices of the poses, relative to a given base space. Returns `true` if all spaces have a valid pose.
- [getDepthInformation()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getDepthInformation) *[experimental]*
  - : Returns an [XRCPUDepthInformation](https://developer.mozilla.org/en-US/docs/Web/API/XRCPUDepthInformation) object containing CPU depth information for the frame.
- [getHitTestResults()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getHitTestResults) *[experimental]*
  - : Returns an array of [XRHitTestResult](Web-API-XRHitTestResult--2481dd3d40.md) objects containing hit test results for a given [XRHitTestSource](https://developer.mozilla.org/en-US/docs/Web/API/XRHitTestSource).
- [getHitTestResultsForTransientInput()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getHitTestResultsForTransientInput) *[experimental]*
  - : Returns an array of [XRTransientInputHitTestResult](Web-API-XRTransientInputHitTestResult--35962651ae.md) objects containing hit test results for a given [XRTransientInputHitTestSource](https://developer.mozilla.org/en-US/docs/Web/API/XRTransientInputHitTestSource).
- [getJointPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getJointPose) *[experimental]*
  - : Returns an [XRJointPose](https://developer.mozilla.org/en-US/docs/Web/API/XRJointPose) object providing the pose of a hand joint (see [XRHand](Web-API-XRHand--e58bc36363.md)) relative to a given base space.
- [getLightEstimate()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getLightEstimate) *[experimental]*
  - : Returns an [XRLightEstimate](https://developer.mozilla.org/en-US/docs/Web/API/XRLightEstimate) object containing estimated lighting values for an [XRLightProbe](Web-API-XRLightProbe--8ac77d5c05.md).
- [getPose()](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame/getPose) *[experimental]*
  - : Returns an [XRPose](Web-API-XRPose--a42b32179b.md) object representing the spatial relationship between the two specified [XRSpace](Web-API-XRSpace--ea67420025.md) objects.
- [getViewerPose()](Web-API-XRFrame-getViewerPose--df6a05107d.md) *[experimental]*
  - : Returns an [XRViewerPose](Web-API-XRViewerPose--271fc75230.md) describing the viewer's position and orientation in a given [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRFrame)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- [Spatial tracking in WebXR](Web-API-WebXR_Device_API-Spatial_tracking--66283e8004.md)

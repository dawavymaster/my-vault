---
title: 'MDN — XRReferenceSpaceEvent: transform property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpaceEvent/transform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8dcc0aef1b246aaf68208bd6da85e66e2f2a08ccbfac126f03a6732ec4752172
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
---

# MDN — XRReferenceSpaceEvent: transform property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRReferenceSpace: reset event](Web-API-XRReferenceSpace-reset_event--4673b7a3d8.md) · [XRReferenceSpaceEvent](Web-API-XRReferenceSpaceEvent--91287fefe9.md) · [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpaceEvent/transform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrreferencespaceevent/transform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrreferencespaceevent/transform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRReferenceSpaceEvent.transform`

## Reference text

*[secure context required]*

The read-only [XRReferenceSpaceEvent](Web-API-XRReferenceSpaceEvent--91287fefe9.md) property
**`transform`** indicates the position and orientation of the
affected [referenceSpace](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpaceEvent/referenceSpace)'s
native origin after the changes the event represents are applied. The
`transform` is defined using the old coordinate system, which allows it to be
used to convert coordinates from the pre-event coordinate system to the post-event
coordinate system.

## Value

An [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) object providing a transform that can be used to
convert coordinates from the pre-event coordinate system to the post-event coordinate
system.

## Usage notes

Upon receiving a `reset` event, you can apply the `transform` to
cached position or orientation information to shift them into the updated coordinate
system. Alternatively, you can just discard any cached positional information and
recompute from scratch. The approach you take will depend on your needs.

For details on what causes a `reset` event and how to respond, see the
[reset](Web-API-XRReferenceSpace-reset_event--4673b7a3d8.md) event's documentation.

## Examples

This example handles the `reset` event by walking through all the objects in
a scene, updating each object's position by multiplying it with the event's given
`transform`. The scene is represented by a `scene` object, with
all the objects in an array called `objects` within it.

```js
xrReferenceSpace.addEventListener("reset", (event) => {
  for (const obj of scene.objects) {
    mat4.multiply(obj.transform, obj.transform, event.transform);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpaceEvent/transform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpaceEvent/transform)

---
title: 'MDN — XRSession: domOverlayState property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/domOverlayState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 518913c247924a6f450fa11f45e625c7aa0129bd710eaa77a811b084fc36d435
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
upstream_status:
- experimental
---

# MDN — XRSession: domOverlayState property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: beforexrselect event](Web-API-Element-beforexrselect_event--9651f67f9e.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [null](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/domOverlayState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/domoverlaystate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/domoverlaystate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRSession.domOverlayState`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/domOverlayState)*[secure context required]*

The _read-only_ **`domOverlayState`** property of an `immersive-ar`
[XRSession](Web-API-XRSession--dbffcc4638.md) provides information about the DOM overlay, if the feature is enabled.

## Value

Returns [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) if the DOM overlay feature is not supported or not enabled or an object containing information about the DOM overlay state with the following properties:

- `type`
  - : A string indicating how the DOM overlay is being displayed. Possible values:
    - `screen`
      - : The overlay is drawn on the entire screen-based device (for handheld AR devices).
    - `head-locked`
      - : The overlay is drawn at a head-locked UI that fills the renderable viewport and follows the user's head movement.
    - `floating`
      - : The overlay appears as a rectangle floating in space that's kept in front of the user. It doesn't necessarily fill up the entire space and/or is strictly head-locked.

## Examples

### Checking which DOM overlay got enabled

```js
if (session.domOverlayState) {
  console.log(session.domOverlayState.type);
} else {
  console.log("DOM overlay not supported or enabled!");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/domOverlayState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/domOverlayState)

## See also

- [beforexrselect](Web-API-Element-beforexrselect_event--9651f67f9e.md)

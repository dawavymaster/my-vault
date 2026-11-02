---
title: 'MDN — Document: fullscreenElement property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreenElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d8443658bb4862443cdd8747dd76055863d602e481a8245fbae08eaa29ecf33c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — Document: fullscreenElement property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: exitFullscreen() method](Web-API-Document-exitFullscreen--db4854b362.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: requestFullscreen() method](Web-API-Element-requestFullscreen--3504e4d927.md) · [Fullscreen API](Web-API-Fullscreen_API--d7f5a06dc0.md) · [Guide to the Fullscreen API](Web-API-Fullscreen_API-Guide--435a2c4677.md) · [`::backdrop` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreenElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/fullscreenelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/fullscreenelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Document.fullscreenElement`

## Reference text

The
**`Document.fullscreenElement`** read-only
property returns the [Element](Web-API-Element--269bf6482f.md) that is currently being presented in
fullscreen mode in this document, or `null` if fullscreen mode is not
currently in use.

Although this property is read-only, it will not throw if it is modified (even in
strict mode); the setter is a no-operation and it will be ignored.

## Value

The [Element](Web-API-Element--269bf6482f.md) object that's currently in fullscreen mode; if fullscreen
mode isn't currently in use by the `document`, the returned
value is `null`. If there are multiple elements in fullscreen mode, the topmost (most recently requested) element is returned.

## Examples

This example presents a function, `isVideoInFullscreen()`, which looks at
the value returned by `fullscreenElement`; if the document is in fullscreen
mode (`fullscreenElement` isn't `null`) and the fullscreen
element's [nodeName](https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeName) is `VIDEO`, indicating a
[video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, the function returns `true`, indicating
that the video is in fullscreen mode.

```js
function isVideoInFullscreen() {
  if (document.fullscreenElement?.nodeName === "VIDEO") {
    return true;
  }
  return false;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreenElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreenElement)

## See also

- [Fullscreen API](Web-API-Fullscreen_API--d7f5a06dc0.md)
- [Guide to the Fullscreen API](Web-API-Fullscreen_API-Guide--435a2c4677.md)
- [Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md)
- [Document.exitFullscreen()](Web-API-Document-exitFullscreen--db4854b362.md)
- [:fullscreen](../web-css/Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md) and [::backdrop](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)
- The [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) [`allowfullscreen`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)
  attribute

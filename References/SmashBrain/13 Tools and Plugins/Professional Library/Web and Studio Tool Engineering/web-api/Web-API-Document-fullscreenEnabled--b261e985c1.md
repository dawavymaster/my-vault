---
title: 'MDN — Document: fullscreenEnabled property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreenEnabled
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 975ebf59439c975dfcad6f91a214d363be27014be1d37bd4681b1af6b778f229
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — Document: fullscreenEnabled property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: exitFullscreen() method](Web-API-Document-exitFullscreen--db4854b362.md) · [Document: fullscreenElement property](Web-API-Document-fullscreenElement--0e4792070c.md) · [Element: requestFullscreen() method](Web-API-Element-requestFullscreen--3504e4d927.md) · [Fullscreen API](Web-API-Fullscreen_API--d7f5a06dc0.md) · [Guide to the Fullscreen API](Web-API-Fullscreen_API-Guide--435a2c4677.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreenEnabled) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/fullscreenenabled/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/fullscreenenabled/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Document.fullscreenEnabled`

## Reference text

The read-only **`fullscreenEnabled`**
property on the [Document](Web-API-Document--50ea3a2869.md) interface indicates whether or not fullscreen
mode is available.

fullscreen mode is available only for a page that has no
windowed plug-ins in any of its documents, and if all [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements
which contain the document have their [`allowfullscreen`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)
attribute set.

Although this property is read-only, it will not throw if it is modified (even in
strict mode); the setter is a no-operation and it will be ignored.

## Value

A boolean value which is `true` if the document and the
elements within can be placed into fullscreen mode by calling
[Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md). If fullscreen mode isn't available, this
value is `false`.

## Examples

In this example, before attempting to request fullscreen mode for a
[video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, the value of `fullscreenEnabled` is
checked, in order to avoid making the attempt when not available.

```js
function requestFullscreen() {
  if (document.fullscreenEnabled) {
    videoElement.requestFullscreen();
  } else {
    console.log("Your browser cannot use fullscreen right now");
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreenEnabled)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/fullscreenEnabled)

## See also

- [Fullscreen API](Web-API-Fullscreen_API--d7f5a06dc0.md)
- [Guide to the Fullscreen API](Web-API-Fullscreen_API-Guide--435a2c4677.md)
- [Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md)
- [Document.exitFullscreen()](Web-API-Document-exitFullscreen--db4854b362.md)
- [Document.fullscreenElement](Web-API-Document-fullscreenElement--0e4792070c.md)
- [:fullscreen](../web-css/Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md) and [::backdrop](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)
- The [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) [`allowfullscreen`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)
  attribute

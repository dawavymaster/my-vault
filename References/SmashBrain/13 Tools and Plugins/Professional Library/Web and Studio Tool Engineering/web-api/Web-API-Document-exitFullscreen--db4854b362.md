---
title: 'MDN — Document: exitFullscreen() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/exitFullscreen
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fb1f5d191bca17ec8a67bef2af3d8f8baa485ede1647b8bd47ea7de399595c37
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
---

# MDN — Document: exitFullscreen() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: fullscreenElement property](Web-API-Document-fullscreenElement--0e4792070c.md) · [Element: requestFullscreen() method](Web-API-Element-requestFullscreen--3504e4d927.md) · [Fullscreen API](Web-API-Fullscreen_API--d7f5a06dc0.md) · [Guide to the Fullscreen API](Web-API-Fullscreen_API-Guide--435a2c4677.md) · [`::backdrop` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/exitFullscreen) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/exitfullscreen/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/exitfullscreen/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.exitFullscreen`

## Reference text

The [Document](Web-API-Document--50ea3a2869.md) method
**`exitFullscreen()`** requests that the element on this
document which is currently being presented in fullscreen mode be taken out of
fullscreen mode, restoring the previous state of the screen. This usually
reverses the effects of a previous call to [Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md).

## Syntax

```js-nolint
exitFullscreen()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is resolved once the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) has
finished exiting fullscreen mode. If an error occurs while attempting to exit
fullscreen mode, the `catch()` handler for the promise is called.

## Examples

This example causes the current document to toggle in and out of a fullscreen
presentation whenever the mouse button is clicked within it.

```js
document.onclick = (event) => {
  if (document.fullscreenElement) {
    document
      .exitFullscreen()
      .then(() => console.log("Document Exited from Full screen mode"))
      .catch((err) => console.error(err));
  } else {
    document.documentElement.requestFullscreen();
  }
};
```

> [!NOTE]
> For a more complete example, see the
> [`Element.requestFullscreen()` examples](Web-API-Element-requestFullscreen--3504e4d927.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/exitFullscreen)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/exitFullscreen)

## See also

- [Fullscreen API](Web-API-Fullscreen_API--d7f5a06dc0.md)
- [Guide to the Fullscreen API](Web-API-Fullscreen_API-Guide--435a2c4677.md)
- [Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md)
- [Document.fullscreenElement](Web-API-Document-fullscreenElement--0e4792070c.md)
- [:fullscreen](../web-css/Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md) and [::backdrop](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)
- The [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) [`allowfullscreen`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)
  attribute

---
title: MDN — EyeDropper API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b69380f22ad493484d6e42a75b6b2b62fe5250c9314bb6c202098819d6a532dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 340
upstream_status:
- experimental
---

# MDN — EyeDropper API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EyeDropper: open() method](Web-API-EyeDropper-open--de0d864d71.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eyedropper_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eyedropper_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.EyeDropper`

## Reference text

*[secure context required]*[MDN DefaultAPISidebar — EyeDropper API](https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper_API)

The **EyeDropper API** provides a mechanism for creating an eyedropper tool. Using this tool, users can sample colors from their screens, including outside of the browser window.

## Concept

Creative applications often allow users to sample colors from drawings or shapes in the application to reuse. Web applications can use the **EyeDropper API** to provide a similar eyedropper mode, provided by the browser.

Using the API, a web application can start the eyedropper mode. Once started, the cursor changes to indicate to the user that the mode is active. The user can then either select a color from anywhere on the screen, or dismiss the eyedropper mode by pressing <kbd>Escape</kbd>.

## Security and privacy measures

To prevent malicious websites from getting pixel data from a user's screen without them realizing, the **EyeDropper API** implements the following measures:

- The API doesn't let the eyedropper mode start without user intent. The [EyeDropper.open()](Web-API-EyeDropper-open--de0d864d71.md) method can only be called in response to a user action (such as a button click).
- No pixel information can be retrieved without user intent. The promise returned by [EyeDropper.open()](Web-API-EyeDropper-open--de0d864d71.md) only resolves to a color value in response to a user action (clicking on a pixel). So the eyedropper cannot be used in the background without the user noticing it.
- To help users notice the eyedropper mode more easily, it is made obvious by browsers. The normal mouse cursor disappears after a short delay and a magnifying glass appears instead. There is also a delay between when the eyedropper mode starts and when the user can select a pixel to ensure the user has had time to see the magnifying glass.
- Users are also able to cancel the eyedropper mode at any time (by pressing the <kbd>Escape</kbd> key).

## Interfaces

- [EyeDropper](https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper) *[experimental]*
  - : The **`EyeDropper`** interface represents an instance of an eyedropper tool that can be opened and used by the user to select colors from the screen.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EyeDropper_API)

## See also

- [Picking colors of any pixel on the screen with the EyeDropper API](https://developer.chrome.com/docs/capabilities/web-apis/eyedropper)
- [The EyeDropper API W3C/SMPTE Joint Workshop](https://www.w3.org/2021/03/media-production-workshop/talks/patrick-brosset-eyedropper-api.html)

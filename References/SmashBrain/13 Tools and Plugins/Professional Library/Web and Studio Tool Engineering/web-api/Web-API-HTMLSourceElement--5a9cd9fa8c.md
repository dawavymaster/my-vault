---
title: MDN — HTMLSourceElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bf27a9e5f5e13448b7d72c95eee214ada6befca878a614e9e257f8d19fb46bdc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 345
---

# MDN — HTMLSourceElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<picture>` HTML picture element](../web-html/Web-HTML-Reference-Elements-picture--c421fc8c64.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlsourceelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlsourceelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLSourceElement`

## Reference text

The **`HTMLSourceElement`** interface provides special properties (beyond the regular [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) object interface it also has available to it by inheritance) for manipulating [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLSourceElement.height](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement/height)
  - : A number that reflects the [`height`](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) HTML attribute, indicating the height of the image resource in CSS pixels. The property has a meaning only if the parent of the current [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element is a [picture](../web-html/Web-HTML-Reference-Elements-picture--c421fc8c64.md) element.
- [HTMLSourceElement.media](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement/media)
  - : A string reflecting the [`media`](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) HTML attribute, containing the intended type of the media resource.
- [HTMLSourceElement.sizes](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement/sizes)
  - : A string representing image sizes between breakpoints
- [HTMLSourceElement.src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement/src)
  - : A string reflecting the [`src`](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) HTML attribute, containing the URL for the media resource. The [HTMLSourceElement.src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement/src) property has a meaning only when the associated [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element is nested in a media element that is a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) or an [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element. It has no meaning and is ignored when it is nested in a [picture](../web-html/Web-HTML-Reference-Elements-picture--c421fc8c64.md) element.

    > [!NOTE]
    > If the `src` property is updated (along with any siblings), the parent [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md)'s `load` method should be called when done, since `<source>` elements are not re-scanned automatically.

- [HTMLSourceElement.srcset](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement/srcset)
  - : A string reflecting the [`srcset`](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) HTML attribute, containing a list of candidate images, separated by a comma (`',', U+002C COMMA`). A candidate image is a URL followed by a `'w'` with the width of the images, or an `'x'` followed by the pixel density.
- [HTMLSourceElement.type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement/type)
  - : A string reflecting the [`type`](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) HTML attribute, containing the type of the media resource.
- [HTMLSourceElement.width](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement/width)
  - : A number that reflects the [`width`](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) HTML attribute, indicating the width of the image resource in CSS pixels. The property has a meaning only if the parent of the current [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element is a [picture](../web-html/Web-HTML-Reference-Elements-picture--c421fc8c64.md) element.

## Instance methods

_No specific method; inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSourceElement)

## See also

- The HTML element implementing this interface: [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md).
- The HTML DOM APIs of the elements that can contain a [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) element: [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md), [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md), [HTMLPictureElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLPictureElement).

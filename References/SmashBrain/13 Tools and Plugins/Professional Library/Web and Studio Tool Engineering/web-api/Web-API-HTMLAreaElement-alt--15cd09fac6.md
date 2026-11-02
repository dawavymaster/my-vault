---
title: 'MDN — HTMLAreaElement: alt property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/alt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6db95d825910efc48f63d64dd9219128e4371d80f873a0d4ef11814f3a4d8dcc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 193
---

# MDN — HTMLAreaElement: alt property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [`<area>` HTML image map area element](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) · [`<map>` HTML image map element](../web-html/Web-HTML-Reference-Elements-map--a82af7414c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/alt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlareaelement/alt/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlareaelement/alt/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLAreaElement.alt`

## Reference text

The **`alt`** property of the [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md) interface specifies the text of the hyperlink, defining the textual label for an image map's link. It reflects the [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) element's [`alt`](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) attribute.

The `alt` value must be text that, when presented with the `alt` text of the other `<area>` hyperlinks within the same [map](../web-html/Web-HTML-Reference-Elements-map--a82af7414c.md), along with the `alt` text of the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) itself, provides the user with the same kind of choice as the hyperlink would when used without its text but with its shape applied to the image.

If the [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) is a link (contains an [href](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/href) property), the `alt` property value should be a non-empty string giving the label for the link that would be appropriate if the image were unavailable. The `alt` attribute for a link `<area>` can only be empty if there is another `<area>` element in the same `<map>` that points to the same resource and has a non-blank `alt` attribute.

## Value

A string.

## Examples

```js
const areaElement = document.getElementById("imageArea");
console.log(areaElement.alt);
areaElement.alt = "A much better link description";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/alt)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/alt)

## See also

- [HTMLImageElement.alt](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/alt)
- [HTMLInputElement.alt](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/alt)
- [HTMLMapElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMapElement)
- [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md)
- [map](../web-html/Web-HTML-Reference-Elements-map--a82af7414c.md)
- [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)
- [Good alt text, bad alt text — Making your content perceivable](https://www.wcag.com/blog/good-alt-text-bad-alt-text-making-your-content-perceivable/) on WCAG.com (2021)
- [An alt decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/) on W3C Web Accessibility Initiative (WAI)

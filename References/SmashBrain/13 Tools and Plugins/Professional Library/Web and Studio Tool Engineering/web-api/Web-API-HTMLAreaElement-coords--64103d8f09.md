---
title: 'MDN — HTMLAreaElement: coords property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/coords
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a0d3cebd1654a9bc70fd51ba4faadece5d74096f668818651245dc198bb024ae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
---

# MDN — HTMLAreaElement: coords property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md) · [HTMLAreaElement: alt property](Web-API-HTMLAreaElement-alt--15cd09fac6.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [`<area>` HTML image map area element](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) · [`<map>` HTML image map element](../web-html/Web-HTML-Reference-Elements-map--a82af7414c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/coords) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlareaelement/coords/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlareaelement/coords/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLAreaElement.coords`

## Reference text

The **`coords`** property of the [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md) interface specifies the coordinates of the element's shape as a list of floating-point numbers. It reflects the [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) element's [`coords`](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) attribute.

If the `shape` is `rect`, the shape is a rectangle and the string value's four comma separated numbers specify the coordinates of the top-left and bottom-right corners of the rectangle. For example, `0,0,200,20` defines the coordinates as `0,0`, which is the top-left of the image map, and `200,20`, which is 200px from the left and 20px from the top of the top-left corner of the image map.

If the `shape` is `circle`, the three comma-separated numbers represent the x and y coordinates of the circle's center and the radius.

If the shape is `poly`, the string consists of at least 6 comma-separated numbers representing at least 3 pairs of coordinates that define the vertices of the polygon.

For all coordinates, the origin is the top-left corner of the [map](../web-html/Web-HTML-Reference-Elements-map--a82af7414c.md) element's image.

## Value

A string; composed of a comma separated series of numbers.

## Examples

```js
const areaElement = document.getElementById("circleArea");
console.log(areaElement.coords);
areaElement.coords = "25,25,25";
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/coords)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/coords)

## See also

- [HTMLAreaElement.shape](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/shape)
- [HTMLAreaElement.alt](Web-API-HTMLAreaElement-alt--15cd09fac6.md)
- [HTMLMapElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMapElement)
- [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md)
- [map](../web-html/Web-HTML-Reference-Elements-map--a82af7414c.md)
- [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)

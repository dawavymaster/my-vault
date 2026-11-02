---
title: 'MDN — HTMLImageElement: isMap property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/isMap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6623c562c12fbaf693e8fbdde20dde215796a1c3c10861c3a9fab45ce185b1b7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
---

# MDN — HTMLImageElement: isMap property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [Add a hitmap on top of an image](../web-html/Web-HTML-How_to-Add_a_hit_map_on_top_of_an_image--240622f884.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/isMap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/ismap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/ismap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLImageElement.isMap`

## Reference text

The **`isMap`** property of the [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) interface indicates that the image is part of a [server-side map](https://en.wikipedia.org/wiki/Image_map#Server-side). If so, the coordinates where the user clicked on the image are sent to the server. It reflects the `<img>` element's [`ismap`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) content attribute. This attribute is allowed only if the `<img>` element is a descendant of an [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element with a valid [`href`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) attribute.

> [!NOTE]
> For accessibility reasons, you should generally avoid using server-side image maps, as they require the use of a mouse. Use a [client-side image map](../web-html/Web-HTML-How_to-Add_a_hit_map_on_top_of_an_image--240622f884.md) instead.

## Value

A Boolean value which is `true` if the image is being used for a server-side image map; otherwise, the value is `false`.

## Usage notes

When an image marked as being part of a server-side image map is clicked, the browser constructs the string "?x,y", where x and y indicate the coordinates at which the mouse was clicked as offsets from the top-left corner of the image, specified in CSS pixels.

The browser then fetches that URL from the server and displays or downloads it depending on the value of the [`download`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) attribute.

Unlike server-side image maps, client-side image maps don't cause the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element to adopt interactive content mode.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/isMap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/isMap)

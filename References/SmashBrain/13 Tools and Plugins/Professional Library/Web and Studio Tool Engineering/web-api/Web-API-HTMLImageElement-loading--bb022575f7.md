---
title: 'MDN — HTMLImageElement: loading property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/loading
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a9f39a85bf985a74fe18a3b59f0137176d02640b948a0cc4d1694d1db478cd8e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — HTMLImageElement: loading property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web performance](../learn_web_development/Learn_web_development-Extensions-Performance--3ab51ed9e5.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) · [Lazy loading](../web-performance/Web-Performance-Guides-Lazy_loading--8a97483dd4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/loading) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/loading/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/loading/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLImageElement.loading`

## Reference text

The **`loading`** property of the [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) interface provides a hint to the browser on how to handle the loading of the image which is currently outside the window's [visual viewport](https://developer.mozilla.org/en-US/docs/Glossary/visual%20viewport). This helps to optimize the loading of the document's contents by postponing loading the image until it's expected to be needed, rather than immediately during the initial page load. It reflects the `<img>` element's [`loading`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) content attribute.

## Value

A string whose value is one of `eager` or `lazy`. For their meanings, see the HTML [`<img>`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) reference.

## Examples

### Basic usage

The `addImageToList()` function shown below adds a photo thumbnail to a list of items, using lazy-loading to avoid loading the image from the network until it's actually needed.

```js
function addImageToList(url) {
  const list = document.querySelector("div.photo-list");

  const newItem = document.createElement("div");
  newItem.className = "photo-item";

  const newImg = document.createElement("img");
  newImg.loading = "lazy";
  newImg.width = 320;
  newImg.height = 240;
  newImg.src = url;

  newItem.appendChild(newImg);
  list.appendChild(newItem);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/loading)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/loading)

## See also

- The [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element
- [Web performance](../learn_web_development/Learn_web_development-Extensions-Performance--3ab51ed9e5.md) in the MDN Learning Area
- [Lazy loading](../web-performance/Web-Performance-Guides-Lazy_loading--8a97483dd4.md) in the MDN web performance guide

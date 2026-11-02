---
title: MDN — HTMLImageElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 409b6dd0331ca55f2a9e24fbff97f25aefcdd6e50c955142cb0310af9317702f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1369
---

# MDN — HTMLImageElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLImageElement: Image() constructor](Web-API-HTMLImageElement-Image--199e740a34.md) · [HTMLImageElement: complete property](Web-API-HTMLImageElement-complete--0df61d776f.md) · [HTMLImageElement: currentSrc property](Web-API-HTMLImageElement-currentSrc--b98a808c45.md) · [HTMLImageElement: decode() method](Web-API-HTMLImageElement-decode--e3b760430d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlimageelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLImageElement`

## Reference text

The **`HTMLImageElement`** interface represents an HTML [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element, providing the properties and methods used to manipulate image elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement)

## Constructor

- [Image()](Web-API-HTMLImageElement-Image--199e740a34.md)
  - : The `Image()` constructor creates and returns a new `HTMLImageElement` object representing an HTML [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element which is not attached to any DOM tree. It accepts optional width and height parameters. When called without parameters, `new Image()` is equivalent to calling [document.createElement('img')](Web-API-Document-createElement--9564d3a467.md).

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLImageElement.alt](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/alt)
  - : A string that reflects the [`alt`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) HTML attribute, thus indicating the alternate fallback content to be displayed if the image has not been loaded.
- [HTMLImageElement.attributionSrc](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/attributionSrc) *[secure context required]* *[deprecated]* [Upstream template: non-standard_inline]
  - : Gets and sets the [`attributionsrc`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute on an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element programmatically, reflecting the value of that attribute. `attributionsrc` specifies that you want the browser to send an [Attribution-Reporting-Eligible](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Eligible) header along with the image request. On the server-side this is used to trigger sending an [Attribution-Reporting-Register-Source](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Source) or [Attribution-Reporting-Register-Trigger](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Attribution-Reporting-Register-Trigger) header in the response, to register an image-based [attribution source](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API/Registering_sources#html-based_event_sources) or [attribution trigger](https://developer.mozilla.org/en-US/docs/Web/API/Attribution_Reporting_API/Registering_triggers#html-based_attribution_triggers), respectively.
- [HTMLImageElement.complete](Web-API-HTMLImageElement-complete--0df61d776f.md) *[read-only]*
  - : Returns a boolean value that is `true` if the browser has finished fetching the image, whether successful or not. That means this value is also `true` if the image has no [src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/src) value indicating an image to load.
- [HTMLImageElement.crossOrigin](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/crossOrigin)
  - : A string specifying the CORS setting for this image element. See [CORS settings attributes](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) for further details. This may be `null` if CORS is not used.
- [HTMLImageElement.currentSrc](Web-API-HTMLImageElement-currentSrc--b98a808c45.md) *[read-only]*
  - : Returns a string representing the URL from which the currently displayed image was loaded. This may change as the image is adjusted due to changing conditions, as directed by any [media queries](../web-css/Web-CSS-Guides-Media_queries--5f79203313.md) which are in place.
- [HTMLImageElement.decoding](Web-API-HTMLImageElement-decoding--efc598df5e.md)
  - : An optional string representing a hint given to the browser on how it should decode the image. If this value is provided, it must be one of the possible permitted values: `sync` to decode the image synchronously, `async` to decode it asynchronously, or `auto` to indicate no preference (which is the default). Read the [decoding](Web-API-HTMLImageElement-decoding--efc598df5e.md) page for details on the implications of this property's values.
- [HTMLImageElement.fetchPriority](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/fetchPriority)
  - : An optional string representing a hint given to the browser on how it should prioritize fetching of the image relative to other images. If this value is provided, it must be one of the possible permitted values: `high` to fetch at a high priority, `low` to fetch at a low priority, or `auto` to indicate no preference (which is the default).
- [HTMLImageElement.height](Web-API-HTMLImageElement-height--6c6746e2c5.md)
  - : An integer value that reflects the [`height`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) HTML attribute, indicating the rendered height of the image in CSS pixels.
- [HTMLImageElement.isMap](Web-API-HTMLImageElement-isMap--a7c3f162cd.md)
  - : A boolean value that reflects the [`ismap`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) HTML attribute, indicating that the image is part of a server-side image map. This is different from a client-side image map, specified using an `<img>` element and a corresponding [map](../web-html/Web-HTML-Reference-Elements-map--a82af7414c.md) which contains [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) elements indicating the clickable areas in the image. The image _must_ be contained within an [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element; see the `ismap` page for details.
- [HTMLImageElement.loading](Web-API-HTMLImageElement-loading--bb022575f7.md)
  - : A string indicating whether the browser should load the image immediately (`eager`) or when it is needed (`lazy`).
- [HTMLImageElement.naturalHeight](Web-API-HTMLImageElement-naturalHeight--2d7edefffc.md) *[read-only]*
  - : Returns an integer value representing the intrinsic height of the image in CSS pixels, if it is available; else, it shows `0`. This is the height the image would be if it were rendered at its natural full size.
- [HTMLImageElement.naturalWidth](Web-API-HTMLImageElement-naturalWidth--f009ebea42.md) *[read-only]*
  - : An integer value representing the intrinsic width of the image in CSS pixels, if it is available; otherwise, it will show `0`. This is the width the image would be if it were rendered at its natural full size.
- [HTMLImageElement.referrerPolicy](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/referrerPolicy)
  - : A string that reflects the [`referrerpolicy`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) HTML attribute, which tells the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) how to decide which referrer to use in order to fetch the image. Read this article for details on the possible values of this string.
- [HTMLImageElement.sizes](Web-API-HTMLImageElement-sizes--ce4723257e.md)
  - : A string reflecting the [`sizes`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) HTML attribute. This string specifies a list of comma-separated conditional sizes for the image; that is, for a given viewport size, a particular image size is to be used. Read the documentation on the [sizes](Web-API-HTMLImageElement-sizes--ce4723257e.md) page for details on the format of this string.
- [HTMLImageElement.src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/src)
  - : A string that reflects the [`src`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) HTML attribute, which contains the full URL of the image including base URI. You can load a different image into the element by changing the URL in the `src` attribute.
- [HTMLImageElement.srcset](Web-API-HTMLImageElement-srcset--4ed8d6beac.md)
  - : A string reflecting the [`srcset`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) HTML attribute. This specifies a list of candidate images, separated by commas (`',', U+002C COMMA`). Each candidate image is a URL followed by a space, followed by a specially-formatted string indicating the size of the image. The size may be specified either the width or a size multiple. Read the [srcset](Web-API-HTMLImageElement-srcset--4ed8d6beac.md) page for specifics on the format of the size substring.
- [HTMLImageElement.useMap](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/useMap)
  - : A string reflecting the [`usemap`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) HTML attribute, containing the page-local URL of the [map](../web-html/Web-HTML-Reference-Elements-map--a82af7414c.md) element describing the image map to use. The page-local URL is a pound (hash) symbol (`#`) followed by the `name` of the `<map>` element, such as `#my-map-element`. The `<map>` in turn contains [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) elements indicating the clickable areas in the image.
- [HTMLImageElement.width](Web-API-HTMLImageElement-width--a9c3446ef3.md)
  - : An integer value that reflects the [`width`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) HTML attribute, indicating the rendered width of the image in CSS pixels.
- [HTMLImageElement.x](Web-API-HTMLImageElement-x--aaec04d123.md) *[read-only]*
  - : An integer indicating the horizontal offset of the left border edge of the image's CSS layout box relative to the origin of the [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element's containing block.
- [HTMLImageElement.y](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/y) *[read-only]*
  - : The integer vertical offset of the top border edge of the image's CSS layout box relative to the origin of the [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element's containing block.

## Obsolete properties

- [HTMLImageElement.align](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/align) *[deprecated]*
  - : A string indicating the alignment of the image with respect to the surrounding context. The possible values are `"left"`, `"right"`, `"justify"`, and `"center"`. This is obsolete; you should instead use CSS (such as [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md), which works with images despite its name) to specify the alignment.
- [HTMLImageElement.border](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/border) *[deprecated]*
  - : A string which defines the width of the border surrounding the image. This is deprecated; use the CSS [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md) property instead.
- [HTMLImageElement.hspace](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/hspace) *[deprecated]*
  - : An integer value which specifies the amount of space (in pixels) to leave empty on the left and right sides of the image.
- [HTMLImageElement.longDesc](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/longDesc) *[deprecated]*
  - : A string specifying the URL at which a long description of the image's contents may be found. This is used to turn the image into a hyperlink automatically. Modern HTML should instead place an `<img>` inside an [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element defining the hyperlink.
- [HTMLImageElement.name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/name) *[deprecated]*
  - : A string representing the name of the element.
- [HTMLImageElement.vspace](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/vspace) *[deprecated]*
  - : An integer value specifying the amount of empty space, in pixels, to leave above and below the image.

## Instance methods

_Inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLImageElement.decode()](Web-API-HTMLImageElement-decode--e3b760430d.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the image is decoded and it's safe to append the image to the DOM. This prevents rendering of the next frame from having to pause to decode the image, as would happen if an undecoded image were added to the DOM.

## Errors

If an error occurs while trying to load or render the image, and an `onerror` event handler has been configured to handle the [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/error_event) event, that event handler will get called. This can happen in a number of situations, including:

- The [`src`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute is empty or `null`.
- The specified `src` URL is the same as the URL of the page the user is currently on.
- The specified image is corrupted in some way that prevents it from being loaded.
- The specified image's metadata is corrupted in such a way that it's impossible to retrieve its dimensions, and no dimensions were specified in the `<img>` element's attributes.
- The specified image is in a format not supported by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent).

## Examples

### Creating and inserting an image element

```js
const img1 = new Image(); // Image constructor
img1.src = "image1.png";
img1.alt = "alt";
document.body.appendChild(img1);

const img2 = document.createElement("img"); // Use DOM HTMLImageElement
img2.src = "image2.jpg";
img2.alt = "alt text";
document.body.appendChild(img2);

// using first image in the document
alert(document.images[0].src);
```

### Getting width and height

The following example shows the use of the `height` and `width` properties alongside images of varying dimensions:

```html
<p>
  Image 1: no height, width, or style
  <img id="image1" src="https://www.mozilla.org/images/mozilla-banner.gif" />
</p>

<p>
  Image 2: height="50", width="500", but no style
  <img
    id="image2"
    src="https://www.mozilla.org/images/mozilla-banner.gif"
    height="50"
    width="500" />
</p>

<p>
  Image 3: no height, width, but style="height: 50px; width: 500px;"
  <img
    id="image3"
    src="https://www.mozilla.org/images/mozilla-banner.gif"
    style="height: 50px; width: 500px;" />
</p>

<div id="output"></div>
```

```js
const arrImages = [
  document.getElementById("image1"),
  document.getElementById("image2"),
  document.getElementById("image3"),
];

const objOutput = document.getElementById("output");
let strHtml = "<ul>";

for (let i = 0; i < arrImages.length; i++) {
  const img = arrImages[i];
  strHtml += `<li>image${i + 1}: height=${img.height}, width=${img.width}, style.height=${img.style.height}, style.width=${img.style.width}</li>`;
}

strHtml += "</ul>";

objOutput.innerHTML = strHtml;
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement)

## See also

- The HTML element implementing this interface: [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)

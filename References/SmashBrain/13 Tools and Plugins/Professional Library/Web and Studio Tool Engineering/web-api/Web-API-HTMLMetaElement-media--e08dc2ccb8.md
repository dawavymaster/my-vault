---
title: 'MDN — HTMLMetaElement: media property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/media
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6486b1058b3fe0eb63e9af2dcb96d71e23f5acb962194b7c513f9f54f49d4d22
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — HTMLMetaElement: media property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [`<meta>` HTML metadata element](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta name>` HTML attribute](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/media) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmetaelement/media/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmetaelement/media/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLMetaElement.media`

## Reference text

The **`HTMLMetaElement.media`** property enables specifying the media for `theme-color` metadata.

The `theme-color` property enables setting the color of the browser's toolbar or UI in browsers and operating systems that support this property.
The `media` property enables setting different theme colors for different `media` values.

## Value

A string.

## Examples

### Setting the theme color for dark mode

The following example creates a new `<meta>` element with a `name` attribute set to [`theme-color`](../web-html/Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md).
The `content` attribute is set to `#3c790a`, the `media` attribute is set to `prefers-color-scheme: dark`, and the element is appended to the document `<head>`.
When a user has specified a dark mode in their operating system, the `media` property can be used to set a different `theme-color`:

```js
const meta = document.createElement("meta");
meta.name = "theme-color";
meta.content = "#3c790a";
meta.media = "(prefers-color-scheme: dark)";
document.head.appendChild(meta);
```

### Setting theme colors by device size

Most meta properties can be used only once. However, `theme-color` can be used multiple times if unique `media` values are provided.

This example adds two meta elements with a `theme-color`; one for all devices and another for small screens.
The order of matching the `media` query matters, so the more specific query should be added later in the document, as shown below:

```js
// Add a theme-color for all devices
const meta1 = document.createElement("meta");
meta1.name = "theme-color";
meta1.content = "white";
document.head.appendChild(meta1);

// Add a theme-color for small devices
const meta2 = document.createElement("meta");
meta2.name = "theme-color";
meta2.media = "(width <= 600px)";
meta2.content = "black";
document.head.appendChild(meta2);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/media)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMetaElement/media)

## See also

- [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md)
- [Possible values for media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)

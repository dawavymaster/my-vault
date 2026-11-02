---
title: MDN — download
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/download
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9904b31e6229cfff100ece6f45588612206105e1639fcdec0c74bce901a1c463
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 399
---

# MDN — download

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob: type property](../web-api/Web-API-Blob-type--050c82230b.md) · [URL: pathname property](../web-api/Web-API-URL-pathname--dde869973e.md) · [Content-Disposition header](../web-http/Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) · [Content-Type header](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) · [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) · [<a>](Web-SVG-Reference-Element-a--808a2fe716.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/download) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/download/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/download/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.a.download`

## Reference text

The **`download`** attribute instructs browsers to download a [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL) instead of navigating to it, so the user will be prompted to save it as a local file.

You can use this attribute with the following SVG elements:

- [a](Web-SVG-Reference-Element-a--808a2fe716.md)

## Value

The `download` attribute can take an optional string value:

- Without a value (boolean form), the browser will suggest a filename and extension for the download, which may be derived from the following sources:
  - The [Content-Disposition](../web-http/Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) HTTP header
  - The final segment in the URL [path](../web-api/Web-API-URL-pathname--dde869973e.md)
  - The [media type](https://developer.mozilla.org/en-US/docs/Glossary/MIME_type) (from the [Content-Type](../web-http/Web-HTTP-Reference-Headers-Content-Type--a54bfbf41d.md) header, the start of a [`data:` URL](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md), or [Blob.type](../web-api/Web-API-Blob-type--050c82230b.md) for a [`blob:` URL](../web-uri/Web-URI-Reference-Schemes-blob--d410b600bf.md))
- With a string value, the browser will use that string as a suggested filename when downloading. `/` and `\` characters are converted to underscores (`_`). Filesystems may forbid other characters in filenames, so browsers will adjust the suggested name if necessary.

## Description

The `download` attribute works for only [same-origin URLs](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) or for the `blob:` and `data:` schemes.

The download behavior varies by browser, user settings, and other factors. The user may be prompted before the download starts, and the file may be saved and/or opened automatically, either in an external application or in the browser itself.

If the [Content-Disposition](../web-http/Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) header conflicts with the `download` attribute, the resulting behavior depends on the header:

- If the header specifies a filename, it takes priority over the filename specified in the `download` attribute.
- If the header specifies a disposition of `inline`, Chrome and Firefox prioritize the `download` attribute and treat the resource as a download.

## Examples

### Demonstrating the effect of `download`

This example shows the effect of adding the `download` attribute to an SVG link.

```css hidden live-sample___download-effect
html,
body {
  height: 100%;
}

svg {
  height: 100px;
}
```

#### HTML

In this example, we present two very similar SVG links that point to the same [`data:` URL](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md), which encodes a red heart-shaped image. The first one _doesn't_ include the `download` attribute and has the link text "Display my image". The second one includes the `download` attribute and has the link text "Download my image".

```html live-sample___download-effect
<svg viewBox="0 0 160 40" xmlns="http://www.w3.org/2000/svg">
  <a
    href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M50 85 C20 55 5 35 5 22 C5 8 15 0 28 0 C36 0 44 5 50 14 C56 5 64 0 72 0 C85 0 95 8 95 22 C95 35 80 55 50 85Z' fill='%23e03'/%3E%3C/svg%3E">
    <text x="10" y="25">Display my image</text>
  </a>
</svg>

<hr />

<svg viewBox="0 0 160 40" xmlns="http://www.w3.org/2000/svg">
  <a
    href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M50 85 C20 55 5 35 5 22 C5 8 15 0 28 0 C36 0 44 5 50 14 C56 5 64 0 72 0 C85 0 95 8 95 22 C95 35 80 55 50 85Z' fill='%23e03'/%3E%3C/svg%3E"
    download="heart.svg">
    <text x="10" y="25">Download my image</text>
  </a>
</svg>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/download)

Click the two links to see the difference in effect. The first navigates to the linked image and displays it in the embedded document. The second triggers the image to be downloaded.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/download)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/download)

## See also

- [a](Web-SVG-Reference-Element-a--808a2fe716.md)
- [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md)
- [SVGAElement.download](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/download)

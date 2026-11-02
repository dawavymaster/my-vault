---
title: 'MDN — blob: URLs'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/blob
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: abd7c17c155ed492271b7ddeb0f4722553977b9ae83bd60aba9e879aaa590041
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 637
---

# MDN — blob: URLs

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](../web-api/Web-API-Blob--ebae84163e.md) · [Using files from web applications](../web-api/Web-API-File_API-Using_files_from_web_applications--86739960b7.md) · [HTMLMediaElement: srcObject property](../web-api/Web-API-HTMLMediaElement-srcObject--9aec70883e.md) · [MediaSource](../web-api/Web-API-MediaSource--4eaee48aa6.md) · [MediaStream](../web-api/Web-API-MediaStream--61019d13ad.md) · [URL: createObjectURL() static method](../web-api/Web-API-URL-createObjectURL_static--a6930fe5f6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/blob) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/schemes/blob/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/schemes/blob/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `uri-scheme`
- browser-compat: `api.URL.createObjectURL_static`
- spec-urls: `https://w3c.github.io/FileAPI/#url`

## Reference text

**Blob (or object) URLs**, URLs prefixed with the `blob:` scheme, enable integration of [Blob](../web-api/Web-API-Blob--ebae84163e.md)s and [MediaSource](../web-api/Web-API-MediaSource--4eaee48aa6.md)s with other APIs that are only designed to be used with URLs, such as the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element. Blob URLs can also be used to navigate to as well as to trigger downloads of locally generated data. They are designed as opaque identifiers (that is, you shouldn't be handwriting them) and should be managed with the [URL.createObjectURL()](../web-api/Web-API-URL-createObjectURL_static--a6930fe5f6.md) and [URL.revokeObjectURL()](../web-api/Web-API-URL-revokeObjectURL_static--6f84ed1d23.md) functions.

Blob URLs are similar to [data URLs](Web-URI-Reference-Schemes-data--70936cbe8a.md), because they both allow representing in-memory resources as URLs; the difference is that data URLs embed resources in themselves and have severe size limitations, whereas blob URLs require a backing `Blob` or `MediaSource` and can represent larger resources.

## Syntax

```url
blob:<origin>/<uuid>
```

- `blob:`
  - : The scheme of the URL.
- `<origin>`
  - : The [origin](../web-api/Web-API-URL-origin--416bc30485.md) of the creator of this URL. If the creator's origin is opaque, then this part is implementation-defined.
- `<uuid>`
  - : A [UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID).

## Usage notes

### Memory management

Each time you call `createObjectURL()`, a new object URL is created, even if you've already created one for the same object. Each of these must be released by calling [URL.revokeObjectURL()](../web-api/Web-API-URL-revokeObjectURL_static--6f84ed1d23.md) when you no longer need them. As long as there's one object URL active, the underlying object cannot be garbage-collected and may cause memory leaks.

Browsers will release object URLs automatically when the document is unloaded; however, for optimal performance and memory usage, if there are safe times when you can explicitly unload them, you should do so.

However, avoid freeing the object URL too early. One common anti-pattern is the following:

```js example-bad
const url = URL.createObjectURL(blob);
img.src = url;
img.addEventListener("load", () => {
  URL.revokeObjectURL(url);
});
document.body.appendChild(img);
```

Revoking the blob URL immediately after the image gets rendered would make the image unusable for user interactions (such as right-clicking to save the image or opening it in a new tab). For long-lived applications, you should revoke object URLs only when the resource is no longer accessible by the user (such as when the image is removed from the DOM).

### Storage partitioning

Access to resources via blob URLs are subject to the same restrictions as all other storage mechanisms, i.e., [state partitioning](../web-privacy/Web-Privacy-Guides-State_Partitioning--0a27eccc67.md). Blob URLs have an associated creator origin (which is stored in the URL itself) and can only be fetched from environments where the storage key matches that of the creator environment. Blob URL _navigations_ are not subject to this restriction, although browsers may enforce privacy measures such as [`noopener`](../web-html/Web-HTML-Reference-Attributes-rel-noopener--ce181b0302.md) for cross-site navigations to a blob URL.

### Using object URLs for media streams

In older versions of the Media Source specification, attaching a stream to a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element required creating an object URL for the [MediaStream](../web-api/Web-API-MediaStream--61019d13ad.md). This is no longer necessary, and browsers are removing support for doing this.

> [!WARNING]
> If you still have code that relies on `createObjectURL()` to attach streams to media elements, you need to update your code to set [srcObject](../web-api/Web-API-HTMLMediaElement-srcObject--9aec70883e.md) to the `MediaStream` directly.

### Fetching with the Range header

Blob URLs support fetching with the [`Range`](../web-http/Web-HTTP-Reference-Headers-Range--12573fa401.md) header to request partial content. This is particularly useful when working with large blobs, allowing you to fetch only the necessary parts of the blob instead of the entire content. For an example, see [fetching a range from a blob URL](../web-http/Web-HTTP-Reference-Headers-Range--12573fa401.md).

## Examples

### Valid blob URLs

```url
blob:https://example.org/40a5fb5a-d56d-4a33-b4e2-0acf6a8e5f64
```

### Creating blob URLs

In this example, we first create a [Blob](../web-api/Web-API-Blob--ebae84163e.md) from a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), create a blob URL to it, and finally attach the URL to an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element.

```js
const canvas = document.querySelector("canvas");
canvas.toBlob((blob) => {
  const img = document.createElement("img");
  img.src = URL.createObjectURL(blob);
  document.body.appendChild(img);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/blob)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Schemes/blob)

## See also

- [Using files from web applications](../web-api/Web-API-File_API-Using_files_from_web_applications--86739960b7.md)
- [Using object URLs to display images](../web-api/Web-API-File_API-Using_files_from_web_applications--86739960b7.md)
- [URL.createObjectURL()](../web-api/Web-API-URL-createObjectURL_static--a6930fe5f6.md)
- [URL.revokeObjectURL()](../web-api/Web-API-URL-revokeObjectURL_static--6f84ed1d23.md)
- [IANA list of URI schemes](https://www.iana.org/assignments/uri-schemes)

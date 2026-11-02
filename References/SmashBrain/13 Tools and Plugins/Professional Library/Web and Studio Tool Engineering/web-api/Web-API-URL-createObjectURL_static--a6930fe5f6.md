---
title: 'MDN — URL: createObjectURL() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/URL/createObjectURL_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 279c69a598ec970187fd00dc5abb95d646dfdac1a1bb375bc01f477016e3354e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — URL: createObjectURL() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [File](Web-API-File--8e419181af.md) · [Using files from web applications](Web-API-File_API-Using_files_from_web_applications--86739960b7.md) · [HTMLMediaElement: srcObject property](Web-API-HTMLMediaElement-srcObject--9aec70883e.md) · [MediaSource](Web-API-MediaSource--4eaee48aa6.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/URL/createObjectURL_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/url/createobjecturl_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/url/createobjecturl_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.URL.createObjectURL_static`

## Reference text

*[worker availability: see upstream page]*

The **`createObjectURL()`** static method of the [URL](Web-API-URL--0c7990c7b3.md) interface
creates a string containing a [blob URL](../web-uri/Web-URI-Reference-Schemes-blob--d410b600bf.md) pointing to the object given in the parameter.

For more information, see [blob URLs](../web-uri/Web-URI-Reference-Schemes-blob--d410b600bf.md).

To release an object URL, call [revokeObjectURL()](Web-API-URL-revokeObjectURL_static--6f84ed1d23.md).

> [!NOTE]
> This feature is _not_ available in [Service Workers](Web-API-Service_Worker_API--dd1581f80f.md) due to its
> potential to create memory leaks.

## Syntax

```js-nolint
URL.createObjectURL(object)
```

### Parameters

- `object`
  - : A [Blob](Web-API-Blob--ebae84163e.md) (such as a [File](Web-API-File--8e419181af.md)) or [MediaSource](Web-API-MediaSource--4eaee48aa6.md) object to
    create an object URL for.

### Return value

A string containing an object URL that can be used to reference the
contents of the specified source `object`.

## Examples

See [Using object URLs to display images](Web-API-File_API-Using_files_from_web_applications--86739960b7.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL/createObjectURL_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL/createObjectURL_static)

## See also

- [Blob URLs](../web-uri/Web-URI-Reference-Schemes-blob--d410b600bf.md)
- [Using files from web applications](Web-API-File_API-Using_files_from_web_applications--86739960b7.md)
- [Using object URLs to display images](Web-API-File_API-Using_files_from_web_applications--86739960b7.md)
- [URL.revokeObjectURL()](Web-API-URL-revokeObjectURL_static--6f84ed1d23.md)
- [HTMLMediaElement.srcObject](Web-API-HTMLMediaElement-srcObject--9aec70883e.md)
- [FileReader.readAsDataURL()](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readAsDataURL)

---
title: 'MDN — URL: revokeObjectURL() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/URL/revokeObjectURL_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa241fee1e515daef48fe3e58b2d588a61af2c5e76a3bb613cc9f869771ceb51
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — URL: revokeObjectURL() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [Using files from web applications](Web-API-File_API-Using_files_from_web_applications--86739960b7.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [URL](Web-API-URL--0c7990c7b3.md) · [URL: createObjectURL() static method](Web-API-URL-createObjectURL_static--a6930fe5f6.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/URL/revokeObjectURL_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/url/revokeobjecturl_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/url/revokeobjecturl_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.URL.revokeObjectURL_static`

## Reference text

*[worker availability: see upstream page]*

The **`revokeObjectURL()`** static method of the [URL](Web-API-URL--0c7990c7b3.md) interface
releases an existing object URL which was previously created by calling
[URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md).

For more information, see [blob URLs](../web-uri/Web-URI-Reference-Schemes-blob--d410b600bf.md).

Call this method when you've finished
using an object URL to let the browser know not to keep the reference to the file any
longer.

If the `objectURL` argument passed is not a currently-active object URL — for example if it is an invalid URL, non-object URL, or is already revoked — then calling this method does nothing.

> [!NOTE]
> This method is _not_ available in [Service Workers](Web-API-Service_Worker_API--dd1581f80f.md), due to
> issues with the [Blob](Web-API-Blob--ebae84163e.md) interface's life cycle and the potential for leaks.

## Syntax

```js-nolint
URL.revokeObjectURL(objectURL)
```

### Parameters

- `objectURL`
  - : A string representing an object URL that was previously created by
    calling [createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md).

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

See [Using object URLs to display images](Web-API-File_API-Using_files_from_web_applications--86739960b7.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL/revokeObjectURL_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URL/revokeObjectURL_static)

## See also

- [Blob URLs](../web-uri/Web-URI-Reference-Schemes-blob--d410b600bf.md)
- [Using files from web applications](Web-API-File_API-Using_files_from_web_applications--86739960b7.md)
- [Using object URLs to display images](Web-API-File_API-Using_files_from_web_applications--86739960b7.md)
- [URL.createObjectURL()](Web-API-URL-createObjectURL_static--a6930fe5f6.md)

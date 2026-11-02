---
title: 'MDN — File: File() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/File/File
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7625f4d8dc516c05c93fb09312d17d3d221b54c7329432559f2045f6a70c2be6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — File: File() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md) · [Blob](Web-API-Blob--ebae84163e.md) · [File](Web-API-File--8e419181af.md) · [FileReader](Web-API-FileReader--1e09fbd27a.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/File/File) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file/file/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/file/file/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.File.File`

## Reference text

*[worker availability: see upstream page]*

The **`File()`** constructor creates a new [File](Web-API-File--8e419181af.md)
object instance.

## Syntax

```js-nolint
new File(fileBits, fileName)
new File(fileBits, fileName, options)
```

### Parameters

- `fileBits`
  - : An [iterable](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
    object such as an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), having [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)s,
    [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)s, [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)s, [Blob](Web-API-Blob--ebae84163e.md)s, strings,
    or a mix of any of such elements, that will be put inside the [File](Web-API-File--8e419181af.md).
    Note that strings here are encoded as [UTF-8](https://developer.mozilla.org/en-US/docs/Glossary/UTF-8), unlike the usual JavaScript [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md) strings.
- `fileName`
  - : A string representing the file name or the path to the file.
- `options` *[optional]*
  - : An options object containing optional attributes for the file. Available options are
    as follows:
    - `type` *[optional]*
      - : A string representing the MIME type of the
        content that will be put into the file. Defaults to a value of `""`.
    - `endings` *[optional]*
      - : How to interpret newline characters (`\n`) within the contents, if
        the data is text. The default value, `transparent`, copies newline
        characters into the blob without changing them. To convert newlines to the host
        system's native convention, specify the value `native`.
    - `lastModified` *[optional]*
      - : A number representing the number of milliseconds
        between the Unix time epoch and when the file was last modified. Defaults to a
        value of [Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md).

## Examples

```js
const file = new File(["foo"], "foo.txt", {
  type: "text/plain",
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File/File)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/File/File)

## See also

- [FileReader](Web-API-FileReader--1e09fbd27a.md)
- [Blob](Web-API-Blob--ebae84163e.md)

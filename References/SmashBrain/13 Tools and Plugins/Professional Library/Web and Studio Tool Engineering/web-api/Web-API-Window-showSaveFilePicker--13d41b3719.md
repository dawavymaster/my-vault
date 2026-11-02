---
title: 'MDN — Window: showSaveFilePicker() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/showSaveFilePicker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1d979f7f1d416a1e2e5f70e8fc52b7627532f19813fca68ab0349619fadd8c70
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 429
upstream_status:
- experimental
---

# MDN — Window: showSaveFilePicker() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) · [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md) · [File System API](Web-API-File_System_API--ad68eb0532.md) · [Window](Web-API-Window--0813be973f.md) · [Common media types](../web-http/Web-HTTP-Guides-MIME_types-Common_types--b7bec2afb7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/showSaveFilePicker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/showsavefilepicker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/showsavefilepicker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.showSaveFilePicker`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Window/showSaveFilePicker)

The **`showSaveFilePicker()`** method of the
[Window](Web-API-Window--0813be973f.md) interface shows a file picker that allows a user to save a file.
Either by selecting an existing file, or entering a name for a new file.

## Syntax

```js-nolint
showSaveFilePicker()
showSaveFilePicker(options)
```

### Parameters

- `options` *[optional]*
  - : An object containing options, which are as follows:
    - `excludeAcceptAllOption` *[optional]*
      - : A boolean value that defaults to
        `false`. By default, the picker should include an option to not apply
        any file type filters (instigated with the type option below). Setting this option
        to `true` means that option is _not_ available.
    - `id` *[optional]*
      - : By specifying an ID, the browser can remember different directories for different
        IDs. If the same ID is used for another picker, the picker opens in the same
        directory.
    - `startIn` *[optional]*
      - : A [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md) or a well-known directory (`"desktop"`, `"documents"`,
        `"downloads"`, `"music"`, `"pictures"`, or `"videos"`) to open the dialog in.
    - `suggestedName` *[optional]*
      - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md). The suggested file name.
    - `types` *[optional]*
      - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of allowed file types to save. Each
        item is an object with the following options:
        - `description` *[optional]*
          - : An optional description of the category of files
            types allowed. Defaults to an empty string.
        - `accept`
          - : An [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) with the keys set to the [MIME type](../web-http/Web-HTTP-Guides-MIME_types-Common_types--b7bec2afb7.md) and the values an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of file extensions (see below
            for an example).

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) whose fulfillment handler receives a [FileSystemFileHandle](Web-API-FileSystemFileHandle--611ab8691f.md) object.

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the user dismisses the file picker without selecting or inputting a file,
    or if the user agent deems any selected files too sensitive or dangerous.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the call was blocked by the [same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) or it was not called via a user interaction such as a button press.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if accept types can't be processed, which may happen if:
    - Any key string of the `accept` options of any item in `types` options can't parse a valid MIME type.
    - Any value string(s) of the `accept` options of any item in `types` options is invalid, for example, if it does not start with `.` and if end with `.`, or if it contains any invalid code points and its length is more than 16.
    - The `types` options is empty and the `excludeAcceptAllOption` options is `true`.

## Security

[Transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required. The user has to interact with the page or a UI element in order for this feature to work.

## Examples

The following function shows a file picker, with text files highlighted for selection.

```js
async function getNewFileHandle() {
  const opts = {
    types: [
      {
        description: "Text file",
        accept: { "text/plain": [".txt"] },
      },
    ],
  };
  return await window.showSaveFilePicker(opts);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/showSaveFilePicker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/showSaveFilePicker)

## See also

- [File System API](Web-API-File_System_API--ad68eb0532.md)
- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)

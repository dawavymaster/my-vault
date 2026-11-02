---
title: 'MDN — Window: showDirectoryPicker() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/showDirectoryPicker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c92cbe450a3642e0f95490236e1cfdab53071034cb82f4911be6b0eb823fa58a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 253
upstream_status:
- experimental
---

# MDN — Window: showDirectoryPicker() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) · [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md) · [File System API](Web-API-File_System_API--ad68eb0532.md) · [Window](Web-API-Window--0813be973f.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/showDirectoryPicker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/showdirectorypicker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/showdirectorypicker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.showDirectoryPicker`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Window/showDirectoryPicker)

The **`showDirectoryPicker()`** method of the
[Window](Web-API-Window--0813be973f.md) interface displays a directory picker which allows the user to
select a directory.

## Syntax

```js-nolint
showDirectoryPicker()
showDirectoryPicker(options)
```

### Parameters

- `options` *[optional]*
  - : An object containing options, which are as follows:
    - `id` *[optional]*
      - : By specifying an ID, the browser can remember different directories for different
        IDs. If the same ID is used for another picker, the picker opens in the same
        directory.
    - `mode` *[optional]*
      - : A string that defaults to `"read"` for read-only access or `"readwrite"` for read
        and write access to the directory.
    - `startIn` *[optional]*
      - : A [FileSystemHandle](Web-API-FileSystemHandle--ee6f5c7480.md) or a well-known directory (`"desktop"`, `"documents"`,
        `"downloads"`, `"music"`, `"pictures"`, or `"videos"`) to open the dialog in.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) whose fulfillment handler receives a [FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) object.

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the user dismisses the prompt without making a selection,
    or if the user agent deems the selected directory to be too sensitive or dangerous,
    or if the [PermissionStatus.state](https://developer.mozilla.org/en-US/docs/Web/API/PermissionStatus/state) for the selected directory is not `"granted"` in the specified `mode`.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the call was blocked by the [same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) or it was not called via a user interaction such as a button press.

## Security

[Transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required. The user has to interact with the page or a UI element in order for this feature to work.

## Examples

This asynchronous function shows a directory picker and returns a
[FileSystemDirectoryHandle](Web-API-FileSystemDirectoryHandle--8944f9ac6b.md) once selected.

```js
async function getDir() {
  const dirHandle = await window.showDirectoryPicker();

  // run code for dirHandle
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/showDirectoryPicker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/showDirectoryPicker)

## See also

- [File System API](Web-API-File_System_API--ad68eb0532.md)
- [The File System Access API: simplifying access to local files](https://developer.chrome.com/docs/capabilities/web-apis/file-system-access)

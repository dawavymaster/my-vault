---
title: MDN — `input.setFiles` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input/setFiles
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1efe47d25aeffbd38f2ccf3c5c9eb7dabe7a0945ffe4643d1a0527f8f437141d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 533
---

# MDN — `input.setFiles` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<input type="file">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browsingContext.getTree` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) · [`browsingContext.locateNodes` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-locateNodes--ebad07660e.md) · [`input.fileDialogOpened` event](Web-WebDriver-Reference-BiDi-Modules-input-fileDialogOpened--293dbde950.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input/setFiles) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/input/setfiles/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/input/setfiles/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.input.setFiles`

## Reference text

The `input.setFiles` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`input`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input) module simulates a file picker dialog by setting the file selection of an [`<input type="file">`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) element in a given context to the specified file paths.

## Syntax

```json-nolint
{
  "method": "input.setFiles",
  "params": {
    "context": "5f07e3ca-ecac-465e-b9ef-49000c196ecf",
    "element": {
      "sharedId": "3be28343-afd3-4dea-a2b6-a863fbbb80e1"
    },
    "files": ["/home/user/documents/report.pdf"]
  }
}
```

### Parameters

The `params` field contains:

- `context`
  - : A string that contains the ID of the context with the target [`<input type="file">`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) element.
    Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).
- `element`
  - : An object containing the ID that uniquely identifies the `<input type="file">` DOM element to use for file selection.
    The ID is returned by the browser when you locate the element using [`browsingContext.locateNodes`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-locateNodes--ebad07660e.md), [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md), or [`script.callFunction`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md).
- `files`
  - : An array of strings, where each string is the absolute file path of a file to select.
    This command overrides any previously selected files. You can pass an empty array to clear the selection.
    If the array contains more than one file path, ensure that the `<input type="file">` element has the [`multiple`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) attribute.

### Return value

The `result` field in the response is an empty object (`{}`).

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : A required parameter is missing or has an invalid type.
- `no such element`
  - : The element reference cannot be resolved to a valid DOM element in the given context.
- `no such frame`
  - : No context with the given context ID is found.
- `unable to set file input`
  - : The element is not an `<input>` element with `type="file"`, the element is disabled, or more than one file path is provided without the `multiple` attribute.
- `unsupported operation`
  - : The browser is unable to set the selected files to the provided paths; for example, if any of the specified files do not exist on the filesystem.

## Examples

### Setting a file on a file input

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), first obtain the `sharedId` of an `<input type="file">` element using [`browsingContext.locateNodes`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-locateNodes--ebad07660e.md) or an [`input.fileDialogOpened`](Web-WebDriver-Reference-BiDi-Modules-input-fileDialogOpened--293dbde950.md) event, then send the following message to set its selected file:

```json
{
  "id": 1,
  "method": "input.setFiles",
  "params": {
    "context": "5f07e3ca-ecac-465e-b9ef-49000c196ecf",
    "element": {
      "sharedId": "3be28343-afd3-4dea-a2b6-a863fbbb80e1"
    },
    "files": ["/home/user/documents/test-upload.txt"]
  }
}
```

The browser responds as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {}
}
```

### Clearing the file selection

To clear all previously selected files, pass an empty array:

```json
{
  "id": 2,
  "method": "input.setFiles",
  "params": {
    "context": "5f07e3ca-ecac-465e-b9ef-49000c196ecf",
    "element": {
      "sharedId": "3be28343-afd3-4dea-a2b6-a863fbbb80e1"
    },
    "files": []
  }
}
```

The browser responds as follows:

```json
{
  "id": 2,
  "type": "success",
  "result": {}
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input/setFiles)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input/setFiles)

## See also

- [`input.performActions`](Web-WebDriver-Reference-BiDi-Modules-input-performActions--f806961ebe.md) command
- [`input.releaseActions`](Web-WebDriver-Reference-BiDi-Modules-input-releaseActions--3003ae7cdc.md) command
- [`input.fileDialogOpened`](Web-WebDriver-Reference-BiDi-Modules-input-fileDialogOpened--293dbde950.md) event
- [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) command

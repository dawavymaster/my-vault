---
title: MDN — `input.fileDialogOpened` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input/fileDialogOpened
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: be7b3a06b46c0ab6a6d3eb2f8bdd003d381d310c4413fa202f495cb385ae8fa0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 441
---

# MDN — `input.fileDialogOpened` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLInputElement: showPicker() method](../web-api/Web-API-HTMLInputElement-showPicker--c00152fc72.md) · [`<input type="file">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) · [`browsingContext.getTree` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input/fileDialogOpened) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/input/filedialogopened/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/input/filedialogopened/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.input.fileDialogOpened_event`

## Reference text

The `input.fileDialogOpened` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`input`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input) module fires when a file picker dialog opens in a context, for example when [`click()`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/click) or [`showPicker()`](../web-api/Web-API-HTMLInputElement-showPicker--c00152fc72.md) is called on an [`<input type="file">`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) element.

## Event data

The `params` field in the event notification is an object with the following fields:

- `context`
  - : A string that contains the ID of the context in which the file picker dialog was triggered.
    Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).
- `element` *[optional]*
  - : An object containing the ID that uniquely identifies the [`<input type="file">`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) DOM element that triggered the file picker dialog.
    This field is included when the file picker dialog is opened by a file `<input>` element.
- `multiple`
  - : A boolean that indicates whether the file picker dialog allows multiple file paths.
    - `true`: The file picker dialog accepts multiple files (the associated `<input>` element has the [`multiple`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) attribute).
    - `false`: The file picker dialog accepts only a single file path.
- `userContext` *[optional]*
  - : A string that contains the ID of the [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) in which the file picker dialog was triggered.

## Examples

### Receiving an event when a file picker dialog opens

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md), an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), and a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `input.fileDialogOpened` active.

Suppose your page has an [`<input type="file">`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) element that accepts a single file and your script calls [`click()`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/click) on the `<input>`. The browser sends the following notification when the file picker dialog opens:

```json
{
  "type": "event",
  "method": "input.fileDialogOpened",
  "params": {
    "context": "5f07e3ca-ecac-465e-b9ef-49000c196ecf",
    "element": {
      "sharedId": "3be28343-afd3-4dea-a2b6-a863fbbb80e1"
    },
    "multiple": false
  }
}
```

You can then call [`input.setFiles`](Web-WebDriver-Reference-BiDi-Modules-input-setFiles--594004dee9.md) with the `element.sharedId` from the notification to simulate file upload.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input/fileDialogOpened)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input/fileDialogOpened)

## See also

- [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) command
- [`input.setFiles`](Web-WebDriver-Reference-BiDi-Modules-input-setFiles--594004dee9.md) command
- [`input.performActions`](Web-WebDriver-Reference-BiDi-Modules-input-performActions--f806961ebe.md) command
- [`input.releaseActions`](Web-WebDriver-Reference-BiDi-Modules-input-releaseActions--3003ae7cdc.md) command

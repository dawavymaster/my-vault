---
title: MDN — `input.releaseActions` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input/releaseActions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cb578f78fdf3c1a0fcdffd2a9d43b8ec95899ee0f55f7d094a790d9b71f50fd2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 267
---

# MDN — `input.releaseActions` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browsingContext.getTree` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) · [`input.fileDialogOpened` event](Web-WebDriver-Reference-BiDi-Modules-input-fileDialogOpened--293dbde950.md) · [`input.performActions` command](Web-WebDriver-Reference-BiDi-Modules-input-performActions--f806961ebe.md) · [`input.setFiles` command](Web-WebDriver-Reference-BiDi-Modules-input-setFiles--594004dee9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input/releaseActions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/input/releaseactions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/input/releaseactions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.input.releaseActions`

## Reference text

The `input.releaseActions` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`input`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input) module releases any held keys or pressed pointer buttons for a given context and resets the input state for that context. Call it after [`input.performActions`](Web-WebDriver-Reference-BiDi-Modules-input-performActions--f806961ebe.md) to clean up any inputs left in an intermediate state.

## Syntax

```json-nolint
{
  "method": "input.releaseActions",
  "params": {
    "context": "5f07e3ca-ecac-465e-b9ef-49000c196ecf"
  }
}
```

### Parameters

The `params` field contains:

- `context`
  - : A string that contains the ID of the context for which to release inputs. Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).

### Return value

The `result` field in the response is an empty object (`{}`).

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : A required parameter is missing or has an invalid type.
- `no such frame`
  - : No context with the given context ID is found.

## Examples

### Releasing all active inputs

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), send the following message after [`input.performActions`](Web-WebDriver-Reference-BiDi-Modules-input-performActions--f806961ebe.md) to release all held keys and pointer buttons and reset the input state:

```json
{
  "id": 1,
  "method": "input.releaseActions",
  "params": {
    "context": "6B3D5B3A-6571-432B-8E96-E53B5C2ECBB5"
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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input/releaseActions)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/input/releaseActions)

## See also

- [`input.performActions`](Web-WebDriver-Reference-BiDi-Modules-input-performActions--f806961ebe.md) command
- [`input.setFiles`](Web-WebDriver-Reference-BiDi-Modules-input-setFiles--594004dee9.md) command
- [`input.fileDialogOpened`](Web-WebDriver-Reference-BiDi-Modules-input-fileDialogOpened--293dbde950.md) event

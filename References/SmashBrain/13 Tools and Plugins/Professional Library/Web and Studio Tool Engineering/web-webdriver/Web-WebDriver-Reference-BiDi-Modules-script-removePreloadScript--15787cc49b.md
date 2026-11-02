---
title: MDN — `script.removePreloadScript` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/removePreloadScript
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ea125fef8debd31113c687b912867bc97b6f1d5cbe671b9cdca7b288e1bd6cce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 339
---

# MDN — `script.removePreloadScript` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [script module](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) · [`script.addPreloadScript` command](Web-WebDriver-Reference-BiDi-Modules-script-addPreloadScript--f1be570e2b.md) · [`script.callFunction` command](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md) · [`script.evaluate` command](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/removePreloadScript) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/removepreloadscript/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/removepreloadscript/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.script.removePreloadScript`

## Reference text

The `script.removePreloadScript` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`script`](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) module removes the specified preload script.

## Syntax

```json-nolint
/* With required parameters */
{
  "method": "script.removePreloadScript",
  "params": {
    "script": "d4b1a0f6-2a3c-4f7d-9e21-5c6b7a8d9e0f"
  }
}
```

### Parameters

The `params` field contains:

- `script`
  - : A string that contains the [UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID) of the preload script to remove.
    Preload script IDs are returned by the [`script.addPreloadScript`](Web-WebDriver-Reference-BiDi-Modules-script-addPreloadScript--f1be570e2b.md) command.

### Return value

The `result` field in the response is an empty object (`{}`).

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : Thrown if a required parameter is missing or has an invalid type.
- `no such script`
  - : Thrown if no preload script with the specified script ID is found.

## Description

After a [preload script](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) is removed, the browser no longer runs it in new documents.
Removing a preload script does not undo changes it has already made.

When a session ends, the browser automatically removes all preload scripts registered in that session.

## Examples

### Removing a preload script

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md).

Suppose you registered a preload script that logs each new document's URL by using [`script.addPreloadScript`](Web-WebDriver-Reference-BiDi-Modules-script-addPreloadScript--f1be570e2b.md).
The browser returns the preload script's ID in the `script` field.

To stop logging URLs for new documents, send the following message to remove the preload script:

```json
{
  "id": 3,
  "method": "script.removePreloadScript",
  "params": {
    "script": "d4b1a0f6-2a3c-4f7d-9e21-5c6b7a8d9e0f"
  }
}
```

The browser responds with an empty `result` object:

```json
{
  "id": 3,
  "type": "success",
  "result": {}
}
```

When you subsequently navigate a context to a new document, the removed preload script no longer logs the document's URL.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/removePreloadScript)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/removePreloadScript)

## See also

- [`script.addPreloadScript`](Web-WebDriver-Reference-BiDi-Modules-script-addPreloadScript--f1be570e2b.md) command
- [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) command
- [`script.callFunction`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md) command

---
title: MDN — `session.status` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/status
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2af4a214611f09ff739bfdfdcc01d2604b7705cb26deb33a96093cc8a2e98acc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 267
---

# MDN — `session.status` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`session.new` command](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/status) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/session/status/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/session/status/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.session.status`

## Reference text

The `session.status` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`session`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session) module returns information about whether the browser is able to create new BiDi sessions and may additionally include arbitrary meta information.

Since this command is used to check the status of the browser before creating a new session, it runs without an already active session. (In BiDi, such a command is called a static command.)

## Syntax

```json-nolint
{
  "method": "session.status",
  "params": {}
}
```

### Parameters

None. However, you must include the `params` field and set it to an empty object (`{}`).

### Return value

The following fields in the `result` object of the response describe the current status of the browser:

- `message`
  - : A string with information about the browser's current status.
- `ready`
  - : A boolean that indicates whether the browser is ready to create new sessions.
    - `true`: The browser is ready to create a new session.
    - `false`: The browser cannot accept new sessions because it already has an active session or is otherwise in a state where creating a session would fail.

## Examples

### Checking browser status before creating a session

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) established, send the following message to check whether the browser is ready to create a new session:

```json
{
  "id": 1,
  "method": "session.status",
  "params": {}
}
```

When the browser is available, it responds with:

```json
{
  "id": 1,
  "type": "success",
  "result": {
    "ready": true,
    "message": ""
  }
}
```

If the browser already has an active session, the response might look as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {
    "ready": false,
    "message": "Session already started"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/status)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/status)

## See also

- [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) command
- [`session.end`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/end) command

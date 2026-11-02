---
title: MDN — `browsingContext.userPromptClosed` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/userPromptClosed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 266619f190c5a42d670f207b7e5f6a2fd1c57c66ee939c412ce63a1ef1c19044
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 513
---

# MDN — `browsingContext.userPromptClosed` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [Window: beforeunload event](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) · [Window: confirm() method](../web-api/Web-API-Window-confirm--1dc5ec746e.md) · [Window: prompt() method](../web-api/Web-API-Window-prompt--d3501707b2.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/userPromptClosed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/userpromptclosed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/userpromptclosed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.browsingContext.userPromptClosed_event`

## Reference text

The `browsingContext.userPromptClosed` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module fires when a user prompt closes in the browser.

## Event data

The `params` field in the event notification is an object with the following fields:

- `accepted`
  - : A boolean that indicates whether the user prompt was accepted.
    - `true`: The prompt was accepted, for example, by clicking "OK" or by a [`browsingContext.handleUserPrompt`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-handleUserPr--e246a12826.md) command with `accept` set to `true`.
    - `false`: The prompt was dismissed, for example, by clicking "Cancel" or by a [`browsingContext.handleUserPrompt`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-handleUserPr--e246a12826.md) command with `accept` set to `false`.

    The browser can also close the prompt on its own, without an explicit `handleUserPrompt` command, based on the [`unhandledPromptBehavior`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) capability defined for the session, or overridden per user context with [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md).
- `context`
  - : A string that contains the ID of the [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) that had the user prompt.
- `type`
  - : A string that indicates the kind of user prompt that closed.
    It has one of the following values:
    - `"alert"`: An [alert()](../web-api/Web-API-Window-alert--b0356be752.md) dialog.
    - `"beforeunload"`: A dialog shown by the [beforeunload](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) event.
    - `"confirm"`: A [confirm()](../web-api/Web-API-Window-confirm--1dc5ec746e.md) dialog.
    - `"prompt"`: A [prompt()](../web-api/Web-API-Window-prompt--d3501707b2.md) dialog.
- `userText` *[optional]*
  - : A string that contains the text that was in the prompt dialog before it was closed.
    This field is included only when the [`type`](#type) field value is `"prompt"` and the [`accepted`](#accepted) field value is `true`.

## Examples

### Receiving an event when an alert is accepted

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md), suppose a session is created via [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) with the `default` field of the `unhandledPromptBehavior` capability set to `"ignore"` so that the browser leaves dialogs open for the client to handle. Also assume that a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.userPromptClosed` is active.

Suppose an `alert()` dialog is accepted.
The browser sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.userPromptClosed",
  "params": {
    "accepted": true,
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "type": "alert"
  }
}
```

### Receiving an event when a prompt is closed with entered text

Using the same connection, session, and subscription as in the first example, suppose a `prompt()` dialog is accepted after text is typed into it.
The browser sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.userPromptClosed",
  "params": {
    "accepted": true,
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "type": "prompt",
    "userText": "Jane Doe"
  }
}
```

### Receiving an event when a beforeunload dialog is accepted

Using the same connection, session, and subscription as in the first example, suppose the client uses the [`browsingContext.handleUserPrompt`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-handleUserPr--e246a12826.md) command with `accept` set to `true` to close a `beforeunload` dialog.

When the dialog closes, the browser sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.userPromptClosed",
  "params": {
    "accepted": true,
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "type": "beforeunload"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/userPromptClosed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/userPromptClosed)

## See also

- [`browsingContext.userPromptOpened`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-userPromptOp--8a67b4c36c.md) event
- [`browsingContext.handleUserPrompt`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-handleUserPr--e246a12826.md) command
- [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) command

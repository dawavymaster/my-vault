---
title: MDN — `browsingContext.userPromptOpened` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/userPromptOpened
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b677dc7bd473014045f7f53e45d9639994df6c97fcae0ce3a62781741ad91ca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 569
---

# MDN — `browsingContext.userPromptOpened` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [Window: beforeunload event](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) · [Window: confirm() method](../web-api/Web-API-Window-confirm--1dc5ec746e.md) · [Window: prompt() method](../web-api/Web-API-Window-prompt--d3501707b2.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/userPromptOpened) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/userpromptopened/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/userpromptopened/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.browsingContext.userPromptOpened_event`

## Reference text

The `browsingContext.userPromptOpened` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module fires when a user prompt opens in the browser.

## Event data

The `params` field in the event notification is an object with the following fields:

- `context`
  - : A string that contains the ID of the [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) that has the user prompt.
- `defaultValue` *[optional]*
  - : A string that contains the default value of the [prompt()](../web-api/Web-API-Window-prompt--d3501707b2.md) dialog.
    This field is included only when the [`type`](#type) field value is `"prompt"` and the default value is not `null`.
- `handler`
  - : A string that indicates how the prompt will be handled.
    The behavior is set by the [`unhandledPromptBehavior`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) capability for the session, or overridden per user context with [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md).
    It has one of the following values:
    - `"accept"`: The browser will accept the prompt.
    - `"dismiss"`: The browser will dismiss the prompt.
    - `"ignore"`: The browser will leave the prompt open for the client to close using [`browsingContext.handleUserPrompt`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-handleUserPr--e246a12826.md).
- `message`
  - : A string that contains the message displayed in the prompt.
- `type`
  - : A string that indicates the kind of user prompt that opened.
    It has one of the following values:
    - `"alert"`: An [alert()](../web-api/Web-API-Window-alert--b0356be752.md) dialog.
    - `"beforeunload"`: A dialog shown by the [beforeunload](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) event.
    - `"confirm"`: A [confirm()](../web-api/Web-API-Window-confirm--1dc5ec746e.md) dialog.
    - `"prompt"`: A [prompt()](../web-api/Web-API-Window-prompt--d3501707b2.md) dialog.

## Examples

### Receiving an event when an alert opens

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md), suppose a session is created via [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) with the `default` field of the [`unhandledPromptBehavior`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) capability set to `"ignore"` so that the browser leaves dialogs open for the client to handle. Also assume that a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.userPromptOpened` is active.

Suppose a page calls `alert("Are you sure?")`.
The browser sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.userPromptOpened",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "handler": "ignore",
    "message": "Are you sure?",
    "type": "alert"
  }
}
```

### Receiving an event when a prompt with a default value opens

Using the same connection, session, and subscription as in the first example, suppose a page calls `prompt("Enter your name:", "Jane Doe")`.

The browser sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.userPromptOpened",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "handler": "ignore",
    "message": "Enter your name:",
    "type": "prompt",
    "defaultValue": "Jane Doe"
  }
}
```

### Receiving an event when a beforeunload dialog opens

Using the same connection, session, and subscription as in the first example, suppose the client uses the [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) command to navigate away from a page with a [`beforeunload`](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) event handler that prompts for confirmation before leaving the page.

When the dialog opens, before the navigation completes, the browser sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.userPromptOpened",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "handler": "ignore",
    "message": "This page is asking you to confirm that you want to leave — information you've entered may not be saved.",
    "type": "beforeunload"
  }
}
```

The session's `unhandledPromptBehavior` capability setting also applies to the handling of the `beforeunload` dialogs, so the notification in this example reports a `handler` value of `"ignore"`.
The dialog stays open until the client closes it with the [`browsingContext.handleUserPrompt`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-handleUserPr--e246a12826.md) command.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/userPromptOpened)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/userPromptOpened)

## See also

- [`browsingContext.userPromptClosed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-userPromptCl--4aa4a9a9ea.md) event
- [`browsingContext.handleUserPrompt`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-handleUserPr--e246a12826.md) command
- [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) command

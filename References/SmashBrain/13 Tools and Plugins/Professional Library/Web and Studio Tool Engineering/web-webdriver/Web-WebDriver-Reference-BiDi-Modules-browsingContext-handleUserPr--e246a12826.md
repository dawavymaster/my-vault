---
title: MDN — `browsingContext.handleUserPrompt` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/handleUserPrompt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd3adc557b8adc2b38718f5b2eb37a45f0977ec38c6d008c2ecdc1e644d8a42e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 462
---

# MDN — `browsingContext.handleUserPrompt` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [Window: beforeunload event](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) · [Window: confirm() method](../web-api/Web-API-Window-confirm--1dc5ec746e.md) · [Window: prompt() method](../web-api/Web-API-Window-prompt--d3501707b2.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/handleUserPrompt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/handleuserprompt/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/handleuserprompt/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browsingContext.handleUserPrompt`

## Reference text

The `browsingContext.handleUserPrompt` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module closes an open user prompt: an [alert()](../web-api/Web-API-Window-alert--b0356be752.md), [confirm()](../web-api/Web-API-Window-confirm--1dc5ec746e.md), [prompt()](../web-api/Web-API-Window-prompt--d3501707b2.md), or [beforeunload](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) prompt.

## Syntax

```json-nolint
/* With required parameters */
{
  "method": "browsingContext.handleUserPrompt",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f"
  }
}

/* With required and optional parameters */
{
  "method": "browsingContext.handleUserPrompt",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "accept": true,
    "userText": "some input text"
  }
}
```

### Parameters

The `params` field contains:

- `accept` *[optional]*
  - : A boolean that indicates whether to accept or dismiss the prompt; its effect depends on the prompt type.

    For an [alert()](../web-api/Web-API-Window-alert--b0356be752.md), this value has no effect and the prompt is always acknowledged. For the other prompt types:

    - `true`: This is the default.

      For a [confirm()](../web-api/Web-API-Window-confirm--1dc5ec746e.md), the action is confirmed.
      For a [prompt()](../web-api/Web-API-Window-prompt--d3501707b2.md), the prompt is submitted with the value of `userText`.
      For a [beforeunload](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) prompt, the navigation is confirmed.

    - `false`:

      For a `confirm()`, the action is declined.
      For a `prompt()`, the prompt is canceled.
      For a `beforeunload` prompt, the navigation is refused.
- `context`
  - : A string that contains the ID of the context that has the user prompt to close.
    Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).
- `userText` *[optional]*
  - : A string that specifies the value to submit for a `prompt()`. This field is ignored for prompt types other than `prompt()`.
    If not specified, it defaults to an empty string.

### Return value

The `result` field in the response is an empty object (`{}`).
The [`browsingContext.userPromptClosed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-userPromptCl--4aa4a9a9ea.md) event fires when the prompt is closed.

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : A required parameter is missing or has an invalid type.

- `no such frame`
  - : No context with the given context ID is found.

- `no such alert`
  - : The context specified by `context` does not have a user prompt.

## Examples

### Accepting a `confirm()` prompt

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), suppose a page calls `confirm()`, opening a prompt that blocks the page.

Listen for the [`browsingContext.userPromptOpened`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-userPromptOp--8a67b4c36c.md) event to detect the prompt, then send the following message to accept it:

```json
{
  "id": 1,
  "method": "browsingContext.handleUserPrompt",
  "params": {
    "context": "5e5e96e8-5247-4f22-9b35-a4a2d841cbaa",
    "accept": true
  }
}
```

The browser closes the prompt and responds as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {}
}
```

### Accepting a `prompt()` with text

Using the same connection and session, suppose a page calls `prompt()` and shows the resulting text input dialog.
Send the following message to submit a value:

```json
{
  "id": 2,
  "method": "browsingContext.handleUserPrompt",
  "params": {
    "context": "5e5e96e8-5247-4f22-9b35-a4a2d841cbaa",
    "accept": true,
    "userText": "example input"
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/handleUserPrompt)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/handleUserPrompt)

## See also

- [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) command
- [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) command
- [`browsingContext.reload`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-reload--ce2716d5f7.md) command
- [`browsingContext.userPromptOpened`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-userPromptOp--8a67b4c36c.md) event
- [`browsingContext.userPromptClosed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-userPromptCl--4aa4a9a9ea.md) event

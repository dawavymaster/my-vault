---
title: MDN — `browsingContext.close` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/close
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2920e9542d3dce9dbe2569c161ecde0fa09239c42ba33b6bbbd3eedc74dc53d6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 440
---

# MDN — `browsingContext.close` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: beforeunload event](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.activate` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-activate--96f0f0eb38.md) · [`browsingContext.contextDestroyed` event](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextDestr--9603dc7a10.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/close) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/close/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/close/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browsingContext.close`

## Reference text

The `browsingContext.close` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module closes the specified [top-level context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md).

## Syntax

```json-nolint
/* With required parameters */
{
  "method": "browsingContext.close",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f"
  }
}

/* With required and optional parameters */
{
  "method": "browsingContext.close",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "promptUnload": true
  }
}
```

### Parameters

The `params` field contains:

- `context`
  - : A string that contains the ID of the [top-level context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) to close.
    Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).
- `promptUnload` *[optional]*
  - : A boolean that indicates whether the browser runs [`beforeunload`](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) event handlers before closing the context.
    - `false`: The specified context closes immediately without running `beforeunload` event handlers. This is the default.
    - `true`: The browser runs `beforeunload` event handlers before closing the specified context.
      Any resulting prompt is handled as defined by the `unhandledPromptBehavior` capability specified via the [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) command.

### Return value

The `result` field in the response is an empty object (`{}`).

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : A required parameter is missing or has an invalid type.
    This error is also returned when the context specified by `context` is not a top-level context.
- `no such frame`
  - : No context with the given context ID is found.

## Examples

### Closing a tab with a page unload prompt

The following example shows how to close a tab and allow its [`beforeunload`](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) event handlers to run before closing.

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md), suppose a session is created via [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) with the `default` field of the `unhandledPromptBehavior` capability set to `"accept"` so that the browser accepts any confirmation prompt automatically.
First get the context ID using [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md), then send the following message:

```json
{
  "id": 1,
  "method": "browsingContext.close",
  "params": {
    "context": "5e5e96e8-5247-4f22-9b35-a4a2d841cbaa",
    "promptUnload": true
  }
}
```

The browser closes the context and responds as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {}
}
```

Since `promptUnload` is `true`, the browser runs any `beforeunload` handlers on the page before closing.
The confirmation prompt, if shown, is automatically accepted based on the `unhandledPromptBehavior` setting defined in `session.new`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/close)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/close)

## See also

- [`browsingContext.activate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-activate--96f0f0eb38.md) command
- [`browsingContext.create`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md) command
- [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) command
- [`browsingContext.contextDestroyed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextDestr--9603dc7a10.md) event

---
title: MDN — `browsingContext.activate` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/activate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b82bb667a312d4202587ccad54c33f7075c2d367d15beff44367fdb7bcb436d8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 315
---

# MDN — `browsingContext.activate` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.close` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-close--d5344d2331.md) · [`browsingContext.create` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md) · [`browsingContext.getTree` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/activate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/activate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/activate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browsingContext.activate`

## Reference text

The `browsingContext.activate` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module brings a [top-level context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) to the foreground and gives it focus.

## Syntax

```json-nolint
{
  "method": "browsingContext.activate",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f"
  }
}
```

### Parameters

The `params` field contains:

- `context`
  - : A string that contains the ID of the [top-level context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) to bring to the foreground and give focus.
    Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).

### Return value

The `result` field in the response is an empty object (`{}`).

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : A required parameter is missing or has an invalid type.
    This error is also returned when the context specified by `context` is not a top-level context.
- `no such frame`
  - : No context with the given context ID is found.
- `unsupported operation`
  - : The browser cannot bring the context to the foreground.

## Examples

### Activating a background tab

The following example shows how to activate a background tab.

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), suppose you create a tab in the background using [`browsingContext.create`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md) with `background: true`, which returns the context ID of the tab. Send the following message to activate it:

```json
{
  "id": 1,
  "method": "browsingContext.activate",
  "params": {
    "context": "5e5e96e8-5247-4f22-9b35-a4a2d841cbaa"
  }
}
```

The browser brings the tab to the foreground and responds as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {}
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/activate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/activate)

## See also

- [`browsingContext.close`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-close--d5344d2331.md) command
- [`browsingContext.create`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md) command
- [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) command

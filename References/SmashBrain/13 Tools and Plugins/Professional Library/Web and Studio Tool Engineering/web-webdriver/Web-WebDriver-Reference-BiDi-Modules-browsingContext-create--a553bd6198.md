---
title: MDN — `browsingContext.create` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/create
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 39ef3afa0c95324e5138bd3af5454c7e8918ac16a5aa4bc2e2fe432363ef454b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 939
---

# MDN — `browsingContext.create` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) · [`browser.createUserContext` command](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) · [`browser.getUserContexts` command](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/create) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/create/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/create/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browsingContext.create`

## Reference text

The `browsingContext.create` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module creates a [top-level context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) as a new tab or a new window and returns its context ID.

## Syntax

```json-nolint
/* With required parameters */
{
  "method": "browsingContext.create",
  "params": {
    "type": "window"
  }
}

/* With required and optional parameters */
{
  "method": "browsingContext.create",
  "params": {
    "type": "tab",
    "background": true,
    "referenceContext": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "userContext": "4e4b1f6d-3f1a-4b2e-9f8c-1a2b3c4d5e6f"
  }
}
```

### Parameters

The `params` field contains:

- `background` *[optional]*
  - : A boolean that indicates whether the context is created in the background or the foreground.
    - `false`: The context is brought to the foreground and receives focus after it is created. This is the default.
    - `true`: The context is created in the background. See [`browsingContext.activate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-activate--96f0f0eb38.md) to bring it to the foreground and give it focus.
- `referenceContext` *[optional]*
  - : A string that contains the ID of an existing [top-level context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) that is used to position the new context.

    When `type` is `"tab"`, the new context opens in the same window as the context specified by `referenceContext`.
    If `type` is `"window"` or `referenceContext` is omitted, the browser determines where the new context appears.

    The new context inherits the [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) of the specified reference context, unless `userContext` is explicitly specified.

    Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).

- `type`
  - : A string that specifies the type of the context that is created.
    It accepts one of the following values:
    - `"tab"`: Creates the context as a tab in an existing window.
      If `referenceContext` is provided, the new tab opens next to it.
    - `"window"`: Creates the context in a new browser window.
- `userContext` *[optional]*
  - : A string that contains the ID of the [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) in which the context is created.

    If not specified, the new context uses the `"default"` user context or inherits the user context of `referenceContext` if provided.

    User context IDs are returned by [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md) or [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md).

### Return value

The `result` object in the response contains the following fields:

- `context`
  - : A string that contains the ID of the newly created context.

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : A required parameter is missing or has an invalid type.
    This error is also returned when the context specified by `referenceContext` is not a top-level context.
- `no such frame`
  - : No context with the given `referenceContext` ID is found.
- `no such user context`
  - : No user context with the given `userContext` ID is found.
- `unsupported operation`
  - : The browser is unable to create a new [top-level context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md).

## Description

The `browsingContext.create` command always creates a [top-level context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md).
The `type` parameter determines how the new context appears in the browser: `"window"` creates a new [client window](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md), while `"tab"` opens it as a tab inside an existing client window.

By default, the new context receives focus immediately.
To turn off this behavior, set `background` to `true`.
You can later bring a background context to the foreground using [`browsingContext.activate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-activate--96f0f0eb38.md).

If you want the new tab to open next to a specific existing tab, pass that tab's context ID as `referenceContext`. Without it, the browser places the new tab wherever it decides.

By default, the new context is added to the `"default"` [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) and shares storage with other tabs in that context. To isolate it, that is, give it separate cookies and session data, specify a different user context using `userContext`.

## Examples

### Creating a tab

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), send the following message to create a new tab:

```json
{
  "id": 1,
  "method": "browsingContext.create",
  "params": {
    "type": "tab"
  }
}
```

On successful creation, the browser responds with the context ID of the new tab:

```json
{
  "id": 1,
  "type": "success",
  "result": {
    "context": "5e5e96e8-5247-4f22-9b35-a4a2d841cbaa"
  }
}
```

Since `background` is not specified, the tab opens in the foreground by default.

### Creating a tab next to an existing context

The following example shows how to create a tab in the background next to an existing tab within the specified user context.

First, get the context ID of the reference tab using [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) and the user context ID using [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md) or [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md). Then send the following message:

```json
{
  "id": 2,
  "method": "browsingContext.create",
  "params": {
    "type": "tab",
    "referenceContext": "5e5e96e8-5247-4f22-9b35-a4a2d841cbaa",
    "background": true,
    "userContext": "3a8e2d1f-4b5c-6d7e-8f9a-0b1c2d3e4f5a"
  }
}
```

The browser opens the new tab in the same window as the reference context and responds as follows:

```json
{
  "id": 2,
  "type": "success",
  "result": {
    "context": "b2e3f461-8a5c-4d12-9b87-c3d4e5f6a7b8"
  }
}
```

### Creating a window in the background

Send the following message to create a new window without activating it:

```json
{
  "id": 3,
  "method": "browsingContext.create",
  "params": {
    "type": "window",
    "background": true
  }
}
```

The browser responds with the context ID of the new window as follows:

```json
{
  "id": 3,
  "type": "success",
  "result": {
    "context": "d87a0c61-7b0e-4e8b-b4f0-0a7d5af2e0c3"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/create)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/create)

## See also

- [`browsingContext.activate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-activate--96f0f0eb38.md) command
- [`browsingContext.close`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-close--d5344d2331.md) command
- [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) command
- [`browsingContext.contextCreated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextCreat--9331f2212b.md) event
- [`browsingContext.contextDestroyed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextDestr--9603dc7a10.md) event

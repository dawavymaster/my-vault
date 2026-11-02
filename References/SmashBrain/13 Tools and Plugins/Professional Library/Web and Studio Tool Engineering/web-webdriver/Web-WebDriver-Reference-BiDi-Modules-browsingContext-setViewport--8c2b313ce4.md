---
title: MDN — `browsingContext.setViewport` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/setViewport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9309538d236cdd43da066b999cd7632e6c6ab68244ef7e6299d4ccb02beb4c79
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 723
---

# MDN — `browsingContext.setViewport` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: devicePixelRatio property](../web-api/Web-API-Window-devicePixelRatio--1abff58403.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) · [`browser.createUserContext` command](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) · [`browser.getUserContexts` command](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/setViewport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/setviewport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/setviewport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browsingContext.setViewport`

## Reference text

The `browsingContext.setViewport` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module changes viewport characteristics, such as the viewport size and the device pixel ratio, for one or more [top-level contexts](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md).

## Syntax

```json-nolint
/* With the required `context` parameter */
{
  "method": "browsingContext.setViewport",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f"
  }
}

/* With the required `userContexts` parameter */
{
  "method": "browsingContext.setViewport",
  "params": {
    "userContexts": ["a812d4d0-8c8f-4c78-9de1-3e5c5b3b3c3c"]
  }
}

/* With required and optional parameters */
{
  "method": "browsingContext.setViewport",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "viewport": {
      "width": 1280,
      "height": 720
    },
    "devicePixelRatio": 3.0
  }
}
```

### Parameters

The `params` field contains:

- `context`
  - : A string that contains the ID of the [top-level context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) in which to apply the viewport settings.
    Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).

    This field cannot be used if `userContexts` is also specified.
- `userContexts`
  - : An array of one or more [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) ID strings, each identifying a user context in which to apply the viewport settings.
    User context IDs are returned by commands such as [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) or [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md).

    This field cannot be used if `context` is also specified.

For both `context` and `userContexts`, the `params` field can also contain:

- `devicePixelRatio` *[optional]*
  - : A number greater than `0.0` that overrides the [Window.devicePixelRatio](../web-api/Web-API-Window-devicePixelRatio--1abff58403.md), or `null` to remove the override and restore the actual device pixel ratio.
    If not specified, the device pixel ratio is left unchanged.
- `viewport` *[optional]*
  - : An object that specifies the new viewport size using the following fields, or `null` to reset to the browser's default viewport size:
    - `height`
      - : A non-negative integer that specifies the viewport height in CSS pixels.
    - `width`
      - : A non-negative integer that specifies the viewport width in CSS pixels.

    If not specified, the viewport size is left unchanged.

### Return value

The `result` field in the response is an empty object (`{}`).

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : Thrown in any of the following cases:
    - A required parameter is missing or has an invalid type.
    - Both `context` and `userContexts` are provided in the same request.
    - Neither `context` nor `userContexts` is provided.
    - The context specified by `context` is not a top-level context.
- `no such frame`
  - : No context with the given `context` ID is found.
- `no such user context`
  - : No user context with the given user context ID is found.
- `unsupported operation`
  - : The browser cannot adjust the viewport with the given parameters.

## Description

This command allows you to change the characteristics of the viewport of a specific context, which can be useful to emulate narrow viewports or test responsive design.
Specify `context` to apply the viewport settings to a single top-level context or `userContexts` to apply them to every top-level context in one or more [user contexts](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md).

When `userContexts` is specified, the `viewport` size and `devicePixelRatio` you provide apply to every top-level context currently in each given user context.
They also apply to every top-level context created later in that user context until you change or clear them with another `setViewport` command.

## Examples

### Resizing a single tab's viewport

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), send the following message to resize a tab's viewport to 480x640 CSS pixels:

```json
{
  "id": 1,
  "method": "browsingContext.setViewport",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "viewport": {
      "width": 480,
      "height": 640
    }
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

### Overriding the device pixel ratio

Using the same connection and session as in the first example, send the following message to simulate a high-density display without changing the viewport size:

```json
{
  "id": 2,
  "method": "browsingContext.setViewport",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "devicePixelRatio": 3.0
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

### Applying a viewport override to a user context

Using the same connection and session as in the first example, send the following message to apply the viewport settings to every top-level context in the specified user context:

```json
{
  "id": 3,
  "method": "browsingContext.setViewport",
  "params": {
    "userContexts": ["a812d4d0-8c8f-4c78-9de1-3e5c5b3b3c3c"],
    "viewport": {
      "width": 375,
      "height": 667
    }
  }
}
```

The browser responds as follows:

```json
{
  "id": 3,
  "type": "success",
  "result": {}
}
```

### Removing a viewport override

Using the same connection and session as in the first example, send the following message to restore the default viewport size on a context by setting `viewport` to `null`:

```json
{
  "id": 4,
  "method": "browsingContext.setViewport",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "viewport": null
  }
}
```

The browser responds as follows:

```json
{
  "id": 4,
  "type": "success",
  "result": {}
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/setViewport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/setViewport)

## See also

- [`browsingContext.captureScreenshot`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-captureScree--256491e0a3.md) command
- [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) command

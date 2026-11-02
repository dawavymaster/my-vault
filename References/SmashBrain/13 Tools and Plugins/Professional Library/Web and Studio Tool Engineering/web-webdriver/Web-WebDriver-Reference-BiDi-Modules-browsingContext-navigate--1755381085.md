---
title: MDN — `browsingContext.navigate` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/navigate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 916384e556cbc47c3e691742b52fde621edaa8a22433eb0df68f500a999ab76e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 644
---

# MDN — `browsingContext.navigate` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.create` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md) · [`browsingContext.getTree` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) · [`browsingContext.navigationCommitted` event](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationCo--6cf759c48d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/navigate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/navigate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/navigate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browsingContext.navigate`

## Reference text

The `browsingContext.navigate` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module navigates the specified [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) to the given URL.

## Syntax

```json-nolint
{
  "method": "browsingContext.navigate",
  "params": {
    "context": "<contextId>",
    "url": "<url>"
  }
}
```

### Parameters

The `params` field contains:

- `context`
  - : A string that contains the ID of the context to be navigated.
    Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).
- `url`
  - : A string that contains the destination URL.
- `wait` *[optional]*
  - : A keyword that specifies the stage of document loading at which the command returns (the stages correspond to those of the [`document.readyState`](https://developer.mozilla.org/en-US/docs/Web/API/Document/readyState) property).
    It can take one of the following values:
    - `"complete"`
      - : The command returns when the document and all its subresources have finished loading.
        Use this value when your automation needs to interact with page content — for example, to click a button or read text — before sending further commands.
    - `"interactive"`
      - : The command returns when the document has been parsed and is ready for interaction.
        Use this value when you need the DOM to be available but don't need images or other subresources to finish loading.
    - `"none"`
      - : The command returns once the navigation has committed, that is, the browser has accepted the URL and begun loading the new page, but page content is not yet available.
        This is also the default behavior when `wait` is omitted.
        Use this value when you only need to initiate the navigation and track its progress through navigation events.

### Return value

The `result` object in the response contains the following fields:

- `navigation`
  - : A string that contains the ID ([UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID)) that uniquely identifies this navigation. A new UUID is generated for each `browsingContext.navigate` command.
    If you are subscribed to navigation events such as [`browsingContext.navigationStarted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationSt--6923e079f1.md), the event includes this same UUID, letting you match the event back to this specific navigate call.
- `url`
  - : A string that contains the URL of the loaded document, including the fragment.

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : A required parameter is missing or has an invalid type.
    This error is also returned if the `url` parameter is not a valid URL.
- `no such frame`
  - : No context with the given context ID is found.
- `unknown error`
  - : A navigation failure occurred, such as a network error or an aborted navigation.

## Examples

### Navigating to a URL

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md).

Suppose you create a new tab using [`browsingContext.create`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md). Using the context ID of that tab, send the following message to navigate it to `https://example.com/page.html`:

```json
{
  "id": 1,
  "method": "browsingContext.navigate",
  "params": {
    "context": "5e5e96e8-5247-4f22-9b35-a4a2d841cbaa",
    "url": "https://example.com/page.html"
  }
}
```

The browser responds as follows with the navigation ID and the URL of the loaded document:

```json
{
  "id": 1,
  "type": "success",
  "result": {
    "navigation": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
    "url": "https://example.com/page.html"
  }
}
```

### Navigating and waiting for the page to fully load

Suppose you want to navigate a context to `https://example.com/form.html` and wait until the page has fully loaded before continuing. Send the following message:

```json
{
  "id": 2,
  "method": "browsingContext.navigate",
  "params": {
    "context": "d84e9b52-c4a1-4f88-b537-613c8a5b9e2d",
    "url": "https://example.com/form.html",
    "wait": "complete"
  }
}
```

The browser responds as follows, once the document and all its subresources have finished loading:

```json
{
  "id": 2,
  "type": "success",
  "result": {
    "navigation": "b2c3d4e5-f6a7-8901-bcde-f01234567890",
    "url": "https://example.com/form.html"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/navigate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/navigate)

## See also

- [`browsingContext.reload`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-reload--ce2716d5f7.md) command
- [`browsingContext.traverseHistory`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-traverseHist--12def15b5b.md) command
- [`browsingContext.create`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md) command
- [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) command
- [`browsingContext.navigationStarted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationSt--6923e079f1.md) event
- [`browsingContext.navigationCommitted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationCo--6cf759c48d.md) event
- [`browsingContext.navigationFailed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationFa--4e7737c5e8.md) event

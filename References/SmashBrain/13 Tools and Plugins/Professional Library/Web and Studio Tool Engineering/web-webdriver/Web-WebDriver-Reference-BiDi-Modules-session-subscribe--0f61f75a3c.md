---
title: MDN — `session.subscribe` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/subscribe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9bf16c26efc65b5e0c85656b77d23299e333e3f8f094a79b41cf9b1c6dadb756
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 556
---

# MDN — `session.subscribe` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser.createUserContext` command](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) · [`browser.getUserContexts` command](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md) · [`browsingContext.getTree` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) · [`session.new` command](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/subscribe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/session/subscribe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/session/subscribe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.session.subscribe`

## Reference text

The `session.subscribe` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`session`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session) module registers the client to receive events asynchronously, either per event or per module, globally or scoped to specific contexts.

## Syntax

```json-nolint
/* With required parameters */
{
  "method": "session.subscribe",
  "params": {
    "events": ["log.entryAdded"]
  }
}

/* With required and optional parameters */
{
  "method": "session.subscribe",
  "params": {
    "events": ["log.entryAdded"],
    "contexts": ["93ee5bd6-d256-4608-a002-9a8995cc0e5f"]
  }
}
```

### Parameters

The `params` field contains:

- `contexts` *[optional]*
  - : An array of one or more context ID strings, each corresponding to a tab or frame.
    If specified, events are received only for those contexts and their descendants.
    If the context ID corresponds to a frame, the subscription is created for the top-level context (tab) that owns the frame.

    This field cannot be used if `userContexts` is also specified.

    Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).

- `events`
  - : An array of one or more event name strings.
    Use a module name (for example, `"log"`) to subscribe to all events in that module or a specific event name (for example, `"log.entryAdded"`) to subscribe to only that event.
- `userContexts` *[optional]*
  - : An array of one or more user context ID strings, each corresponding to a browser context or container.
    If specified, events are received only for those user contexts.

    This field cannot be used if `contexts` is also specified.

    User context IDs are returned by commands such as [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) or [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md).

If neither `contexts` nor `userContexts` is provided, the subscription is global, so events are received for all contexts.

### Return value

The `result` field in the response is an object with the following field:

- `subscription`
  - : A string that contains the unique identifier for this subscription.

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : Thrown in any of the following cases:
    - The `events` array is empty, omitted, or contains an unrecognized event name.
    - `contexts` or `userContexts` is provided but empty.
    - Both `contexts` and `userContexts` are provided in the same request.
    - A parameter value has an invalid type.

## Examples

### Subscribing to an event globally

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), send the following message to subscribe to the `log.entryAdded` event for all contexts:

```json
{
  "id": 2,
  "method": "session.subscribe",
  "params": {
    "events": ["log.entryAdded"]
  }
}
```

The browser responds with a subscription ID as follows:

```json
{
  "id": 2,
  "type": "success",
  "result": {
    "subscription": "c7b7b3a2-1f4b-4b4e-8a1f-2a3b4c5d6e7f"
  }
}
```

### Subscribing to multiple events globally

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), send the following message to subscribe to all events in the `log` module and a specific event from the `network` module:

```json
{
  "id": 3,
  "method": "session.subscribe",
  "params": {
    "events": ["log", "network.beforeRequestSent"]
  }
}
```

The browser responds with a subscription ID as follows:

```json
{
  "id": 3,
  "type": "success",
  "result": {
    "subscription": "e9d0a5c4-3h6d-6d6g-0c3h-4c5d6e7f8g9h"
  }
}
```

### Subscribing to events scoped to a tab

Suppose your automation has two tabs open — one for the homepage and another for the checkout page. To receive `log.entryAdded` events only from the Checkout tab, send the following message with that tab's context ID:

```json
{
  "id": 4,
  "method": "session.subscribe",
  "params": {
    "events": ["log.entryAdded"],
    "contexts": ["9b4e2f1a-3c7d-4b8e-a2f5-6d1c9e3b7f4a"]
  }
}
```

The browser responds with a subscription ID as follows:

```json
{
  "id": 4,
  "type": "success",
  "result": {
    "subscription": "a1b2c3d4-5e6f-7a8b-9c0d-1e2f3a4b5c6d"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/subscribe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/subscribe)

## See also

- [`session.unsubscribe`](Web-WebDriver-Reference-BiDi-Modules-session-unsubscribe--55388d94ce.md) command
- [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) command
- [`session.end`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/end) command

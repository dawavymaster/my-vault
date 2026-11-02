---
title: MDN — `session.unsubscribe` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/unsubscribe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 160fcfb8d55e9fb2f11361d2aef1a849f5a702157e2c855181bddf83c320c4c8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 371
---

# MDN — `session.unsubscribe` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`session.new` command](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) · [`session.subscribe` command](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/unsubscribe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/session/unsubscribe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/session/unsubscribe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.session.unsubscribe`

## Reference text

The `session.unsubscribe` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`session`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session) module cancels event subscriptions previously registered with [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md), either by subscription ID or by event name.

## Syntax

```json-nolint
/* Using event name */
{
  "method": "session.unsubscribe",
  "params": {
    "events": ["log.entryAdded"]
  }
}

/* Using subscription ID */
{
  "method": "session.unsubscribe",
  "params": {
    "subscriptions": ["a1b2c3d4-e5f6-7890-abcd-ef1234567890"]
  }
}
```

### Parameters

The `params` field contains one of the following fields:

- `events`
  - : An array of one or more strings that specifies event names for canceling subscriptions.
    Each string can be either a specific event name (for example, `"log.entryAdded"`) or a module name (for example, `"log"`) that unsubscribes the client from all events in that module.
    Only global subscriptions can be removed using event names; those created using [`contexts`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) or [`userContexts`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) cannot be.
- `subscriptions`
  - : An array of one or more subscription IDs that specifies the subscriptions to cancel, including both global and context-scoped subscriptions.

### Return value

The `result` field in the response is an empty object (`{}`).

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : When unsubscribing using IDs, a subscription ID is not found.
    When unsubscribing using event names, the `events` array is empty or omitted, or an event name does not match any active global subscription.

## Examples

### Unsubscribing using a subscription ID

With an active subscription, send the following message to cancel it by ID:

```json
{
  "id": 3,
  "method": "session.unsubscribe",
  "params": {
    "subscriptions": ["c7b7b3a2-1f4b-4b4e-8a1f-2a3b4c5d6e7f"]
  }
}
```

After successfully unsubscribing, the browser responds as follows:

```json
{
  "id": 3,
  "type": "success",
  "result": {}
}
```

### Unsubscribing from an event globally using an event name

With a global subscription to `log.entryAdded` active, send the following message to stop receiving that event:

```json
{
  "id": 4,
  "method": "session.unsubscribe",
  "params": {
    "events": ["log.entryAdded"]
  }
}
```

After successfully unsubscribing, the browser responds as follows:

```json
{
  "id": 4,
  "type": "success",
  "result": {}
}
```

### Unsubscribing from multiple events globally using event names

With global subscriptions active, send the following message to unsubscribe from all events in the `log` module and a specific event from the `network` module:

```json
{
  "id": 5,
  "method": "session.unsubscribe",
  "params": {
    "events": ["log", "network.beforeRequestSent"]
  }
}
```

After successfully unsubscribing, the browser responds as follows:

```json
{
  "id": 5,
  "type": "success",
  "result": {}
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/unsubscribe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/unsubscribe)

## See also

- [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) command
- [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) command
- [`session.end`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/end) command

---
title: MDN — WebDriver BiDi modules
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4603b237a359d81ae9d7c2a47505eb4af6d9467fb24082d6ef047661a6efebd3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 403
---

# MDN — WebDriver BiDi modules

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`session.new` command](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) · [`session.status` command](Web-WebDriver-Reference-BiDi-Modules-session-status--3bf18a7eed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `listing-page`
- browser-compat: `webdriver.bidi`

## Reference text

The WebDriver BiDi protocol is organized into modules.
Each module represents a collection of related [commands](#commands) and [events](#events) used in specific browser automation cases.

Both command and event names use the module name as a prefix: `module_name.command_name` for commands and `module_name.event_name` for events.

## List of modules

[MDN SubpagesWithSummaries](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules)

## Commands

A command is an asynchronous operation sent from the client to the browser. Each command message _you send_ to the browser has three fields:

- `id`: A number you assign to the command. Unlike HTTP where each request waits for a response, a WebSocket connection can have multiple commands in flight at the same time and responses may arrive out of order. The `id` lets you match each response to the command that triggered it.
- `method`: The command to run, in the form `module_name.command_name`.
- `params`: An object with any additional information the command needs. Some commands require no parameters, but an empty `params` object (`{}`) must still be sent.

For example, to create a new session, you would send the [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) command as follows:

```json
{
  "id": 1,
  "method": "session.new",
  "params": {}
}
```

Each command results in either a success response containing a `result` field or an error response containing an `error` field. The structure of `result` is specific to each command.

All commands except [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) and [`session.status`](Web-WebDriver-Reference-BiDi-Modules-session-status--3bf18a7eed.md) require an active WebDriver BiDi session.

## Events

An event is a notification sent by the browser to the client when something of interest occurs.
To receive events, the client must first subscribe to them using the `session.subscribe` command.

The client can subscribe to a specific event or to all events in a module. For example, subscribing to `"browsingContext.contextCreated"` subscribes the client to that single event, while subscribing to `"browsingContext"` subscribes the client to every event in the `browsingContext` module.

Every event notification _you receive_ from the browser has three fields:

- `type`: Always `"event"`.
- `method`: The event name, in the form `module_name.event_name`.
- `params`: An object containing the event-specific data. The structure of `params` is specific to each event.

The following is a sample event message sent by the browser when the client is subscribed to `log.entryAdded` and a console message is logged (some fields have been omitted for brevity):

```json
{
  "type": "event",
  "method": "log.entryAdded",
  "params": {
    "type": "console",
    "level": "info",
    "text": "Hello world",
    "timestamp": 1657282076037,
    "method": "log"
  }
}
```

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules)

## See also

- [WebDriver BiDi web client](https://firefox-dev.tools/bidi-web-client/web/)

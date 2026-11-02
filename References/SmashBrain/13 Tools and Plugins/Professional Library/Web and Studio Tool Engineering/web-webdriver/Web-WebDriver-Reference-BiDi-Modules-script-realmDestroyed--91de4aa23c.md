---
title: MDN — `script.realmDestroyed` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/realmDestroyed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b7c27c604c0c5da84cf56de46b8792ed23dc4fa03f0bfc17cb5213010e00a23
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 484
---

# MDN — `script.realmDestroyed` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.navigate` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) · [script module](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) · [`script.disown` command](Web-WebDriver-Reference-BiDi-Modules-script-disown--a6568a4694.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/realmDestroyed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/realmdestroyed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/realmdestroyed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.script.realmDestroyed_event`

## Reference text

The `script.realmDestroyed` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`script`](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) module fires when the [realm](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) of a document, a worker, or a worklet is destroyed.

## Event data

The `params` field in the event notification is an object with the following field:

- `realm`
  - : A string that contains the ID of the realm that was destroyed.

## Description

Together with [`script.realmCreated`](Web-WebDriver-Reference-BiDi-Modules-script-realmCreated--1bf5b3e938.md), use this event to monitor the lifetime of JavaScript realms.

This event fires when a document is unloaded, which happens when its [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) navigates to a new document or is closed.
Unloading a document destroys the realm of the document and the realms of its worklets, so the event fires once for each of them.
The event also fires when a worker reaches the end of its lifecycle or is terminated.

The event payload contains only the realm ID.
If you need to identify the context or worker to which the realm belonged, match this ID against the realm information previously received from [`script.realmCreated`](Web-WebDriver-Reference-BiDi-Modules-script-realmCreated--1bf5b3e938.md) or retrieved using [`script.getRealms`](Web-WebDriver-Reference-BiDi-Modules-script-getRealms--093ac2af1e.md).

After this event fires, the ID of the destroyed realm is no longer valid. The realm's objects are also released when it is destroyed, so you don't need to release them using [`script.disown`](Web-WebDriver-Reference-BiDi-Modules-script-disown--a6568a4694.md).

Unlike [`script.realmCreated`](Web-WebDriver-Reference-BiDi-Modules-script-realmCreated--1bf5b3e938.md), this event is never replayed; it fires only for realms destroyed after you subscribe to it.

## Examples

### Tracking realms across a navigation

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) with a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to both `script.realmDestroyed` and [`script.realmCreated`](Web-WebDriver-Reference-BiDi-Modules-script-realmCreated--1bf5b3e938.md).

Suppose a tab is open at `https://example.com` and you use [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) to navigate the context to `https://example.org`.

The browser first sends the following notification about the destroyed realm of the previous document:

```json
{
  "type": "event",
  "method": "script.realmDestroyed",
  "params": {
    "realm": "7c37f4c0-abcd-1234-ef56-789012345678"
  }
}
```

It then sends the following notification about the realm of the new document:

```json
{
  "type": "event",
  "method": "script.realmCreated",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "origin": "https://example.org",
    "realm": "2b8e6d41-0f9a-4c3b-8d7e-1a2b3c4d5e6f",
    "type": "window"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/realmDestroyed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/realmDestroyed)

## See also

- [`script.disown`](Web-WebDriver-Reference-BiDi-Modules-script-disown--a6568a4694.md) command
- [`script.getRealms`](Web-WebDriver-Reference-BiDi-Modules-script-getRealms--093ac2af1e.md) command
- [`script.realmCreated`](Web-WebDriver-Reference-BiDi-Modules-script-realmCreated--1bf5b3e938.md) event
- [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) command

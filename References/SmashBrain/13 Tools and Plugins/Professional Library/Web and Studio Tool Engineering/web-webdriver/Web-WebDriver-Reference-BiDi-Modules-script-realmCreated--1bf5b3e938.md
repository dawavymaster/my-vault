---
title: MDN — `script.realmCreated` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/realmCreated
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0a2a52d74dea7b09afec7218df292db70855909d0699ef2ad69854cc745ad2e3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 710
---

# MDN — `script.realmCreated` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [AudioWorkletGlobalScope](../web-api/Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md) · [DedicatedWorkerGlobalScope](../web-api/Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) · [PaintWorkletGlobalScope](../web-api/Web-API-PaintWorkletGlobalScope--2cab821491.md) · [ServiceWorkerGlobalScope](../web-api/Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) · [SharedWorkerGlobalScope](../web-api/Web-API-SharedWorkerGlobalScope--cc1de6fd89.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/realmCreated) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/realmcreated/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/realmcreated/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.script.realmCreated_event`

## Reference text

The `script.realmCreated` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`script`](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) module fires when a new [realm](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) is created for a document, a worker, or a worklet.

## Event data

The `params` field in the event notification is an object that can contain the following fields, depending on the value of the `type` field:

- `context` *[optional]*
  - : A string that contains the ID of the [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) to which the realm belongs.
    This field is included only when the `type` field value is `"window"`.
- `origin`
  - : A string with the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) of the realm.
- `owners` *[optional]*
  - : A single-element array that contains the ID of the realm that owns the worker.
    This field is included only when the `type` field value is `"dedicated-worker"`.
- `realm`
  - : A string that contains the ID of the realm.
    Pass this value as the `realm` field of the `target` parameter of commands such as [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md).
- `sandbox` *[optional]*
  - : A string that contains the name of the [sandbox realm](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md).
    This field is included only for a sandbox realm, which is of type `"window"`.
- `type`
  - : A string that indicates the [type of realm](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md).
    It has one of the following values:
    - `"window"`: A realm whose global object is a [Window](../web-api/Web-API-Window--0813be973f.md).
      This includes [sandbox realms](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md).
    - `"worker"`: A realm whose global object is a [WorkerGlobalScope](../web-api/Web-API-WorkerGlobalScope--22f2def4ea.md), but not one of the more specific dedicated, shared, or service worker global scopes.
    - `"dedicated-worker"`: A realm whose global object is a [DedicatedWorkerGlobalScope](../web-api/Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md).
    - `"shared-worker"`: A realm whose global object is a [SharedWorkerGlobalScope](../web-api/Web-API-SharedWorkerGlobalScope--cc1de6fd89.md).
    - `"service-worker"`: A realm whose global object is a [ServiceWorkerGlobalScope](../web-api/Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md).
    - `"worklet"`: A realm whose global object is a [WorkletGlobalScope](https://developer.mozilla.org/en-US/docs/Web/API/WorkletGlobalScope), but not one of the more specific audio or paint worklet global scopes.
    - `"audio-worklet"`: A realm whose global object is an [AudioWorkletGlobalScope](../web-api/Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md).
    - `"paint-worklet"`: A realm whose global object is a [PaintWorkletGlobalScope](../web-api/Web-API-PaintWorkletGlobalScope--2cab821491.md).

## Description

Together with [`script.realmDestroyed`](Web-WebDriver-Reference-BiDi-Modules-script-realmDestroyed--91de4aa23c.md), use this event to monitor the lifetime of JavaScript realms.

When you [subscribe](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to this event, the browser first sends a `script.realmCreated` event for each realm that already exists and is ready to run scripts, and then sends further events as new realms are created.
This means you don't need to call [`script.getRealms`](Web-WebDriver-Reference-BiDi-Modules-script-getRealms--093ac2af1e.md) to discover the realms that existed before you subscribed.

A cross-document navigation creates a new realm for the document, so you receive a new event with a new realm ID.
The realm ID from before the navigation is no longer valid.

## Examples

### Receiving an event when a document is loaded

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) with a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `script.realmCreated`.

If any realms already exist when you subscribe, you receive an event for each of them first.
Then, when a tab loads a document at `https://example.com`, the browser sends the following notification:

```json
{
  "type": "event",
  "method": "script.realmCreated",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "origin": "https://example.com",
    "realm": "7c37f4c0-abcd-1234-ef56-789012345678",
    "type": "window"
  }
}
```

### Receiving an event when a worker starts

Using the same connection and session as in the previous example, suppose the page starts a dedicated worker.

The browser sends the following notification, which has no `context` field because a worker realm doesn't belong to a context.
Instead, `owners` contains the ID of the realm that owns the worker:

```json
{
  "type": "event",
  "method": "script.realmCreated",
  "params": {
    "origin": "https://example.com",
    "owners": ["7c37f4c0-abcd-1234-ef56-789012345678"],
    "realm": "a1b2c3d4-e5f6-4708-9a1b-2c3d4e5f6071",
    "type": "dedicated-worker"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/realmCreated)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/realmCreated)

## See also

- [`script.callFunction`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md) command
- [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) command
- [`script.getRealms`](Web-WebDriver-Reference-BiDi-Modules-script-getRealms--093ac2af1e.md) command
- [`script.realmDestroyed`](Web-WebDriver-Reference-BiDi-Modules-script-realmDestroyed--91de4aa23c.md) event
- [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) command

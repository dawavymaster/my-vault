---
title: MDN — `script.getRealms` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/getRealms
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8b81d9e70dff42128c2953c392f5c08aff4f5b1fea54ad873027cd78d5a4372c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 939
---

# MDN — `script.getRealms` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [AudioWorkletGlobalScope](../web-api/Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md) · [DedicatedWorkerGlobalScope](../web-api/Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) · [PaintWorkletGlobalScope](../web-api/Web-API-PaintWorkletGlobalScope--2cab821491.md) · [ServiceWorkerGlobalScope](../web-api/Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) · [SharedWorkerGlobalScope](../web-api/Web-API-SharedWorkerGlobalScope--cc1de6fd89.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/getRealms) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/getrealms/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/getrealms/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.script.getRealms`

## Reference text

The `script.getRealms` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`script`](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) module returns a list of all [realms](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md).
You can optionally filter the list by [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) or by the [type of realm](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md).

## Syntax

```json-nolint
/* With no parameters */
{
  "method": "script.getRealms",
  "params": {}
}

/* With optional parameters */
{
  "method": "script.getRealms",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "type": "window"
  }
}
```

### Parameters

The `params` field can contain:

- `context` *[optional]*
  - : A string that contains the ID of the context whose realms you want to list.
    Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).
    If not specified, realms of all contexts are returned.
- `type` *[optional]*
  - : A string that contains the [type of realm](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) you want to list.
    It can take one of the following values:
    - `"window"`: A realm whose global object is a [Window](../web-api/Web-API-Window--0813be973f.md).
      This includes [sandbox realms](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md).
    - `"worker"`: A realm whose global object is a [WorkerGlobalScope](../web-api/Web-API-WorkerGlobalScope--22f2def4ea.md), but not one of the more specific dedicated, shared, or service worker global scopes.
    - `"dedicated-worker"`: A realm whose global object is a [DedicatedWorkerGlobalScope](../web-api/Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md).
    - `"shared-worker"`: A realm whose global object is a [SharedWorkerGlobalScope](../web-api/Web-API-SharedWorkerGlobalScope--cc1de6fd89.md).
    - `"service-worker"`: A realm whose global object is a [ServiceWorkerGlobalScope](../web-api/Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md).
    - `"worklet"`: A realm whose global object is a [WorkletGlobalScope](https://developer.mozilla.org/en-US/docs/Web/API/WorkletGlobalScope), but not one of the more specific audio or paint worklet global scopes.
    - `"audio-worklet"`: A realm whose global object is an [AudioWorkletGlobalScope](../web-api/Web-API-AudioWorkletGlobalScope--5f6d1b8c32.md).
    - `"paint-worklet"`: A realm whose global object is a [PaintWorkletGlobalScope](../web-api/Web-API-PaintWorkletGlobalScope--2cab821491.md).

    If the `type` field is not specified, realms of all types are returned.

### Return value

The `result` object in the response contains the following field:

- `realms`
  - : An array of realm objects, one for each matching realm, or an empty array if there are no matching realms.
    The value of the `type` field in each object determines the other fields that are present:
    - `context` *[optional]*
      - : A string that contains the ID of the context to which the realm belongs.
        This field is included only when the `type` field value is `"window"`.
    - `origin`
      - : A string with the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) of the realm.
    - `owners` *[optional]*
      - : A single-element array that contains the ID of the realm that owns the worker.
        This field is included only when the `type` field value is `"dedicated-worker"`.
    - `realm`
      - : A string that contains the ID of the realm.
    - `sandbox` *[optional]*
      - : A string that contains the name of the [sandbox realm](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md).
        This field is included only for a sandbox realm, which is of type `"window"`.
    - `type`
      - : A string that indicates the type of realm.
        See the [`type`](#type) parameter for possible values.

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : A parameter has an invalid type.
    This error is also returned when `type` is not one of the recognized realm types.
- `no such frame`
  - : No context with the given `context` ID is found.

## Description

The `script.getRealms` command lets you discover realm IDs, which you can then pass to commands such as [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md), [`script.callFunction`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md), or [`script.disown`](Web-WebDriver-Reference-BiDi-Modules-script-disown--a6568a4694.md) instead of a context ID.
Since worker and worklet realms have no associated context ID, referring to a realm directly is the only way to run a script in them.

A context can have several realms, so filtering by `context` can return the realm of the active document, any sandbox realms, and any realms of the workers that the document owns.
The realms of child contexts are not included.
To get the realms of a child context, call the command with the ID of that context.

Only realms that are ready to run scripts are returned, so a realm that is still initializing does not appear in the result.
Realm IDs change on each cross-document navigation, so make sure to fetch them again after navigating.

## Examples

### Getting all realms

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md).

Suppose a tab is open at `https://example.com` and the page has started a dedicated worker.
You also created a sandbox realm named `myAutomationSandbox` earlier using [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md).

Send the following message to get every available realm:

```json
{
  "id": 1,
  "method": "script.getRealms",
  "params": {}
}
```

The browser responds with the three realms as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {
    "realms": [
      {
        "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
        "origin": "https://example.com",
        "realm": "7c37f4c0-abcd-1234-ef56-789012345678",
        "type": "window"
      },
      {
        "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
        "origin": "https://example.com",
        "realm": "e4f5a6b7-c8d9-4012-b3c4-d5e6f7a8b9c0",
        "sandbox": "myAutomationSandbox",
        "type": "window"
      },
      {
        "origin": "https://example.com",
        "owners": ["7c37f4c0-abcd-1234-ef56-789012345678"],
        "realm": "a1b2c3d4-e5f6-4708-9a1b-2c3d4e5f6071",
        "type": "dedicated-worker"
      }
    ]
  }
}
```

### Getting only the window realms of one context

Using the same connection and session as in the previous example, suppose you open a second tab at `https://example.net`.
The new tab has its own context.

Send the following message to get only the window realms of the first tab, the one at `https://example.com`:

```json
{
  "id": 2,
  "method": "script.getRealms",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "type": "window"
  }
}
```

The browser responds with only the realms that match the specified `context` and `type`.
The realm of the dedicated worker does not match the `type`, and the realm of the second tab belongs to a different `context`, so both are omitted from the response:

```json
{
  "id": 2,
  "type": "success",
  "result": {
    "realms": [
      {
        "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
        "origin": "https://example.com",
        "realm": "7c37f4c0-abcd-1234-ef56-789012345678",
        "type": "window"
      },
      {
        "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
        "origin": "https://example.com",
        "realm": "e4f5a6b7-c8d9-4012-b3c4-d5e6f7a8b9c0",
        "sandbox": "myAutomationSandbox",
        "type": "window"
      }
    ]
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/getRealms)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/getRealms)

## See also

- [`script.callFunction`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md) command
- [`script.disown`](Web-WebDriver-Reference-BiDi-Modules-script-disown--a6568a4694.md) command
- [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) command
- [`script.realmCreated`](Web-WebDriver-Reference-BiDi-Modules-script-realmCreated--1bf5b3e938.md) event
- [`script.realmDestroyed`](Web-WebDriver-Reference-BiDi-Modules-script-realmDestroyed--91de4aa23c.md) event

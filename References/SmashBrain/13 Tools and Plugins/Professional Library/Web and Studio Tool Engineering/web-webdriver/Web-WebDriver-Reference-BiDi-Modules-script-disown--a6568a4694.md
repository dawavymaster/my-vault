---
title: MDN — `script.disown` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/disown
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 265c386b8647ad0a207387bcd6ae30823419fb88f3bba66515b53939eed363ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 849
---

# MDN — `script.disown` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.getTree` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) · [script module](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) · [`script.callFunction` command](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/disown) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/disown/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/script/disown/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.script.disown`

## Reference text

The `script.disown` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`script`](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) module releases the specified handles returned by the [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) and [`script.callFunction`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md) commands or received in [`script.message`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/message) events.

## Syntax

```json-nolint
/* With required parameters */
{
  "method": "script.disown",
  "params": {
    "handles": ["f1e2d3c4-b5a6-4978-8b9c-0d1e2f3a4b5c"],
    "target": {
      "realm": "7c37f4c0-abcd-1234-ef56-789012345678"
    }
  }
}

/* With required and optional parameters */
{
  "method": "script.disown",
  "params": {
    "handles": ["f1e2d3c4-b5a6-4978-8b9c-0d1e2f3a4b5c"],
    "target": {
      "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
      "sandbox": "myAutomationSandbox"
    }
  }
}
```

### Parameters

The `params` field contains:

- `handles`
  - : An array of strings that specifies the handles to release.
    Any specified handle not found in the target realm is ignored.
    Handles are returned in a `handle` field when a command such as [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) is sent with [`resultOwnership`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) set to `root`.
- `target`
  - : An object that specifies the [realm](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) that owns the specified handles.
    The object must contain either a `context` field or a `realm` field:
    - `context`
      - : A string that contains the ID of the [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) whose active document provides the realm that owns the handles.
        Context IDs are returned by commands such as [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).
    - `realm`
      - : A string that contains the ID of the realm that owns the handles.
        Realm IDs are returned by the [`script.getRealms`](Web-WebDriver-Reference-BiDi-Modules-script-getRealms--093ac2af1e.md) command.
    - `sandbox` *[optional]*
      - : A string that contains the name of the [sandbox realm](Web-WebDriver-Reference-BiDi-Modules-script--f586a6619d.md) that owns the handles.
        For a non-empty name, the browser creates a sandbox realm with that name in the specified context if one doesn't already exist.
        For an empty name (`""`), handles are released from the realm of the active document instead.
        This field is available only when the `target` object contains a `context` field.

### Return value

The `result` field in the response is an empty object (`{}`).

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : Thrown if a required parameter is missing or has an invalid type.
- `no such frame`
  - : Thrown in any of the following cases:
    - No context with the specified `context` ID is found.
    - No realm with the specified `realm` ID is found.

## Description

A handle is a string identifier you can use to refer to an object in subsequent `script` module commands, for example, to pass the object as an argument to [`script.callFunction`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md).
You can use it only in the realm in which it was created.
After a handle is released, you can no longer use it in other `script` commands.
The object isn't necessarily garbage collected.
Other handles or references from the page's own scripts can keep the object alive.

The browser automatically releases handles when their realm is destroyed (see the [`script.realmDestroyed`](Web-WebDriver-Reference-BiDi-Modules-script-realmDestroyed--91de4aa23c.md) event).
You can use `script.disown` to release handles you no longer need before the realm is destroyed.

## Examples

### Releasing a handle using a context ID

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md).
You get an open tab's context ID by using [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).

Suppose the tab's page contains a button, and you evaluate the expression `document.querySelector('button')` by using [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md).
In that command, you pass the context ID in the [`target`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) parameter and set the [`resultOwnership`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) parameter to `root`.
The expression returns the button element, a DOM node that supports a handle.
With `resultOwnership` set to `root`, the browser includes a handle for that element in the response.

When you no longer need the handle for this element, send the following message to release it.
Use the tab's context ID and the returned handle, without navigating or reloading the page between the two commands:

```json
{
  "id": 5,
  "method": "script.disown",
  "params": {
    "handles": ["f1e2d3c4-b5a6-4978-8b9c-0d1e2f3a4b5c"],
    "target": {
      "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f"
    }
  }
}
```

The browser responds with an empty `result` object:

```json
{
  "id": 5,
  "type": "success",
  "result": {}
}
```

### Releasing multiple handles using a realm ID

Using the same connection and session as in the first example, suppose you have two handles for objects in the same realm.
Send the following message to release both handles, using the ID of that realm in `target`:

```json
{
  "id": 6,
  "method": "script.disown",
  "params": {
    "handles": [
      "a9b8c7d6-e5f4-4321-9a8b-7c6d5e4f3a2b",
      "b2c3d4e5-f6a7-4b89-9c0d-1e2f3a4b5c6d"
    ],
    "target": {
      "realm": "7c37f4c0-abcd-1234-ef56-789012345678"
    }
  }
}
```

The browser responds with an empty `result` object:

```json
{
  "id": 6,
  "type": "success",
  "result": {}
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/disown)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/script/disown)

## See also

- [`script.evaluate`](Web-WebDriver-Reference-BiDi-Modules-script-evaluate--4b42fcbb4e.md) command
- [`script.callFunction`](Web-WebDriver-Reference-BiDi-Modules-script-callFunction--76791d5b90.md) command
- [`script.getRealms`](Web-WebDriver-Reference-BiDi-Modules-script-getRealms--093ac2af1e.md) command
- [`script.realmDestroyed`](Web-WebDriver-Reference-BiDi-Modules-script-realmDestroyed--91de4aa23c.md) event

---
title: MDN — `browser.removeUserContext` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/removeUserContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24b25350bbd4e16093104111ba2f7ca3426ffe7ad4789a4dd66a903b89bc2a7d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 335
---

# MDN — `browser.removeUserContext` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: beforeunload event](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) · [`browser.close` command](Web-WebDriver-Reference-BiDi-Modules-browser-close--62cf91c52c.md) · [`browser.createUserContext` command](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/removeUserContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browser/removeusercontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browser/removeusercontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browser.removeUserContext`

## Reference text

The `browser.removeUserContext` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browser`](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) module removes the specified [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) and all its tabs across all windows. Tabs are closed without running the [`beforeunload`](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) event handler functions.

> [!WARNING]
> This command is irreversible, and all storage associated with the user context is permanently deleted.

## Syntax

```json-nolint
{
  "method": "browser.removeUserContext",
  "params": {
    "userContext": "4e4b1f6d-3f1a-4b2e-9f8c-1a2b3c4d5e6f"
  }
}
```

### Parameters

The `params` field contains:

- `userContext`
  - : A string that contains the ID of the user context to remove.
    User context IDs are returned by commands such as [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) or [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md).
    The default user context (`"default"`) cannot be removed.

### Return value

The `result` field in the response is an empty object (`{}`).

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : The `userContext` field is `"default"`. The default user context cannot be removed.
- `no such user context`
  - : No user context with the given user context ID is found.

## Examples

### Removing a user context

Consider a scenario where you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md). After [creating a user context](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) with `browser.createUserContext`, send the following message if you want to remove it:

```json
{
  "id": 1,
  "method": "browser.removeUserContext",
  "params": {
    "userContext": "4e4b1f6d-3f1a-4b2e-9f8c-1a2b3c4d5e6f"
  }
}
```

The browser responds with a successful removal as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {}
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/removeUserContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/removeUserContext)

## See also

- [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) command
- [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) command
- [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md) command
- [`browser.close`](Web-WebDriver-Reference-BiDi-Modules-browser-close--62cf91c52c.md) command
- [`session.end`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/session/end) command

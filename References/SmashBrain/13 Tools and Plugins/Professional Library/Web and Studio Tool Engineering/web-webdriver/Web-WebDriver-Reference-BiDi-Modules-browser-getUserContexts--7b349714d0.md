---
title: MDN — `browser.getUserContexts` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/getUserContexts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d64aa258027b8c466c42312778acfe2bffde190b59bb95deac78617c12f6b5dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 288
---

# MDN — `browser.getUserContexts` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) · [`browser.createUserContext` command](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) · [`browser.removeUserContext` command](Web-WebDriver-Reference-BiDi-Modules-browser-removeUserContext--deaae0afa6.md) · [`session.new` command](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/getUserContexts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browser/getusercontexts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browser/getusercontexts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browser.getUserContexts`

## Reference text

The `browser.getUserContexts` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browser`](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) module returns a list of all current [user contexts](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) in the browser.

## Syntax

```json-nolint
{
  "method": "browser.getUserContexts",
  "params": {}
}
```

### Parameters

None. However, you must include the `params` field and set it to an empty object (`{}`).

### Return value

The following field in the `result` object of the response describes the user contexts in the browser:

- `userContexts`
  - : An array of one or more objects, each representing a user context.
    Each object has the following field:
    - `userContext`
      - : A string that contains the ID that uniquely identifies the user context.
        The default user context has the value `"default"`; it always exists and cannot be removed, so the array is never empty.

## Examples

### Getting a list of user contexts

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), send the following message to get a list of all user contexts:

```json
{
  "id": 1,
  "method": "browser.getUserContexts",
  "params": {}
}
```

When only the default user context exists, the browser responds as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {
    "userContexts": [
      {
        "userContext": "default"
      }
    ]
  }
}
```

### Getting a list of user contexts after creating additional ones

After creating a few user contexts with [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md), send the following message to list all of them:

```json
{
  "id": 2,
  "method": "browser.getUserContexts",
  "params": {}
}
```

The browser responds with all user contexts, including the `default` one, as follows:

```json
{
  "id": 2,
  "type": "success",
  "result": {
    "userContexts": [
      {
        "userContext": "default"
      },
      {
        "userContext": "4e4b1f6d-3f1a-4b2e-9f8c-1a2b3c4d5e6f"
      },
      {
        "userContext": "7d9e2a1b-5c3f-4e6d-8a7b-2c1d0e9f8a7b"
      }
    ]
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/getUserContexts)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/getUserContexts)

## See also

- [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) command
- [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) command
- [`browser.removeUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-removeUserContext--deaae0afa6.md) command

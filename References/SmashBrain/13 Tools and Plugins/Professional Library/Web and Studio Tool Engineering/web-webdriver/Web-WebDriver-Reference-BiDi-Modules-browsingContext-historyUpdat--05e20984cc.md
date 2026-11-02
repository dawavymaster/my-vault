---
title: MDN — `browsingContext.historyUpdated` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/historyUpdated
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f30f8ab9de326feed28acabfd586aaf23bfa2aae9dd9f8b786d2093dc398e97d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 281
---

# MDN — `browsingContext.historyUpdated` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: open() method](../web-api/Web-API-Document-open--fe51924deb.md) · [History: pushState() method](../web-api/Web-API-History-pushState--0aca46369f.md) · [History: replaceState() method](../web-api/Web-API-History-replaceState--d480054be2.md) · [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/historyUpdated) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/historyupdated/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/historyupdated/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.browsingContext.historyUpdated_event`

## Reference text

The `browsingContext.historyUpdated` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module fires when the active URL in a [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) is updated programmatically without a full navigation.

## Event data

The `params` field in the event notification is an object with the following fields:

- `context`
  - : A string that contains the ID of the context in which the history update is occurring.
- `timestamp`
  - : A non-negative integer that represents the time when the event was fired, as milliseconds elapsed since the [epoch](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).
- `url`
  - : A string that contains the updated URL.

## Description

This event fires when [history.pushState()](../web-api/Web-API-History-pushState--0aca46369f.md) or [history.replaceState()](../web-api/Web-API-History-replaceState--d480054be2.md) is called to update the URL, or when [document.open()](../web-api/Web-API-Document-open--fe51924deb.md) is called to replace the document.
These calls change the active URL in the context.

`browsingContext.historyUpdated` fires specifically when the URL is changed programmatically, unlike [`browsingContext.fragmentNavigated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-fragmentNavi--6b9ae9d16d.md), which fires for same-document navigations to a URL fragment.

## Examples

### Receiving an event when `history.pushState()` is called

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) with a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.historyUpdated`.

Suppose [history.pushState()](../web-api/Web-API-History-pushState--0aca46369f.md) is called to update the URL to `https://example.com/new-path`. The browser sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.historyUpdated",
  "params": {
    "context": "5e5e96e8-5247-4f22-9b35-a4a2d841cbaa",
    "timestamp": 1781888825943,
    "url": "https://example.com/new-path"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/historyUpdated)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/historyUpdated)

## See also

- [`browsingContext.navigationStarted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationSt--6923e079f1.md) event
- [`browsingContext.fragmentNavigated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-fragmentNavi--6b9ae9d16d.md) event

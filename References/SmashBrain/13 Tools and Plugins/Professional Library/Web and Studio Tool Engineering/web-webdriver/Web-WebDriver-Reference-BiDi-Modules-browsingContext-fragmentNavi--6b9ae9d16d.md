---
title: MDN — `browsingContext.fragmentNavigated` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/fragmentNavigated
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9e8f83408990351b869271869a581386f11d03a385bb17718b407e76932ac8f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 331
---

# MDN — `browsingContext.fragmentNavigated` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [URI fragment](../web-uri/Web-URI-Reference-Fragment--4ebdbf920a.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.historyUpdated` event](Web-WebDriver-Reference-BiDi-Modules-browsingContext-historyUpdat--05e20984cc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/fragmentNavigated) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/fragmentnavigated/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/fragmentnavigated/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.browsingContext.fragmentNavigated_event`

## Reference text

The `browsingContext.fragmentNavigated` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module fires when a same-document navigation to a [URL fragment](../web-uri/Web-URI-Reference-Fragment--4ebdbf920a.md) occurs in a [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md).

## Event data

The `params` field in the event notification is an object with the following fields:

- `context`
  - : A string that contains the ID of the context in which the fragment navigation is occurring.
- `navigation`
  - : A string that contains the [UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID) that uniquely identifies this navigation.
    If the navigation was started using the [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) or [`browsingContext.reload`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-reload--ce2716d5f7.md) command, this ID matches the `navigation` value in the command's response.
    The same ID is shared by all events related to this navigation, including other navigation events in the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module and events in the [`network`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/network) module.
- `timestamp`
  - : A non-negative integer that represents the time when the event was fired, as milliseconds elapsed since the [epoch](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).
- `url`
  - : A string that contains the updated URL, including the fragment.

## Examples

### Receiving a fragment navigation event

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) with a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.fragmentNavigated`.

Suppose a navigation to a section on `https://example.com/page` occurs. The browser sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.fragmentNavigated",
  "params": {
    "context": "5e5e96e8-5247-4f22-9b35-a4a2d841cbaa",
    "navigation": "a1b2c3d4-5678-90ab-cdef-1234567890ab",
    "timestamp": 1712345678901,
    "url": "https://example.com/page#section-2"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/fragmentNavigated)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/fragmentNavigated)

## See also

- [`browsingContext.navigationStarted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationSt--6923e079f1.md) event
- [`browsingContext.historyUpdated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-historyUpdat--05e20984cc.md) event

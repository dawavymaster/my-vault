---
title: MDN — `browsingContext.navigationCommitted` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/navigationCommitted
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 90d6c2b24e4b060ab4bb07717d3949411a93e1484f1357503f35b1dd57a46bf6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 621
---

# MDN — `browsingContext.navigationCommitted` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.domContentLoaded` event](Web-WebDriver-Reference-BiDi-Modules-browsingContext-domContentLo--bd3e12f7ec.md) · [`browsingContext.fragmentNavigated` event](Web-WebDriver-Reference-BiDi-Modules-browsingContext-fragmentNavi--6b9ae9d16d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/navigationCommitted) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/navigationcommitted/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/navigationcommitted/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.browsingContext.navigationCommitted_event`

## Reference text

The `browsingContext.navigationCommitted` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module fires when the browser commits a cross-document navigation and begins loading the new page.

## Event data

The `params` field in the event notification is an object with the following fields:

- `context`
  - : A string that contains the ID of the context in which the navigation is committed.
- `navigation`
  - : A string that contains the [UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID) that uniquely identifies this navigation.
    If the navigation was started using the [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) or [`browsingContext.reload`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-reload--ce2716d5f7.md) command, this ID matches the `navigation` value in the command's response.
    The same ID is shared by all events related to this navigation, including other navigation events in the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module and events in the [`network`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/network) module.
- `timestamp`
  - : A non-negative integer that represents the time when the event was fired, as milliseconds elapsed since the [epoch](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).
- `url`
  - : A string that contains the URL being loaded, including any basic auth credentials.

## Description

A navigation is committed when the browser has accepted the URL from the server response and begun loading the new page, but before any content has been parsed or rendered. Page content is not yet available at this point.

In the lifecycle of a successful navigation, this event fires after [`browsingContext.navigationStarted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationSt--6923e079f1.md) and before [`browsingContext.domContentLoaded`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-domContentLo--bd3e12f7ec.md) and [`browsingContext.load`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-load--09b4a15015.md) events.

If you set `wait` to `"none"` for the [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) and [`browsingContext.reload`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-reload--ce2716d5f7.md) commands, they return as soon as `browsingContext.navigationCommitted` fires.

This event does not fire for same-document navigations.
For navigations to a URL fragment, see [`browsingContext.fragmentNavigated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-fragmentNavi--6b9ae9d16d.md).
For URL changes made through the History API without a full navigation, see [`browsingContext.historyUpdated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-historyUpdat--05e20984cc.md).

## Examples

### Receiving an event when a cross-document navigation commits

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) with a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.navigationCommitted`.

Suppose you use [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) to load `https://example.com`, passing the context ID you obtain from [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).

The browser first fires a [`browsingContext.navigationStarted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationSt--6923e079f1.md) event (you don't receive that notification because the subscription in this example is only to `browsingContext.navigationCommitted`).

Once the browser accepts the server response and commits to loading the page, it sends the following notification, where the `context` value matches the context ID you passed to `browsingContext.navigate`:

```json
{
  "type": "event",
  "method": "browsingContext.navigationCommitted",
  "params": {
    "context": "9f271a75-04b2-4b35-80cc-e22427d446fc",
    "navigation": "dc716296-7076-4ec0-b446-51c6fb5fefe8",
    "timestamp": 1781715436774,
    "url": "https://example.com"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/navigationCommitted)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/navigationCommitted)

## See also

- [`browsingContext.navigationStarted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationSt--6923e079f1.md) event
- [`browsingContext.navigationFailed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationFa--4e7737c5e8.md) event
- [`browsingContext.fragmentNavigated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-fragmentNavi--6b9ae9d16d.md) event
- [`browsingContext.historyUpdated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-historyUpdat--05e20984cc.md) event

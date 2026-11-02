---
title: MDN — `browsingContext.navigationStarted` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/navigationStarted
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dc5177ad13d262bc210fb0703159f76c2549c575815d2dc8edce82c94e4a72e0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 635
---

# MDN — `browsingContext.navigationStarted` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.domContentLoaded` event](Web-WebDriver-Reference-BiDi-Modules-browsingContext-domContentLo--bd3e12f7ec.md) · [`browsingContext.fragmentNavigated` event](Web-WebDriver-Reference-BiDi-Modules-browsingContext-fragmentNavi--6b9ae9d16d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/navigationStarted) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/navigationstarted/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/navigationstarted/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.browsingContext.navigationStarted_event`

## Reference text

The `browsingContext.navigationStarted` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module fires when a cross-document navigation begins in a [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md).

## Event data

The `params` field in the event notification is an object with the following fields:

- `context`
  - : A string that contains the ID of the context in which the navigation is starting.
- `navigation`
  - : A string that contains the [UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID) that uniquely identifies this navigation.
    If the navigation was started using the [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) or [`browsingContext.reload`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-reload--ce2716d5f7.md) command, this ID matches the `navigation` value in the command's response.
    The same ID is shared by all events related to this navigation, including other navigation events in the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module and events in the [`network`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/network) module.
- `timestamp`
  - : A non-negative integer that represents the time when the event was fired, as milliseconds elapsed since the [epoch](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).
- `url`
  - : A string that contains the URL being loaded.

## Description

The navigation to a different page can be triggered by the [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) or [`browsingContext.reload`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-reload--ce2716d5f7.md) command, by user interaction with elements on the page, or by JavaScript running in the page's context.

For cross-document navigations, this is the first in the sequence of navigation events and fires when the browser begins fetching the URL.
If the navigation succeeds, [`browsingContext.navigationCommitted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationCo--6cf759c48d.md) fires next, when the browser has accepted the response and begun loading the new page.
After that, [`browsingContext.domContentLoaded`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-domContentLo--bd3e12f7ec.md) fires when the HTML has been parsed, and [`browsingContext.load`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-load--09b4a15015.md) fires last when the document and all its subresources have finished loading.
If the navigation fails, [`browsingContext.navigationFailed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationFa--4e7737c5e8.md) fires instead.

> [!NOTE]
> This event is not emitted when the initial `about:blank` page is loaded for a new top-level browsing context.

This event does not fire for same-document navigations.
For navigations to a URL fragment, see [`browsingContext.fragmentNavigated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-fragmentNavi--6b9ae9d16d.md).
For URL changes made through the History API without a full navigation, see [`browsingContext.historyUpdated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-historyUpdat--05e20984cc.md).

## Examples

### Receiving an event when a cross-document navigation starts

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) with a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.navigationStarted`.

Suppose you use [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) to load `https://example.com`, passing the context ID you obtained from [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).

The browser sends the following notification, where the `context` value matches the context ID you passed to `browsingContext.navigate`:

```json
{
  "type": "event",
  "method": "browsingContext.navigationStarted",
  "params": {
    "context": "5e5e96e8-5247-4f22-9b35-a4a2d841cbaa",
    "navigation": "a1b2c3d4-5678-90ab-cdef-1234567890ab",
    "timestamp": 1781646423959,
    "url": "https://example.com"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/navigationStarted)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/navigationStarted)

## See also

- [`browsingContext.navigationCommitted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationCo--6cf759c48d.md) event
- [`browsingContext.navigationFailed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationFa--4e7737c5e8.md) event
- [`browsingContext.fragmentNavigated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-fragmentNavi--6b9ae9d16d.md) event
- [`browsingContext.historyUpdated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-historyUpdat--05e20984cc.md) event

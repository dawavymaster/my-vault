---
title: MDN — `browsingContext.domContentLoaded` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/domContentLoaded
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 928422e2c52713ab1fcefcdcee38afc45ee2418899387333008a1f8ebb1807b4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 559
---

# MDN — `browsingContext.domContentLoaded` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: DOMContentLoaded event](../web-api/Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) · [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.getTree` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/domContentLoaded) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/domcontentloaded/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/domcontentloaded/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.browsingContext.domContentLoaded_event`

## Reference text

The `browsingContext.domContentLoaded` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module fires when the HTML document has been parsed during a cross-document navigation in a [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md).

## Event data

The `params` field in the event notification is an object with the following fields:

- `context`
  - : A string that contains the ID of the context in which the HTML document is being parsed.
- `navigation`
  - : A string that contains the [UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID) that uniquely identifies this navigation.
    If the navigation was started using the [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) or [`browsingContext.reload`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-reload--ce2716d5f7.md) command, this ID matches the `navigation` value in the command's response.
    The same ID is shared by all events related to this navigation, including other navigation events in the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module and events in the [`network`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/network) module.
- `timestamp`
  - : A non-negative integer that represents the time when the event was fired, as milliseconds elapsed since the [epoch](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).
- `url`
  - : A string that contains the URL being loaded.

## Description

In the lifecycle of a successful navigation, this event fires after [`browsingContext.navigationCommitted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationCo--6cf759c48d.md) and before [`browsingContext.load`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-load--09b4a15015.md) events.

At this point, the HTML has been parsed, but subresources such as stylesheets and images may still be loading. This event is equivalent to the [DOMContentLoaded](../web-api/Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event firing in the context.

If you set `wait` to `"interactive"` for the [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) and [`browsingContext.reload`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-reload--ce2716d5f7.md) commands, they return as soon as `browsingContext.domContentLoaded` fires.

## Examples

### Receiving an event when a document is parsed

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) with a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.domContentLoaded`.

Suppose you use [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) to load `https://example.com`, passing the context ID you obtain from [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).

The browser first fires [`browsingContext.navigationStarted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationSt--6923e079f1.md) and [`browsingContext.navigationCommitted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationCo--6cf759c48d.md) events (you don't receive those notifications because the subscription in this example is only to `browsingContext.domContentLoaded`).

Once the HTML has been parsed, the browser sends the following notification, where the `context` value matches the context ID you passed to `browsingContext.navigate`:

```json
{
  "type": "event",
  "method": "browsingContext.domContentLoaded",
  "params": {
    "context": "5e5e96e8-5247-4f22-9b35-a4a2d841cbaa",
    "navigation": "a1b2c3d4-5678-90ab-cdef-1234567890ab",
    "timestamp": 1782342489906,
    "url": "https://example.com"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/domContentLoaded)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/domContentLoaded)

## See also

- [`browsingContext.navigationStarted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationSt--6923e079f1.md) event
- [`browsingContext.navigationCommitted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationCo--6cf759c48d.md) event
- [`browsingContext.load`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-load--09b4a15015.md) event
- [`browsingContext.navigationFailed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationFa--4e7737c5e8.md) event

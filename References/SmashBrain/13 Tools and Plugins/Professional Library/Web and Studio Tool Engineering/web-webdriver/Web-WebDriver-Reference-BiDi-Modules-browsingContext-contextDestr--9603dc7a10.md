---
title: MDN — `browsingContext.contextDestroyed` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/contextDestroyed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8d4977e7017c3fffffd6808af37973a9d6e6510076f3c20a4acf170a0cc1c4ca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 584
---

# MDN — `browsingContext.contextDestroyed` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.close` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-close--d5344d2331.md) · [`browsingContext.contextCreated` event](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextCreat--9331f2212b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/contextDestroyed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/contextdestroyed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/contextdestroyed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.browsingContext.contextDestroyed_event`

## Reference text

The `browsingContext.contextDestroyed` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module fires when a [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) is discarded from the browser, such as when a tab is closed or when an `<iframe>` is removed from the DOM.

## Event data

The `params` field in the event notification is an object with the following fields:

- `children`
  - : An array of [context objects](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) that represents child contexts.
    This event includes the full subtree of child contexts that were discarded ([`maxDepth`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) is `null`).
    An empty array indicates that the context had no children.
- `clientWindow`
  - : A string that contains the ID of the [client window](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) that contained this context.
- `context`
  - : A string that contains the ID of the discarded context.
- `originalOpener`
  - : A string that contains the ID of the context that originally opened this context.
    The value is `null` if the context was opened directly (not by another context).
- `parent`
  - : A string that contains the ID of the parent context.
    The value is `null` if the context had no parent (that is, it was a [top-level context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md)).
    This field is present only for the top-level context in the event data.
- `url`
  - : A string that contains the URL of the context, including the fragment, at the time it was discarded.
- `userContext`
  - : A string that contains the ID of the [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) associated with this context.

## Description

If the [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) was scoped to specific contexts using the [`contexts`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) parameter, the discarded context's ID is automatically removed from that subscription's scope after the event is emitted.

If the discarded context was the only context in the subscription's scope, the subscription itself is automatically removed.

## Examples

### Receiving an event when a tab is closed

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md), an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), and a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.contextDestroyed` active.

When your automation script closes a tab using [`browsingContext.close`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-close--d5344d2331.md), the browser sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.contextDestroyed",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "children": [],
    "originalOpener": null,
    "url": "https://example.com/",
    "userContext": "default",
    "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386",
    "parent": null
  }
}
```

### Receiving an event when a tab with child frames is closed

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md), an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), and a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.contextDestroyed` active.

Suppose a tab that contains two `<iframe>`s is closed. The browser sends the following notification, which includes the full subtree in the `children` field:

```json
{
  "type": "event",
  "method": "browsingContext.contextDestroyed",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "children": [
      {
        "context": "6442450945",
        "children": [],
        "originalOpener": null,
        "url": "https://example.com/frame1.html",
        "userContext": "default",
        "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386"
      },
      {
        "context": "15032385537",
        "children": [],
        "originalOpener": null,
        "url": "https://example.com/frame2.html",
        "userContext": "default",
        "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386"
      }
    ],
    "originalOpener": null,
    "url": "https://example.com/",
    "userContext": "default",
    "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386",
    "parent": null
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/contextDestroyed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/contextDestroyed)

## See also

- [`browsingContext.contextCreated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextCreat--9331f2212b.md) event
- [`browsingContext.close`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-close--d5344d2331.md) command
- [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) command
- [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) command

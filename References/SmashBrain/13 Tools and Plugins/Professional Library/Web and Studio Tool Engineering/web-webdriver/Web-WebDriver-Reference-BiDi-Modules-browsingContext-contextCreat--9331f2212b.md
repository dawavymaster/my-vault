---
title: MDN — `browsingContext.contextCreated` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/contextCreated
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 78b834440d5065f3b9d41791ea63f7e5184a56ec57a956d833906cc5c2d86b10
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 697
---

# MDN — `browsingContext.contextCreated` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.contextDestroyed` event](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextDestr--9603dc7a10.md) · [`browsingContext.create` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/contextCreated) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/contextcreated/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/contextcreated/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.browsingContext.contextCreated_event`

## Reference text

The `browsingContext.contextCreated` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module fires when a new [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) is created in the browser.

## Event data

The `params` field in the event notification is an object with the following fields:

- `children`
  - : An array of [context objects](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) that represents child contexts.
    This event does not include child contexts ([`maxDepth`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) is `0`).
    To retrieve the children of a context, use [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).
- `clientWindow`
  - : A string that contains the ID of the [client window](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) that contains this context.
- `context`
  - : A string that contains the ID of the newly created context.
- `originalOpener`
  - : A string that contains the ID of the context that originally opened this context.
    The value is `null` if the context was opened directly (not by another context).
- `parent`
  - : A string that contains the ID of the parent context.
    The value is `null` if the context has no parent (that is, it is a [top-level context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md)).
- `url`
  - : A string that contains the URL of the context, including the fragment, at the time it was created.
    For newly created contexts, the value is `"about:blank"` because the event fires before any navigation has occurred and content has loaded.
    For existing contexts at subscription time, the value reflects their current URL.
- `userContext`
  - : A string that contains the ID of the [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) associated with this context.

## Description

When you subscribe to this event, the browser immediately fires the event recursively for all contexts that already exist at the time of subscription, starting from top-level contexts down through their children.

If the [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) was scoped to specific contexts using the [`contexts`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) parameter, only child contexts created within those contexts will fire the event.

## Examples

### Receiving an event for a new tab

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md), an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), and a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.contextCreated` active.

When your automation script creates a tab using [`browsingContext.create`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md), the browser sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.contextCreated",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "children": null,
    "originalOpener": null,
    "url": "about:blank",
    "userContext": "default",
    "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386",
    "parent": null
  }
}
```

### Receiving an event for a child context

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md), an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), and a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.contextCreated` active.

Suppose a page containing an `<iframe>` loads. The browser sends the following notification for the new child context:

```json
{
  "type": "event",
  "method": "browsingContext.contextCreated",
  "params": {
    "context": "6442450945",
    "children": null,
    "originalOpener": null,
    "url": "about:blank",
    "userContext": "default",
    "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386",
    "parent": "93ee5bd6-d256-4608-a002-9a8995cc0e5f"
  }
}
```

### Identifying the opener of a context

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md).

Consider a scenario where two tabs are already open: Tab 1 at `https://example.com/page1.html`, and Tab 2 at `https://example.com/page2.html`, which was opened from Tab 1 using `window.open()`. When you subscribe to `browsingContext.contextCreated`, the browser fires events for the two existing contexts. The `originalOpener` field in Tab 2's notification identifies the context that opened it.

The browser sends the following notification for Tab 1:

```json
{
  "type": "event",
  "method": "browsingContext.contextCreated",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "children": null,
    "originalOpener": null,
    "url": "https://example.com/page1.html",
    "userContext": "default",
    "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386",
    "parent": null
  }
}
```

This is immediately followed by the notification for Tab 2:

```json
{
  "type": "event",
  "method": "browsingContext.contextCreated",
  "params": {
    "context": "32ed30da-24ad-459d-8f0d-660526e92d96",
    "children": null,
    "originalOpener": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "url": "https://example.com/page2.html",
    "userContext": "default",
    "clientWindow": "08c697a1-2664-447d-9c88-52bcee3bb386",
    "parent": null
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/contextCreated)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/contextCreated)

## See also

- [`browsingContext.contextDestroyed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextDestr--9603dc7a10.md) event
- [`browsingContext.create`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md) command
- [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) command
- [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) command

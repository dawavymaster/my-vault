---
title: MDN — NavigationCurrentEntryChangeEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigationCurrentEntryChangeEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e9cb1b29686dd6c9fbddcbae5edccdf673313c38c4140c0a32e4ececb85aff5d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — NavigationCurrentEntryChangeEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [History: replaceState() method](Web-API-History-replaceState--d480054be2.md) · [Navigation: back() method](Web-API-Navigation-back--3c06ae1190.md) · [Navigation: navigate() method](Web-API-Navigation-navigate--dba3a7074a.md) · [Navigation: traverseTo() method](Web-API-Navigation-traverseTo--d78aa8655b.md) · [Navigation: updateCurrentEntry() method](Web-API-Navigation-updateCurrentEntry--4df9874f0c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigationCurrentEntryChangeEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationcurrententrychangeevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationcurrententrychangeevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NavigationCurrentEntryChangeEvent`

## Reference text

The **`NavigationCurrentEntryChangeEvent`** interface of the [Navigation API](https://developer.mozilla.org/en-US/docs/Web/API/Navigation%20API) is the event object for the [currententrychange](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currententrychange_event) event, which fires when the [Navigation.currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry) has changed.

This event will fire for same-document navigations (e.g., [back()](Web-API-Navigation-back--3c06ae1190.md) or [traverseTo()](Web-API-Navigation-traverseTo--d78aa8655b.md)), replacements (i.e., a [navigate()](Web-API-Navigation-navigate--dba3a7074a.md) call with `history` set to `replace`), or other calls that change the entry's state (e.g., [updateCurrentEntry()](Web-API-Navigation-updateCurrentEntry--4df9874f0c.md), or the [History API](https://developer.mozilla.org/en-US/docs/Web/API/History%20API)'s [History.replaceState()](Web-API-History-replaceState--d480054be2.md)).

This event fires after the navigation is committed, meaning that the visible URL has changed and the [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) update has occurred. It is useful for migrating from usage of older API features like the [hashchange](https://developer.mozilla.org/en-US/docs/Web/API/Window/hashchange_event) or [popstate](Web-API-Window-popstate_event--bf56a5c094.md) events.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationCurrentEntryChangeEvent)

## Constructor

- [NavigationCurrentEntryChangeEvent()](https://developer.mozilla.org/en-US/docs/Web/API/NavigationCurrentEntryChangeEvent/NavigationCurrentEntryChangeEvent)
  - : Creates a new `NavigationCurrentEntryChangeEvent` object instance.

## Instance properties

_Inherits properties from its parent, [Event](Web-API-Event--dafe6b375e.md)._

- [from](https://developer.mozilla.org/en-US/docs/Web/API/NavigationCurrentEntryChangeEvent/from) *[read-only]*
  - : Returns the [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) that was navigated from.
- [navigationType](https://developer.mozilla.org/en-US/docs/Web/API/NavigationCurrentEntryChangeEvent/navigationType) *[read-only]*
  - : Returns the type of the navigation that resulted in the change.

## Examples

Navigation data reporting:

```js
navigation.addEventListener("currententrychange", () => {
  const data = navigation.currentEntry.getState();
  submitAnalyticsData(data.analytics);
});
```

Setting up a per-entry event:

```js
navigation.addEventListener("currententrychange", () => {
  navigation.currentEntry.addEventListener("dispose", genericDisposeHandler);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationCurrentEntryChangeEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationCurrentEntryChangeEvent)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
- [Navigation API explainer](https://github.com/WICG/navigation-api/blob/main/README.md)
- [Navigation API live demo](https://mdn.github.io/dom-examples/navigation-api/) ([view demo source](https://github.com/mdn/dom-examples/tree/main/navigation-api))

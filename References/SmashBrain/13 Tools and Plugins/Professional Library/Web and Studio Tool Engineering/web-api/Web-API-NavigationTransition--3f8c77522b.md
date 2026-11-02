---
title: MDN — NavigationTransition
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b1771a83dd8c0003d0288b1399b329d58e16a6f5659bdd337f47900bbb6d5b7a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — NavigationTransition

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NavigateEvent: intercept() method](Web-API-NavigateEvent-intercept--40172daaf8.md) · [Navigation: navigate event](Web-API-Navigation-navigate_event--be94c3783a.md) · [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationtransition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigationtransition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NavigationTransition`

## Reference text

The **`NavigationTransition`** interface of the [Navigation API](https://developer.mozilla.org/en-US/docs/Web/API/Navigation%20API) represents an ongoing navigation — a navigation that hasn't yet reached the [navigatesuccess](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigatesuccess_event) or [navigateerror](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigateerror_event) stage.

It is accessed via the [Navigation.transition](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/transition) property.
Note that this property is only populated while the [`intercept()`](Web-API-NavigateEvent-intercept--40172daaf8.md) handler is unresolved (i.e., during a [navigation interception](Web-API-Navigation-navigate_event--be94c3783a.md)), and is otherwise `null`.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition)

## Instance properties

- [committed](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition/committed) *[read-only]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills when [Navigation.currentEntry](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/currentEntry) is updated and the new URL is displayed in the browser, marking the navigation as committed.
- [finished](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition/finished) *[read-only]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills at the same time the [navigatesuccess](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigatesuccess_event) event fires, or rejects at the same time the [navigateerror](https://developer.mozilla.org/en-US/docs/Web/API/Navigation/navigateerror_event) event fires.
- [from](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition/from) *[read-only]*
  - : Returns the [NavigationHistoryEntry](Web-API-NavigationHistoryEntry--33faf7cf28.md) that the transition is coming from.
- [navigationType](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition/navigationType) *[read-only]*
  - : Returns the type of the ongoing navigation.
- [to](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition/to) *[read-only]* *[experimental]*
  - : Returns the [NavigationDestination](https://developer.mozilla.org/en-US/docs/Web/API/NavigationDestination) that the transition is navigating to.

## Examples

```js
async function cleanupNavigation() {
  await navigation.transition.finished;
  // Navigation has completed successfully
  // Cleanup any ongoing monitoring
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NavigationTransition)

## See also

- [Modern client-side routing: the Navigation API](https://developer.chrome.com/docs/web-platform/navigation-api/)
- [Navigation API explainer](https://github.com/WICG/navigation-api/blob/main/README.md)
- [Navigation API live demo](https://mdn.github.io/dom-examples/navigation-api/) ([view demo source](https://github.com/mdn/dom-examples/tree/main/navigation-api))

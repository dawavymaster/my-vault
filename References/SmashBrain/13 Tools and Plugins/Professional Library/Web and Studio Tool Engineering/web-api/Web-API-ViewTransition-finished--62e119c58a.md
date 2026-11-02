---
title: 'MDN — ViewTransition: finished property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/finished
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ef49629d6e0f0b3fcd20b6af287feddbd020fef134800723ab2d258e42c93019
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 204
---

# MDN — ViewTransition: finished property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: startViewTransition() method](Web-API-Document-startViewTransition--436016824b.md) · [Navigation API](Web-API-Navigation_API--51e1e0df0f.md) · [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/finished) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewtransition/finished/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewtransition/finished/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ViewTransition.finished`

## Reference text

The **`finished`** read-only property of the
[ViewTransition](Web-API-ViewTransition--46e9c090bf.md) interface is a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills once the transition animation is finished, and the new page view is visible and interactive to the user.

`finished` will only reject in the case of a same-document (SPA) transition, if the callback passed to [document.startViewTransition()](Web-API-Document-startViewTransition--436016824b.md) throws or returns a promise that rejects. This would indicate that the new state of the page wasn't created.

If a transition animation fails to start or is skipped during the transition using [ViewTransition.skipTransition()](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/skipTransition), the end state is still reached therefore `finished` will still fulfill.

## Value

A Promise.

## Examples

### Different transitions for different navigations

Sometimes certain navigations will require specifically tailored transitions, for example, a "back" navigation may want a different transition to a "forward" navigation. The best way to handle such cases is to set a class name on the `<html>` element, handle the transition — applying the correct animation using a tailored selector — and then remove the class name once the transition is finished.

```js
async function handleTransition() {
  if (isBackNavigation) {
    document.documentElement.classList.add("back-transition");
  }

  const transition = document.startViewTransition(() =>
    updateTheDOMSomehow(data),
  );

  try {
    await transition.finished;
  } finally {
    document.documentElement.classList.remove("back-transition");
  }
}
```

> [!NOTE]
> `isBackNavigation` isn't a built-in feature; it's a theoretical function that could be implemented using the [Navigation API](Web-API-Navigation_API--51e1e0df0f.md) or similar.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/finished)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/finished)

## See also

- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/)

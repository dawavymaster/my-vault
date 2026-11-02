---
title: MDN — MediaQueryList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fe0e3f575d33d356bd6799ad1c9e96e63b1918f02ecf572ca96d78a0f8bc15ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 434
---

# MDN — MediaQueryList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [Document](Web-API-Document--50ea3a2869.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [EventTarget: removeEventListener() method](Web-API-EventTarget-removeEventListener--92c435a228.md) · [Window](Web-API-Window--0813be973f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediaquerylist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediaquerylist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaQueryList`

## Reference text

A **`MediaQueryList`** object stores information on a [media query](../web-css/Web-CSS-Guides-Media_queries--5f79203313.md) applied to a document, with support for both immediate and event-driven matching against the state of the document.

You can create a `MediaQueryList` by calling [matchMedia()](Web-API-Window-matchMedia--8e8b5413b9.md) on the [window](Web-API-Window--0813be973f.md) object. The resulting object handles sending notifications to listeners when the media query state changes (i.e., when the media query test starts or stops evaluating to `true`).

This is very useful for adaptive design, since this makes it possible to observe a document to detect when its media queries change, instead of polling the values periodically, and allows you to programmatically make changes to a document based on media query status.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList)

## Instance properties

_The `MediaQueryList` interface inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [matches](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/matches) *[read-only]*
  - : A boolean value that returns `true` if the [document](Web-API-Document--50ea3a2869.md) currently matches the media query list, or `false` if not.
- [media](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/media) *[read-only]*
  - : A string representing a serialized media query.

## Instance methods

_The `MediaQueryList` interface inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [addListener()](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/addListener) *[deprecated]*
  - : Adds to the `MediaQueryList` a callback which is invoked whenever the media query status—whether or not the document matches the media queries in the list—changes. This method exists primarily for backward compatibility; if possible, you should instead use [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to watch for the [change](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/change_event) event.
- [removeListener()](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/removeListener) *[deprecated]*
  - : Removes the specified listener callback from the callbacks to be invoked when the `MediaQueryList` changes media query status, which happens any time the document switches between matching and not matching the media queries listed in the `MediaQueryList`. This method has been kept for backward compatibility; if possible, you should generally use [removeEventListener()](Web-API-EventTarget-removeEventListener--92c435a228.md) to remove change notification callbacks (which should have previously been added using `addEventListener()`).

## Events

_The following events are delivered to `MediaQueryList` objects:_

- [change](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/change_event)
  - : Sent to the `MediaQueryList` when the result of running the media query against the document changes. For example, if the media query is `(width >= 400px)`, the `change` event is fired any time the width of the document's [viewport](../glossary/Glossary-Viewport--80a2af57d9.md) changes such that its width moves across the 400px boundary in either direction.

## Examples

This example creates a `MediaQueryList` and then sets up a listener to detect when the media query status changes, running a custom function when it does to change the appearance of the page.

```js
const para = document.querySelector("p");
const mql = window.matchMedia("(width <= 600px)");

function screenTest(e) {
  if (e.matches) {
    /* the viewport is 600 pixels wide or less */
    para.textContent = "This is a narrow screen — less than 600px wide.";
    document.body.style.backgroundColor = "red";
  } else {
    /* the viewport is more than 600 pixels wide */
    para.textContent = "This is a wide screen — more than 600px wide.";
    document.body.style.backgroundColor = "blue";
  }
}

mql.addEventListener("change", screenTest);
```

> [!NOTE]
> You can find this example on GitHub (see the [source code](https://github.com/mdn/dom-examples/blob/main/mediaquerylist/index.html), and also see it [running live](https://mdn.github.io/dom-examples/mediaquerylist/index.html)).

You can find other examples on the individual property and method pages.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList)

## See also

- [Media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [Using media queries from code](../web-css/Web-CSS-Guides-Media_queries-Testing--1ee51b51fd.md)
- [window.matchMedia()](Web-API-Window-matchMedia--8e8b5413b9.md)
- [MediaQueryListEvent](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryListEvent)
- The article [Window.devicePixelRatio](Web-API-Window-devicePixelRatio--1abff58403.md) also has a useful example

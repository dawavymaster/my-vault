---
title: 'MDN — Window: opener property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/opener
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aec9905e537ecb93edeb9c5633db31c3ab9d8ed25fe78aa9b3e9ce3921b0150a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 376
---

# MDN — Window: opener property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Window](Web-API-Window--0813be973f.md) · [Window: close() method](Web-API-Window-close--4a24a51c44.md) · [Window: location property](Web-API-Window-location--ecdb89d87d.md) · [Window: open() method](Web-API-Window-open--d2ca9b46c1.md) · [Window: postMessage() method](Web-API-Window-postMessage--9e3b12bb0e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/opener) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/opener/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/opener/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Window.opener`

## Reference text

The [Window](Web-API-Window--0813be973f.md) interface's
**`opener`** property returns a reference to the window that
opened the window, either with [open()](Web-API-Window-open--d2ca9b46c1.md), or by navigating
a link with a [`target`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) attribute.

In other words, if window `A` opens window `B`,
`B.opener` returns `A`.

## Value

A [Window](Web-API-Window--0813be973f.md)-like object referring to the window that opened the current
window (using [window.open()](Web-API-Window-open--d2ca9b46c1.md), or by a link with [`target`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) attribute set). If this window was not opened by being linked to or created by
another, returns [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md).

If the opener is not on the same origin as the current page, functionality of the
opener object is limited. For example, variables and functions on the window object are
not accessible. However, navigation of the opener window is possible, which means that
the opened page can open a URL in the original tab or window. In some cases, this makes
phishing attacks possible, where a trusted page that is opened in the original window is
replaced by a phishing page by the newly opened page.

To be exact, for cross-origin opener objects, the following properties are available:

- [window](Web-API-Window-window--7e6ad3ede4.md)
- [self](https://developer.mozilla.org/en-US/docs/Web/API/Window/self)
- [location](Web-API-Window-location--ecdb89d87d.md): with only the [Location.replace](https://developer.mozilla.org/en-US/docs/Web/API/Location/replace) and [Location.href](https://developer.mozilla.org/en-US/docs/Web/API/Location/href) properties available
- [close](Web-API-Window-close--4a24a51c44.md)
- [closed](https://developer.mozilla.org/en-US/docs/Web/API/Window/closed)
- [focus](https://developer.mozilla.org/en-US/docs/Web/API/Window/focus)
- [blur](https://developer.mozilla.org/en-US/docs/Web/API/Window/blur)
- [frames](https://developer.mozilla.org/en-US/docs/Web/API/Window/frames)
- [length](https://developer.mozilla.org/en-US/docs/Web/API/Window/length)
- [top](https://developer.mozilla.org/en-US/docs/Web/API/Window/top)
- `opener`
- [parent](https://developer.mozilla.org/en-US/docs/Web/API/Window/parent)
- [postMessage](Web-API-Window-postMessage--9e3b12bb0e.md)
- `window[0]`, `window[1]`, etc.

In addition, there are a few properties: [`then`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md), [\[Symbol.toStringTag\]](../web-javascript/Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md), [\[Symbol.hasInstance\]](../web-javascript/Web-JavaScript-Reference-Global_Objects-Symbol-hasInstance--f7ef73504b.md), [\[Symbol.isConcatSpreadable\]](../web-javascript/Web-JavaScript-Reference-Global_Objects-Symbol-isConcatSpreadable--74cb1500d6.md), which are used by various JavaScript operations. These properties have values `undefined`. All other properties generate a `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md) when accessed.

In the following cases, the browser does not populate `window.opener`, but
leaves it [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md):

- The opener can be omitted by specifying
  [`rel=noopener`](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) on a link, or passing
  `noopener` in the [windowFeatures](Web-API-Window-open--d2ca9b46c1.md) parameter.
- Windows opened because of links with a [`target`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) of `_blank` don't get an `opener`, unless explicitly
  requested with [`rel=opener`](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md).
- Having a [Cross-Origin-Opener-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md) header with a value of
  `same-origin` prevents setting `opener`. Since the new window is
  loaded in a different browsing context, it won't have a reference to the opening
  window.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/opener)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/opener)

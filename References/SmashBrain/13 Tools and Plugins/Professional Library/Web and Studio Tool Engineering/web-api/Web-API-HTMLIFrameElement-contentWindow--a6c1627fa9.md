---
title: 'MDN — HTMLIFrameElement: contentWindow property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/contentWindow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd35f8ed51f55de05c5dbcec1be6897ee14e419ebd51eb2581e73bcd85e8ee1a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — HTMLIFrameElement: contentWindow property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLIFrameElement](Web-API-HTMLIFrameElement--cd95a900af.md) · [Window](Web-API-Window--0813be973f.md) · [Window: postMessage() method](Web-API-Window-postMessage--9e3b12bb0e.md) · [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/contentWindow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmliframeelement/contentwindow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmliframeelement/contentwindow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLIFrameElement.contentWindow`

## Reference text

The **`contentWindow`** property returns the [Window](Web-API-Window--0813be973f.md) object of an [HTMLIFrameElement](Web-API-HTMLIFrameElement--cd95a900af.md).

This attribute is read-only.

## Value

A [Window](Web-API-Window--0813be973f.md) object.

## Description

Access to the [Window](Web-API-Window--0813be973f.md) returned by `contentWindow` is subject to the rules defined by the [same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md), meaning that if the iframe is same-origin with the parent, then the parent can access the iframe's document and its internal DOM, and if they are cross-origin, it gets very limited access to the window's attributes. See ["Cross-origin script API access"](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) for details.

Pages can also use this property to find out which iframe sent a message using [Window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md), by comparing it with the message event's [source](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/source) property.

## Examples

### Accessing an iframe's document

This example modifies the `style` attribute of the document body.

Note that this only works if the iframe's window is same-origin with its parent: otherwise attempting to access `contentWindow.document` will throw an exception.

```js
const iframe = document.querySelector("iframe").contentWindow;

iframe.document.querySelector("body").style.backgroundColor = "blue";
// this would turn the 1st iframe in document blue.
```

### Mapping message sources to iframes

This example could run in a page that hosts several iframes, any of which can send it messages using [Window.postMessage()](Web-API-Window-postMessage--9e3b12bb0e.md). When the page receives a message, it wants to know which iframe contains the window that sent the message.

To do this, when it receives a message, the page first checks that the message was from the expected origin, and then finds the iframe that was the source of the message by comparing the message event's [source](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/source) property with the iframe's `contentWindow` property.

```js
const expectedOrigin = "https://example.org";

const iframes = Array.from(document.querySelectorAll("iframe"));

window.addEventListener("message", (e) => {
  if (e.origin !== expectedOrigin) return;

  const sourceIframe = iframes.find(
    (iframe) => iframe.contentWindow === e.source,
  );

  console.log(sourceIframe);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/contentWindow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/contentWindow)

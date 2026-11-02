---
title: MDN — `browsingContext` module
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f6d67767f42d95c30aef1c9bca5222291a288c4b84ce0ccd88d955ff58432fbd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 535
---

# MDN — `browsingContext` module

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) · [`browsingContext.activate` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-activate--96f0f0eb38.md) · [`browsingContext.captureScreenshot` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-captureScree--256491e0a3.md) · [`browsingContext.close` command](Web-WebDriver-Reference-BiDi-Modules-browsingContext-close--d5344d2331.md) · [`browsingContext.contextCreated` event](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextCreat--9331f2212b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `listing-page`
- browser-compat: `webdriver.bidi.browsingContext`

## Reference text

The **`browsingContext`** module contains commands and events for managing contexts.

## Contexts

A context is a navigable that can load a document, such as a tab, an iframe, or a popup.
Each context has a unique string identifier called a context ID that is used to reference it across commands and events.

There are two types of contexts:

- **Top-level context**
  - : This type of context has no parent, corresponding to a browser tab or a standalone window.
    Top-level contexts belong to a [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) and live inside a [client window](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md).
- **Child context**
  - : This type of context is nested inside a top-level context, such as an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).
    Child contexts are returned as children of their parent by [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md).

For example, if you open a browser window and navigate to `https://example.com`, that creates one top-level context with its own context ID.
If that page contains an `<iframe>` loading `https://other.com`, that creates a child context nested under the top-level context.
Opening a new tab creates a second top-level context with its own context ID.
Calling [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md) would return both top-level contexts, with the first one having a child context.

## Commands

- [`browsingContext.activate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-activate--96f0f0eb38.md)
- [`browsingContext.captureScreenshot`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-captureScree--256491e0a3.md)
- [`browsingContext.close`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-close--d5344d2331.md)
- [`browsingContext.create`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-create--a553bd6198.md)
- [`browsingContext.getTree`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-getTree--59f9aa14e3.md)
- [`browsingContext.handleUserPrompt`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-handleUserPr--e246a12826.md)
- [`browsingContext.locateNodes`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-locateNodes--ebad07660e.md)
- [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md)
- [`browsingContext.print`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-print--da13718828.md)
- [`browsingContext.reload`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-reload--ce2716d5f7.md)
- [`browsingContext.setViewport`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-setViewport--8c2b313ce4.md)
- [`browsingContext.traverseHistory`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-traverseHist--12def15b5b.md)

## Events

- [`browsingContext.contextCreated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextCreat--9331f2212b.md)
- [`browsingContext.contextDestroyed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-contextDestr--9603dc7a10.md)
- [`browsingContext.domContentLoaded`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-domContentLo--bd3e12f7ec.md)
- [`browsingContext.downloadEnd`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-downloadEnd--4475fa8ad4.md)
- [`browsingContext.downloadWillBegin`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-downloadWill--22aebb11e7.md)
- [`browsingContext.fragmentNavigated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-fragmentNavi--6b9ae9d16d.md)
- [`browsingContext.historyUpdated`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-historyUpdat--05e20984cc.md)
- [`browsingContext.load`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-load--09b4a15015.md)
- [`browsingContext.navigationCommitted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationCo--6cf759c48d.md)
- [`browsingContext.navigationFailed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationFa--4e7737c5e8.md)
- [`browsingContext.navigationStarted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationSt--6923e079f1.md)
- [`browsingContext.userPromptClosed`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-userPromptCl--4aa4a9a9ea.md)
- [`browsingContext.userPromptOpened`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-userPromptOp--8a67b4c36c.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext)

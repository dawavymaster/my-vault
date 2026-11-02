---
title: MDN — `browsingContext.downloadWillBegin` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/downloadWillBegin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6afc16d27272b254cbcc9b940572e20e97adf43a71ac6125865e39c6d6c3ab09
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 501
---

# MDN — `browsingContext.downloadWillBegin` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [Content-Disposition header](../web-http/Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) · [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser.setDownloadBehavior` command](Web-WebDriver-Reference-BiDi-Modules-browser-setDownloadBehavior--960295b032.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/downloadWillBegin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/downloadwillbegin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/downloadwillbegin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.browsingContext.downloadWillBegin_event`

## Reference text

The `browsingContext.downloadWillBegin` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module fires when the browser is about to start a file download.

## Event data

The `params` field in the event notification is an object with the following fields:

- `context`
  - : A string that contains the ID of the [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) in which the download was triggered.
- `download`
  - : A string that contains the [UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID) that uniquely identifies this download.
    The same ID is included in the corresponding [`browsingContext.downloadEnd`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-downloadEnd--4475fa8ad4.md) event, so you can correlate the two.
- `navigation`
  - : A string that contains the [UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID) that uniquely identifies the associated navigation, or `null` if the download is not associated with a navigation.
    If the navigation was started using the [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) or [`browsingContext.reload`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-reload--ce2716d5f7.md) command, this ID matches the `navigation` value in the command's response.
    The same ID is shared by other events that fire for this navigation, such as [`browsingContext.navigationStarted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationSt--6923e079f1.md) and [`network`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/network) module events.
- `suggestedFilename`
  - : A string that contains the filename that the browser suggests for the download.
- `timestamp`
  - : A non-negative integer that represents the time when the event was fired, as milliseconds elapsed since the [epoch](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).
- `url`
  - : A string that contains the URL of the download.

## Description

A download can start in several ways. For example, it can start when a link with the [`download`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) attribute is activated. It can also start when the browser receives a response with a [`Content-Disposition`](../web-http/Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) header that marks the resource as an attachment.

After this event fires, the browser determines whether to allow the download and where to save it, based on the download behavior configured using [`browser.setDownloadBehavior`](Web-WebDriver-Reference-BiDi-Modules-browser-setDownloadBehavior--960295b032.md).

## Examples

### Receiving an event when a download starts

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md), an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), and a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.downloadWillBegin` active.

Suppose a link on the page points to `https://example.com/files/report.pdf`.
Before starting the download, the browser sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.downloadWillBegin",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "download": "6bfa8781-e33c-4f2c-8e63-4d0f6dc5d1a1",
    "navigation": "0e2f4d20-8f0a-4de7-9749-1b12a0d6c8b0",
    "suggestedFilename": "report.pdf",
    "timestamp": 1737033600000,
    "url": "https://example.com/files/report.pdf"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/downloadWillBegin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/downloadWillBegin)

## See also

- [`browsingContext.downloadEnd`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-downloadEnd--4475fa8ad4.md) event
- [`browser.setDownloadBehavior`](Web-WebDriver-Reference-BiDi-Modules-browser-setDownloadBehavior--960295b032.md) command
- [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) command

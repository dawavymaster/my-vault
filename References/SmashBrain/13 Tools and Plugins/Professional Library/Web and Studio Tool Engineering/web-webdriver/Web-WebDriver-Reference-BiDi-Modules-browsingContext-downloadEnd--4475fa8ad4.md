---
title: MDN — `browsingContext.downloadEnd` event
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/downloadEnd
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aa5ec986c59ea366823627558ad2953ddc1403acdf86c3038a64864aed96d73c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 539
---

# MDN — `browsingContext.downloadEnd` event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser.setDownloadBehavior` command](Web-WebDriver-Reference-BiDi-Modules-browser-setDownloadBehavior--960295b032.md) · [`browsingContext` module](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) · [`browsingContext.downloadWillBegin` event](Web-WebDriver-Reference-BiDi-Modules-browsingContext-downloadWill--22aebb11e7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/downloadEnd) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/downloadend/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browsingcontext/downloadend/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-event`
- browser-compat: `webdriver.bidi.browsingContext.downloadEnd_event`

## Reference text

The `browsingContext.downloadEnd` [event](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browsingContext`](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) module fires when a file download finishes, either because it completed or because it was canceled.

## Event data

The `params` field in the event notification is an object that includes a `status` field.
The value of `status` determines which additional fields are present.

- `context`
  - : A string that contains the ID of the [context](Web-WebDriver-Reference-BiDi-Modules-browsingContext--d4a7f6cd1c.md) in which the download occurred.
- `download`
  - : A string that contains the [UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID) that uniquely identifies this download.
    The same ID is included in the corresponding [`browsingContext.downloadWillBegin`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-downloadWill--22aebb11e7.md) event, so you can correlate the two.
- `filepath` *[optional]*
  - : A string that contains the path where the browser saved the downloaded file, or `null` if the path is not available.
    This field is included only when the [`status`](#status) field value is `"complete"`.
- `navigation`
  - : A string that contains the [UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID) that uniquely identifies the associated navigation, or `null` if the download is not associated with a navigation.
    If the navigation was started using the [`browsingContext.navigate`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigate--1755381085.md) or [`browsingContext.reload`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-reload--ce2716d5f7.md) command, this ID matches the `navigation` value in the command's response.
    The same ID is shared by other events that fire for this navigation, such as [`browsingContext.navigationStarted`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-navigationSt--6923e079f1.md) and [`network`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/network) module events.
- `status`
  - : A string that indicates the result of the download.
    It has one of the following values:
    - `"canceled"`: The download was canceled before it completed.
    - `"complete"`: The download completed successfully.
- `timestamp`
  - : A non-negative integer that represents the time when the event was fired, as milliseconds elapsed since the [epoch](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md).
- `url`
  - : A string that contains the URL of the download.

## Examples

### Receiving an event when a download completes

Assume you have a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md), an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), and a [subscription](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) to `browsingContext.downloadEnd` active.

Suppose a download finishes and the browser saves the file to disk.
The browser then sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.downloadEnd",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "download": "6bfa8781-e33c-4f2c-8e63-4d0f6dc5d1a1",
    "filepath": "/home/user/Downloads/report.pdf",
    "navigation": "0e2f4d20-8f0a-4de7-9749-1b12a0d6c8b0",
    "status": "complete",
    "timestamp": 1737033601500,
    "url": "https://example.com/files/report.pdf"
  }
}
```

### Receiving an event when a download is canceled

Using the same connection, session, and subscription as in the previous example, suppose the [`type`](Web-WebDriver-Reference-BiDi-Modules-browser-setDownloadBehavior--960295b032.md) field of the `downloadBehavior` object passed to the `browser.setDownloadBehavior` command is set to `"denied"`.
This causes the browser to reject the download rather than save it.
In this case, the browser sends the following notification:

```json
{
  "type": "event",
  "method": "browsingContext.downloadEnd",
  "params": {
    "context": "93ee5bd6-d256-4608-a002-9a8995cc0e5f",
    "download": "6bfa8781-e33c-4f2c-8e63-4d0f6dc5d1a1",
    "navigation": "0e2f4d20-8f0a-4de7-9749-1b12a0d6c8b0",
    "status": "canceled",
    "timestamp": 1737033601500,
    "url": "https://example.com/files/report.pdf"
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/downloadEnd)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browsingContext/downloadEnd)

## See also

- [`browsingContext.downloadWillBegin`](Web-WebDriver-Reference-BiDi-Modules-browsingContext-downloadWill--22aebb11e7.md) event
- [`browser.setDownloadBehavior`](Web-WebDriver-Reference-BiDi-Modules-browser-setDownloadBehavior--960295b032.md) command
- [`session.subscribe`](Web-WebDriver-Reference-BiDi-Modules-session-subscribe--0f61f75a3c.md) command

---
title: MDN — `browser.setDownloadBehavior` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/setDownloadBehavior
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b3ad0ca877afcfb5be806c9a13f2a01a6090eb367ef4a2d599cd5a6f499ecd3c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 553
---

# MDN — `browser.setDownloadBehavior` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) · [`browser.createUserContext` command](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) · [`browser.getUserContexts` command](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md) · [`session.new` command](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/setDownloadBehavior) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browser/setdownloadbehavior/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browser/setdownloadbehavior/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browser.setDownloadBehavior`

## Reference text

The `browser.setDownloadBehavior` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browser`](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) module allows file downloads to a specified folder, blocks file downloads entirely, or resets the behavior to the browser's default. The behavior can be configured for all or some [user contexts](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md).

## Syntax

```json-nolint
/* With required parameters */
{
  "method": "browser.setDownloadBehavior",
  "params": {
    "downloadBehavior": {
      "type": "allowed",
      "destinationFolder": "/tmp/downloads"
    }
  }
}

/* With required and optional parameters */
{
  "method": "browser.setDownloadBehavior",
  "params": {
    "downloadBehavior": {
      "type": "allowed",
      "destinationFolder": "/tmp/downloads"
    },
    "userContexts": ["4e4b1f6d-3f1a-4b2e-9f8c-1a2b3c4d5e6f"]
  }
}
```

### Parameters

The `params` field contains:

- `downloadBehavior`
  - : An object with the following fields, or `null` to reset to the browser's default download behavior:
    - `type`
      - : A string that specifies whether downloads are allowed or blocked. Valid values are:
        - `"allowed"`: Indicates that downloads are permitted. When this value is set, the `destinationFolder` field is required.
        - `"denied"`: Indicates that downloads are blocked.
    - `destinationFolder`
      - : A string that specifies the path to the folder where downloaded files are saved.
        This field is required when `type` is `"allowed"`.
- `userContexts` *[optional]*
  - : An array of strings where each string is the ID of a [user context](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) in which to apply the download behavior.
    User context IDs are returned by commands such as [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) or [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md).
    - If included, the specified download behavior is applied to each listed user context. If `downloadBehavior` is `null`, the per-context override is reset for each listed user context.
    - If not included, the specified download behavior is applied as a global default to all user contexts.

### Return value

The `result` field in the response is an empty object (`{}`).

### Errors

- [`invalid argument`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidArgument)
  - : A required parameter is missing or has an invalid type.
- `unsupported operation`
  - : The browser does not support the specified download behavior.
- `no such user context`
  - : No user context with the given user context ID is found.

## Examples

### Allowing downloads to a specific folder

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), send the following message to set the global download behavior and direct downloads to a specific folder:

```json
{
  "id": 1,
  "method": "browser.setDownloadBehavior",
  "params": {
    "downloadBehavior": {
      "type": "allowed",
      "destinationFolder": "/home/user/downloads"
    }
  }
}
```

The browser responds as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {}
}
```

### Allowing downloads in multiple user contexts

To allow downloads in multiple user contexts, get the user context IDs using [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) or [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md), and then send the following message to direct downloads to a specified folder:

```json
{
  "id": 2,
  "method": "browser.setDownloadBehavior",
  "params": {
    "downloadBehavior": {
      "type": "allowed",
      "destinationFolder": "/home/user/downloads/user-context"
    },
    "userContexts": [
      "4e4b1f6d-3f1a-4b2e-9f8c-1a2b3c4d5e6f",
      "9c2d8e45-fb12-4a67-bc34-567890abcdef"
    ]
  }
}
```

The browser responds as follows:

```json
{
  "id": 2,
  "type": "success",
  "result": {}
}
```

### Blocking downloads in a specific user context

To block downloads in a specific user context, first obtain the user context ID using [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) or [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md). Then send the following message:

```json
{
  "id": 3,
  "method": "browser.setDownloadBehavior",
  "params": {
    "downloadBehavior": {
      "type": "denied"
    },
    "userContexts": ["4e4b1f6d-3f1a-4b2e-9f8c-1a2b3c4d5e6f"]
  }
}
```

The browser responds as follows:

```json
{
  "id": 3,
  "type": "success",
  "result": {}
}
```

### Resetting download behavior to the browser default

Send the following message to reset the global download behavior back to the browser's default:

```json
{
  "id": 4,
  "method": "browser.setDownloadBehavior",
  "params": {
    "downloadBehavior": null
  }
}
```

The browser responds as follows:

```json
{
  "id": 4,
  "type": "success",
  "result": {}
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/setDownloadBehavior)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/setDownloadBehavior)

## See also

- [`browser.createUserContext`](Web-WebDriver-Reference-BiDi-Modules-browser-createUserContext--732f0bdbf8.md) command
- [`browser.getUserContexts`](Web-WebDriver-Reference-BiDi-Modules-browser-getUserContexts--7b349714d0.md) command

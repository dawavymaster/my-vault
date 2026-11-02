---
title: MDN — `browser.getClientWindows` command
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/getClientWindows
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5b004681032c67643ec0fb5cfb542f8e1ed598b7aef06abe4d77f9e01618c7ab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 375
---

# MDN — `browser.getClientWindows` command

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create a WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) · [`browser` module](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) · [`session.new` command](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/getClientWindows) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browser/getclientwindows/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/modules/browser/getclientwindows/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.bidi.browser.getClientWindows`

## Reference text

The `browser.getClientWindows` [command](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md) of the [`browser`](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md) module returns a list of [client windows](Web-WebDriver-Reference-BiDi-Modules-browser--d699acd775.md).

## Syntax

```json-nolint
{
  "method": "browser.getClientWindows",
  "params": {}
}
```

### Parameters

None. However, you must include the `params` field and set it to an empty object (`{}`).

### Return value

The following field in the `result` object of the response describes the client windows in the browser:

- `clientWindows`
  - : An array of objects, each representing a client window.
    The array may be empty if the browser has no open windows.
    Each object has the following fields:
    - `active`
      - : A boolean that indicates whether the client window can receive keyboard input from the operating system.
        This can mean a tab within the window has system focus, or the browser UI itself is focused.
    - `clientWindow`
      - : A string that uniquely identifies the client window.
    - `height`
      - : A number that indicates the height of the window in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel).
    - `state`
      - : A string that indicates the current state of the window.
        - `"fullscreen"`
          - : Indicates that the window is in fullscreen mode.
        - `"maximized"`
          - : Indicates that the window is maximized to fill the screen area.
        - `"minimized"`
          - : Indicates that the window is minimized (hidden from view).
        - `"normal"`
          - : Indicates that the window is in its normal (restored) state.
    - `width`
      - : A number that indicates the width of the window in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel).
    - `x`
      - : A number that indicates the x-coordinate of the window in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel), measured from the left edge of the screen area.
    - `y`
      - : A number that indicates the y-coordinate of the window in [CSS pixels](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel), measured from the top edge of the screen area.

## Examples

### Getting all client windows

With a [WebDriver BiDi connection](Web-WebDriver-How_to-Create_BiDi_connection--718c68bd25.md) and an [active session](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md), send the following message to retrieve all client windows:

```json
{
  "id": 1,
  "method": "browser.getClientWindows",
  "params": {}
}
```

The browser responds successfully with the list of client windows as follows:

```json
{
  "id": 1,
  "type": "success",
  "result": {
    "clientWindows": [
      {
        "active": true,
        "clientWindow": "09a7bf22-c52d-4011-88ad-507a7e0012c7",
        "height": 970,
        "state": "normal",
        "width": 1280,
        "x": 4,
        "y": 38
      }
    ]
  }
}
```

### Getting client windows when multiple browser windows are open

When multiple browser windows are open, the browser responds with one entry per window as follows:

```json
{
  "id": 2,
  "type": "success",
  "result": {
    "clientWindows": [
      {
        "active": true,
        "clientWindow": "09a7bf22-c52d-4011-88ad-507a7e0012c7",
        "height": 800,
        "state": "normal",
        "width": 1280,
        "x": 0,
        "y": 26
      },
      {
        "active": false,
        "clientWindow": "b3f8a1e5-d4c2-4e9f-8b3a-1f2e3d4c5b6a",
        "height": 0,
        "state": "minimized",
        "width": 0,
        "x": 0,
        "y": 0
      }
    ]
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/getClientWindows)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/getClientWindows)

## See also

- [`session.new`](Web-WebDriver-Reference-BiDi-Modules-session-new--d21fa98a1c.md) command
- [`browser.setClientWindowState`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi/Modules/browser/setClientWindowState) command

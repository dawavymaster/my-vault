---
title: MDN — Close Window
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/CloseWindow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d8a554562e39c219a545d660ca5d6d279ec15548cb66dff6f5379790ec69b61a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — Close Window

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [DELETE request method](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Get Window Handles](Web-WebDriver-Reference-Classic-Commands-GetWindowHandles--7d7f24784a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/CloseWindow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/closewindow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/closewindow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.CloseWindow`

## Reference text

The _Close Window_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) of the [WebDriver](Web-WebDriver--e0671e369c.md) API closes the current top-level browsing context (window or tab) and returns with the list of currently open [`WebWindow`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebWindow)s. If it is the last window that is being closed, the WebDriver session will implicitly be deleted. Subsequent commands after the session is ended will therefore cause [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID) errors.

## Syntax

| Method                                                    | URI template                   |
| --------------------------------------------------------- | ------------------------------ |
| [`DELETE`](../web-http/Web-HTTP-Reference-Methods-DELETE--0dd4053345.md) | `/session/{session id}/window` |

### URL parameters

- `session id`
  - : Identifier of the session.

### Errors

- [`invalid session id`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSessionID)
  - : Session does not exist.
- [`unexpected alert open`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnexpectedAlertOpen)
  - : A user prompt, such as [`window.alert`](../web-api/Web-API-Window-alert--b0356be752.md), blocks execution of command until it is dealt with.

## Example

Python:

```python
from selenium import webdriver

session = webdriver.Firefox()
original_window = session.window_handle

new_window = session.execute_script("return window.open()")
session.switch_to.window(new_window)

session.close()
session.switch_to.window(original_window)
```

C#:

```cs
using OpenQA.Selenium.Firefox;

namespace MDNWebDriverExamples
{
    class Example
    {
        public static void Main(string[] args)
        {
            FirefoxDriver session = new FirefoxDriver();
            string original_window = session.CurrentWindowHandle;// Optional if you want to store the handle in a variable

            session.ExecuteScript("window.open()");
            session.SwitchTo().Window(session.WindowHandles[1]); // Switch to the second window

            session.Close(); // Close current window
            session.SwitchTo().Window(session.WindowHandles[0]); // Switch back to the first window
        }
    }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/CloseWindow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/CloseWindow)

## See also

- [Switch To Window](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/SwitchToWindow) command
- [Get Window Handle](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/GetWindowHandle) command
- [Get Window Handles](Web-WebDriver-Reference-Classic-Commands-GetWindowHandles--7d7f24784a.md) command

---
title: MDN — Get Window Handles
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetWindowHandles
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8bbed162a726da3281bb9dd1ec91a9e5bd9ccc183252729efba24acf85415f1b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — Get Window Handles

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GET request method](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [Close Window](Web-WebDriver-Reference-Classic-Commands-CloseWindow--94e2900acc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetWindowHandles) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/getwindowhandles/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/getwindowhandles/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.GetWindowHandles`

## Reference text

The _Get Window Handles_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) of the [WebDriver](Web-WebDriver--e0671e369c.md) API returns a list of all [`WebWindow`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebWindow)s. Each tab or window, depending on whether you are using a tabbed browser, is associated by a _window handle_ that is used as a reference when [switching to the window](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/SwitchToWindow).

In order to determine whether or not a particular interaction with the browser opens a new window, one can obtain the set of window handles before the interaction is performed and compare it with the set after the action is performed.

## Syntax

| Method                                              | URI template                           |
| --------------------------------------------------- | -------------------------------------- |
| [`GET`](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) | `/session/{session id}/window/handles` |

### URL parameters

- `session id`
  - : Identifier of the session.

### Errors

- `invalid session id`
  - : Session does not exist.

## Example

C#:

```cs
using System.Collections.ObjectModel;
using OpenQA.Selenium.Firefox;

namespace MDNWebDriverExamples
{
    class Example
    {
        public static void Main(string[] args)
        {
            FirefoxDriver session = new FirefoxDriver();

            session.ExecuteScript("window.open()");

            ReadOnlyCollection<string> currentWindowHandles = session.WindowHandles;
        }
    }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetWindowHandles)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetWindowHandles)

## See also

- [Switch To Window](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/SwitchToWindow) command
- [Get Window Handle](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/GetWindowHandle) command
- [Close Window](Web-WebDriver-Reference-Classic-Commands-CloseWindow--94e2900acc.md) command

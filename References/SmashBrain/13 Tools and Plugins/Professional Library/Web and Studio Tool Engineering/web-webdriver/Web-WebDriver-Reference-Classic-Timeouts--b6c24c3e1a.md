---
title: MDN — WebDriver classic timeouts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Timeouts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8b4a31c61715c4cc9420869d8856ea7c361177bd8d2b642d269e8ec8ea67c234
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 564
---

# MDN — WebDriver classic timeouts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebDriver](Web-WebDriver--e0671e369c.md) · [WebDriver capabilities](Web-WebDriver-Reference-Capabilities--bda879e5b2.md) · [Get Timeouts](Web-WebDriver-Reference-Classic-Commands-GetTimeouts--01937c7162.md) · [New Session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) · [Set Timeouts](Web-WebDriver-Reference-Classic-Commands-SetTimeouts--fae848af81.md) · [`script timeout` error code](Web-WebDriver-Reference-Errors-ScriptTimeout--c3967c5e79.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Timeouts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/timeouts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/timeouts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `reference`

## Reference text

Associated with a [WebDriver](Web-WebDriver--e0671e369c.md) session are various timeout definitions that control behavior for [script injection](#script), [document navigation](#pageload), and [element retrieval](#implicit).

You will find the _[timeouts object](#payload)_ used in a few different contexts. It can be used as configuration when [creating a new session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) through [capabilities](Web-WebDriver-Reference-Capabilities--bda879e5b2.md), it is returned as part of the matched, effective capabilities after the session has been created, and it is used as input and output for the [Set Timeouts](Web-WebDriver-Reference-Classic-Commands-SetTimeouts--fae848af81.md) and [Get Timeouts](Web-WebDriver-Reference-Classic-Commands-GetTimeouts--01937c7162.md) commands.

The default values can be overridden when [creating the session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md) and they will be effective until the session is closed. If you call [Set Timeouts](Web-WebDriver-Reference-Classic-Commands-SetTimeouts--fae848af81.md) during the session's lifetime, the defaults are overridden and will take effect for the lifetime of the session or until [Set Timeouts](Web-WebDriver-Reference-Classic-Commands-SetTimeouts--fae848af81.md) is called again.

## Payload

The **timeouts object** is a JSON Object that either describes the current session's timeout values, or which is used as input when configuring the timeouts:

- `implicit`
  - : Time in milliseconds to retry the [element location strategy](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement) when finding an element. This defaults to 0, meaning the strategy is run only once.
- `pageLoad`
  - : Time in milliseconds to wait for the document to finish loading. By default WebDriver will wait five minutes (or 300,000 ms).
- `script`
  - : Scripts injected with [Execute Script](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/ExecuteScript) or [Execute Async Script](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/ExecuteAsyncScript) will run until they hit the script timeout duration, which is also given in milliseconds. The scripts will then be interrupted and a [script timeout error](Web-WebDriver-Reference-Errors-ScriptTimeout--c3967c5e79.md) will be returned. Defaults to 30 seconds (or 30,000 ms).

When the object is used as input for the [Set Timeouts](Web-WebDriver-Reference-Classic-Commands-SetTimeouts--fae848af81.md) command or as part of the [timeouts capability](Web-WebDriver-Reference-Capabilities--bda879e5b2.md) when [creating a new session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md), all fields are optional. This means you can configure zero or more of the timeout duration values individually or all at once.

When it is returned by the driver, either by [Get Timeouts](Web-WebDriver-Reference-Classic-Commands-GetTimeouts--01937c7162.md) or in the matched capabilities from [having created a session](Web-WebDriver-Reference-Classic-Commands-NewSession--c751319653.md), all fields will be present.

## Examples

### Setting timeouts at session creation

You can override the default session timeouts by providing a [timeouts capabilities object](Web-WebDriver-Reference-Capabilities--bda879e5b2.md) when you start a new WebDriver session:

```python
import urllib

from selenium import webdriver

def inline(doc):
    return "data:text/html;charset=utf-8,{}".format(urllib.quote(doc))

session = webdriver.Firefox(capabilities={"timeouts": {"implicit": 4500}})
session.get(inline("""
    <h1>Example</h1>

    <script>
      // Inserts <p> below <h1> after 2.5 seconds:
      setTimeout(() => {
        const delayedElement = document.createElement("p");
        const h1 = document.querySelector("h1");
        document.body.insertAfter(delayedElement, h1);
      }, 2500);
    </script>
    """)

# This will cause the driver to wait 4.5 seconds
# for #foo to appear in the DOM:
delayed_element = session.find_element_by_tag_name("p")
```

### Setting and getting timeouts at runtime

Timeouts can also be set at runtime using the Set Timeouts command. These will override the session's current timeouts and will take effect for the entire lifetime of the session or until a subsequent call is made to the same command:

```python
from selenium import webdriver

session = webdriver.Firefox()

session.set_timeouts({"implicit": 4.5})
print(session.get_timeouts)
```

The output will be in seconds because this is the idiomatic time unit in Python:

```json
{ "implicit": 4.5, "script": 300, "pageLoad": 30000 }
```

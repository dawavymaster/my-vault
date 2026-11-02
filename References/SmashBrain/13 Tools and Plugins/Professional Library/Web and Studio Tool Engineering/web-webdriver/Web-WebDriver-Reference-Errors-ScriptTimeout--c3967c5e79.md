---
title: MDN — `script timeout` error code
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/ScriptTimeout
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1281a3196abd029296aefc180bcaf772c9cc80f4347ea516392f556580c4fe9e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 224
---

# MDN — `script timeout` error code

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebDriver errors](Web-WebDriver-Reference-Errors--112af2c514.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/ScriptTimeout) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/errors/scripttimeout/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/errors/scripttimeout/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-error`

## Reference text

The **script timeout** error is a [WebDriver error](Web-WebDriver-Reference-Errors--112af2c514.md) that occurs when a script the user has provided did not complete before the session's script timeout duration expired.

The script timeout duration is a configurable capability, which means you can change how long it will take before the driver interrupts an injected script. The driver will by default wait 30 seconds before interrupting the script and returning with a script timeout error, but this can be both extended, limited, and be set to indefinite.

If the session script timeout duration is set to indefinite by using a `null` value, you are at risk of putting the session into a non-recoverable state. Be aware that this should be used with caution.

## Example

Consider the following asynchronous script that will resolve the promise, or invoke the callback, after 35 seconds have passed:

```python
from selenium import webdriver
from selenium.common import exceptions

session = webdriver.Firefox()
try:
    session.execute_script("""
        let [resolve] = arguments;
        setTimeout(resolve, 35000);
        """)
except exceptions.ScriptTimeoutException as e:
    print(e.message)
```

Output:

```plain
ScriptTimeoutException: Timed out after 35000 ms
```

However, it is possible to _extend_ the session's default script timeout by using capabilities if you have a script that you expect will take longer:

```python
from selenium import webdriver
from selenium.common import exceptions

session = webdriver.Firefox(capabilities={"alwaysMatch": {"timeouts": {"script": 150000}}})
session.execute_script("""
    let [resolve] = arguments;
    setTimeout(resolve, 35000);
    """)
print("finished successfully")
```

Output:

```plain
finished successfully
```

## See also

- [List of WebDriver errors](Web-WebDriver-Reference-Errors--112af2c514.md)
- Associated commands and types:
  - [JavaScript error](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/JavaScriptError)
  - [Execute Script](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/ExecuteScript)
  - [Execute Async Script](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/ExecuteAsyncScript)

---
title: MDN — `stale element reference` error code
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/StaleElementReference
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1431b7c0e7fb889b05eca5eb7b9b81be0019a7ee778904849365303cc3c5852e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
---

# MDN — `stale element reference` error code

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Get Element Property](Web-WebDriver-Reference-Classic-Commands-GetElementProperty--8c8cacb6f5.md) · [Get Element Tag Name](Web-WebDriver-Reference-Classic-Commands-GetElementTagName--ddf600c658.md) · [WebDriver errors](Web-WebDriver-Reference-Errors--112af2c514.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/StaleElementReference) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/errors/staleelementreference/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/errors/staleelementreference/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-error`

## Reference text

The **stale element reference** error is a [WebDriver error](Web-WebDriver-Reference-Errors--112af2c514.md) that occurs because the referenced [web element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement) is no longer attached to the [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM).

Every DOM element is represented in WebDriver by a unique identifying reference, known as a _[web element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement)_.
The web element reference is a [UUID](https://developer.mozilla.org/en-US/docs/Glossary/UUID) used to execute commands targeting specific elements, such as [getting an element's tag name](Web-WebDriver-Reference-Classic-Commands-GetElementTagName--ddf600c658.md) and [retrieving a property](Web-WebDriver-Reference-Classic-Commands-GetElementProperty--8c8cacb6f5.md) off an element.

When an element is no longer attached to the DOM, i.e., it has been removed from the document or the document has changed, it is said to be _stale_. Staleness occurs for example when you have a web element reference and the document it was retrieved from navigates.

## Examples

### Document navigation

Upon navigation, all web element references to the previous document will be discarded along with the document. This will cause any subsequent interaction with the [web element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement) to fail with the stale element reference error:

```python
import urllib

from selenium import webdriver
from selenium.common import exceptions

def inline(doc):
    return "data:text/html;charset=utf-8,{}".format(urllib.quote(doc))

session = webdriver.Firefox()
session.get(inline("<strong>foo</strong>"))
foo = session.find_element_by_css_selector("strong")

session.get(inline("<i>bar</i>"))
try:
    foo.tag_name
except exceptions.StaleElementReferenceException as e:
    print(e)
```

Output:

```plain
StaleElementReferenceException: The element reference of e75a1764-ff73-40fa-93c1-08cb90394b65 is stale either the element is no longer attached to the DOM, it is not in the current frame context, or the document has been refreshed
```

### Node removal

When a document node is removed from the DOM, its web element reference will be invalidated. This will also cause any subsequent interaction with the [web element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement) to fail with the stale element reference error:

```python
import urllib

from selenium import webdriver
from selenium.common import exceptions

def inline(doc):
    return "data:text/html;charset=utf-8,{}".format(urllib.quote(doc))

session = webdriver.Firefox()
session.get(inline("<button>foo</button>"))
button = session.find_element_by_css_selector("button")
session.execute_script("""
    let [button] = arguments;
    button.remove();
    """, script_args=(button,))

try:
    button.click()
except exceptions.StaleElementReferenceException as e:
    print(e)
```

Output:

```plain
StaleElementReferenceException: The element reference of e75a1764-ff73-40fa-93c1-08cb90394b65 is stale either the element is no longer attached to the DOM, it is not in the current frame context, or the document has been refreshed
```

## See also

- [WebElement](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement)
- Associated commands:
  - [Find Element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/FindElement)
  - [Find Elements](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/FindElements)
  - [Find Element From Element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/FindElementFromElement)
  - [Find Elements From Element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/FindElementsFromElement)

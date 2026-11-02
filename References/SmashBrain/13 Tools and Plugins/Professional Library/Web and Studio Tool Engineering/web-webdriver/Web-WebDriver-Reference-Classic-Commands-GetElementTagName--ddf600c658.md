---
title: MDN — Get Element Tag Name
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetElementTagName
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6daaa66d170bc2c8df341d0dd6b6ceb24a173937cc9dad758eb1993ad031ab01
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
---

# MDN — Get Element Tag Name

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: tagName property](../web-api/Web-API-Element-tagName--6262c95438.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [Window: alert() method](../web-api/Web-API-Window-alert--b0356be752.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) · [WebDriver](Web-WebDriver--e0671e369c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetElementTagName) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/getelementtagname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/classic/commands/getelementtagname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-command`
- browser-compat: `webdriver.classic.GetElementTagName`

## Reference text

The _Get Element Tag Name_ [command](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Command) of the [WebDriver](Web-WebDriver--e0671e369c.md) API returns the tag name of the referenced [web element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement). If for example the element is an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), the returned tag name is `"IMG"`, which is equivalent to calling [Element.tagName](../web-api/Web-API-Element-tagName--6262c95438.md) on the element. For XML/XHTML documents it may be cased differently.

## Syntax

| Method | URI template                                      |
| ------ | ------------------------------------------------- |
| `GET`  | `/session/{session id}/element/{element id}/name` |

### URL parameters

- `session id`
  - : Identifier of the session.
- `element id`
  - : Identifier of the [web element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement) to get the tag name of.

### Errors

- [`session not created`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/SessionNotCreated)
  - : Session does not exist.
- [`no such window`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/NoSuchWindow)
  - : The [`window`](../web-api/Web-API-Window--0813be973f.md) object has been discarded, indicating that the tab or window has been closed.
- [`unexpected alert open`](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/UnexpectedAlertOpen)
  - : A user prompt, such as [`window.alert`](../web-api/Web-API-Window-alert--b0356be752.md), blocks execution of command until it is dealt with.

## Examples

Python:

```python
from selenium import webdriver

session = webdriver.Firefox()
session.get("https://google.com/?hl=en")
search_box = driver.find_element_by_id("q")

print(search_box.tag_name)
```

Output:

```plain
INPUT
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetElementTagName)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic/Commands/GetElementTagName)

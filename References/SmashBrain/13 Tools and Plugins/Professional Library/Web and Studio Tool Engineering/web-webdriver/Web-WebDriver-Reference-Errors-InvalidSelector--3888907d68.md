---
title: MDN — `invalid selector` error code
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSelector
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e164dce78b35ebdd68602b6d3ec5012db21dc6b7f6b97b6784bcc4911470fdc5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — `invalid selector` error code

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebDriver errors](Web-WebDriver-Reference-Errors--112af2c514.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Errors/InvalidSelector) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/errors/invalidselector/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/errors/invalidselector/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webdriver-error`

## Reference text

The **invalid selector** error is a [WebDriver error](Web-WebDriver-Reference-Errors--112af2c514.md) that occurs when an element retrieval command is used with an unknown [web element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement) selector strategy.

The available selector strategies are [CSS](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement#css-selector), [link text](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement#link-text-selector), [partial link text](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement#partial-link-text-selector), [tag name](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement#tag-name-selector), and [XPath](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement#tag-name-selector). Any other selector strategy is rejected with this error.

## See also

- [List of WebDriver errors](Web-WebDriver-Reference-Errors--112af2c514.md)
- [WebElement](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/WebElement)
- Element retrieval commands:
  - [Find Element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/FindElement)
  - [Find Elements](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/FindElements)
  - [Find Element From Element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/FindElementFromElement)
  - [Find Elements From Element](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Commands/FindElementsFromElement)

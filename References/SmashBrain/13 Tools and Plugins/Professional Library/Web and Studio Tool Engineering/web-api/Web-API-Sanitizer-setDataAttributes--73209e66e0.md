---
title: 'MDN — Sanitizer: setDataAttributes() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/setDataAttributes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 80c19d50a412c261e86b3590b0f333b5edf485200d8d52409a8ee7303dd29fcc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — Sanitizer: setDataAttributes() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md) · [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) · [Sanitizer: allowAttribute() method](Web-API-Sanitizer-allowAttribute--67c8164209.md) · [Sanitizer: allowElement() method](Web-API-Sanitizer-allowElement--3e37b9374d.md) · [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) · [`data-*` HTML global attributes](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/setDataAttributes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/setdataattributes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/sanitizer/setdataattributes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Sanitizer.setDataAttributes`

## Reference text

The **`setDataAttributes()`** method of the [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) interface sets whether all [`data-*` attributes](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md) will be allowed by the sanitizer, or if they must be individually specified.

If this is set `true`, then data attributes are automatically allowed and you should not add them individually using [Sanitizer.allowAttribute()](Web-API-Sanitizer-allowAttribute--67c8164209.md) (or [Sanitizer.allowElement()](Web-API-Sanitizer-allowElement--3e37b9374d.md) for local attributes).

Note that this method is useful for [allow configurations](Web-API-HTML_Sanitizer_API--2edf651734.md) which have a lot of `data-*` attributes that you want to allow.
The method returns `false` when used with remove configurations, which can allow all `data-*` attributes simply by omitting them.

## Syntax

```js-nolint
setDataAttributes(allow);
```

### Parameters

- `allow`
  - : `true` if all `data-*` attributes are allowed, and `false` if they must be explicitly specified.

### Return value

`true` if the operation changed the configuration, and `false` if the configuration already set [`dataAttributes`](Web-API-SanitizerConfig--81ae03d6b3.md) to the specified value or `dataAttributes` cannot be set `true` because this sanitizer has a remove configuration.

## Examples

### Basic usage

The code below shows the basic usage of the `setDataAttributes()` method.

```js
// Create sanitizer (in this case the default)
const sanitizer = new Sanitizer();

// Allow all data-* attributes
sanitizer.setDataAttributes(true);

// data-* attributes are allowed by adding them
// to the attributes array
sanitizer.setDataAttributes(false);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/setDataAttributes)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/setDataAttributes)

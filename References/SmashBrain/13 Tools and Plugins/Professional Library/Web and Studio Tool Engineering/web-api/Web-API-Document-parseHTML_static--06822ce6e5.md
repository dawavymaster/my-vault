---
title: 'MDN — Document: parseHTML() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/parseHTML_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: be3eafc7b45b01df1c143fea74a99ffdb61bbdfbfe8c137465b8013fa6bf109b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 501
---

# MDN — Document: parseHTML() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMParser: parseFromString() method](Web-API-DOMParser-parseFromString--824d715fb4.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: parseHTMLUnsafe() static method](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md) · [Element: setHTML() method](Web-API-Element-setHTML--1c33afa742.md) · [Element: setHTMLUnsafe() method](Web-API-Element-setHTMLUnsafe--50ffd99126.md) · [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/parseHTML_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/parsehtml_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/parsehtml_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.Document.parseHTML_static`

## Reference text

The **`parseHTML()`** static method of the [Document](Web-API-Document--50ea3a2869.md) object provides an XSS-safe method to parse and sanitize a string of HTML in order to create a new [Document](Web-API-Document--50ea3a2869.md) instance.

## Syntax

```js-nolint
Document.parseHTML(input)
Document.parseHTML(input, options)
```

### Parameters

- `input`
  - : A string defining HTML to be sanitized and injected into the shadow root.
- `options` *[optional]*
  - : An options object with the following optional parameters:
    - `sanitizer`
      - : A [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) or [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) object which defines what elements of the input will be allowed or removed, or the string `"default"` for the [default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md).
        The method will remove any XSS-unsafe elements and attributes, even if allowed by the sanitizer.
        If not specified, the default `Sanitizer` configuration is used.

        Note that if you're using the same configuration multiple times, it's expected to be more efficient to use a `Sanitizer` and modify it when you need to.

### Return value

A [Document](Web-API-Document--50ea3a2869.md).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : This is thrown if `options.sanitizer` is passed a:
    - [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that isn't [valid](Web-API-SanitizerConfig--81ae03d6b3.md).
      For example, a configuration that includes both "allowed" and "removed" configuration settings.
    - string that does not have the value `"default"`.
    - value that is not a [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md), [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md), or string.

## Description

The **`parseHTML()`** method parses and sanitize a string of HTML in order to create a new [Document](Web-API-Document--50ea3a2869.md) instance that is XSS-safe.
The resulting `Document` will have a [content type](https://developer.mozilla.org/en-US/docs/Web/API/Document/contentType) of "text/html", a [character set](https://developer.mozilla.org/en-US/docs/Web/API/Document/characterSet) of UTF-8, and a URL of "about:blank".

If no sanitizer is specified in the `options.sanitizer` parameter, `parseHTML()` is used with the [default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md).
This configuration is suitable for the majority of use cases as it prevents XSS attacks, as well as other attacks like clickjacking or spoofing.

A custom `Sanitizer` or `SanitizerConfig` can be specified to choose which elements, attributes, and comments are allowed or removed.
Note that even if unsafe options are allowed by the sanitizer, they will still be removed when using this method (it removes the same elements as a sanitizer on which [Sanitizer.removeUnsafe()](Web-API-Sanitizer-removeUnsafe--bea05b9900.md) has been called).

The input HTML may include [declarative shadow roots](../web-html/Web-HTML-Reference-Elements-template--d459404402.md).
If the string of HTML defines more than one [declarative shadow root](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) in a particular shadow host then only the first [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) is created — subsequent declarations are parsed as [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) elements within that shadow root.

`parseHTML()` should be used instead of [Document.parseHTMLUnsafe()](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md), unless there is a specific need to allow unsafe elements and attributes.
If the HTML to be parsed doesn't need to contain unsafe HTML entities, then you should use `Document.parseHTML()`.

Note that since this method always sanitizes input strings of XSS-unsafe entities, it is not secured or validated using the [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/parseHTML_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/parseHTML_static)

## See also

- [Document.parseHTMLUnsafe()](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md)
- [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) and [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md)
- [ShadowRoot.setHTML()](Web-API-ShadowRoot-setHTML--f0f65b67e5.md) and [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md)
- [DOMParser.parseFromString()](Web-API-DOMParser-parseFromString--824d715fb4.md) for parsing HTML or XML into a DOM tree
- [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md)

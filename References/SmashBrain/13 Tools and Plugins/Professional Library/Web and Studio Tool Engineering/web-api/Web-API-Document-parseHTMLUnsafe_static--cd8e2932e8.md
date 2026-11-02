---
title: 'MDN — Document: parseHTMLUnsafe() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/parseHTMLUnsafe_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 03e1bcf2ed0ff04ba090f66af45328ab1892f017fd5b91d5c6608f9ce80f5923
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 738
---

# MDN — Document: parseHTMLUnsafe() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMParser: parseFromString() method](Web-API-DOMParser-parseFromString--824d715fb4.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: parseHTML() static method](Web-API-Document-parseHTML_static--06822ce6e5.md) · [Element: setHTML() method](Web-API-Element-setHTML--1c33afa742.md) · [Element: setHTMLUnsafe() method](Web-API-Element-setHTMLUnsafe--50ffd99126.md) · [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/parseHTMLUnsafe_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/parsehtmlunsafe_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/parsehtmlunsafe_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.Document.parseHTMLUnsafe_static`

## Reference text

> [!WARNING]
> This method parses its input as HTML, writing the result into the DOM.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, if the input originally came from an attacker.
>
> You can mitigate this risk by always passing `TrustedHTML` objects instead of strings and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](#security_considerations) for more information.

> [!NOTE]
> [Document.parseHTML()](Web-API-Document-parseHTML_static--06822ce6e5.md) should almost always be used instead of this method — on browsers where it is supported — as it always removes XSS-unsafe HTML entities.

The **`parseHTMLUnsafe()`** static method of the [Document](Web-API-Document--50ea3a2869.md) object is used to parse HTML input, optionally filtering unwanted HTML elements and attributes, in order to create a new [Document](Web-API-Document--50ea3a2869.md) instance.

## Syntax

```js-nolint
Document.parseHTMLUnsafe(input)
Document.parseHTMLUnsafe(input, options)
```

### Parameters

- `input`
  - : A [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instance or a string defining HTML to be parsed.
- `options` *[optional]*
  - : An options object with the following optional parameters:
    - `sanitizer` *[optional]*
      - : A [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) or [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) object which defines what elements of the input will be allowed or removed.
        This can also be a string with the value `"default"`, which applies a `Sanitizer` with the (XSS-safe) [default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md).
        If not specified, no sanitizer is used.

        Note that if you're using the same configuration multiple times, it's expected to be more efficient to use a `Sanitizer` and modify it when you need to.

### Return value

A [Document](Web-API-Document--50ea3a2869.md).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : This is thrown if:
    - `html` is passed a string when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.
    - `options.sanitizer` is passed a:
      - [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that isn't [valid](Web-API-SanitizerConfig--81ae03d6b3.md).
        For example, a configuration that includes both "allowed" and "removed" configuration settings.
      - string that does not have the value `"default"`.
      - value that is not a [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md), [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md), or string.

## Description

The **`parseHTMLUnsafe()`** static method can be used to create a new [Document](Web-API-Document--50ea3a2869.md) instance, optionally filter out unwanted elements and attributes.
The resulting `Document` will have a [content type](https://developer.mozilla.org/en-US/docs/Web/API/Document/contentType) of "text/html", a [character set](https://developer.mozilla.org/en-US/docs/Web/API/Document/characterSet) of UTF-8, and a URL of "about:blank".

The input HTML may include [declarative shadow roots](../web-html/Web-HTML-Reference-Elements-template--d459404402.md).
If the string of HTML defines more than one [declarative shadow root](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) in a particular shadow host then only the first [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) is created — subsequent declarations are parsed as [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) elements within that shadow root.

`parseHTMLUnsafe()` doesn't perform any sanitization by default.
If no sanitizer is passed as a parameter, all HTML entities in the input will be injected.

### Security considerations

The suffix "Unsafe" in the method name indicates that it does not enforce removal of all XSS-unsafe HTML entities (unlike [Document.parseHTML()](Web-API-Document-parseHTML_static--06822ce6e5.md)).
While it can do so if used with an appropriate sanitizer, it doesn't have to use an effective sanitizer, or any sanitizer at all!
The method is therefore a possible vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, where potentially unsafe strings provided by a user are injected into the DOM without first being sanitized.

You should mitigate this risk by always passing [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) objects instead of strings, and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive.
This ensures that the input is passed through a transformation function, which has the chance to [sanitize](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) the input to remove potentially dangerous markup (such as [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements and event handler attributes), before it is injected.

Using `TrustedHTML` makes it possible to audit and check that sanitization code is effective in just a few places, rather than scattered across all your injection sinks.
You should not need to pass a sanitizer to the method when using `TrustedHTML`.

If for any reason you can't use `TrustedHTML` (or even better, `setHTML()`) then the next safest option is to use `setHTMLUnsafe()` with the XSS-safe [default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/parseHTMLUnsafe_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/parseHTMLUnsafe_static)

## See also

- [Document.parseHTML()](Web-API-Document-parseHTML_static--06822ce6e5.md)
- [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) and [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md)
- [ShadowRoot.setHTML()](Web-API-ShadowRoot-setHTML--f0f65b67e5.md) and [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md)
- [DOMParser.parseFromString()](Web-API-DOMParser-parseFromString--824d715fb4.md) for parsing HTML or XML into a DOM tree
- [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md)

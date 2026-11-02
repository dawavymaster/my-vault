---
title: 'MDN — Content-Security-Policy: style-src directive'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/style-src
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3b321833369f23236bd6395e392bb35cc9dab18ffe286e1246db508311542138
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 628
---

# MDN — Content-Security-Policy: style-src directive

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleSheet: insertRule() method](../web-api/Web-API-CSSStyleSheet-insertRule--34e1738300.md) · [HTMLElement: style property](../web-api/Web-API-HTMLElement-style--e3fa4f3b49.md) · [`@import` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md) · [`<link>` HTML external resource link element](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) · [`<style>` HTML style information element](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) · [Content-Security-Policy (CSP) header](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/style-src) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/style-src/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/style-src/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-csp-directive`
- browser-compat: `http.headers.Content-Security-Policy.style-src`

## Reference text

The HTTP [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) (CSP) **`style-src`** directive specifies valid sources for stylesheets.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">CSP version</th>
      <td>1</td>
    </tr>
    <tr>
      <th scope="row">Directive type</th>
      <td>[Fetch directive](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20directive)</td>
    </tr>
    <tr>
      <th scope="row">[MDN CSP — default-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/style-src) fallback</th>
      <td>
        Yes. If this directive is absent, the user agent will look for the
        <code>default-src</code> directive.
      </td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy: style-src 'none';
Content-Security-Policy: style-src <source-expression-list>;
```

This directive may have one of the following values:

- `'none'`
  - : No resources of this type may be loaded. The single quotes are mandatory.
- `<source-expression-list>`
  - : A space-separated list of _source expression_ values. Resources of this type may be loaded if they match any of the given source expressions. For this directive, the following source expression values are applicable:
    - [`<host-source>`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`<scheme-source>`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`'self'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`'unsafe-inline'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`'unsafe-hashes'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`'nonce-<nonce_value>'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`'<hash_algorithm>-<hash_value>'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
    - [`'report-sample'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)

    Note that the specification also includes [`'unsafe-eval'`](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) as a valid source expression value, in order to permit the CSSOM methods that parse and insert CSS strings, including the `insertRule()` methods and `cssText` setters on various interfaces, such as [CSSStyleSheet.insertRule()](../web-api/Web-API-CSSStyleSheet-insertRule--34e1738300.md) and [CSSStyleDeclaration.cssText](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/cssText). However no browser currently blocks these methods, so there is no need to apply `unsafe-eval`.

## Examples

### Violation cases

Given this CSP header:

```http
Content-Security-Policy: style-src https://example.com/
```

the following stylesheets are blocked and won't load:

```html
<link href="https://not-example.com/styles/main.css" rel="stylesheet" />

<style>
  #inline-style {
    background: red;
  }
</style>

<style>
  @import "https://not-example.com/styles/print.css" print;
</style>
```

as well as styles loaded using the [Link](Web-HTTP-Reference-Headers-Link--1933920007.md) header:

```http
Link: <https://not-example.com/styles/stylesheet.css>;rel=stylesheet
```

Inline style attributes are also blocked:

```html
<div style="display:none">Foo</div>
```

As well as styles that are applied in JavaScript by setting the `style` attribute directly, or by setting [cssText](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/cssText):

```js
document.querySelector("div").setAttribute("style", "display:none;");
document.querySelector("div").style.cssText = "display:none;";
```

However, styles properties that are set directly on the element's [style](../web-api/Web-API-HTMLElement-style--e3fa4f3b49.md) property will not be blocked, allowing users to safely manipulate styles via JavaScript:

```js
document.querySelector("div").style.display = "none";
```

These types of manipulations can be prevented by disallowing JavaScript via the [MDN CSP — script-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/style-src) CSP directive.

### Unsafe inline styles

> [!NOTE]
> Disallowing inline styles and inline scripts is one of the biggest security wins CSP provides. However, if you absolutely have to use it, there are a few mechanisms that will allow them.

To allow inline styles, `'unsafe-inline'`, a nonce-source or a hash-source that matches the inline block can be specified.
The following Content Security Policy will allow inline styles like the [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element, and the `style` attribute on any element:

```http
Content-Security-Policy: style-src 'unsafe-inline';
```

The following [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element and `style` attribute will be allowed by the policy:

```html
<style>
  #inline-style {
    background: red;
  }
</style>

<div style="display:none">Foo</div>
```

You can use a nonce-source to only allow specific inline style blocks.
You need to generate a random [nonce](https://developer.mozilla.org/en-US/docs/Glossary/Nonce) value (using a cryptographically secure random token generator) and include it in the policy.
It is important to note, this nonce value needs to be dynamically generated as it has to be unique for each HTTP request:

```http
Content-Security-Policy: style-src 'nonce-2726c7f26c'
```

You will have to set the same nonce on the [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element:

```html
<style nonce="2726c7f26c">
  #inline-style {
    background: red;
  }
</style>
```

Alternatively, you can create hashes from your inline styles. CSP supports sha256, sha384 and sha512. The **binary** form of the hash has to be encoded with base64. You can obtain the hash of a string on the command line via the `openssl` program:

```bash
echo -n "#inline-style { background: red; }" | openssl dgst -sha256 -binary | openssl enc -base64
```

You can use a hash-source to only allow specific inline style blocks:

```http
Content-Security-Policy: style-src 'sha256-ozBpjL6dxO8fsS4u6fwG1dFDACYvpNxYeBA6tzR+FY8='
```

When generating the hash, don't include the [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) tags and note that capitalization and whitespace matter, including leading or trailing whitespace.

```html
<style>
  #inline-style {
    background: red;
  }
</style>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/style-src)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/style-src)

## See also

- [Content-Security-Policy](Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
- [MDN CSP — style-src-elem](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/style-src)
- [MDN CSP — style-src-attr](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/style-src)
- [Link](Web-HTTP-Reference-Headers-Link--1933920007.md) header
- [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md), [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md)
- [@import](../web-css/Web-CSS-Reference-At-rules--import--95293e565f.md)
- [CSSStyleSheet.insertRule()](../web-api/Web-API-CSSStyleSheet-insertRule--34e1738300.md)
- [CSSGroupingRule.insertRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSGroupingRule/insertRule)
- [CSSStyleDeclaration.cssText](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleDeclaration/cssText)

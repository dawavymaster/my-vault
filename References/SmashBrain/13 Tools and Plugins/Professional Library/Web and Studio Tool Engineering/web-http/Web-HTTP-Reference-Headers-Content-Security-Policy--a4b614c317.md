---
title: MDN — Content-Security-Policy (CSP) header
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cf7e7e0d669c47beb63054c814b3ef963e853973f183e96bd58f782e00c74061
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3025
---

# MDN — Content-Security-Policy (CSP) header

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [CSPViolationReport](../web-api/Web-API-CSPViolationReport--bd0d585391.md) · [CSPViolationReport: sample property](../web-api/Web-API-CSPViolationReport-sample--00dcd50e53.md) · [Document: createElement() method](../web-api/Web-API-Document-createElement--9564d3a467.md) · [HTMLElement: style property](../web-api/Web-API-HTMLElement-style--e3fa4f3b49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/reference/headers/content-security-policy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-header`
- browser-compat: `http.headers.Content-Security-Policy`

## Reference text

The HTTP **`Content-Security-Policy`** response header allows website administrators to control resources the user agent is allowed to load for a given page.
With a few exceptions, policies mostly involve specifying server origins and script endpoints.
This helps guard against [cross-site scripting](https://developer.mozilla.org/en-US/docs/Glossary/cross-site%20scripting) attacks.

Violations may be reported using the [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md).
Reports can be observed in the page for which the policy is being enforced, using a [`ReportingObserver`](../web-api/Web-API-ReportingObserver--8ef4273e0e.md), and sent to server endpoints defined in a [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP response header and selected using the CSP [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy) directive.
For more information see [CSPViolationReport](../web-api/Web-API-CSPViolationReport--bd0d585391.md).

See the [Content Security Policy (CSP)](Web-HTTP-Guides-CSP--5295cefa75.md) guide for details about how a CSP is delivered to the browser, what it looks like, along with use cases and deployment strategies.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Header type</th>
      <td>[Response header](https://developer.mozilla.org/en-US/docs/Glossary/Response%20header)</td>
    </tr>
  </tbody>
</table>

## Syntax

```http
Content-Security-Policy: <policy-directive>; <policy-directive>
```

where `<policy-directive>` consists of:
`<directive> <value>` with no internal punctuation.

## Directives

### Fetch directives

Fetch directives control the locations from which certain resource types may be loaded.

- [MDN CSP — child-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Defines the valid sources for [web workers](../web-api/Web-API-Web_Workers_API--375311b38e.md) and nested browsing contexts loaded using elements such as
    [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame) and [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).

    [Fallback](#fallbacks) for `frame-src` and `worker-src`.

- [MDN CSP — connect-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Restricts the URLs which can be loaded using script interfaces.
- [MDN CSP — default-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Serves as a fallback for the other [fetch directives](https://developer.mozilla.org/en-US/docs/Glossary/Fetch%20directive).

    [Fallback](#fallbacks) for all other fetch directives.

- [MDN CSP — fenced-frame-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy) *[experimental]*
  - : Specifies valid sources for nested browsing contexts loaded into [fencedframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fencedframe) elements.
- [MDN CSP — font-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources for fonts loaded using [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md).
- [MDN CSP — frame-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources for nested browsing contexts loaded into elements such as
    [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame) and [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).
- [MDN CSP — img-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources of images and favicons.
- [MDN CSP — manifest-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources of application manifest files.
- [MDN CSP — media-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources for loading media using the [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md),
    [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) elements.
- [MDN CSP — object-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources for the [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) and [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) elements.
- [MDN CSP — prefetch-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Specifies valid sources to be prefetched or prerendered.
- [MDN CSP — script-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources for JavaScript and WebAssembly resources.

    [Fallback](#fallbacks) for `script-src-elem` and `script-src-attr`.

- [MDN CSP — script-src-elem](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources for JavaScript [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements.
- [MDN CSP — script-src-attr](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources for JavaScript inline event handlers.
- [MDN CSP — style-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources for stylesheets.

    [Fallback](#fallbacks) for `style-src-elem` and `style-src-attr`.

- [MDN CSP — style-src-elem](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources for stylesheets [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) elements and
    [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) elements with `rel="stylesheet"`.
- [MDN CSP — style-src-attr](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources for inline styles applied to individual DOM elements.
- [MDN CSP — worker-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid sources for [Worker](../web-api/Web-API-Worker--631c914a06.md), [SharedWorker](../web-api/Web-API-SharedWorker--7e151cc5c5.md), or
    [ServiceWorker](../web-api/Web-API-ServiceWorker--f41532192a.md) scripts.

All fetch directives may be specified the single value `'none'`, indicating that the specific resource type should be completely blocked, or as one or more _source expression_ values, indicating valid sources for that resource type. See [Fetch directive syntax](#fetch_directive_syntax) for more details.

#### Fallbacks

Some fetch directives function as fallbacks for other more granular directives. This means that if the more granular directive is not specified, then the fallback is used to provide a policy for that resource type.

- `default-src` is a fallback for all other fetch directives.
- `script-src` is a fallback for `script-src-attr` and `script-src-elem`.
- `style-src` is a fallback for `style-src-attr` and `style-src-elem`.
- `child-src` is a fallback for `frame-src` and `worker-src`.

For example:

- If `img-src` is omitted but `default-src` is included, then the policy defined by `default-src` will be applied to images.
- If `script-src-elem` is omitted but `script-src` is included, then the policy defined by `script-src` will be applied to `<script>` elements.
- If `script-src-elem` and `script-src` are both omitted, but `default-src` is included, then the policy defined by `default-src` will be applied to `<script>` elements.

### Document directives

Document directives govern the properties of a document or [worker](../web-api/Web-API-Web_Workers_API--375311b38e.md) environment to which a policy
applies.

- [MDN CSP — base-uri](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Restricts the URLs which can be used in a document's [base](../web-html/Web-HTML-Reference-Elements-base--1ad2123a63.md)
    element.
- [MDN CSP — sandbox](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Enables a sandbox for the requested resource similar to the
    [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) [`sandbox`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute.

### Navigation directives

Navigation directives govern to which locations a user can navigate or submit a form,
for example.

- [MDN CSP — form-action](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Restricts the URLs which can be used as the target of a form submissions from a
    given context.
- [MDN CSP — frame-ancestors](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Specifies valid parents that may embed a page using [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame),
    [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md), or [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md).

### Reporting directives

Reporting directives control the destination URL for CSP violation reports in `Content-Security-Policy` and [Content-Security-Policy-Report-Only](Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md).

- [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Provides the browser with a token identifying the reporting endpoint or group of endpoints to send CSP violation information to.
    The endpoints that the token represents are provided through other HTTP headers, such as [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) and [Report-To](Web-HTTP-Reference-Headers-Content-Security-Policy-report-to--5bc75a2aa4.md) *[deprecated]*.

    > [!WARNING]
    > This directive is intended to replace [`report-uri`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/report-uri); in browsers that support `report-to`, the `report-uri` directive is ignored.
    > However until `report-to` is broadly supported you should specify both headers as shown (where `endpoint_name` is the name of a separately provided endpoint):
    >
    > ```http
    > Content-Security-Policy: …; report-uri https://endpoint.example.com; report-to endpoint_name
    > ```

### Other directives

- [MDN CSP — require-trusted-types-for](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Enforces [Trusted Types](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) at the DOM XSS injection sinks.
- [MDN CSP — trusted-types](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Used to specify an allowlist of [Trusted Types](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) policies.
    Trusted Types allows applications to lock down DOM XSS injection sinks to only accept non-spoofable, typed values in place of strings.
- [MDN CSP — upgrade-insecure-requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
  - : Instructs user agents to treat all of a site's insecure URLs (those served over HTTP) as though they have been replaced with secure URLs (those served over HTTPS).
    This directive is intended for websites with large numbers of insecure legacy URLs that need to be rewritten.

### Deprecated directives

- [MDN CSP — block-all-mixed-content](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy) *[deprecated]*
  - : Prevents loading any assets using HTTP when the page is loaded using HTTPS.

- [MDN CSP — report-uri](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy) *[deprecated]*
  - : Provides the browser with a URL where CSP violation reports should be sent.
    This has been superseded by the [`report-to`](Web-HTTP-Reference-Headers-Content-Security-Policy-report-to--5bc75a2aa4.md) directive.

## Fetch directive syntax

All fetch directives may be specified as one of the following:

- the single value `'none'`, indicating that the specific resource type should be completely blocked
- one or more _source expression_ values, indicating valid sources for that resource type.

Each source expression takes one of the forms listed below. Note that not all forms are applicable to all fetch directives: see the documentation for each fetch directive to find out which forms are applicable to it.

The `<host-source>` and `<scheme-source>` formats must be unquoted, and all other formats must be enclosed in single quotes.

### 'nonce-\<nonce_value>'

This value consists of the string `nonce-` followed by a [nonce](https://developer.mozilla.org/en-US/docs/Glossary/Nonce) value. The nonce value may use any of the characters from [Base64](../glossary/Glossary-Base64--04edb03913.md) or [URL-safe Base64](../glossary/Glossary-Base64--04edb03913.md).

This string is a random value that the server generates for every HTTP response. For example:

```plain
'nonce-416d1177-4d12-4e3b-b7c9-f6c409789fb8'
```

The server can then include the same value as the value of the `nonce` attribute of any [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) or [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) resources that they intend to load from the document.

The browser compares the value from the CSP directive against the value in the element attribute, and loads the resource only if they match.

If a directive contains a nonce and `unsafe-inline`, then the browser ignores `unsafe-inline`.

See [Nonces](Web-HTTP-Guides-CSP--5295cefa75.md) in the CSP guide for more usage information.

> [!NOTE]
> Nonce source expressions are only applicable to [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) and [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) elements.

### '\<hash_algorithm>-<hash_value>'

This value consists of a string identifying a hash algorithm, followed by `-`, followed by a hash value. The hash value may use any of the characters from [Base64](../glossary/Glossary-Base64--04edb03913.md) or [URL-safe Base64](../glossary/Glossary-Base64--04edb03913.md).

- The hash algorithm identifier must be one of `sha256`, `sha384`, or `sha512`.
- The hash value is the base64-encoded [hash](https://developer.mozilla.org/en-US/docs/Glossary/hash%20function) of a `<script>` or `<style>` resource, calculated using one of the following hash functions: SHA-256, SHA-384, or SHA-512.

For example:

```plain
'sha256-cd9827ad...'
```

When the browser receives the document, it hashes the contents of any `<script>` and `<style>` elements, compares the result with any hashes in the CSP directive, and loads the resource only if there is a match.

If the element loads an external resource (for example, using the [`src`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) attribute), then the element must also have the [`integrity`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) attribute set.

If a directive contains a hash and `unsafe-inline`, then the browser ignores `unsafe-inline`.

See [Hashes](Web-HTTP-Guides-CSP--5295cefa75.md) in the CSP guide for more usage information.

> [!NOTE]
> Hash source expressions are only applicable to [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) and [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) elements.

### \<host-source>

The [URL](../web-uri/Web-URI--bf798014c0.md) or IP address of a [host](https://developer.mozilla.org/en-US/docs/Glossary/host) that is a valid source for the resource.

The scheme, port number, and path are optional.

If the scheme is omitted, the scheme of the document's origin is used.

When matching schemes, secure upgrades are allowed. For example:

- `http://example.com` will also permit resources from `https://example.com`
- `ws://example.org` will also permit resources from `wss://example.org`.

Wildcards (`'*'`) can be used for subdomains, host address, and port number, indicating that all legal values of each are valid. For example:

- `http://*.example.com` permits resources from any subdomain of `example.com`, over HTTP or HTTPS.

Paths that end in `/` match any path they are a prefix of. For example:

- `example.com/api/` will permit resources from `example.com/api/users/new`.

Paths that do not end in `/` are matched exactly. For example:

- `https://example.com/file.js` permits resources from `https://example.com/file.js` but not `https://example.com/file.js/file2.js`.

### \<scheme-source>

A [scheme](../web-uri/Web-URI-Reference-Schemes--0465d15070.md), such as `https:`. The colon is required.

Secure upgrades are allowed, so:

- `http:` will also permit resources loaded using HTTPS
- `ws:` will also permit resources loaded using WSS.

### 'self'

Resources of the given type may only be loaded from the same [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) as the document.

Secure upgrades are allowed. For example:

- If the document is served from `http://example.com`, then a CSP of `'self'` will also permit resources from `https://example.com`.
- If the document is served from `ws://example.org`, then a CSP of `'self'` will also permit resources from `wss://example.org`.

### 'trusted-types-eval'

By default, if a CSP contains a `default-src` or a `script-src` directive, then JavaScript functions which evaluate their arguments as JavaScript are disabled.
This includes [`eval()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md), the [`code`](../web-api/Web-API-Window-setTimeout--cb825d9220.md) argument to [setTimeout()](../web-api/Web-API-Window-setTimeout--cb825d9220.md), or the [Function()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md) constructor.

The `trusted-types-eval` keyword can be used to undo this protection, but only when [Trusted Types](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) are enforced and passed to these functions instead of strings.
This allows dynamic evaluation of strings as JavaScript, but only after inputs have been passed through a transformation function before it is injected, which has the chance to [sanitize](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) the input to remove potentially dangerous markup.

The `trusted-types-eval` must be used instead of [`'unsafe-eval'`](#unsafe-eval) when using these methods with trusted types.
This ensures that access to the methods is blocked on browsers that don't support trusted types.

> [!NOTE]
> Developers should avoid using `trusted-types-eval` or these methods unless absolutely necessary.
> Trusted types ensure that the input passes through a transformation function — they don't ensure that the transformation makes the input safe (and this can be very hard to get right).

See [`eval()` and similar APIs](Web-HTTP-Guides-CSP--5295cefa75.md) in the CSP guide for more usage information.

### 'unsafe-eval'

By default, if a CSP contains a `default-src` or a `script-src` directive, then JavaScript functions which evaluate their arguments as JavaScript are disabled.
This includes [`eval()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md), the [`code`](../web-api/Web-API-Window-setTimeout--cb825d9220.md) argument to [setTimeout()](../web-api/Web-API-Window-setTimeout--cb825d9220.md), or the [Function()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md) constructor.

The `unsafe-eval` keyword can be used to undo this protection, allowing dynamic evaluation of strings as JavaScript.

> [!WARNING]
> Developers should avoid `'unsafe-eval'`, because it defeats much of the purpose of having a CSP.
> ['trusted-types-eval'](#trusted-types-eval) provides a "potentially" safer alternative if using these methods is necessary.

See [`eval()` and similar APIs](Web-HTTP-Guides-CSP--5295cefa75.md) in the CSP guide for more usage information.

### 'wasm-unsafe-eval'

By default, if a CSP contains a `default-src` or a `script-src` directive, then a page won't be allowed to compile WebAssembly using functions like [`WebAssembly.compileStreaming()`](../webassembly/WebAssembly-Reference-JavaScript_interface-compileStreaming_stati--01a0cab586.md).

The `wasm-unsafe-eval` keyword can be used to undo this protection. This is a much safer alternative to `'unsafe-eval'`, since it does not enable general evaluation of JavaScript.

### 'unsafe-inline'

By default, if a CSP contains a `default-src` or a `script-src` directive, then inline JavaScript is not allowed to execute. This includes:

- inline `<script>` tags
- inline event handler attributes
- `javascript:` URLs.

Similarly, if a CSP contains `default-src` or a `style-src` directive, then inline CSS will not be loaded, including:

- inline `<style>` tags
- [style](../web-api/Web-API-HTMLElement-style--e3fa4f3b49.md) attributes.

The `unsafe-inline` keyword can be used to undo this protection, allowing all these forms to be loaded.

> [!WARNING]
> Developers should avoid `'unsafe-inline'`, because it defeats much of the purpose of having a CSP.

See [Inline JavaScript](Web-HTTP-Guides-CSP--5295cefa75.md) in the CSP guide for more usage information.

### 'unsafe-hashes'

By default, if a CSP contains a `default-src` or a `script-src` directive, then inline event handler attributes like `onclick` and inline `style` attributes are not allowed to execute.

The `'unsafe-hashes'` expression allows the browser to use [hash expressions](#hash_algorithm-hash_value) for inline event handlers and `style` attributes. For example, a CSP might contain a directive like this:

```http
script-src 'unsafe-hashes' 'sha256-cd9827ad...'
```

If the hash value matches the hash of an inline event handler attribute value or of a `style` attribute value, then the code will be allowed to execute.

> [!WARNING]
> The `'unsafe-hashes'` value is unsafe.
>
> In particular, it enables an attack in which the content of the inline event handler attribute is injected into the document as an inline `<script>` element. Suppose the inline event handler is:
>
> ```html
> <button onclick="transferAllMyMoney()">Transfer all my money</button>
> ```
>
> If an attacker can inject an inline `<script>` element containing this code, the CSP will allow it to execute automatically.
>
> However, `'unsafe-hashes'` is much safer than `'unsafe-inline'`.

### 'inline-speculation-rules'

By default, if a CSP contains a `default-src` or a `script-src` directive, then inline JavaScript is not allowed to execute. The `'inline-speculation-rules'` allows the browser to load inline `<script>` elements that have a [`type`](../web-html/Web-HTML-Reference-Elements-script-type--df7a3b8fa4.md) attribute of [`speculationrules`](../web-html/Web-HTML-Reference-Elements-script-type-speculationrules--bd10aed15f.md).

See the [Speculation Rules API](../web-api/Web-API-Speculation_Rules_API--f372be217e.md) for more information.

### 'strict-dynamic'

The `'strict-dynamic'` keyword makes the trust conferred on a script by a [nonce](#nonce-nonce_value) or a [hash](#hash_algorithm-hash_value) extend to scripts that this script dynamically loads, for example by creating new `<script>` tags using [Document.createElement()](../web-api/Web-API-Document-createElement--9564d3a467.md) and then inserting them into the document using [Node.appendChild()](../web-api/Web-API-Node-appendChild--4f942c0924.md).

If this keyword is present in a directive, then the following source expression values are all ignored:

- [\<host-source>](#host-source)
- [\<scheme-source>](#scheme-source)
- [`'self'`](#self)
- [`'unsafe-inline'`](#unsafe-inline)

See [The `strict-dynamic` keyword](Web-HTTP-Guides-CSP--5295cefa75.md) in the CSP guide for more usage information.

### 'report-sample'

If this expression is included in a directive controlling scripts or styles, and the directive causes the browser to block any inline scripts, inline styles, or event handler attributes, then the [violation report](Web-HTTP-Guides-CSP--5295cefa75.md) that the browser generates will contain a [sample](../web-api/Web-API-CSPViolationReport-sample--00dcd50e53.md) property containing the first 40 characters of the blocked resource.

## CSP in workers

[Workers](../web-api/Web-API-Worker--631c914a06.md) are in general _not_ governed
by the content security policy of the document (or parent worker) that created them. To
specify a content security policy for the worker, set a
`Content-Security-Policy` response header for the request which requested the
worker script itself.

The exception to this is if the worker script's origin is a globally unique identifier
(for example, if its URL has a scheme of data or blob). In this case, the worker does
inherit the content security policy of the document or worker that created it.

## Multiple content security policies

The CSP mechanism allows multiple policies being specified for a resource, including
via the `Content-Security-Policy` header, the
[Content-Security-Policy-Report-Only](Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md) header and a
[meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element.

You can use the `Content-Security-Policy` header more than once, as in the
example below. Pay special attention to the [MDN CSP — connect-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy) directive here. Even
though the second policy would allow the connection, the first policy contains
`connect-src 'none'`. Adding additional policies _can only further
restrict_ the capabilities of the protected resource, which means that there will
be no connection allowed and, as the strictest policy, `connect-src 'none'`
is enforced.

```http
Content-Security-Policy: default-src 'self' http://example.com;
                          connect-src 'none';
Content-Security-Policy: connect-src http://example.com/;
                          script-src http://example.com/
```

## Examples

### Disable unsafe inline code and only allow HTTPS resources

This HTTP header sets the default policy to only allow resource loading (images, fonts, scripts, etc.) over HTTPS.
Because the `unsafe-inline` and `unsafe-eval` directives are not set, inline scripts will be blocked.

```http
Content-Security-Policy: default-src https:
```

The same restrictions can be applied using the HTML [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) element.

```html
<meta http-equiv="Content-Security-Policy" content="default-src https:" />
```

### Allow inline code and HTTPS resources, but disable plugins

This policy could be used on a pre-existing site that uses too much inline code to fix, to ensure resources are loaded only over HTTPS and disable plugins:

```http
Content-Security-Policy: default-src https: 'unsafe-eval' 'unsafe-inline'; object-src 'none'
```

### Report but don't enforce violations when testing

This example sets the same restrictions as the previous example, but using the [Content-Security-Policy-Report-Only](Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md) header and the [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy) directive.
This approach is used during testing to report violations but not block code from executing.

Endpoints (URLs) to send reports to are defined using the [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md) HTTP response header.

```http
Reporting-Endpoints: csp-endpoint="https://example.com/csp-reports"
```

A particular endpoint is then selected as the report target in the CSP policy using the [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy) directive.

```http
Content-Security-Policy-Report-Only: default-src https:; report-uri /csp-violation-report-url/; report-to csp-endpoint
```

Note that the [MDN CSP — report-uri](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy) *[deprecated]* directive is also specified above because `report-to` is not yet broadly supported by browsers.

See [Content Security Policy (CSP) implementation](../web-security/Web-Security-Practical_implementation_guides-CSP--6a99a4e6ad.md) for more examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)

## See also

- [Content-Security-Policy-Report-Only](Web-HTTP-Reference-Headers-Content-Security-Policy-Report-Only--dc3a23d822.md)
- CSP [MDN CSP — report-to](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy) directive
- [Reporting-Endpoints](Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)
- [CSPViolationReport](../web-api/Web-API-CSPViolationReport--bd0d585391.md)
- [Reporting API](../web-api/Web-API-Reporting_API--f9fe17ef41.md).
- [Learn about: Content Security Policy](Web-HTTP-Guides-CSP--5295cefa75.md)
- [Content Security in WebExtensions](https://developer.mozilla.org/en-US/docs/Mozilla/Add-ons/WebExtensions/Content_Security_Policy)
- [Adopting a strict policy](https://csp.withgoogle.com/docs/strict-csp.html)
- [CSP Evaluator](https://github.com/google/csp-evaluator) - Evaluate your
  Content Security Policy

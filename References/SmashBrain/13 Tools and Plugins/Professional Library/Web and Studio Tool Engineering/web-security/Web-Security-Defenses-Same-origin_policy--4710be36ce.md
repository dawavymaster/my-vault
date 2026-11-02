---
title: MDN — Same-origin policy
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Same-origin_policy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 495635f4f47987ea7f37df90fa15fdbf5b1fc927f9a32bf728c1056988f93a63
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1439
---

# MDN — Same-origin policy

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [BroadcastChannel](../web-api/Web-API-BroadcastChannel--d8b5b393dd.md) · [DOMException](../web-api/Web-API-DOMException--e2b088cb9e.md) · [HTMLIFrameElement: contentWindow property](../web-api/Web-API-HTMLIFrameElement-contentWindow--a6c1627fa9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Same-origin_policy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/defenses/same-origin_policy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/defenses/same-origin_policy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

The **same-origin policy** is a critical security mechanism that restricts how a document or script loaded by one [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) can interact with a resource from another origin.

It helps isolate potentially malicious documents, reducing possible attack vectors. For example, it prevents a malicious website on the Internet from running JS in a browser to read data from a third-party webmail service (which the user is signed into) or a company intranet (which is protected from direct access by the attacker by not having a public IP address) and relaying that data to the attacker.

## Definition of an origin

Two URLs have the _same origin_ if the [protocol](https://developer.mozilla.org/en-US/docs/Glossary/protocol), [port](https://developer.mozilla.org/en-US/docs/Glossary/port) (if specified), and [host](https://developer.mozilla.org/en-US/docs/Glossary/host) are the same for both. You may see this referenced as the "scheme/host/port tuple", or just "tuple". (A "tuple" is a set of items that together comprise a whole — a generic form for double/triple/quadruple/quintuple/etc.)

The following table gives examples of origin comparisons with the URL `http://store.company.com/dir/page.html`:

| URL                                               | Outcome     | Reason                                           |
| ------------------------------------------------- | ----------- | ------------------------------------------------ |
| `http://store.company.com/dir2/other.html`        | Same origin | Only the path differs                            |
| `http://store.company.com/dir/inner/another.html` | Same origin | Only the path differs                            |
| `https://store.company.com/page.html`             | Failure     | Different protocol                               |
| `http://store.company.com:81/dir/page.html`       | Failure     | Different port (`http://` is port 80 by default) |
| `http://news.company.com/dir/page.html`           | Failure     | Different host                                   |

### Inherited origins

Scripts executed from pages with an `about:blank` or [`javascript:` URL](../web-uri/Web-URI-Reference-Schemes-javascript--32a967a624.md) inherit the origin of the document containing that URL, since these types of URLs do not contain information about an origin server.

For example, `about:blank` is often used as a URL of new, empty popup windows into which the parent script writes content (e.g., via the [Window.open()](../web-api/Web-API-Window-open--d2ca9b46c1.md) mechanism). If this popup also contains JavaScript, that script would inherit the same origin as the script that created it.

`data:` URLs get a new, empty, security context.

### File origins

Modern browsers usually treat the origin of files loaded using the `file:///` scheme as _opaque origins_.
What this means is that if a file includes other files from the same folder (say), they are not assumed to come from the same origin, and may trigger [CORS](../glossary/Glossary-CORS--da176def7b.md) errors.

Note that the [URL specification](https://url.spec.whatwg.org/#origin) states that the origin of files is implementation-dependent, and some browsers may treat files in the same directory or subdirectory as same-origin even though this has [security implications](https://www.mozilla.org/en-US/security/advisories/mfsa2019-21/#CVE-2019-11730).

## Changing origin

> [!WARNING]
> The approach described here (using the [document.domain](https://developer.mozilla.org/en-US/docs/Web/API/document/domain) setter) is deprecated because it undermines the security protections provided by the same origin policy, and complicates the origin model in browsers, leading to interoperability problems and security bugs.

A page may change its own origin, with some limitations. A script can set the value of [document.domain](https://developer.mozilla.org/en-US/docs/Web/API/document/domain) to its current domain or a superdomain of its current domain. If set to a superdomain of the current domain, the shorter superdomain is used for same-origin checks.

For example, assume a script from the document at `http://store.company.com/dir/other.html` executes the following:

```js
document.domain = "company.com";
```

Afterward, the page can pass the same-origin check with `http://company.com/dir/page.html` (assuming `http://company.com/dir/page.html` sets its `document.domain` to `"company.com"` to indicate that it wishes to allow that - see [document.domain](https://developer.mozilla.org/en-US/docs/Web/API/document/domain) for more). However, `company.com` could **not** set `document.domain` to `othercompany.com`, since that is not a superdomain of `company.com`.

The port number is checked separately by the browser. Any call to `document.domain`, including `document.domain = document.domain`, causes the port number to be overwritten with `null`. Therefore, one **cannot** make `company.com:8080` talk to `company.com` by only setting `document.domain = "company.com"` in the first. It has to be set in both so their port numbers are both `null`.

The mechanism has some limitations. For example, it will throw a `SecurityError` [`DOMException`](../web-api/Web-API-DOMException--e2b088cb9e.md) if the document is in a sandboxed [`<iframe>`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), and changing the origin in this way does not affect the origin checks used by many Web APIs (e.g., [`localStorage`](../web-api/Web-API-Window-localStorage--1597ace4bb.md), [`indexedDB`](../web-api/Web-API-IndexedDB_API--e275a22abb.md), [`BroadcastChannel`](../web-api/Web-API-BroadcastChannel--d8b5b393dd.md), [`SharedWorker`](../web-api/Web-API-SharedWorker--7e151cc5c5.md)). A more exhaustive list of failure cases can be found in [Document.domain > Failures](https://developer.mozilla.org/en-US/docs/Web/API/Document/domain#failures).

> [!NOTE]
> When using `document.domain` to allow a subdomain to access its parent, you need to set `document.domain` to the _same value_ in both the parent domain and the subdomain. This is necessary even if doing so is setting the parent domain back to its original value. Failure to do this may result in permission errors.

## Cross-origin network access

The same-origin policy controls interactions between two different origins, such as when you use [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) or an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element. These interactions are typically placed into three categories:

- Cross-origin _writes_ are typically allowed. Examples are links, redirects, and form submissions. Some HTTP requests require [preflight](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md).
- Cross-origin _embedding_ is typically allowed. (Examples are listed below.)
- Cross-origin _reads_ are typically disallowed, but read access is often leaked by embedding. For example, you can read the dimensions of an embedded image, the actions of an embedded script, or the [availability of an embedded resource](https://bugzil.la/629094).

Here are some examples of resources which may be embedded cross-origin:

- JavaScript with `<script src="…"></script>`. Error details for syntax errors are only available for same-origin scripts.
- CSS applied with `<link rel="stylesheet" href="…">`. Due to the relaxed syntax rules of CSS, cross-origin CSS requires a correct `Content-Type` header. Browsers block stylesheet loads if it is a cross-origin load where the MIME type is incorrect and the resource does not start with a valid CSS construct.
- Images displayed by [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md).
- Media played by [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) and [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md).
- External resources embedded with [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) and [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md).
- Fonts applied with [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md). Some browsers allow cross-origin fonts, others require same-origin.
- Anything embedded by [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md). Sites can use the [X-Frame-Options](../web-http/Web-HTTP-Reference-Headers-X-Frame-Options--031ed0f39a.md) header to prevent cross-origin framing.

### How to allow cross-origin access

Use [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) to allow cross-origin access. CORS is a part of [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) that lets servers specify any other hosts from which a browser should permit loading of content.

### How to block cross-origin access

- To prevent cross-origin writes, check an unguessable token in the request — known as a [Cross-Site Request Forgery (CSRF)](https://community.owasp.org/attacks/csrf) token. You must prevent cross-origin reads of pages that require this token.
- To prevent cross-origin reads of a resource, ensure that it is not embeddable. It is often necessary to prevent embedding because embedding a resource always leaks some information about it.
- To prevent cross-origin embeds, ensure that your resource cannot be interpreted as one of the embeddable formats listed above. Browsers may not respect the `Content-Type` header. For example, if you point a `<script>` tag at an HTML document, the browser will try to parse the HTML as JavaScript. When your resource is not an entry point to your site, you can also use a CSRF token to prevent embedding.

## Cross-origin script API access

JavaScript APIs like [iframe.contentWindow](../web-api/Web-API-HTMLIFrameElement-contentWindow--a6c1627fa9.md), [window.parent](https://developer.mozilla.org/en-US/docs/Web/API/window/parent), [window.open](../web-api/Web-API-Window-open--d2ca9b46c1.md), and [window.opener](../web-api/Web-API-Window-opener--18af04cafb.md) allow documents to directly reference each other. When two documents do not have the same origin, these references provide very limited access to [Window](../web-api/Web-API-Window--0813be973f.md) and [Location](../web-api/Web-API-Location--bc5c94c778.md) objects, as described in the next two sections.

To communicate between documents from different origins, use [window.postMessage](../web-api/Web-API-Window-postMessage--9e3b12bb0e.md).

Specification: [HTML Living Standard § Cross-origin objects](https://html.spec.whatwg.org/multipage/browsers.html#cross-origin-objects).

### Window

The following cross-origin access to these `Window` properties is allowed:

| Methods                           |
| --------------------------------- |
| [window.blur](https://developer.mozilla.org/en-US/docs/Web/API/window/blur)        |
| [window.close](../web-api/Web-API-Window-close--4a24a51c44.md)       |
| [window.focus](https://developer.mozilla.org/en-US/docs/Web/API/window/focus)       |
| [window.postMessage](../web-api/Web-API-Window-postMessage--9e3b12bb0e.md) |

| Attributes                     |             |
| ------------------------------ | ----------- |
| [window.closed](https://developer.mozilla.org/en-US/docs/Web/API/window/closed)   | Read only.  |
| [window.frames](https://developer.mozilla.org/en-US/docs/Web/API/window/frames)   | Read only.  |
| [window.length](https://developer.mozilla.org/en-US/docs/Web/API/window/length)   | Read only.  |
| [window.location](../web-api/Web-API-Window-location--ecdb89d87d.md) | Read/Write. |
| [window.opener](../web-api/Web-API-Window-opener--18af04cafb.md)   | Read only.  |
| [window.parent](https://developer.mozilla.org/en-US/docs/Web/API/window/parent)   | Read only.  |
| [window.self](https://developer.mozilla.org/en-US/docs/Web/API/window/self)     | Read only.  |
| [window.top](https://developer.mozilla.org/en-US/docs/Web/API/window/top)      | Read only.  |
| [window.window](../web-api/Web-API-Window-window--7e6ad3ede4.md)   | Read only.  |

Some browsers allow access to more properties than the above.

### Location

The following cross-origin access to `Location` properties is allowed:

| Methods                         |
| ------------------------------- |
| [location.replace](https://developer.mozilla.org/en-US/docs/Web/API/location/replace) |

| Attributes                   |             |
| ---------------------------- | ----------- |
| [location.href](https://developer.mozilla.org/en-US/docs/Web/API/location/href) | Write-only. |

Some browsers allow access to more properties than the above.

## Cross-origin data storage access

Access to data stored in the browser such as [Web Storage](../web-api/Web-API-Web_Storage_API--76be8558d5.md) and [IndexedDB](../web-api/Web-API-IndexedDB_API--e275a22abb.md) are separated by origin. Each origin gets its own separate storage, and JavaScript in one origin cannot read from or write to the storage belonging to another origin.

[Cookies](https://developer.mozilla.org/en-US/docs/Glossary/Cookie) use a separate definition of origins. A page can set a cookie for its own domain or any parent domain, as long as the parent domain is not a public suffix. Firefox and Chrome use the [Public Suffix List](https://publicsuffix.org/) to determine if a domain is a public suffix. When you set a cookie, you can limit its availability using the `Domain`, `Path`, `Secure`, and `HttpOnly` flags. When you read a cookie, you cannot see from where it was set. Even if you use only secure https connections, any cookie you see may have been set using an insecure connection.

## See also

- [Same Origin Policy at W3C](https://www.w3.org/Security/wiki/Same_Origin_Policy)
- [Same-origin policy at web.dev](https://web.dev/articles/same-origin-policy)
- [Cross-Origin-Resource-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Resource-Policy--36c86f453e.md)
- [Cross-Origin-Embedder-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Embedder-Policy--4b662c5a24.md)

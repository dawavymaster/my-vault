---
title: MDN — URLPattern
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/URLPattern
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 73ccdbfa3bf99a3022dc420a8375f818b10d0c229dd96ccb6f94c07d78bd4f47
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — URLPattern

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [URLPattern: URLPattern() constructor](Web-API-URLPattern-URLPattern--96253b7c4d.md) · [URLPattern: exec() method](Web-API-URLPattern-exec--8ea5884180.md) · [URLPattern: port property](Web-API-URLPattern-port--e725d3d1f9.md) · [URLPattern: test() method](Web-API-URLPattern-test--1ca075a9fb.md) · [Groups and backreferences](../web-javascript/Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/urlpattern/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/urlpattern/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.URLPattern`

## Reference text

*[worker availability: see upstream page]*

The **`URLPattern`** interface of the [URL Pattern API](https://developer.mozilla.org/en-US/docs/Web/API/URL%20Pattern%20API) matches URLs or parts of URLs against a pattern. The pattern can contain capturing groups that extract parts of the matched URL.

More information about the syntax of patterns can be found on the API overview
page: [URL Pattern API](https://developer.mozilla.org/en-US/docs/Web/API/URL%20Pattern%20API).

## Constructor

- [URLPattern()](Web-API-URLPattern-URLPattern--96253b7c4d.md)
  - : Returns a new `URLPattern` object based on the given pattern and base URL.

## Instance properties

- [hash](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/hash) *[read-only]*
  - : A string containing a pattern to match the _hash_ part
    of a URL.
- [hasRegExpGroups](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/hasRegExpGroups) *[read-only]*
  - : A boolean indicating whether or not any of the `URLPattern` components contain [regular expression capturing groups](../web-javascript/Web-JavaScript-Guide-Regular_expressions-Groups_and_backreference--64f9428699.md).
- [hostname](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/hostname) *[read-only]*
  - : A string containing a pattern to match the _hostname_
    part of a URL.
- [password](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/password) *[read-only]*
  - : A string containing a pattern to match the _password_
    part of a URL.
- [pathname](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/pathname) *[read-only]*
  - : A string containing a pattern to match the _pathname_
    part of a URL.
- [port](Web-API-URLPattern-port--e725d3d1f9.md) *[read-only]*
  - : A string containing a pattern to match the _port_ part
    of a URL.
- [protocol](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/protocol) *[read-only]*
  - : A string containing a pattern to match the _protocol_
    part of a URL.
- [search](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/search) *[read-only]*
  - : A string containing a pattern to match the _search_ part
    of a URL.
- [username](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern/username) *[read-only]*
  - : A string containing a pattern to match the _username_
    part of a URL.

## Instance methods

- [exec()](Web-API-URLPattern-exec--8ea5884180.md)
  - : Returns an object with the matched parts of the URL or `null` if the URL
    does not match.
- [test()](Web-API-URLPattern-test--1ca075a9fb.md)
  - : Returns `true` if the URL matches the given pattern, `false` otherwise.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern)

## See also

- A polyfill of `URLPattern` is available
  [on GitHub](https://github.com/kenchris/urlpattern-polyfill)
- The pattern syntax used by URLPattern is similar to the syntax used by
  [path-to-regexp](https://github.com/pillarjs/path-to-regexp)

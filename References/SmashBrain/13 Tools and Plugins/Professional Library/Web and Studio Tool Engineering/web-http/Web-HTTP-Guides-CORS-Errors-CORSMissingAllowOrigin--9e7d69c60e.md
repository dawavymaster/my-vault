---
title: 'MDN — Reason: CORS header ''Access-Control-Allow-Origin'' missing'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSMissingAllowOrigin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c4b5ace7f2846469400681774d8f2fcc6f5ec8652230c367308f5d9870bf0d8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 473
---

# MDN — Reason: CORS header 'Access-Control-Allow-Origin' missing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [Request: mode property](../web-api/Web-API-Request-mode--ccf8750b05.md) · [`crossorigin` HTML attribute](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) · [Cross-Origin Resource Sharing (CORS)](Web-HTTP-Guides-CORS--171fb169f5.md) · [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md) · [Access-Control-Allow-Origin header](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSMissingAllowOrigin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsmissingalloworigin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/http/guides/cors/errors/corsmissingalloworigin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `http-cors-error`

## Reference text

## Reason

```plain
Reason: CORS header 'Access-Control-Allow-Origin' missing
```

## What went wrong?

The response to the [CORS](../glossary/Glossary-CORS--da176def7b.md) request is missing the required
[Access-Control-Allow-Origin](Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) header, which is used to determine whether
or not the resource can be accessed by content operating within the current origin.

If the server is under your control, add the origin of the requesting site to the set
of domains permitted access by adding it to the `Access-Control-Allow-Origin`
header's value.

For example, to allow a site at `https://example.com` to access the resource using CORS,
the header should be:

```http
Access-Control-Allow-Origin: https://example.com
```

You can also configure a site to allow any site to access it by using the
`*` wildcard. You should only use this for public APIs. Private APIs should
never use `*`, and should instead have a specific domain or domains set. In
addition, the wildcard only works for requests made with the
[`crossorigin`](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) attribute set to `anonymous`, and it prevents
sending credentials like cookies in requests.

```http
Access-Control-Allow-Origin: *
```

> [!WARNING]
> Using the wildcard to allow all sites to access a private
> API is a bad idea.

To allow any site to make CORS requests _without_ using the `*`
wildcard (for example, to enable credentials), your server must read the value of the
request's `Origin` header and use that value to set
`Access-Control-Allow-Origin`, and must also set a `Vary: Origin`
header to indicate that some headers are being set dynamically depending on the origin.

## Examples for common web servers

The exact directive for setting headers depends on your web server.

In the examples below,

In **Apache** ([docs](https://httpd.apache.org/docs/2.4/mod/mod_headers.html#header)), add a
line such as the following to the server's configuration (within the appropriate
`<Directory>`, `<Location>`,
`<Files>`, or `<VirtualHost>` section). The
configuration is typically found in a `.conf` file (`httpd.conf`
and `apache.conf` are common names for these), or in an
`.htaccess` file:

```apacheconf
Header set Access-Control-Allow-Origin 'https://example.com'
```

For **Nginx** ([docs](https://nginx.org/en/docs/http/ngx_http_headers_module.html#add_header)), the command to set up this header is:

```nginx
add_header 'Access-Control-Allow-Origin' 'https://example.com' always;
```

## If you don't control the server

If the remote server is not under your control and does not include the `Access-Control-Allow-Origin` header, you cannot fix this error on the server side. Consider these alternatives:

- Restructure your request as a [simple request](Web-HTTP-Guides-CORS--171fb169f5.md) to avoid triggering a preflight, if the server handles simple cross-origin requests.
- If you don't need to read the response, use [`mode: "no-cors"`](../web-api/Web-API-Request-mode--ccf8750b05.md) in your `fetch()` call. The response will be opaque (unreadable), but the request will succeed.
- Route the request through a proxy server you control, which fetches the resource and returns it with appropriate CORS headers.

See [Client-side considerations](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md) for more detail.

## See also

- [CORS errors](Web-HTTP-Guides-CORS-Errors--f7ef0a0013.md)
- Glossary: [CORS](../glossary/Glossary-CORS--da176def7b.md)
- [CORS introduction](Web-HTTP-Guides-CORS--171fb169f5.md)

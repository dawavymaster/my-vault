---
title: MDN — URI authority
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Authority
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 642cf61be8b90becb4d4df0d181c44d084176abbf36e07e3a75f6c225a3f7f1d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 471
---

# MDN — URI authority

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [URIs](Web-URI--bf798014c0.md) · [Choosing between www and non-www URLs](Web-URI-Guides-Choosing_between_www_and_non-www_URLs--b0b8792e3f.md) · [URI schemes](Web-URI-Reference-Schemes--0465d15070.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Authority) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/authority/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/reference/authority/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `uri-component`
- spec-urls: `https://www.rfc-editor.org/info/rfc3986/#section-3.2`

## Reference text

The **authority** of a URI is the section that comes after the [scheme](Web-URI-Reference-Schemes--0465d15070.md) and before the path. It may have up to three parts: user information, host, and port.

## Syntax

```url
host
host:port
user@host
user@host:port
```

- `host`
  - : The _host_ is usually the domain name or IP address of the server hosting the resource. The domain name is resolved to an IP address using the [Domain Name System](https://developer.mozilla.org/en-US/docs/Glossary/DNS).
- `port` *[optional]*
  - : The _port_ is a number that indicates the port on which the server is listening for requests. It is optional and defaults to 80 for HTTP and 443 for HTTPS. Other schemes may define their own defaults or make it mandatory.
- `user` *[optional]*
  - : The _user_ is optional and is used for authentication purposes. It is not commonly used in web URIs.

    > [!WARNING]
    > Providing user information directly in HTTP URLs is not recommended, as it can expose sensitive information. Use other methods like HTTP authentication or session cookies instead. Sometimes, phishing sites trick users by displaying misleading URLs whose "user" part appears as if it's a domain name, known as [semantic URL attack](https://en.wikipedia.org/wiki/Semantic_URL_attack).

## Description

Consider the following URL:

```url
http://www.example.com:80/path/to/myfile.html?key1=value1&key2=value2#SomewhereInTheDocument
```

The authority in this case is `www.example.com:80`, comprised of the host name (specifically a domain name) and a port.

[Source image: Domain Name](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Authority/mdn-url-domain@x2.png)

`www.example.com` is the _host name_ of the URI, indicating which Web server is being requested. Here, we use a domain name, but it's also possible to use an [IP address](https://developer.mozilla.org/en-US/docs/Glossary/IP%20address) of the host.
Because IP addresses are less convenient and harder to remember, it's more common to use a domain name unless the server doesn't have one registered.

[Source image: Port](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Authority/mdn-url-port@x2.png)

`:80` is the _port_ of the URL, indicating the technical "gate" used to access the resources on the web server. It is usually omitted if the web server uses the standard ports of the HTTP protocol (80 for HTTP and 443 for HTTPS) to grant access to its resources. Otherwise, it is mandatory.

## Examples

- `https://developer.mozilla.org`
  - : The host is `developer.mozilla.org`. The port is not specified but will default to 443 if accessed via `https:`.
- `http://localhost:8080`
  - : The host is `localhost` and the port is `8080`. `localhost` is a special host name that the browser resolves to the local address `127.0.0.1`.
- `postgresql://postgres:admin123@db:5432`
  - : The host is `db`, and the port is `5432`. It also specifies a user `postgres` and its password `admin123`. This can be used to connect to a PostgreSQL database.
- `https://cnn.example.com&story=breaking_news@10.0.0.1`
  - : A misleading URL that looks like it's pointing to a trusted website. However, the host name is `10.0.0.1`, and the `cnn.example.com&story=breaking_news` part is the "user".

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/URI/Reference/Authority)

## See also

- [URIs](Web-URI--bf798014c0.md)
- [Choosing between www and non-www URLs](Web-URI-Guides-Choosing_between_www_and_non-www_URLs--b0b8792e3f.md)

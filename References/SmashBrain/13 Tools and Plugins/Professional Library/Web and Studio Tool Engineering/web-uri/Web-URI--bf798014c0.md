---
title: MDN — URIs
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/URI
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ca55e0cd7bae4372446d18e3ee45fad7cf23d895857e0461928c6801df7cbd1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 371
---

# MDN — URIs

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [HTTP: Hypertext Transfer Protocol](../web-http/Web-HTTP--b32a60486b.md) · [Choosing between www and non-www URLs](Web-URI-Guides-Choosing_between_www_and_non-www_URLs--b0b8792e3f.md) · [URI authority](Web-URI-Reference-Authority--8688bdb4c1.md) · [URI fragment](Web-URI-Reference-Fragment--4ebdbf920a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/URI) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/uri/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- spec-urls: `https://www.rfc-editor.org/info/rfc3986.html`

## Reference text

**Uniform Resource Identifiers (URI)** are used to identify "resources" on the web.
URIs are commonly used as targets of [HTTP](../web-http/Web-HTTP--b32a60486b.md) requests, in which case the URI represents a location for a resource, such as a document, a photo, binary data.
The most common type of URI is a Uniform Resource Locator ([URL](https://developer.mozilla.org/en-US/docs/Glossary/URL)), which is known as the _web address_.

URIs can be used to trigger behaviors other than fetching a resource, including opening an email client, sending text messages, or executing JavaScript, when used in other places such as the [`href`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) of an HTML `<a>` link.

## Reference

The [URI reference](https://developer.mozilla.org/en-US/docs/Web/URI/Reference) provides details about the components that make up a URI.

- [Schemes](Web-URI-Reference-Schemes--0465d15070.md)
  - : The first part of the URI, before the `:` character, which indicates the protocol the browser must use to fetch the resource.
- [Authority](Web-URI-Reference-Authority--8688bdb4c1.md)
  - : The section that comes after the scheme and before the path.
    It may have up to three parts: `user` information, `host`, and `port`.
- [Path](Web-URI-Reference-Path--bc2351c14b.md)
  - : The section after the authority.
    Contains data, usually organized in hierarchical form, to identify a resource within the scope of the URI's scheme and authority.
- [Query](Web-URI-Reference-Query--074a3aa141.md)
  - : The section after the path.
    Contains non-hierarchical data to identify a resource within the scope of the URI's scheme and naming authority along with data in the path component.
- [Fragment](Web-URI-Reference-Fragment--4ebdbf920a.md)
  - : An optional part at the end of a URI starting with a `#` character.
    It is used to identify a specific part of the resource, such as a section of a document or a position in a video.

## Guides

The [URI guides](https://developer.mozilla.org/en-US/docs/Web/URI/Guides) help you work with URIs on the web.

- [Choosing between www and non-www URLs](Web-URI-Guides-Choosing_between_www_and_non-www_URLs--b0b8792e3f.md)
  - : Guidance on when sites should use a `www.` prefix in URLs (`www.example.com` vs `example.com`).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/URI)

## See also

- [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md)

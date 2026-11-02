---
title: MDN — Robots.txt
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Robots.txt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f1edf2b8159cc9054528b0ecbba03eecdf5b47d7f29f4262cbee87a7183f93ba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 193
---

# MDN — Robots.txt

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<meta name="robots">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-meta-name-robots--23d7c939f5.md) · [robots.txt configuration](../web-security/Web-Security-Practical_implementation_guides-Robots_txt--5b3f86dae3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Robots.txt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/robots.txt/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/robots.txt/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **robots.txt** is a file that is usually placed in the root of a website (for example, `https://www.example.com/robots.txt`).
It specifies whether or not [crawlers](https://developer.mozilla.org/en-US/docs/Glossary/crawler) are allowed access to an entire website, or to specified resources.
A restrictive `robots.txt` file can prevent bandwidth consumption by crawlers.

A site owner can forbid crawlers to detect a certain path (and all files in that path) or a specific file.
This is often done to prevent these resources from being indexed or served by search engines.

If a crawler is allowed to access resources, you can define [indexing rules](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Robots-Tag#directives) for those resources via [`<meta name="robots">`](../web-html/Web-HTML-Reference-Elements-meta-name-robots--23d7c939f5.md) elements (commonly referred to as a "robots tag") and [X-Robots-Tag](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Robots-Tag) HTTP headers.
Search-related crawlers use these rules to determine how to index and serve resources in search results, or to adjust the crawl rate for specific resources over time.

## See also

- [robots.txt configuration](../web-security/Web-Security-Practical_implementation_guides-Robots_txt--5b3f86dae3.md) security guide
- [Search engine](https://developer.mozilla.org/en-US/docs/Glossary/Search%20engine) glossary term
- [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html)
- [How Google interprets the robots.txt specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) on developers.google.com
- https://www.robotstxt.org
- [Robots.txt](https://en.wikipedia.org/wiki/Robots.txt) on Wikipedia

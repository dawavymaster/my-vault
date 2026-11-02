---
title: MDN — robots.txt configuration
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/Robots_txt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0f373332f561950982121b59c9a86e059c64b940177fa3f1b4cb34b28b0c6587
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
---

# MDN — robots.txt configuration

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Robots.txt](../glossary/Glossary-Robots-txt--310f2737c5.md) · [`<meta name="robots">` HTML attribute value](../web-html/Web-HTML-Reference-Elements-meta-name-robots--23d7c939f5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/Robots_txt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/robots_txt/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/practical_implementation_guides/robots_txt/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[`robots.txt`](../glossary/Glossary-Robots-txt--310f2737c5.md) is a text file that tells robots (such as search engine indexers) how to behave, by instructing them not to crawl certain paths on the website. It is placed within the root directory of a website.

## Problem

Many factors can increase the load on your website; this includes web crawlers. In addition, if allowed to crawl the entirety of a site, web crawlers can cause pollution of search results with resources that don't benefit from being searchable.

## Solution

Use `robots.txt` to reduce website load and stop unsuitable content appearing in search results. Using this file is optional and should only be used for these purposes. It should not be used as a way to prevent the disclosure of private information or to hide portions of a website.

While using this file can prevent pages from appearing in search engine results, it does not secure websites against attackers. On the contrary, it can unintentionally help them: `robots.txt` is publicly accessible, and by adding your sensitive page paths to it, you are showing their locations to potential attackers.

Also be aware that some robots, such as malware robots and email address harvesters, will ignore your `robots.txt` file.

## Examples

Stop all search engines from crawling a site:

```http
User-agent: *
Disallow: /
```

Hide certain directories (this is not recommended):

```http example-bad
User-agent: *
Disallow: /secret/admin-interface
```

## See also

- [X-Robots-Tag](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Robots-Tag) HTTP header
- [`<meta name="robots">`](../web-html/Web-HTML-Reference-Elements-meta-name-robots--23d7c939f5.md) HTML element ("robots tag")
- [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html)
- [About /robots.txt](https://www.robotstxt.org/robotstxt.html) on `robotstxt.org`

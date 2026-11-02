---
title: MDN — `<meta name="robots">` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/robots
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a2fd4c6f97c84fae957bfde9869f348d62aeb35809e3e3b0f5ce3f2e0bcaf350
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 639
---

# MDN — `<meta name="robots">` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Robots.txt](../glossary/Glossary-Robots-txt--310f2737c5.md) · [`<meta>` HTML metadata element](Web-HTML-Reference-Elements-meta--bd56857722.md) · [`<meta name>` HTML attribute](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) · [robots.txt configuration](../web-security/Web-Security-Practical_implementation_guides-Robots_txt--5b3f86dae3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/robots) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/robots/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/name/robots/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`

## Reference text

The **`robots`** value for the [`name`](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) attribute of the [meta](Web-HTML-Reference-Elements-meta--bd56857722.md) element (often called a "robots tag") defines the crawl and indexing behavior that web [crawlers](https://developer.mozilla.org/en-US/docs/Glossary/Crawler) should use with the page.
If specified, you define instructions for crawlers in the [`content`](Web-HTML-Reference-Elements-meta--bd56857722.md) attribute of the `<meta>` element as a comma-separated list of one or more rules.

For example, to hint to crawlers that a page should be excluded from their search indexes, a `noindex` value can be used:

```html
<meta name="robots" content="noindex" />
```

> [!NOTE]
> Only cooperative robots follow these rules.
> A crawler still needs to access the resource to read headers and meta elements (see [X-Robots-Tag: Interaction with robots.txt](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Robots-Tag#interaction_with_robots.txt)).
> If you want to prevent bandwidth consumption by crawlers, a restrictive [robots.txt](../glossary/Glossary-Robots-txt--310f2737c5.md) file is more effective than indexing rules as it blocks resources from being crawled entirely.

## Usage notes

A `<meta name="robots">` element can have the following additional attributes:

- [`content`](Web-HTML-Reference-Elements-meta--bd56857722.md)
  - : The `content` attribute must be defined, and its value sets indexing and crawling behavior for cooperative search engine robots.
    Accepts one or more of the following keywords as a comma-separated list:
    - `index`
      - : Allows the robot to index the page. This is the default behavior.
        Used by all major crawlers.
    - `noindex`
      - : Requests the robot not to index the page.
        Used by all major crawlers.
    - `follow`
      - : Allows the robot to follow links on the page. This is the default behavior.
        Used by all major crawlers.
    - `nofollow`
      - : Requests the robot not to follow the links on the page.
        Used by all major crawlers.
    - `all`
      - : Equivalent to `index, follow`.
        Used by: [Google](https://developers.google.com/search/docs/crawling-indexing/special-tags?visit_id=637855965067987211-415685194&rd=1).
    - `none`
      - : Equivalent to `noindex, nofollow`.
        Used by: [Google](https://developers.google.com/search/docs/crawling-indexing/special-tags?visit_id=637855965074074862-574753619&rd=1).
    - `noarchive`
      - : Requests that the search engine not cache the page content.
        Used by: [Google](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag), [Yahoo](https://help.yahoo.com/kb/search-for-desktop/SLN2213.html), [Bing](https://www.bing.com/webmasters/help/robots-meta-tags-and-attributes-that-bing-supports-5198d240).
    - `nosnippet`
      - : Prevents displaying any description of the page in search engine results.
        Used by: [Google](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag), [Bing](https://www.bing.com/webmasters/help/robots-meta-tags-and-attributes-that-bing-supports-5198d240).
    - `noimageindex`
      - : Requests that this page not appear as the referring page of an indexed image.
        Used by: [Google](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag).
    - `nocache`
      - : Synonym of `noarchive`.
        Used by: [Bing](https://www.bing.com/webmasters/help/robots-meta-tags-and-attributes-that-bing-supports-5198d240).

## Description

There are several important considerations to note when setting a `robots` meta value:

- Only cooperative robots follow these rules. They won't prevent malicious actors like email harvesters from ignoring the directives.
- If defined in a `<meta>` tag, robots still need to access the page to read these rules. To reduce bandwidth, consider using a [robots.txt file](../web-security/Web-Security-Practical_implementation_guides-Robots_txt--5b3f86dae3.md) instead.
- The `<meta name="robots">` tag and `robots.txt` serve different roles: `robots.txt` controls crawling, while the `robots` meta tag influences indexing and other behavior.
- A page blocked by `robots.txt` may still be indexed if linked from other sources.
- The `noindex` directive will only take effect after the robot revisits the page, so ensure `robots.txt` doesn't prevent this.
- Some values, such as `index` vs. `noindex` or `follow` vs. `nofollow`, are mutually exclusive. Behavior is undefined when conflicting values are used.
- Robots like Google, Yahoo, and Bing also support these directives in the HTTP header [X-Robots-Tag](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Robots-Tag), which is useful for non-HTML content such as PDFs or images.

## Examples

### Using a robots keyword

The following example uses `nofollow` to request that a crawler doesn't follow links on a page and `noindex` to request that the page is excluded from indexing:

```html
<meta name="robots" content="nofollow, noindex" />
```

## Specifications

While not part of any specification, it is a de-facto standard method for communicating with search bots, web crawlers, and similar user agents.

## Browser compatibility

This feature is intended for crawlers to observe, so "browser" compatibility doesn't apply.

## See also

- [X-Robots-Tag](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Robots-Tag) HTTP header
- [robots.txt configuration](../web-security/Web-Security-Practical_implementation_guides-Robots_txt--5b3f86dae3.md) guide
- [robots.txt](../glossary/Glossary-Robots-txt--310f2737c5.md) glossary entry
- [Search engine](https://developer.mozilla.org/en-US/docs/Glossary/Search%20engine) glossary entry
- [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html)
- [WHATWG Wiki MetaExtensions page](https://wiki.whatwg.org/wiki/MetaExtensions)
- [Using the robots meta tag](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#robotsmeta) on developers.google.com

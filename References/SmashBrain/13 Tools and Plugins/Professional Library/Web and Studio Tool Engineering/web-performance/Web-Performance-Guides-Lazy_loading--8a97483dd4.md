---
title: MDN — Lazy loading
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Lazy_loading
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0fb7c85917be3521f4ab12c2be83377b43977353ad5a0791f1af1ae4c325d2a9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 738
---

# MDN — Lazy loading

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS performance optimization](../learn_web_development/Learn_web_development-Extensions-Performance-CSS--03b038e299.md) · [CSS Font Loading API](../web-api/Web-API-CSS_Font_Loading_API--c0c5f82278.md) · [CSS Object Model (CSSOM)](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) · [HTMLImageElement: complete property](../web-api/Web-API-HTMLImageElement-complete--0df61d776f.md) · [IntersectionObserver](../web-api/Web-API-IntersectionObserver--561e97a8d3.md) · [`font-display` CSS at-rule descriptor](../web-css/Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Lazy_loading) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/performance/guides/lazy_loading/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/performance/guides/lazy_loading/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `https://html.spec.whatwg.org/multipage/#lazy-loading-attributes`

## Reference text

**Lazy loading** is a strategy to identify resources as non-blocking (non-critical) and load these only when needed. It's a way to shorten the length of the [critical rendering path](Web-Performance-Guides-Critical_rendering_path--4b4c9fe3d5.md), which translates into reduced page load times.

Lazy loading can occur on different moments in the application, but it typically happens on some user interactions such as scrolling and navigation.

## Overview

As the web has evolved, we have come to see huge increases in the number and size of assets sent to users.
Between 2011 and 2019, the median resource weight increased from **\~100KB** to **\~400KB** for desktop and **\~50KB** to **\~350KB** for mobile. While Image size has increased from **\~250KB** to **\~900KB** on desktop and **\~100KB** to **\~850KB** on mobile.

One of the methods we can use to tackle this problem is to shorten the [Critical Rendering Path](Web-Performance-Guides-Critical_rendering_path--4b4c9fe3d5.md) length by lazy loading resources that are not critical for the first render to happen.
A practical example would be when you land on the home page of an e-commerce site with a link to a cart page/section, and none of the cart page's resources (such as JavaScript, CSS, and images) are downloaded **until** you navigate there.

## Strategies

Lazy loading can be applied to multiple resources and through multiple strategies.

### General

#### Code splitting

JavaScript, CSS and HTML can be split into smaller chunks. This enables sending the minimal code required to provide value upfront, improving page-load times. The rest can be loaded on demand.

- Entry point splitting: separates code by entry point(s) in the app
- Dynamic splitting: separates code where [dynamic import()](../web-javascript/Web-JavaScript-Reference-Operators-import--300ba3cd57.md) expressions are used

### JavaScript

#### Script type module

Any script tag with `type="module"` is treated as a [JavaScript module](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md) and is deferred by default.

### CSS

By default, CSS is treated as a [render blocking](Web-Performance-Guides-Critical_rendering_path--4b4c9fe3d5.md) resource, so the browser won't render any processed content until the [CSSOM](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) is constructed. CSS must be thin, delivered as quickly as possible, and the usage media types and queries are advised to unblock rendering.

```html
<link href="style.css" rel="stylesheet" media="all" />
<link href="portrait.css" rel="stylesheet" media="(orientation:portrait)" />
<link href="print.css" rel="stylesheet" media="print" />
```

It is possible to perform some [CSS optimizations](../learn_web_development/Learn_web_development-Extensions-Performance-CSS--03b038e299.md) to achieve that.

### Fonts

By default, font requests are delayed until the render tree is constructed, which can result in delayed text rendering.

It is possible to override the default behavior and preload web font resources using `<link rel="preload">`, the [CSS `font-display` descriptor](../web-css/Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md), and the [Font Loading API](../web-api/Web-API-CSS_Font_Loading_API--c0c5f82278.md).

See also: [Element Link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md).

### Images, iframes, videos and audio

Very often, webpages contain many images that contribute to data-usage and how fast a page can load. Most of those images are off-screen ([non-critical](Web-Performance-Guides-Critical_rendering_path--4b4c9fe3d5.md)), requiring a user interaction, like scrolling, in order to view them. Similarly, many iframes, videos, and audio may be offscreen initially.

#### Loading attribute

The [`loading`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute on an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), or [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element can be used to instruct the browser to defer loading of linked resources when elements are off-screen until the user scrolls near them.
This allows non-critical resources to load only if needed, potentially speeding up initial page loads and reducing network usage.

```html
<img loading="lazy" src="image.jpg" alt="..." />
<iframe loading="lazy" src="video-player.html" title="..."></iframe>
```

The `load` event fires when the eagerly-loaded content has all been loaded. At that time, it's entirely possible (or even likely) that there may be lazily-loaded images, iframes, videos, or audio within the [visual viewport](https://developer.mozilla.org/en-US/docs/Glossary/visual%20viewport) that haven't yet loaded.

You can determine if a given image has finished loading by examining the value of its Boolean [complete](../web-api/Web-API-HTMLImageElement-complete--0df61d776f.md) property.

#### Intersection Observer API

[Intersection Observers](../web-api/Web-API-IntersectionObserver--561e97a8d3.md) allow the user to know when an observed element enters or exits the browser's viewport.

#### Event handlers

When browser compatibility is crucial, there are a few options:

- [polyfill intersection observer](https://github.com/w3c/IntersectionObserver)
- fallback to scroll, resize or orientation change event handlers to determine if a specific element is in viewport

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Lazy_loading)

## See also

- [Render blocking CSS](https://web.dev/articles/critical-rendering-path/render-blocking-css)
- [Browser-level image lazy loading for the web](https://web.dev/articles/browser-level-image-lazy-loading)
- [It's time to lazy-load offscreen iframes!](https://web.dev/articles/iframe-lazy-loading)

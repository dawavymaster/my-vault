---
title: MDN — Web Performance best practices & tips
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/Best_practices
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a7cc9099057cc76a55ea4adb1cbe68d2c078107d6351a66796c97009d3d1f099
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 686
---

# MDN — Web Performance best practices & tips

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP/2](../glossary/Glossary-HTTP_2--1b29724c74.md) · [CSS performance optimization](Learn_web_development-Extensions-Performance-CSS--03b038e299.md) · [Perceived performance](Learn_web_development-Extensions-Performance-Perceived_performanc--3190a89e37.md) · [`font-weight` CSS property](../web-css/Web-CSS-Reference-Properties-font-weight--d4108eda1d.md) · [`rel="preconnect"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md) · [`rel="prefetch"` HTML attribute value](../web-html/Web-HTML-Reference-Attributes-rel-prefetch--15ae5a6101.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/Best_practices) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/performance/best_practices/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/performance/best_practices/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenu — Learn_web_development/Extensions/Performance/business_case_for_performance](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/Best_practices)

There are many [reasons](https://web.dev/learn/performance/why-speed-matters) why your website should perform as well as possible.
Below is a quick review of best practices, tools, APIs with links to provide more information about each topic.

## Best practices

- Start with learning the [critical rendering path](../web-performance/Web-Performance-Guides-Critical_rendering_path--4b4c9fe3d5.md) of the browser. Knowing this will help you understand how to improve the performance of the site.
- Using _resource hints_ such as [`rel=preconnect`](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md), [`rel=dns-prefetch`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/dns-prefetch), [`rel=prefetch`](../web-html/Web-HTML-Reference-Attributes-rel-prefetch--15ae5a6101.md), [`rel=preload`](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md).
- Keep the size of JavaScript to a [minimum](https://medium.com/@addyosmani/the-cost-of-javascript-in-2018-7d8950fbb5d4). Only use as much JavaScript as needed for the current page.
- [CSS](Learn_web_development-Extensions-Performance-CSS--03b038e299.md) performance factors
- Use [HTTP/2](../glossary/Glossary-HTTP_2--1b29724c74.md) on your server (or CDN).
- Use a CDN for resources which can reduce load times significantly.
- Compress your resources using [gzip](https://www.gnu.org/software/gzip/), [Brotli](https://github.com/google/brotli), and [Zopfli](https://github.com/google/zopfli).
- Image optimization (use CSS animation, or SVG if possible).
- Lazy loading parts of your application outside the viewport. If you do, have a backup plan for SEO (e.g., render full page for bot traffic); for example, by using the [`loading`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute on the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element, or similarly on [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) elements.
- It is also crucial to realize what is really important to your users. It might not be absolute timing, but [user perception](Learn_web_development-Extensions-Performance-Perceived_performanc--3190a89e37.md).

## Quick Wins

### CSS

Web performance is all about user experience and perceived performance. As we learned in the [critical rendering path](../web-performance/Web-Performance-Guides-Critical_rendering_path--4b4c9fe3d5.md) document, linking CSS with a traditional link tag with `rel="stylesheet"` is synchronous and blocks rendering. Optimize the rendering of your page by removing blocking CSS.

To load CSS asynchronously one can set the media type to `print` and then change to `all` once loaded. This requires JavaScript, so it is important to include a `<noscript>` tag with a traditional fallback.

```html
<link
  id="my-stylesheet"
  rel="stylesheet"
  href="/path/to/my.css"
  media="print" />
<noscript><link rel="stylesheet" href="/path/to/my.css" /></noscript>
```

```js
const stylesheet = document.getElementById("my-stylesheet");
stylesheet.addEventListener("load", () => {
  stylesheet.media = "all";
});
```

The downside with this approach is the flash of unstyled text (FOUT.) The simplest way to address this is by inlining CSS that is required for any content that is rendered above the fold, or what you see in the browser viewport before scrolling. These styles will improve perceived performance as the CSS does not require a file request.

```html
<style>
  /* Insert your CSS here */
</style>
```

### JavaScript

Avoid JavaScript blocking by using the [`async`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) or [`defer`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) attributes, or link JavaScript assets after the page's DOM elements. JavaScript only block rendering for elements that appear after the script tag in the DOM tree.

### Web Fonts

EOT and TTF formats are not compressed by default. Apply compression such as GZIP or Brotli for these file types. Use WOFF and WOFF2. These formats have compression built in.

Within @font-face use font-display: swap. By using font display swap the browser will not block rendering and will use the backup system fonts that are defined. Optimize [font weight](../web-css/Web-CSS-Reference-Properties-font-weight--d4108eda1d.md) to match the web font as closely as possible.

#### Icon web fonts

If possible avoid icon web fonts and use compressed SVGs. To further optimize inline your SVG data within HTML markup to avoid HTTP requests.

## Tools

- Learn to use the [Firefox Dev Tools](https://firefox-source-docs.mozilla.org/devtools-user/performance/index.html) to profile your site.
- [PageSpeed Insights](https://pagespeed.web.dev/) can analyze your page and give some general hints to improve performance.
- [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview/) can give you a detailed breakdown of many aspects of your site including performance, SEO and accessibility.
- Test your page's speed using [WebPageTest.org](https://www.webpagetest.org/), where you can use different real device types and locations.
- Try the [Chrome User Experience Report](https://developer.chrome.com/docs/crux/) which quantifies real user metrics.
- Define a [performance budget](../web-performance/Web-Performance-Guides-Performance_budgets--cae770791c.md).

### APIs

- Gather user metrics using the [boomerang](https://github.com/akamai/boomerang) library.
- Or directly gather with [window.performance.timing](https://developer.mozilla.org/en-US/docs/Web/API/Performance/timing)

### Things not to do (bad practices)

- Download everything
- Use uncompressed media files

## See also

- <https://github.com/filamentgroup/loadCSS>

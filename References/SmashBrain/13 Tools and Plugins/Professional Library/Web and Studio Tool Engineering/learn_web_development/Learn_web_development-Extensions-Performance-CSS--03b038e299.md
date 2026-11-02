---
title: MDN — CSS performance optimization
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8fce9e9aad8498352ee51a105dea09df54692aa41e3c4bc4a6e494d5b1fc6f93
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2808
---

# MDN — CSS performance optimization

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Flexbox](Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) · [Handling conflicts](Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md) · [Fundamental text and font styling](Learn_web_development-Core-Text_styling-Fundamentals--008db71af3.md) · [Measuring performance](Learn_web_development-Extensions-Performance-Measuring_performanc--d58e0afbba.md) · [Installing basic software](Learn_web_development-Getting_started-Environment_setup-Installin--1c1ca8c770.md) · [Your first website](Learn_web_development-Getting_started-Your_first_website--6f77292e46.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/performance/css/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/performance/css/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Extensions/Performance/HTML](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS)

When developing a website, you need to consider how the browser is handling the CSS on your site. To mitigate any performance issues that CSS might be causing, you should optimize it. For example, you should optimize the CSS to mitigate [render-blocking](https://developer.mozilla.org/en-US/docs/Glossary/Render_blocking) and minimize the number of required reflows. This article walks you through key CSS performance optimization techniques.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        <a
          href="Learn_web_development-Getting_started-Environment_setup-Installin--1c1ca8c770.md"
          >Basic software installed</a
        >, and basic knowledge of
        <a href="Learn_web_development-Getting_started-Your_first_website--6f77292e46.md"
          >client-side web technologies</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>
        To learn about the impact of CSS on website performance
        and how to optimize your CSS to improve performance.
      </td>
    </tr>
  </tbody>
</table>

## To optimize or not to optimize

The first question you should answer before starting to optimize your CSS is "what do I need to optimize?". Some of the tips and techniques discussed below are good practices that will benefit just about any web project, whereas some are only needed in certain situations. Trying to apply all these techniques everywhere is probably unnecessary, and may be a waste of your time. You should figure out what performance optimizations are actually needed in each project.

To do this, you need to [measure the performance](Learn_web_development-Extensions-Performance-Measuring_performanc--d58e0afbba.md) of your site. As the previous link shows, there are several different ways to measure performance, some involving sophisticated [performance APIs](../web-api/Web-API-Performance_API--59b9cc3174.md). The best way to get started however, is to learn how to use tools such as built-in browser [network](Learn_web_development-Extensions-Performance-Measuring_performanc--d58e0afbba.md) and [performance](Learn_web_development-Extensions-Performance-Measuring_performanc--d58e0afbba.md) tools, to see what parts of the page load are taking a long time and need optimizing.

## Optimizing rendering

Browsers follow a specific rendering path — paint only occurs after layout, which occurs after the render tree is created, which in turn requires both the DOM and the CSSOM trees.

Showing users an unstyled page and then repainting it after the CSS styles have been parsed would be a bad user experience. For this reason, CSS is render blocking until the browser determines that the CSS is required. The browser can paint the page after it has downloaded the CSS and built the [CSS object model (CSSOM)](https://developer.mozilla.org/en-US/docs/Glossary/CSSOM).

To optimize the CSSOM construction and improve page performance, you can do one or more of the following based on the current state of your CSS:

- **Remove unnecessary styles**: This may sound obvious, but it is surprising how many developers forget to clean up unused CSS rules that were added to their stylesheets during development and ended up not being used. All styles get parsed, whether they are being used during layout and painting or not, so it can speed up page rendering to get rid of unused ones. As [How Do You Remove Unused CSS From a Site?](https://css-tricks.com/how-do-you-remove-unused-css-from-a-site/) (csstricks.com, 2019) summarizes, this is a difficult problem to solve for a large codebase, and there isn't a magic bullet to reliably find and remove unused CSS. You need to do the hard work of keeping your CSS modular and being careful and deliberate about what is added and removed.

- **Split CSS into separate modules**: Keeping CSS modular means that CSS not required at page load can be loaded later on, reducing initial CSS render-blocking and loading times. The simplest way to do this is by splitting up your CSS into separate files and loading only what is needed:

  ```html
  <!-- Loading and parsing styles.css is render-blocking -->
  <link rel="stylesheet" href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS/styles.css" />

  <!-- Loading and parsing print.css is not render-blocking -->
  <link rel="stylesheet" href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS/print.css" media="print" />

  <!-- Loading and parsing mobile.css is not render-blocking on large screens -->
  <link
    rel="stylesheet"
    href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS/mobile.css"
    media="screen and (width <= 480px)" />
  ```

  The above example provides three sets of styles — default styles that will always load, styles that will only be loaded when the document is being printed, and styles that will be loaded only by devices with narrow screens. By default, the browser assumes that each specified style sheet is render-blocking. You can tell the browser when a style sheet should be applied by adding a `media` attribute containing a [media query](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md). When the browser sees a style sheet that it only needs to apply in a specific scenario, it still downloads the stylesheet, but doesn't render-block. By separating the CSS into multiple files, the main render-blocking file, in this case `styles.css`, is much smaller, reducing the time for which rendering is blocked.

- **Minify and compress your CSS**: Minifying involves removing all the whitespace in the file that is only there for human readability, once the code is put into production. You can reduce loading times considerably by minifying your CSS. Minification is generally done as part of a build process (for example, most JavaScript frameworks will minify code when you build a project ready for deployment). In addition to minification, make sure that the server that your site is hosted on uses compression such as gzip on files before serving them.

- **Simplify selectors**: People often write selectors that are more complex than needed for applying the required styles. This not only increases file sizes, but also the parsing time for those selectors. For example:

  ```css
  /* Very specific selector */
  body div#main-content article.post h2.headline {
    font-size: 24px;
  }

  /* You probably only need this */
  .headline {
    font-size: 24px;
  }
  ```

  Making your selectors less complex and specific is also good for maintenance. It is easy to understand what simple selectors are doing, and it is easy to override styles when needed later on if the selectors are less [specific](Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md).

- **Don't apply styles to more elements than needed**: A common mistake is to apply styles to all elements using the [universal selector](../web-css/Web-CSS-Reference-Selectors-Universal_selectors--3f06e8f3b1.md), or at least, to more elements than needed. This kind of styling can impact performance negatively, especially on larger sites.

  ```css
  /* Selects every element inside the <body> */
  body * {
    font-size: 14px;
    display: flex;
  }
  ```

  Remember that many properties (such as [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)) inherit their values from their parents, so you don't need to apply them everywhere. And powerful tools such as [Flexbox](Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) need to be used sparingly. Using them everywhere can cause all kinds of unexpected behavior.

- **Cut down on image HTTP requests with CSS sprites**: [CSS sprites](https://css-tricks.com/css-sprites/) is a technique that places several small images (such as icons) that you want to use on your site into a single image file, and then uses different [background-position](../web-css/Web-CSS-Reference-Properties-background-position--996f99cb33.md) values to display the chunk of image that you want to show in each different place. This can dramatically cut down on the number of HTTP requests needed to fetch the images.

- **Preload important assets**: You can use [`rel="preload"`](../web-html/Web-HTML-Reference-Attributes-rel-preload--9268e8a2cd.md) to turn [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) elements into preloaders for critical assets. This includes CSS files, fonts, and images:

  ```html
  <link rel="preload" href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS/style.css" as="style" />

  <link
    rel="preload"
    href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS/ComicSans.woff2"
    as="font"
    type="font/woff2"
    crossorigin />

  <link
    rel="preload"
    href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS/bg-image-wide.png"
    as="image"
    media="(width > 600px)" />
  ```

  With `preload`, the browser will fetch the referenced resources as soon as possible and make them available in the browser cache so that they will be ready for use sooner when they are referenced in subsequent code. It is useful to preload high-priority resources that the user will encounter early on in a page so that the experience is as smooth as possible. Note how you can also use `media` attributes to create responsive preloaders.

  See also [Preload critical assets to improve loading speed](https://web.dev/articles/preload-critical-assets) on web.dev (2020)

## Handling animations

Animations can improve perceived performance, making interfaces feel snappier and making users feel like progress is being made when they are waiting for a page to load (loading spinners, for example). However, larger animations and a higher number of animations will naturally require more processing power to handle, which can degrade performance.

The simplest advice is to cut down on all unnecessary animations. You could also provide users with a control/site preference to turn off animations if they are using a low-powered device or a mobile device with limited battery power. You could also use JavaScript to control whether or not animation is applied to the page in the first place. There is also a media query called [@media/prefers-reduced-motion](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) that can be used to selectively serve animation styles or not based on a user's OS-level preferences for animation.

For essential DOM animations, you are advised to use [CSS animations](../web-css/Web-CSS-Guides-Animations-Using--529aa3a3f6.md) where possible, rather than JavaScript animations (the [Web Animations API](../web-api/Web-API-Web_Animations_API--b6261b54ec.md) provides a way to directly hook into CSS animations using JavaScript).

### Choosing properties to animate

Next, animation performance relies heavily on what properties you are animating. Certain properties, when animated, trigger a [reflow](https://developer.mozilla.org/en-US/docs/Glossary/Reflow) (and therefore also a [repaint](https://developer.mozilla.org/en-US/docs/Glossary/Repaint)) and should be avoided. These include properties that:

- Alter an element's dimensions, such as [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md), [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md), and [padding](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md).
- Reposition an element, such as [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md), [top](../web-css/Web-CSS-Reference-Properties-top--7c0d87a01f.md), [bottom](../web-css/Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md), [left](../web-css/Web-CSS-Reference-Properties-left--07d3f9e195.md), and [right](../web-css/Web-CSS-Reference-Properties-right--3a0610df33.md).
- Change an element's layout, such as [align-content](../web-css/Web-CSS-Reference-Properties-align-content--fd25c475d6.md), [align-items](../web-css/Web-CSS-Reference-Properties-align-items--a05351cdc5.md), and [flex](../web-css/Web-CSS-Reference-Properties-flex--8a44a2eb92.md).
- Add visual effects that change the element geometry, such as [box-shadow](../web-css/Web-CSS-Reference-Properties-box-shadow--3671c335c8.md).

Modern browsers are smart enough to repaint only the changed area of the document, rather than the entire page. As a result, larger animations are more costly.

If at all possible, it is better to animate properties that do not cause reflow/repaint. This includes:

- [Transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md)
- [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)
- [filter](../web-css/Web-CSS-Reference-Properties-filter--8043f060d3.md)

### Animating on the GPU

To further improve performance, you should consider moving animation work off the main thread and onto the device's GPU (also referred to as compositing). This is done by choosing specific types of animations that the browser will automatically send to the GPU to handle; these include:

- 3D transform animations such as [`transform: translateZ()`](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) and [transform-function/rotate3d](../web-css/Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md).
- Elements with certain other properties animated such as [`position: fixed`](../web-css/Web-CSS-Reference-Properties-position--eb23718820.md).
- Elements with [will-change](../web-css/Web-CSS-Reference-Properties-will-change--12f5db4229.md) applied (see the section below).
- Certain elements that are rendered in their own layer, including [`<video>`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), [`<canvas>`](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), and [`<iframe>`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).

Animation on the GPU can result in improved performance, especially on mobile. However, moving animations to GPU is not always that simple. Read [CSS GPU Animation: Doing It Right](https://www.smashingmagazine.com/2016/12/gpu-animation-doing-it-right/) (smashingmagazine.com, 2016) for a very useful and detailed analysis.

## Optimizing element changes with `will-change`

Browsers may set up optimizations before an element is actually changed. These kinds of optimizations can increase the responsiveness of a page by doing potentially expensive work before it is required. The CSS [will-change](../web-css/Web-CSS-Reference-Properties-will-change--12f5db4229.md) property hints to browsers how an element is expected to change.

> [!NOTE]
> `will-change` is intended to be used as a last resort to try to deal with existing performance problems. It should not be used to anticipate performance problems.

```css
.element {
  will-change: opacity, transform;
}
```

## Optimizing for render blocking

CSS can scope styles to particular conditions with media queries. Media queries are important for a responsive web design and help us optimize a critical rendering path. The browser blocks rendering until it parses all of these styles but will not block rendering on styles it knows it will not use, such as the print stylesheets. By splitting the CSS into multiple files based on media queries, you can prevent render blocking during download of unused CSS. To create a non-blocking CSS link, move the not-immediately used styles, such as print styles, into separate file, add a [`<link>`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) to the HTML mark up, and add a media query, in this case stating it's a print stylesheet.

```html
<!-- Loading and parsing styles.css is render-blocking -->
<link rel="stylesheet" href="styles.css" />

<!-- Loading and parsing print.css is not render-blocking -->
<link rel="stylesheet" href="print.css" media="print" />

<!-- Loading and parsing mobile.css is not render-blocking on large screens -->
<link rel="stylesheet" href="mobile.css" media="screen and (width <= 480px)" />
```

By default, the browser assumes that each specified style sheet is render blocking. Tell the browser when the style sheet should be applied by adding a `media` attribute with the [media query](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md). When the browser sees a style sheet it knows that it only needs to apply it for a specific scenario, it still downloads the stylesheet, but doesn't render block. By separating out the CSS into multiple files, the main render-blocking file, in this case `styles.css`, is much smaller, reducing the time that rendering is blocked.

## Improving font performance

This section contains some useful tips for improving web font performance.

In general, think carefully about the fonts you use on your site. Some font files can be very large (multiple megabytes). While it can be tempting to use lots of fonts for visual excitement, this can slow down page load significantly, and cause your site to look like a mess. You probably only need about two or three fonts, and you can get away with less if you choose to use [web safe fonts](Learn_web_development-Core-Text_styling-Fundamentals--008db71af3.md).

### Font loading

Bear in mind that a font is only loaded when it is actually applied to an element using the [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family) property, not when it is first referenced using the [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) at-rule:

```css
/* Font not loaded here */
@font-face {
  font-family: "Open Sans";
  src: url("OpenSans-Regular-webfont.woff2") format("woff2");
}

h1,
h2,
h3 {
  /* It is actually loaded here */
  font-family: "Open Sans", sans-serif;
}
```

It can therefore be beneficial to use `rel="preload"` to load important fonts early, so they will be available more quickly when they are actually needed:

```html
<link
  rel="preload"
  href="OpenSans-Regular-webfont.woff2"
  as="font"
  type="font/woff2"
  crossorigin />
```

This is more likely to be beneficial if your `font-family` declaration is hidden inside a large external stylesheet, and won't be reached until significantly later in the parsing process. It is a tradeoff however — font files are quite large, and if you preload too many of them, you may delay other resources.

You can also consider:

- Using [`rel="preconnect"`](../web-html/Web-HTML-Reference-Attributes-rel-preconnect--2542a266f0.md) to make an early connection with the font provider. See [Preconnect to critical third-party origins](https://web.dev/articles/font-best-practices#preconnect_to_critical_third-party_origins) for details.
- Using the [CSS Font Loading API](../web-api/Web-API-CSS_Font_Loading_API--c0c5f82278.md) to customize the font loading behavior via JavaScript.

### Loading only the glyphs you need

When choosing a font for body copy, it is harder to be sure of the glyphs that will be used in it, especially if you are dealing with user-generated content and/or content across multiple languages.

However, if you know you are going to use a specific set of glyphs (for example, glyphs for headings or specific punctuation characters only), you could limit the number of glyphs the browser has to download. This can be done by creating a font file that only contains the required subset. A process called [subsetting](https://fonts.google.com/knowledge/glossary/subsetting). The [`unicode-range`](../web-css/Web-CSS-Reference-At-rules--font-face-unicode-range--c102ffd251.md) `@font-face` descriptor can then be used to specify when your subset font is used. If the page doesn't use any character in this range, the font is not downloaded.

```css
@font-face {
  font-family: "Open Sans";
  src: url("OpenSans-Regular-webfont.woff2") format("woff2");
  unicode-range: U+0025-00FF;
}
```

### Defining font display behavior with the `font-display` descriptor

Applied to the `@font-face` at-rule, the [`font-display`](../web-css/Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md) descriptor defines how font files are loaded and displayed by the browser, allowing text to appear with a fallback font while a font loads, or fails to load. This improves performance by making the text visible instead of having a blank screen, with a trade-off being a flash of unstyled text.

```css
@font-face {
  font-family: "someFont";
  src: url("/path/to/fonts/someFont.woff") format("woff");
  font-weight: normal;
  font-style: normal;
  font-display: fallback;
}
```

## Optimizing styling recalculation with CSS containment

By using the properties defined in the [CSS containment](../web-css/Web-CSS-Guides-Containment--7e7f415270.md) module, you can instruct the browser to isolate different parts of a page and optimize their rendering independently from one another. This allows for improved performance in rendering individual sections. As an example, you can specify to the browser to not render certain containers until they are visible in the viewport.

The [contain](../web-css/Web-CSS-Reference-Properties-contain--d523e131ee.md) property allows an author to specify exactly what [containment types](../web-css/Web-CSS-Guides-Containment-Using--8bc61fe8bf.md) they want applied to individual containers on the page. This allows the browser to recalculate layout, style, paint, size, or any combination of them for a limited part of the DOM.

```css
article {
  contain: content;
}
```

The [content-visibility](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property is a useful shortcut, which allows authors to apply a strong set of containments on a set of containers and specify that the browser should not lay out and render those containers until needed.

A second property, [contain-intrinsic-size](../web-css/Web-CSS-Reference-Properties-contain-intrinsic-size--9d91c5e652.md), is also available, which allows you to provide a placeholder size for containers while they are under the effects of containment. This means that the containers will take up space even if their contents have not yet been rendered, allowing containment to do its performance magic without the risk of scroll bar shift and jank as elements render and come into view. This improves the quality of the user experience as the content is loaded.

```css
article {
  content-visibility: auto;
  contain-intrinsic-size: 1000px;
}
```

## Optimizing `:has()` selectors

The [:has()](../web-css/Web-CSS-Reference-Selectors--has--96d5097472.md) pseudo-class enables powerful selection capabilities but requires careful use to avoid performance bottlenecks. For detailed guidance on writing efficient `:has()` selectors, see [Performance considerations in the `:has()` reference documentation](../web-css/Web-CSS-Reference-Selectors--has--96d5097472.md).

## See also

- [CSS animation performance](../web-performance/Web-Performance-Guides-CSS_JavaScript_animation_performance--b824ba366b.md)
- [Best practices for fonts](https://web.dev/articles/font-best-practices) on web.dev (2022)
- [content-visibility: the new CSS property that boosts your rendering performance](https://web.dev/articles/content-visibility) on web.dev (2022)

[MDN PreviousMenuNext — Learn_web_development/Extensions/Performance/HTML](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/CSS)

---
title: MDN — `rel="preload"` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/preload
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d6635126bb75851d6c58cb1743e8bc00068a8fe1d656761c77a5b212a1d3e540
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1333
---

# MDN — `rel="preload"` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLLinkElement](../web-api/Web-API-HTMLLinkElement--1bb580b98a.md) · [MediaQueryList](../web-api/Web-API-MediaQueryList--fc68bb5536.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [Window: matchMedia() method](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) · [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) · [Testing media queries programmatically](../web-css/Web-CSS-Guides-Media_queries-Testing--1ee51b51fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/preload) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/rel/preload/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/rel/preload/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.link.rel.preload`

## Reference text

The `preload` value of the [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) element's [`rel`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute lets you declare fetch requests in the
HTML's [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md), specifying resources that your page will need very soon, which you want to start loading early in the page lifecycle,
before browsers' main rendering machinery kicks in. This ensures they are available earlier and are less likely to block the page's render, improving performance. Even though the name contains the term _load_, it doesn't load and execute the script but only schedules it to be downloaded and cached with a higher priority.

## The basics

You most commonly use `<link>` to load a CSS file to style your page with:

```html
<link rel="stylesheet" href="styles/main.css" />
```

Here however, we will use a `rel` value of `preload`, which turns `<link>` into a preloader for any resource we want. You will also need to specify:

- The path to the resource in the [`href`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute.
- The type of resource in the [`as`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute.

An example might look like this (see our [JS and CSS example source](https://github.com/mdn/html-examples/tree/main/link-rel-preload/js-and-css), and [also live](https://mdn.github.io/html-examples/link-rel-preload/js-and-css/)):

```html
<head>
  <meta charset="utf-8" />
  <title>JS and CSS preload example</title>

  <link rel="preload" href="style.css" as="style" />
  <link rel="preload" href="main.js" as="script" />

  <link rel="stylesheet" href="style.css" />
</head>

<body>
  <h1>bouncing balls</h1>
  <canvas></canvas>

  <script src="main.js" defer></script>
</body>
```

Here we preload our CSS and JavaScript files so they will be available as soon as they are required for the rendering of the page later on. This example is trivial, as the browser probably discovers the `<link rel="stylesheet">` and `<script>` elements in the same chunk of HTML as the preloads, but the benefits can be seen much more clearly the later resources are discovered and the larger they are. For example:

- Resources that are pointed to from inside CSS, like fonts or images.
- Resources that JavaScript can request, like imported scripts.

`preload` has other advantages too. Using `as` to specify the type of content to be preloaded allows the browser to:

- Store in the cache for future requests, reusing the resource if appropriate.
- Apply the correct [content security policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) to the resource.
- Set the correct [Accept](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md) request headers for it.

### What types of content can be preloaded?

Many content types can be preloaded. The possible `as` attribute values are:

- `fetch`: Resource to be accessed by a fetch or XHR request, such as an ArrayBuffer, WebAssembly binary, or JSON file.
- `font`: Font file.
- `image`: Image file.
- `script`: JavaScript file.
- `style`: CSS stylesheet.
- `track`: WebVTT file.

> [!NOTE]
> `font` and `fetch` preloading requires the `crossorigin` attribute to be set; see [CORS-enabled fetches](#cors-enabled_fetches) below.

> [!NOTE]
> There's more detail about these values and the web features they expect to be consumed by in the HTML spec — see [Link type "preload"](https://html.spec.whatwg.org/multipage/links.html#link-type-preload). Also note that the full list of values the `as` attribute can take is governed by the HTML spec — see [Link type "preload" destinations](https://html.spec.whatwg.org/multipage/links.html#preload-destination).

## Including a MIME type

`<link>` elements can accept a [`type`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute, which contains the MIME type of the resource the element points to. This is especially useful when preloading resources — the browser will use the `type` attribute value to work out if it supports that resource, and will only download it if so, ignoring it if not.

```html
<head>
  <meta charset="utf-8" />
  <title>Image preload example</title>

  <link rel="preload" href="flower.avif" as="image" type="image/avif" />
</head>
<body>
  <picture>
    <source src="flower.avif" type="image/avif" />
    <source src="flower.webp" type="image/webp" />
    <img src="flower.jpg" />
  </picture>
</body>
```

The code in the example above causes the `image/avif` image to be preloaded only in supporting browsers — and for users who have `image/avif` support in their browsers, causes the `image/avif` image to actually be used (since it's the first [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md) specified). That makes the image download hopefully smaller for users who have `image/avif` support in their browsers.

Note that for users whose browsers have both `image/avif` and `image/webp` support, if in that code a `<link rel="preload" href="flower.webp" as="image" type="image/webp">` element were also specified, then _both_ the `image/avif` and `image/webp` images would be preloaded — even though only one of them would actually be used.

Therefore, specifying preloading for multiple types of the same resource is discouraged. Instead, the best practice is to specify preloading only for the type the majority of your users are likely to actually use. That's why the code in the example above doesn't specify preloading for the `image/webp` image.

However, the lack of preloading doesn't prevent the `image/webp` image from actually being used by those who need it: for users whose browsers don't have `image/avif` support but do have `image/webp` support, the code in the example above does still cause the `image/webp` image to be used — but it does so without also causing it to also be preloaded unnecessarily for the majority of other users.

## CORS-enabled fetches

When preloading resources that are fetched with [CORS](../web-http/Web-HTTP-Guides-CORS--171fb169f5.md) enabled (e.g., [`fetch()`](../web-api/Web-API-Window-fetch--920006feb5.md), [`XMLHttpRequest`](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) or [fonts](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md)), special care needs to be taken to setting the [`crossorigin`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attribute on your [`<link>`](Web-HTML-Reference-Elements-link--3d96bb0983.md) element. The attribute needs to be set to match the resource's CORS and credentials mode, even when the fetch is not cross-origin.

As mentioned above, one interesting case where this applies is font files. Because of various reasons, these have to be fetched using anonymous-mode CORS (see [Font fetching requirements](https://drafts.csswg.org/css-fonts/#font-fetching-requirements)).

Let's use this case as an example. You can see the full [example source code on GitHub](https://github.com/mdn/html-examples/tree/main/link-rel-preload/fonts) ([also see it live](https://mdn.github.io/html-examples/link-rel-preload/fonts/)):

```html
<head>
  <meta charset="utf-8" />
  <title>Web font example</title>

  <link
    rel="preload"
    href="fonts/cicle_fina-webfont.woff2"
    as="font"
    type="font/woff2"
    crossorigin />
  <link
    rel="preload"
    href="fonts/zantroke-webfont.woff2"
    as="font"
    type="font/woff2"
    crossorigin />

  <link href="style.css" rel="stylesheet" />
</head>
<body>
  …
</body>
```

Not only are we providing the MIME type hints in the `type` attributes, but we are also providing the `crossorigin` attribute to make sure the preload's CORS mode matches the eventual font resource request.

## Including media

One nice feature of `<link>` elements is their ability to accept [`media`](Web-HTML-Reference-Elements-link--3d96bb0983.md) attributes. These can accept [media types](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) or full-blown [media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md), allowing you to do responsive preloading!

Let's look at an example (see it on GitHub — [source code](https://github.com/mdn/html-examples/tree/main/link-rel-preload/media), [live example](https://mdn.github.io/html-examples/link-rel-preload/media/)):

```html
<head>
  <meta charset="utf-8" />
  <title>Responsive preload example</title>

  <link
    rel="preload"
    href="bg-image-narrow.png"
    as="image"
    media="(width <= 600px)" />
  <link
    rel="preload"
    href="bg-image-wide.png"
    as="image"
    media="(width > 600px)" />

  <link rel="stylesheet" href="main.css" />
</head>
<body>
  <header>
    <h1>My site</h1>
  </header>

  <script>
    const mediaQueryList = window.matchMedia("(width <= 600px)");
    const header = document.querySelector("header");

    if (mediaQueryList.matches) {
      header.style.backgroundImage = 'url("bg-image-narrow.png")';
    } else {
      header.style.backgroundImage = 'url("bg-image-wide.png")';
    }
  </script>
</body>
```

We include `media` attributes on our `<link>` elements so that a narrow image is preloaded if the user has a narrow viewport, and a wider image is loaded if they have a wide viewport. We use [Window.matchMedia](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) / [MediaQueryList](../web-api/Web-API-MediaQueryList--fc68bb5536.md) to do this (see [Testing media queries](../web-css/Web-CSS-Guides-Media_queries-Testing--1ee51b51fd.md) for more).

This same technique also applies to other resource types. For example, when used with fonts, preloading makes it more likely the font will be available at render time, reducing the chance of a flash of unstyled text (FOUT).

This doesn't have to be limited to images, or even files of the same type — think big! You could perhaps preload and display a simplified SVG diagram if the user is on a narrow screen where bandwidth and CPU is potentially more limited, or preload a complex chunk of JavaScript then use it to render an interactive 3D model if the user's resources are more plentiful.

## Scripting and preloads

> [!NOTE]
> Use [`<link rel="modulepreload">`](Web-HTML-Reference-Attributes-rel-modulepreload--64702adf22.md) instead if you are working with [JavaScript modules](../web-javascript/Web-JavaScript-Guide-Modules--92a75f8890.md).

Another nice thing about these preloads is that you can execute them with script.
For example, here we create a [HTMLLinkElement](../web-api/Web-API-HTMLLinkElement--1bb580b98a.md) instance, then attach it to the DOM:

```js
const preloadLink = document.createElement("link");
preloadLink.href = "myscript.js";
preloadLink.rel = "preload";
preloadLink.as = "script";
document.head.appendChild(preloadLink);
```

This means that the browser will preload the `myscript.js` file, but not actually use it yet. To use it, you could do this:

```js
const preloadedScript = document.createElement("script");
preloadedScript.src = "myscript.js";
document.body.appendChild(preloadedScript);
```

This is useful when you want to preload a script, but then defer execution until exactly when you need it.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/preload)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/preload)

## See also

- [Speculative loading](../web-performance/Web-Performance-Guides-Speculative_loading--90cb44a9d1.md) for a comparison of `<link rel="preload">` and other similar performance improvement features.
- [Preload: What Is It Good For?](https://www.smashingmagazine.com/2016/02/preload-what-is-it-good-for/) by Yoav Weiss

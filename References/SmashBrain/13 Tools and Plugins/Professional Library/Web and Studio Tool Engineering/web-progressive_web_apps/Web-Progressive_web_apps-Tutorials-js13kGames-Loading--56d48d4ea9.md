---
title: 'MDN — js13kGames: Progressive loading'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/js13kGames/Loading
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2839d8835fbbe59260b0d5f78fc03b6c58cdab610494c4e03ad1ef2dd87b849a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1620
---

# MDN — js13kGames: Progressive loading

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IntersectionObserver](../web-api/Web-API-IntersectionObserver--561e97a8d3.md) · [Intersection Observer API](../web-api/Web-API-Intersection_Observer_API--1f86403826.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) · [`<noscript>` HTML noscript element](../web-html/Web-HTML-Reference-Elements-noscript--18c4c531f6.md) · [import()](../web-javascript/Web-JavaScript-Reference-Operators-import--300ba3cd57.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/js13kGames/Loading) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/tutorials/js13kgames/loading/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/tutorials/js13kgames/loading/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN PreviousMenu — Web/Progressive_web_apps/Tutorials/js13kGames/Re-engageable_Notifications_Push](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/js13kGames/Loading)

In previous steps of this tutorial, we covered APIs that help us make our [js13kPWA](https://mdn.github.io/pwa-examples/js13kpwa/) example a Progressive Web App using [Service Workers](Web-Progressive_web_apps-Tutorials-js13kGames-Offline_Service_wor--ecbec1730e.md), [Web Manifests](Web-Progressive_web_apps-Tutorials-js13kGames-Installable_PWAs--875300ca72.md), and [Notifications and Push](Web-Progressive_web_apps-Tutorials-js13kGames-Re-engageable_Notif--43da168cbc.md). In this article, we will go further and improve the performance of the app by progressively loading its resources.

## First meaningful paint

It's important to deliver something meaningful to the user as soon as possible — the longer they wait for the page to load, the bigger the chance they will leave before waiting for everything to finish. We should be able to show them at least the basic view of the page they want to see, with placeholders in the places more content will eventually be loaded.

This could be achieved by progressive loading — also known as [Lazy loading](https://en.wikipedia.org/wiki/Lazy_loading). This is all about deferring loading of as many resources as possible (HTML, CSS, JavaScript), and only loading those immediately that are really needed for the very first experience.

## Bundling versus splitting

Many visitors won't go through every single page of a website, yet the usual approach is to bundle every feature we have into one big file. A `bundle.js` file can be many megabytes, and a single `style.css` bundle can contain everything from basic CSS structure definitions to all the possible styles of every version of the site: mobile, tablet, desktop, print only, etc.

It is faster to load all that information as one file rather than many small ones, but if the user doesn't need everything at the very beginning, we could load only what's crucial and then manage other resources when needed.

## Render-blocking resources

Bundling is a problem, because the browser has to load the HTML, CSS, and JavaScript before it can paint their rendered results onto the screen. During the few seconds between initial website access and completion of loading, the user sees a blank page, which is a bad experience.

To fix that we can, for example, add `defer` to JavaScript files:

```html
<script src="app.js" defer></script>
```

They will be downloaded and executed _after_ the document itself has been parsed, so it won't block rendering the HTML structure.

Another technique is to load JavaScript modules using [dynamic import](../web-javascript/Web-JavaScript-Reference-Operators-import--300ba3cd57.md) only when needed.

For example, if a website has a search button, we can load the JavaScript for the search function after the user clicks on the search button:

```js
document.getElementById("open-search").addEventListener("click", async () => {
  const searchModule = await import("/modules/search.js");
  searchModule.loadAutoComplete();
});
```

Once the user clicks on the button, the async click handler is called. The function waits till the module is loaded, then calls the `loadAutoComplete()` function exported from that module. The `search.js` module is therefore only downloaded, parsed, and executed when the interaction happens.

We can also split CSS files and add media types to them:

```html
<link rel="stylesheet" href="style.css" />
<link rel="stylesheet" href="print.css" media="print" />
```

This will tell the browser to load them only when the condition is met.

In our js13kPWA demo app, the CSS is simple enough to leave it all in a single file with no specific rules as to how to load them. We could go even further and move everything from `style.css` to the `<style>` tag in the `<head>` of `index.html` — this would improve performance even more, but for the readability of the example we will skip that approach too.

## Images

Besides JavaScript and CSS, websites will likely contain a number of images. When you include [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) elements in your HTML, then every referenced image will be fetched and downloaded during initial website access. It's not unusual to have megabytes of image data to download before announcing the site is ready, but this again creates a bad perception of performance. We don't need all of the images in the best possible quality at the very beginning of viewing the site.

This can be optimized. First of all, you should use tools or services similar to [TinyPNG](https://tinypng.com/), which will reduce the file size of your images without altering the quality too much. If you're past that point, then you can start thinking about optimizing the image loading using JavaScript. We'll explain this below.

### Placeholder image

Instead of having all the screenshots of games referenced in `<img>` element `src` attributes, which will force the browser to download them automatically, we can do it selectively via JavaScript. The js13kPWA app uses a placeholder image instead, which is small and lightweight, while the final paths to target images are stored in `data-src` attributes:

```html
<img src="data/img/placeholder.png" data-src="data/img/SLUG.jpg" alt="NAME" />
```

Those images will be loaded via JavaScript _after_ the site finishes building the HTML structure. The placeholder image is scaled the same way the original images are, so it will take up the same space and not cause the layout to repaint as the images load.

### Loading via JavaScript

The `app.js` file processes the `data-src` attributes like so:

```js
let imagesToLoad = document.querySelectorAll("img[data-src]");
const loadImages = (image) => {
  image.setAttribute("src", image.getAttribute("data-src"));
  image.onload = () => {
    image.removeAttribute("data-src");
  };
};
```

The `imagesToLoad` variable contains references to all the images, while the `loadImages` function moves the path from `data-src` to `src`. When each image is actually loaded, we remove its `data-src` attribute as it's not needed anymore. Then we loop through each image and load it:

```js
imagesToLoad.forEach((img) => {
  loadImages(img);
});
```

### Blur in CSS

To make the whole process more visually appealing, the placeholder is blurred in CSS.

[Source image: Screenshot of placeholder images in the js13kPWA app.](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/js13kGames/Loading/js13kpwa-placeholders.png)

We render the images with a blur at the beginning, so a transition to the sharp one can be achieved:

```css
article img[data-src] {
  filter: blur(0.2em);
}

article img {
  filter: blur(0em);
  transition: filter 0.5s;
}
```

This will remove the blur effect within half a second, which looks good enough for the "loading" effect.

## Loading on demand

The image loading mechanism discussed in the above section works OK — it loads the images after rendering the HTML structure, and applies a nice transition effect in the process. The problem is that it still loads _all_ the images at once, even though the user will only see the first two or three upon page load.

This problem can be solved by loading the images only when needed: this is called _lazy loading_. [Lazy loading](../web-performance/Web-Performance-Guides-Lazy_loading--8a97483dd4.md) is a technique to load images only when they appear in the viewport. There are several ways to tell the browser to lazy load images.

### The loading attribute on \[Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/js13kGames/Loading)

The easiest way to tell the browser to load lazily doesn't involve JavaScript. You add the [`loading`](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) attribute to an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element with the value `lazy`, and the browser will know to load this image only when needed.

```html
<img
  src="data/img/placeholder.png"
  data-src="data/img/SLUG.jpg"
  alt="NAME"
  loading="lazy" />
```

### Intersection Observer

This is a progressive enhancement to the previously working example — [Intersection Observer](../web-api/Web-API-Intersection_Observer_API--1f86403826.md) will load target images only when the user scrolls down, causing them to display in the viewport.

Here's what the relevant code looks like:

```js
if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver((items, observer) => {
    items.forEach((item) => {
      if (item.isIntersecting) {
        loadImages(item.target);
        observer.unobserve(item.target);
      }
    });
  });
  imagesToLoad.forEach((img) => {
    observer.observe(img);
  });
} else {
  imagesToLoad.forEach((img) => {
    loadImages(img);
  });
}
```

If the [IntersectionObserver](../web-api/Web-API-IntersectionObserver--561e97a8d3.md) object is supported, the app creates a new instance of it. The function passed as a parameter is handling the case when one or more items are intersecting with the observer (i.e., is appearing inside the viewport). We can iterate over each case and react accordingly — when an image is visible, we load the correct image and stop observing it as we no longer need to observe it.

Let's reiterate our earlier mention of progressive enhancement — the code is written so that the app will work whether Intersection Observer is supported or not. If it's not, we just load the images using the more basic approach covered earlier.

## Improvements

Remember that there are many ways to optimize loading times, and this example is exploring only one of the approaches. You could try to make your apps more bulletproof by making them work without JavaScript — either using [noscript](../web-html/Web-HTML-Reference-Elements-noscript--18c4c531f6.md) to show the image with final `src` already assigned, or by wrapping `<img>` tags with [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements pointing at the target images, so the user can click and access them when desired.

We won't do that because the app itself is dependent on JavaScript — without it, the list of games wouldn't even be loaded, and the Service Worker code wouldn't be executed.

We could rewrite the loading process to load not only the images, but the complete items consisting of full descriptions and links. It would work like an infinite scroll — loading the items on the list only when the user scrolls the page down. That way the initial HTML structure would be minimal, loading time even smaller, and we would have even greater performance benefits.

## Conclusion

Fewer files to load initially, smaller files split into modules, use of placeholders, and loading more content on demand — this will help achieve faster initial load times, which brings benefits to the app creator and offers a smoother experience to the user.

Remember about the progressive enhancement approach — offer a usable product no matter the device or platform, but be sure to enrich the experience to those using modern browsers.

## Final thoughts

That's all for this tutorial series — we went through the [source code of the js13kPWA example app](https://github.com/mdn/pwa-examples/tree/main/js13kpwa) and learned about the [PWA structure](Web-Progressive_web_apps-Tutorials-js13kGames-App_structure--9239441197.md), [offline availability with Service Workers](Web-Progressive_web_apps-Tutorials-js13kGames-Offline_Service_wor--ecbec1730e.md), [installable PWAs](Web-Progressive_web_apps-Tutorials-js13kGames-Installable_PWAs--875300ca72.md), and finally [notifications](Web-Progressive_web_apps-Tutorials-js13kGames-Re-engageable_Notif--43da168cbc.md).

And in this article, we've looked into the concept of progressive loading, including an interesting example that makes use of the [Intersection Observer API](../web-api/Web-API-Intersection_Observer_API--1f86403826.md).

Feel free to experiment with the code, enhance your existing app with PWA features, or build something entirely new on your own. PWAs give a huge advantage over regular web apps.

[MDN PreviousMenu — Web/Progressive_web_apps/Tutorials/js13kGames/Re-engageable_Notifications_Push](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/js13kGames/Loading)

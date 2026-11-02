---
title: MDN — Implementing feature detection
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Testing/Feature_detection
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f06d54b642411307fec24a74770d1c96f36278c3f7f8c4e15a3450753dff0aea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1301
---

# MDN — Implementing feature detection

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [Polyfill](../glossary/Glossary-Polyfill--b2f4f8859d.md) · [Dynamic scripting with JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md) · [JavaScript debugging and error handling](Learn_web_development-Core-Scripting-Debugging_JavaScript--c524865c49.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [CSS styling basics](Learn_web_development-Core-Styling_basics--fe237d2fbc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Testing/Feature_detection) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/testing/feature_detection/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/testing/feature_detection/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Extensions/Testing/HTML_and_CSS](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Testing/Feature_detection)

Feature detection involves working out whether a browser supports a certain block of code, and running different code depending on whether it does (or doesn't), so that the browser can always provide a working experience rather than crashing/erroring in some browsers. This article details how to write your own simple feature detection, how to use a library to speed up implementation, and native features for feature detection such as `@supports`.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        Familiarity with the core <a href="Learn_web_development-Core-Structuring_content--5f44fc4322.md">HTML</a>,
        <a href="Learn_web_development-Core-Styling_basics--fe237d2fbc.md">CSS</a>, and
        <a href="Learn_web_development-Core-Scripting--fd7e44438f.md">JavaScript</a> languages; an idea
        of the high-level
        <a
          href="Learn_web_development-Extensions-Testing-Introduction--45e4771db7.md"
          >principles of cross-browser testing</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>
        To understand what the concept of feature detection is, and be able to
        implement suitable solutions in CSS and JavaScript.
      </td>
    </tr>
  </tbody>
</table>

## The concept of feature detection

The idea behind feature detection is that you can run a test to determine whether a feature is supported in the current browser, and then conditionally run code to provide an acceptable experience both in browsers that _do_ support the feature, and browsers that _don't_. If you don't do this, browsers that don't support the features you are using in your code may not display your sites properly or might fail altogether, creating a bad user experience.

Let's recap and look at the example we touched on in our [JavaScript debugging and error handling](Learn_web_development-Core-Scripting-Debugging_JavaScript--c524865c49.md) article — the [Geolocation API](../web-api/Web-API-Geolocation_API--901036a048.md) (which exposes available location data for the device the web browser is running on) has the main entry point for its use, a `geolocation` property available on the global [Navigator](../web-api/Web-API-Navigator--b2cd0cceb8.md) object. Therefore, you can detect whether the browser supports geolocation or not by using something like the following:

```js
if ("geolocation" in navigator) {
  navigator.geolocation.getCurrentPosition((position) => {
    // show the location on a map, such as the Google Maps API
  });
} else {
  // Give the user a choice of static maps
}
```

Before we move on, we'd like to say one thing upfront — don't confuse feature detection with **browser sniffing** (detecting what specific browser is accessing the site) — this is a terrible practice that should be discouraged at all costs. See [Browser detection using the user agent string (UA sniffing)](../web-http/Web-HTTP-Guides-Browser_detection_using_the_user_agent--18204b97af.md) for more details.

## Writing your own feature detection tests

In this section, we'll look at implementing your own feature detection tests, in both CSS and JavaScript.

### CSS

You can write tests for CSS features by testing for the existence of _[element.style.property](../web-api/Web-API-HTMLElement-style--e3fa4f3b49.md)_ (e.g., `paragraph.style.rotate`) in JavaScript.

A classic example might be to test for [Subgrid](../web-css/Web-CSS-Guides-Grid_layout-Subgrid--57d37fe9d2.md) support in a browser; for browsers that support the `subgrid` value for a subgrid value for [grid-template-columns](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) and [grid-template-rows](../web-css/Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md), we can use subgrid in our layout. For browsers that don't, we could use regular grid that works fine but is not as cool-looking.

Using this as an example, we could include a subgrid stylesheet if the value is supported and a regular grid stylesheet if not. To do so, we could include two stylesheets in the head of our HTML file: one for all the styling, and one that implements the default layout if subgrid is not supported:

```html
<link href="basic-styling.css" rel="stylesheet" />
<link class="conditional" href="grid-layout.css" rel="stylesheet" />
```

Here, `basic-styling.css` handles all the styling that we want to give to every browser. We have two additional CSS files, `grid-layout.css` and `subgrid-layout.css`, which contain the CSS we want to selectively apply to browsers depending on their support levels.

We use JavaScript to test the support for the subgrid value, then update the `href` of our conditional stylesheet based on browser support.

We can add a `<script></script>` to our document, filled with the following JavaScript

```js
const conditional = document.querySelector(".conditional");
if (CSS.supports("grid-template-columns", "subgrid")) {
  conditional.setAttribute("href", "subgrid-layout.css");
}
```

In our conditional statement, we test to see if the [grid-template-columns](../web-css/Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) property supports the `subgrid` value using [`CSS.supports()`](../web-api/Web-API-CSS-supports_static--8a10e3a39c.md).

#### @supports

CSS has a native feature detection mechanism: the [@supports](../web-css/Web-CSS-Reference-At-rules--supports--839e2c398e.md) at-rule. This works in a similar manner to [media queries](../web-css/Web-CSS-Guides-Media_queries--5f79203313.md) except that instead of selectively applying CSS depending on a media feature like a resolution, screen width or [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio), it selectively applies CSS depending on whether a CSS feature is supported, similar to `CSS.supports()`.

For example, we could rewrite our previous example to use `@supports`:

```css
@supports (grid-template-columns: subgrid) {
  main {
    display: grid;
    grid-template-columns: repeat(9, 1fr);
    grid-template-rows: repeat(4, minmax(100px, auto));
  }

  .item {
    display: grid;
    grid-column: 2 / 7;
    grid-row: 2 / 4;
    grid-template-columns: subgrid;
    grid-template-rows: repeat(3, 80px);
  }

  .subitem {
    grid-column: 3 / 6;
    grid-row: 1 / 3;
  }
}
```

This at-rule block applies the CSS rule within only if the current browser supports the `grid-template-columns: subgrid;` declaration. For a condition with a value to work, you need to include a complete declaration (not just a property name) and NOT include the semicolon on the end.

`@supports` also has `AND`, `OR`, and `NOT` logic available — the other block applies the regular grid layout if the subgrid option is not available:

```css
@supports not (grid-template-columns: subgrid) {
  /* rules in here */
}
```

This is more convenient than the previous example — we can do all of our feature detection in CSS, no JavaScript required, and we can handle all the logic in a single CSS file, cutting down on HTTP requests. For this reason it is the preferred method of determining browser support for CSS features.

### JavaScript

We already saw an example of a JavaScript feature detection test earlier on. Generally, such tests are done via one of a few common patterns.

Common patterns for detectable features include:

- Members of an object
  - : Check whether a particular method or property (typically an entry point into using the API or other feature you are detecting) exists in its parent `Object`.

    Our earlier example used this pattern to detect [Geolocation](../web-api/Web-API-Geolocation_API--901036a048.md) support by testing the [`navigator`](../web-api/Web-API-Navigator--b2cd0cceb8.md) object for a `geolocation` member:

    ```js
    if ("geolocation" in navigator) {
      // Access navigator.geolocation APIs
    }
    ```

- Properties of an element
  - : Create an element in memory using [Document.createElement()](../web-api/Web-API-Document-createElement--9564d3a467.md) and then check if a property exists on it.

    This example shows a way of detecting [Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md) support:

    ```js
    function supportsCanvas() {
      return !!document.createElement("canvas").getContext;
    }

    if (supportsCanvas()) {
      // Create and draw on canvas elements
    }
    ```

    > [!NOTE]
    > The double `NOT` in the above example (`!!`) is a way to force a return value to become a "proper" boolean value, rather than a [Truthy](https://developer.mozilla.org/en-US/docs/Glossary/Truthy)/[Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) value that may skew the results.

- Specific return values of a method on an element
  - : Create an element in memory using [Document.createElement()](../web-api/Web-API-Document-createElement--9564d3a467.md) and then check if a method exists on it. If it does, check what value it returns.

- Retention of assigned property value by an element
  - : Create an element in memory using [Document.createElement()](../web-api/Web-API-Document-createElement--9564d3a467.md), set a property to a specific value, then check to see if the value is retained.

Bear in mind that some features are, however, known to be undetectable. In these cases, you'll need to use a different approach, such as using a [polyfill](../glossary/Glossary-Polyfill--b2f4f8859d.md).

#### matchMedia

We also wanted to mention the [Window.matchMedia](../web-api/Web-API-Window-matchMedia--8e8b5413b9.md) JavaScript feature at this point too. This is a property that allows you to run media query tests inside JavaScript. It looks like this:

```js
if (window.matchMedia("(width <= 480px)").matches) {
  // run JavaScript in here.
}
```

As an example, our [Snapshot](https://github.com/chrisdavidmills/snapshot) demo makes use of it to selectively apply the Brick JavaScript library and use it to handle the UI layout, but only for the small screen layout (480px wide or less). We first use the `media` attribute to only apply the Brick CSS to the page if the page width is 480px or less:

```html
<link href="dist/brick.css" rel="stylesheet" media="(width <= 480px)" />
```

We then use `matchMedia()` in the JavaScript several times, to only run Brick navigation functions if we are on the small screen layout (in wider screen layouts, everything can be seen at once, so we don't need to navigate between different views).

```js
if (window.matchMedia("(width <= 480px)").matches) {
  deck.shuffleTo(1);
}
```

## Summary

This article covered feature detection in a reasonable amount of detail, going through the main concepts and showing you how to implement your own feature detection tests.

Next up, we'll start looking at automated testing.

[MDN PreviousMenuNext — Learn_web_development/Extensions/Testing/HTML_and_CSS](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Testing/Feature_detection)

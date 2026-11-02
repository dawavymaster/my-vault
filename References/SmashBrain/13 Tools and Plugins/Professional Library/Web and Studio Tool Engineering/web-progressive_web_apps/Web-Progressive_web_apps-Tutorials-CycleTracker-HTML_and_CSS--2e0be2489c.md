---
title: 'MDN — CycleTracker: Base HTML and CSS'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/CycleTracker/HTML_and_CSS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17bbb261316aeb07dad9daf706147380a08ecc2af924f592dded885906d07d16
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1891
---

# MDN — CycleTracker: Base HTML and CSS

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic HTML syntax](../learn_web_development/Learn_web_development-Core-Structuring_content-Basic_HTML_syntax--c9aebd792d.md) · [What's in the head? Web page metadata](../learn_web_development/Learn_web_development-Core-Structuring_content-Webpage_metadata--974c723f31.md) · [CSS styling basics](../learn_web_development/Learn_web_development-Core-Styling_basics--fe237d2fbc.md) · [Web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md) · [Your first website](../learn_web_development/Learn_web_development-Getting_started-Your_first_website--6f77292e46.md) · [JavaScript: Adding interactivity](../learn_web_development/Learn_web_development-Getting_started-Your_first_website-Adding_i--9e33f946bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/CycleTracker/HTML_and_CSS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/tutorials/cycletracker/html_and_css/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/tutorials/cycletracker/html_and_css/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `tutorial-chapter`

## Reference text

[MDN PreviousMenuNext — Web/Progressive_web_apps/Tutorials/CycleTracker](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/CycleTracker/HTML_and_CSS)

To build a PWA, a progressive web application, we need to create a fully-functioning web application. In this section, we will markup the HTML for a static web page and enhance the appearance with CSS.

Our project is to create CycleTracker, a menstrual cycle tracker.
The first step in this introductory [PWA tutorial](Web-Progressive_web_apps-Tutorials--eaa1291154.md) is to write the HTML and CSS. The top section of the page is a form for the user to enter the start and end dates of each period. The bottom is a list of previous menstrual cycles.

We create an HTML file, with meta data in the head and a static web page containing a form and a placeholder to display user inputted data. We'll then add an external CSS stylesheet to improve the site's appearance.

To complete this tutorial, it is helpful to have a basic level of understanding of [HTML](../learn_web_development/Learn_web_development-Getting_started-Your_first_website-Creating--e91c35dd79.md), [CSS](../learn_web_development/Learn_web_development-Getting_started-Your_first_website-Styling_--212f04433a.md), and [JavaScript](../learn_web_development/Learn_web_development-Getting_started-Your_first_website-Adding_i--9e33f946bd.md). If you're not familiar with these, MDN is the home of [Getting Started](../learn_web_development/Learn_web_development-Getting_started-Your_first_website--6f77292e46.md), an introduction to web development series.

In the next sections, we'll set up a [local development environment](Web-Progressive_web_apps-Tutorials-CycleTracker-Secure_connection--bc3efec790.md) and take a look at our progress before adding [JavaScript functionality](Web-Progressive_web_apps-Tutorials-CycleTracker-JavaScript_functi--65d4a2825c.md) to convert the static content created in this section into a functional web application. Once we have a functioning app we will have something that we can progressively enhance into a PWA that is installable and works offline.

## Static web content

Our static site HTML, with placeholder [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) and [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements for yet-to-be-created external CSS and JavaScript files, is:

```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width" />
    <title>Cycle Tracker</title>
    <link rel="stylesheet" href="style.css" />
  </head>
  <body>
    <h1>Period tracker</h1>
    <form>
      <fieldset>
        <legend>Enter your period start and end date</legend>
        <p>
          <label for="start-date">Start date</label>
          <input type="date" id="start-date" required />
        </p>
        <p>
          <label for="end-date">End date</label>
          <input type="date" id="end-date" required />
        </p>
      </fieldset>
      <p>
        <button type="submit">Add Period</button>
      </p>
    </form>
    <section id="past-periods"></section>
    <script src="app.js" defer></script>
  </body>
</html>
```

Copy this HTML and save it in a file called `index.html`.

## HTML content

Even if the HTML in `index.html` is familiar to you, we recommend reading through this section before adding some [temporary hard-coded data](#temporary_hard-coded_results_text), adding CSS to a [`style.css`](#css_content) external stylesheet, and creating `app.js`, the [application's JavaScript](Web-Progressive_web_apps-Tutorials-CycleTracker-JavaScript_functi--65d4a2825c.md) that makes this web page function.

The HTML's first line is a [doctype](https://developer.mozilla.org/en-US/docs/Glossary/doctype) preamble, which ensures the content behaves correctly.

```html
<!doctype html>
```

The root [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) tags wrap all the content with the [`lang`](../web-html/Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute defining the primary language of the page.

```html
<!doctype html>
<html lang="en-US">
  <!-- the <head> and <body> will go here -->
</html>
```

### Document head

The [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) contains machine-readable information about the web application that's not visible to readers except for the `<title>`, which is displayed as the heading of the browser tab.

The `<head>` includes all the [metadata](../learn_web_development/Learn_web_development-Core-Structuring_content-Webpage_metadata--974c723f31.md). The first two bits of information in your `<head>` should always be the character set definition, which defines the [character encoding](https://developer.mozilla.org/en-US/docs/Glossary/Character_encoding), and the [viewport](../web-html/Web-HTML-Reference-Elements-meta-name-viewport--2d351790ea.md) [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) tag, which ensures the page renders at the width of the viewport and isn't shrunken down when loaded on very small screens.

```html
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width" />
</head>
```

We set the title of the page to "Cycle Tracker" with the [title](../web-html/Web-HTML-Reference-Elements-title--b784dd339b.md) element. While the contents of the `<head>` are not displayed within the page, the contents of the `<title>` are seen! The `<title>` element's inner text appears in the browser tab when the page is loaded, in search engine results, and is the default title used when a user bookmarks a web page. The title also provides an accessible name for screen reader users who depend on it to know which tab they're currently on.

While the title could be "Menstrual cycle tracking application", we opted for a shortened name that is more discreet.

```html
<title>Cycle Tracker</title>
```

While officially optional, for better user experience, these two `<meta>` tags and the `<title>` are the three components of the `<head>` that should be considered required components of any HTML document.

For right now, the last component we include in the `<head>` is a [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element linking `style.css`, our yet-to-be-written stylesheet, to our HTML.

```html
<link rel="stylesheet" href="style.css" />
```

The HTML `<link>` element is used to specify a relationship between the current document and an external resource. There are more than 25 defined values for the [`rel`](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) attribute—and many more values that are not in any specification. The most common value, `rel="stylesheet"`, imports an external resource as a stylesheet.

We will revisit the `<link>` element and its `rel` attribute in a future section when we include the [link to the manifest](Web-Progressive_web_apps-Tutorials-CycleTracker-Manifest_file--1b6d8aff25.md) file.

### Document body

The [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element contains all the content we want displayed when users visit the site on the Internet.

Within the `<body>`, we include the name of the app as a level-1 heading using an [`<h1>`](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) and a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md).

```html
<body>
  <h1>Period tracker</h1>
  <form></form>
</body>
```

The form will contain instructions, form controls, a label for each form control, and a submit button. In terms of form controls, we need the user to enter both a start date and an end date for each menstrual cycle submitted.

Within the `<form>`, we include a [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) with a [legend](../web-html/Web-HTML-Reference-Elements-legend--d0798a6b1c.md) labeling the purpose of that set of form fields.

```html
<form>
  <fieldset>
    <legend>Enter your period start and end date</legend>
  </fieldset>
</form>
```

The date pickers are [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements of type [date](../web-html/Web-HTML-Reference-Elements-input-date--7151c95cc1.md). We include the [`required`](../web-html/Web-HTML-Reference-Attributes-required--f011ed4fd1.md) attribute to reduce user errors by preventing the user from accidentally submitting an incomplete form.

To associate a `<label>` with a form control, each `<input>` has an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute matching the [`for`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/for) attribute of the associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md). The associated label provides each `<input>` with an [accessible name](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name).

```html
<label for="start-date">Start date</label>
<input type="date" id="start-date" required />
```

Putting it altogether, within the `<fieldset>`, we include two paragraphs ([p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements), each with a date picker for the start and end dates of the menstrual cycle currently being entered, along with the date pickers' associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md)s. We also include a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element which submits the form; we label it "Add period" by including that text between the opening and closing tags. The `type="submit"` is optional, as `submit` is the default type for `<button>`.

```html
<form>
  <fieldset>
    <legend>Enter your period start and end date</legend>
    <p>
      <label for="start-date">Start date</label>
      <input type="date" id="start-date" required />
    </p>
    <p>
      <label for="end-date">End date</label>
      <input type="date" id="end-date" required />
    </p>
  </fieldset>
  <p>
    <button type="submit">Add Period</button>
  </p>
</form>
```

We encourage you to [learn more about making accessible web forms](../learn_web_development/Learn_web_development-Extensions-Forms--a92a91dd49.md).

### Temporary hard-coded results text

We then include an empty [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md). This container will be populated using JavaScript.

```html
<section id="past-periods"></section>
```

When the user submits the form, we will use JavaScript to capture the data and present a list of past periods along with a header for the section.

For the time being, we temporarily hardcode some content within this `<section>`, including an `<h2>` header and a few past periods, to have something to style as we write the page's CSS.

```html
<section id="past-periods">
  <h2>Past periods</h2>
  <ul>
    <li>From 01/01/2024 to 01/06/2024</li>
    <li>From 01/29/2024 to 02/04/2024</li>
  </ul>
</section>
```

This content, other than the container `<section id="past-periods"></section>`, is temporary. We will remove or comment-out this temporary data once we [complete the CSS](#css_content) and are satisfied with the app's appearance.

### JavaScript link

Before closing the `</body>`, we include a link to the yet-to-be-written `app.js` JavaScript file. We include the [`defer`](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) attribute to defer the loading of this script and ensure the JavaScript is executed after the document's HTML has been parsed.

```html
<script src="app.js" defer></script>
```

The `app.js` file will include all the workings of our application, including the event handlers for the `<button>`, saving the data submitted to local storage, and displaying cycles within the content of the body.

The [HTML file for this step](https://github.com/mdn/pwa-examples/blob/main/cycletracker/html_and_css/index.html) is now complete! You can open the file in your browser at this point, but you'll notice that it's quite plain. We'll fix that in the next section.

## CSS content

We can now style the static HTML using CSS. Our final CSS is:

```css
body {
  margin: 1vh 1vw;
  background-color: #eeffee;
}
ul,
fieldset,
legend {
  border: 1px solid;
  background-color: white;
}
ul {
  padding: 0;
  font-family: monospace;
}
li,
legend {
  list-style-type: none;
  padding: 0.2em 0.5em;
  background-color: #ccffcc;
}
li:nth-of-type(even) {
  background-color: inherit;
}
```

If every line is familiar to you, you can copy the above CSS, or write your own CSS, and save the file as [`style.css`](https://github.com/mdn/pwa-examples/blob/main/cycletracker/html_and_css/style.css), then [finish up the static HTML and CSS](#finishing_the_static_html_and_css_for_our_pwa). If anything in the above CSS is new to you, keep reading for an explanation.

[Source image: Light green web page with a large header, a form with a legend, two date pickers and a button. The bottom shows fake data for two menstrual cycles and a header.](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/CycleTracker/HTML_and_CSS/html.jpg)

### CSS explained

We use the [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) property to set a light green (`#eeffee`) background color on the `body`. Then on the unordered list, fieldset, and legend, we use a white background color, along with a thin solid border added with the [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md) property. We override the `background-color` for the legend, making the legend and the list items a darker green (`#ccffcc`).

We use the [`:nth-of-type(even)`](../web-css/Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md) pseudo-class [selector](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md) to set every even-numbered list item to [inherit](../web-css/Web-CSS-Reference-Values-inherit--3446314b8e.md) the background color from its parent; in this case, inheriting the `white` background color from the unordered list.

```css
body {
  background-color: #eeffee;
}
ul,
fieldset,
legend {
  border: 1px solid;
  background-color: white;
}
li,
legend {
  background-color: #ccffcc;
}
li:nth-of-type(even) {
  background-color: inherit;
}
```

To make the unordered list and list items not look like a list, we remove the padding by setting [padding: 0](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md) on the `ul` and remove the list markers by setting [list-style-type: none](../web-css/Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) on the list items themselves.

```css
ul {
  padding: 0;
}
li {
  list-style-type: none;
}
```

We add a little white space by setting the `body`'s [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) using the `vw` and `vh` [viewport units](../web-css/Web-CSS-Reference-Values-length--3aea6e399e.md), making white space on the outside of our app be proportional to the viewport's size. We also add a little padding to the `li` and `legend`. Finally, to improve, but not fix, the alignment of the past-periods data, we set the [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family) of the `ul` results section to be `monospace`, making each glyph have the same fixed width.

```css
body {
  margin: 1vh 1vw;
}
ul {
  font-family: monospace;
}
li,
legend {
  padding: 0.2em 0.5em;
}
```

We can combine the above, putting multiple properties in each selector declaration block. We can even put the styles for the `li` and `legend` together; irrelevant styles, like the `list-style-type` declaration on `legend`, are ignored.

```css
body {
  margin: 1vh 1vw;
  background-color: #eeffee;
}
ul,
fieldset,
legend {
  border: 1px solid;
  background-color: white;
}
ul {
  padding: 0;
  font-family: monospace;
}
li,
legend {
  list-style-type: none;
  padding: 0.2em 0.5em;
  background-color: #ccffcc;
}
li:nth-of-type(even) {
  background-color: inherit;
}
```

If any of the above CSS still looks unfamiliar to you, you can look up the [CSS properties](https://developer.mozilla.org/en-US/docs/Glossary/Property/CSS) and [selectors](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md), or work through the [CSS Styling basics](../learn_web_development/Learn_web_development-Core-Styling_basics--fe237d2fbc.md) module.

Whether you use the above CSS verbatim, edit the above styles to your preference, or write your own CSS from scratch, include all the CSS in a new file and save it as [`style.css`](https://github.com/mdn/pwa-examples/blob/main/cycletracker/html_and_css/style.css) in the same directory as your `index.html` file.

### Finishing the static HTML and CSS for our PWA

Before moving on, [comment](../learn_web_development/Learn_web_development-Core-Structuring_content-Basic_HTML_syntax--c9aebd792d.md) out or delete the fake past period data and header:

```html
<section id="past-periods">
  <!--
  <h2>Past periods</h2>
  <ul>
    <li>From 01/01/2024 to 01/06/2024</li>
    <li>From 01/29/2024 to 02/04/2024</li>
  </ul>
  -->
</section>
```

## Up next

Before adding the [JavaScript functionality](Web-Progressive_web_apps-Tutorials-CycleTracker-JavaScript_functi--65d4a2825c.md) to convert this static content into a web app and then enhancing it into a progressive web app with a [manifest file](Web-Progressive_web_apps-Tutorials-CycleTracker-Manifest_file--1b6d8aff25.md) and [service worker](Web-Progressive_web_apps-Tutorials-CycleTracker-Service_workers--801d292ae4.md), we'll [create a local development environment](Web-Progressive_web_apps-Tutorials-CycleTracker-Secure_connection--bc3efec790.md) to view our progress.

Until then, you can view the [static CycleTracker shell](https://mdn.github.io/pwa-examples/cycletracker/html_and_css/). You can also download the [CycleTracker HTML and CSS source code](https://github.com/mdn/pwa-examples/tree/main/cycletracker/html_and_css) in its current, non-functional state from GitHub, before moving on to the next steps.

[MDN PreviousMenuNext — Web/Progressive_web_apps/Tutorials/CycleTracker](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Tutorials/CycleTracker/HTML_and_CSS)

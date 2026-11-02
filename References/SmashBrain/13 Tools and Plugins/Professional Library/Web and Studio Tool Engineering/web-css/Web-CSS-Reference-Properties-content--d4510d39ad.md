---
title: MDN — `content` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 811666cf1928c50640b735208b43a420179dc33c0ccba66d094cd861ae16cbe9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1802
---

# MDN — `content` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [What is accessibility?](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md) · [Document Object Model (DOM)](../web-api/Web-API-Document_Object_Model--aeb1a18583.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) · [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/content/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/content/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.content`

## Reference text

The **`content`** [CSS](Web-CSS--2f6ea8623d.md) property replaces content with a generated value. It can be used to define what is rendered inside an element or pseudo-element. For elements, the `content` property specifies whether the element renders normally (`normal` or `none`) or is replaced with an image (and associated "alt" text). For pseudo-elements and margin boxes, `content` defines the content as images, text, both, or none, which determines whether the element renders at all.

Objects inserted using the `content` property are **anonymous [replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements)**.

[MDN InteractiveExample — CSS Demo: content](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

```css interactive-example
.topic-games::before {
  content: "🎮 " / "games";
}

.topic-weather::before {
  content: "⛅ " / "cloudy";
}

.topic-hot::before {
  content: url("/shared-assets/images/examples/fire.png") / "On fire";
  margin-right: 6px;
}
```

```html interactive-example
<p class="topic-games">Game News: A new inFamous is not planned</p>

<p class="topic-weather">
  Weather for Today: Heat, violent storms and twisters
</p>

<p class="topic-hot">Trending Article: Must-watch videos of the week</p>
```

## Syntax

```css
/* Keywords that cannot be combined with other values */
content: normal;
content: none;

/* <content-replacement>: <image> values */
content: url("http://www.example.com/test.png");
content: linear-gradient(#e66465, #9198e5);
content: image-set("image1x.png" 1x, "image2x.png" 2x);

/* speech output: alternative text after a "/"  */
content: url("../img/test.png") / "This is the alt text";
content: counter(chapter) / "Chapter " counter(chapter);

/* <string> value */
content: "unparsed text";

/* <counter> values, optionally with <list-style-type> */
content: counter(chapter_counter);
content: counter(chapter_counter, upper-roman);
content: counters(section_counter, ".");
content: counters(section_counter, ".", decimal-leading-zero);

/* attr() value linked to the HTML attribute value */
content: attr(href);

/* <quote> values */
content: open-quote;
content: close-quote;
content: no-open-quote;
content: no-close-quote;

/* <content-list>: a list of content values. 
Several values can be used simultaneously */
content: "prefix" url("http://www.example.com/test.png");
content: "prefix" url("/img/test.png") "suffix" / "Alt text";
content: open-quote counter(chapter_counter);

/* Global values */
content: inherit;
content: initial;
content: revert;
content: revert-layer;
content: unset;
```

### Values

The value can be:

- One of two keywords: `none` or `normal`. `normal` is the default property value.
- `<content-replacement>` when replacing a DOM node. `<content-replacement>` is always an `<image>`.
- A `<content-list>` when replacing pseudo-elements and margin boxes. A `<content-list>` is a list of one or more anonymous inline boxes appearing in the order specified. Each `<content-list>` item is of type [`<string>`](#string), [`<image>`](#image), [`<counter>`](#counter), [`<quote>`](#quote), [`<target>`](#target), or [`<leader()>`](#leader).
- An optional alternative text value that can include `<string>`, `<counter>`, or [`attr()`](#attrx) function values, preceded by a slash (`/`).

The keywords and data types mentioned above are described in more detail below:

- `none`
  - : When applied to a pseudo-element, the pseudo-element is not generated.
    When applied to an element, the value has no effect.

- `normal`
  - : For the [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) and [::after](Web-CSS-Reference-Selectors--after--632edf527e.md) pseudo-elements, this value computes to `none` . For other pseudo-elements such as [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md), [::placeholder](Web-CSS-Reference-Selectors--placeholder--604f737db2.md), or [::file-selector-button](https://developer.mozilla.org/en-US/docs/Web/CSS/::file-selector-button), it produces the element's initial (or normal) content. For regular elements or page margin boxes, it computes to the element's descendants. This is the default value.

- [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md)
  - : A sequence of characters enclosed in matching single or double quotes. Multiple string values will be concatenated (there is no concatenation operator in CSS).

- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
  - : An [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image), representing an image to display. This can be equal to a [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md), [image-set()](Web-CSS-Reference-Values-image-image-set--14c423eecc.md), or [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md) data type, or a part of the webpage itself, defined by the [element()](Web-CSS-Reference-Values-element--e256d932b9.md) function.

- `<counter>`
  - : The `<counter>` value is a [CSS counter](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md), generally a number produced by computations defined by [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md) and [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md) properties. It can be displayed using either the [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md) or [counters()](Web-CSS-Reference-Values-counters--62b8039616.md) function.
    - [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md)
      - : The [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md) function has two forms: 'counter(_name_)' or 'counter(_name_, style)'. The generated text is the value of the innermost counter of the given name in scope at the given pseudo-element. It is formatted in the specified [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) (`decimal` by default).
    - [counters()](Web-CSS-Reference-Values-counters--62b8039616.md)
      - : The [counters()](Web-CSS-Reference-Values-counters--62b8039616.md) function also has two forms: 'counters(_name_, _string_)' or 'counters(_name_, _string_, _style_)'. The generated text is the value of all counters with the given name in scope at the given pseudo-element, from outermost to innermost, separated by the specified string. The counters are rendered in the indicated [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) (`decimal` by default).

- `<quote>`
  - : The `<quote>` data type includes language- and position-dependent keywords:
    - `open-quote` and `close-quote`
      - : These values are replaced by the appropriate string from the [quotes](Web-CSS-Reference-Properties-quotes--6f5f37e49e.md) property.
    - `no-open-quote` and `no-close-quote`
      - : Introduces no content, but increments (decrements) the level of nesting for quotes.

- `<target>`
  - : The `<target>` data type includes three target functions, `<target-counter()>`, `<target-counters()>`, and `<target-text()>` that create cross-references obtained from the target end of a link. See [Formal syntax](#formal_syntax).

- `<leader()>`
  - : The `<leader()>` data type includes a leader function: `leader( <leader-type> )`. This function accepts the keyword values `dotted`, `solid`, or `space` (equal to `leader(".")`, `leader("_")`, and `leader(" ")`, respectively), or a `<string>` as a parameter. When supported and used as a value for `content`, the leader-type provided will be inserted as a repeating pattern, visually connecting content across a horizontal line.

- `attr(x)`
  - : The `attr(x)` CSS function retrieves the value of an attribute of the selected element, or the pseudo-element's originating element. The value of the element's attribute `x` is an unparsed string representing the attribute name. If there is no attribute `x`, an empty string is returned. The case sensitivity of the attribute name parameter depends on the document language.

- alternative text: `/ <string> | <counter> | attr()`
  - : Alternative text may be specified for an image or any `<content-list>` items, by appending a forward slash and then a combination of strings, counters, and `attr()` functions. The alternative text is intended for speech output by screen-readers, but may also be displayed in some browsers.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

## Accessibility

CSS-generated content is not included in the [DOM](../web-api/Web-API-Document_Object_Model--aeb1a18583.md). Because of this, it will not be represented in the [accessibility tree](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md) and certain assistive technology/browser combinations will not announce it. If the content conveys information that is critical to understanding the page's purpose, it is better to include it in the main document.

If inserted content is not decorative, check that the information is provided to assistive technologies and is also available when CSS is turned off.

- [Accessibility support for CSS generated content – Tink](https://tink.uk/accessibility-support-for-css-generated-content/) (2015)
- [WCAG, Guideline 1.3: Create content that can be presented in different ways](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.3.1 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/content-structure-separation-programmatic.html)
- [Failure of Success Criterion 1.3.1: inserting non-decorative generated content](https://www.w3.org/TR/WCAG20-TECHS/F87) Techniques for WCAG 2.0

## Examples

The first five examples create generated content on pseudo-elements. The last three are [examples of element replacement](#element_replacement_with_url).

### Appending strings based on an element's class

This example inserts generated text after the text of elements that have a particular class name. The text is colored red.

#### HTML

```html
<h2>Paperback Best Sellers</h2>
<ol>
  <li>Political Thriller</li>
  <li class="new-entry">Halloween Stories</li>
  <li>My Biography</li>
  <li class="new-entry">Vampire Romance</li>
</ol>
```

#### CSS

```css
.new-entry::after {
  content: " New!"; /* The leading space creates separation
                       between the DOM node's content and the generated content
                       being added. */
  color: red;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

### Quotes

This example inserts differently colored quotation marks around quotes.

#### HTML

```html
<p>
  According to Sir Tim Berners-Lee,
  <q cite="http://www.w3.org/People/Berners-Lee/FAQ.html#Internet">
    I was lucky enough to invent the Web at the time when the Internet already
    existed - and had for a decade and a half.
  </q>
  We must understand that there is nothing fundamentally wrong with building on
  the contributions of others.
</p>
<p lang="fr-fr">
  Mais c'est Magritte qui a dit,
  <q lang="fr-fr"> Ceci n'est pas une pipe. </q>.
</p>
```

#### CSS

```css
q {
  color: blue;
}

q::before,
q::after {
  font-size: larger;
  color: red;
  background: #cccccc;
}

q::before {
  content: open-quote;
}

q::after {
  content: close-quote;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

Note the [type of quotes generated](Web-CSS-Reference-Properties-quotes--6f5f37e49e.md) is based on the language. Browsers add open- and close-quotes before and after [q](../web-html/Web-HTML-Reference-Elements-q--7e021ee412.md) elements by default, so the quotes in this example would appear without them being explicitly set. They could have been turned off by setting the respective `content` property values to `no-open-quote` and `no-close-quote`, or by setting them both to `none`. They can also be turned off by setting the [quotes](Web-CSS-Reference-Properties-quotes--6f5f37e49e.md) property to `none` instead.

### Adding text to list item counters

This example combines a counter sandwiched between two `<string>`s prepended to all list items, creating a more detailed marker for list items ([li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)) within unordered lists ([ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md)).

#### HTML

```html
<ol>
  <li>Dogs</li>
  <li>Cats</li>
  <li>
    Birds
    <ol>
      <li>Owls</li>
      <li>Ducks</li>
      <li>Flightless</li>
    </ol>
  </li>
  <li>Marsupials</li>
</ol>
```

#### CSS

```css
ol {
  counter-reset: items;
  margin-left: 2em;
}
li {
  counter-increment: items;
}
li::marker {
  content: "item " counters(items, ".", numeric) ": ";
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

The generated content on each list item's marker adds the text "item " as a prefix, including a space to separate the prefix from the counter, which is followed by ": ", a colon and an additional space. The [counters()](Web-CSS-Reference-Values-counters--62b8039616.md) function defines a numeric `items` counter, in which the numbers of nested ordered lists have their numbers separated with a period (`.`) in most browsers.

### Strings with attribute values

This example is useful for print stylesheets. It uses an [attribute selector](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md) to select every fully qualified secure link, adding the value of the `href` attribute after the link text as the content of the [::after](Web-CSS-Reference-Selectors--after--632edf527e.md) pseudo-element.

#### HTML

```html
<ul>
  <li><a href="https://mozilla.com">Mozilla</a></li>
  <li><a href="/">MDN</a></li>
  <li><a href="https://openwebdocs.org">OpenWebDocs</a></li>
</ul>
```

#### CSS

```css
a[href^="https://"]::after {
  content: " (URL: " attr(href) ")";
  color: darkgreen;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

The generated content is the value of the `href` attribute, prepended by "URL: ", with a space, all in parentheses.

### Adding an image with alternative text

This example inserts an image before all links. Two `content` values are provided. The later `content` value includes an image with alternative text that a screen reader can output as speech.

#### HTML

```html
<a href="https://www.mozilla.org/en-US/">Mozilla Home Page</a>
```

#### CSS

The CSS to show the image and set the alternative text is shown below.
This also sets the font and color for the content.

```css
a::before {
  content: url("https://mozorg.cdn.mozilla.net/media/img/favicon.ico") /
    " MOZILLA: ";
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

> [!NOTE]
> The alternative text value is exposed in the browser's accessibility tree. Refer to the [See also](#see_also) section for browser-specific accessibility panels.

If using a screen reader, it should speak the word "MOZILLA" when it reaches the image. You can select the `::before` pseudo-element with your developer tools selection tool, and view the [accessible name](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name) in the accessibility panel.

### Including counters in alternative text

This example features a list of links to a set of book chapters, and shows how to use generated content to include a book icon and a counter before each one, with alternative text that includes the literal word "Chapter" in place of the icon. This results in the word "chapter" and the chapter number preceding the text in each link's [accessible name](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name), which will be announced to screen reader users when the link receives focus.

#### HTML

We include a heading followed by an ordered list of chapter title links using [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md), [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md), and [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements.

```html live-sample___alt-counter
<h2>Chapter list</h2>
<ol>
  <li><a href="#">A stranger calls</a></li>
  <li><a href="#">Two owls</a></li>
  <li><a href="#">Dinner was bland</a></li>
  <li><a href="#">Three owls</a></li>
  <li><a href="#">No-one answered the door</a></li>
  <li><a href="#">The stranger leaves</a></li>
  <li><a href="#">Bedtime</a></li>
</ol>
```

#### CSS

The CSS includes a [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md) for the `chapter` counter on the `<ol>` element. We also increment the `chapter` counter on each `<li>` element using [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md), and remove the list markers by setting a [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) value of `none`.

```css live-sample___alt-counter
ol {
  counter-reset: chapter;
}

li {
  counter-increment: chapter;
  list-style-type: none;
}
```

Next, we set the `<a>` elements' [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) pseudo-elements to have generated `content` equal to a book emoji to represent a chapter, plus the current `chapter` counter value, and a space character so that the generated content is separated from the link text. Finally, we set the generated content's alt text to the current `chapter` counter value preceded by the word "Chapter".

```css live-sample___alt-counter
a::before {
  content: "📖 " counter(chapter) " " / "Chapter " counter(chapter);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

When a screen reader navigates to a link within the list, supporting browsers will announce "Chapter" followed by the current counter number, followed by the link text, for example, "Chapter 1 A stranger calls" and "Chapter 2 Two owls".

### Element replacement with URL

This example replaces a regular element! The element's contents are replaced with an SVG using the [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) type.

Pseudo-elements aren't rendered on replaced elements. As this element is replaced, any matching `::after` or `::before` are not generated or applied. To demonstrate this, we include an `::after` declaration block, attempting to add the `id` as generated content. This pseudo-element will not be generated as the element is replaced.

#### HTML

```html
<div id="replaced">This content is replaced!</div>
```

#### CSS

```css
#replaced {
  content: url("mdn.svg");
}

/* will not show if element replacement is supported */
div::after {
  content: " (" attr(id) ")";
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

When generating content on regular elements (rather than just on pseudo-elements), the entire element is replaced. This means that `::before` and `::after` pseudo-elements are not generated.

### Element replacement with `<gradient>`

This example demonstrates how an element's contents can be replaced by any type of `<image>`, in this case, a CSS gradient. The element's contents are replaced with a [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md). We provide alt text because all images should be described for accessibility.

#### HTML

```html
<div id="replaced">I disappear</div>
```

#### CSS

```css
div {
  border: 1px solid;
  background-color: #cccccc;
  min-height: 100px;
  min-width: 100px;
}

#replaced {
  content: repeating-linear-gradient(blue 0, orange 10%) /
    "Gradients and alt text are supported";
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

Check the [browser compatibility chart](#browser_compatibility). All browsers support gradients and all browsers support replacing elements with images, but not all browsers support gradients as a `content` value.

### Element replacement with `image-set()`

This example replaces an element's content with an [image-set()](Web-CSS-Reference-Values-image-image-set--14c423eecc.md). If the users display has normal resolution the `1x.png` will be displayed. Screens with a higher resolution will display the `2x.png` image.

#### HTML

```html
<div id="replaced">I disappear!</div>
```

#### CSS

```css hidden
div {
  width: 100px;
  border: 1px solid lightgrey;
}
```

```css-nolint
#replaced {
  content: image-set(
    "1x.png" 1x,
    "2x.png" 2x
  ) / "DPI";
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content)

## See also

- [::after](Web-CSS-Reference-Selectors--after--632edf527e.md)
- [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md)
- [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md)
- [::scroll-button()](Web-CSS-Reference-Selectors--scroll-button--694b611c36.md)
- [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md)
- [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current)
- [contain](Web-CSS-Reference-Properties-contain--d523e131ee.md)
- [quotes](Web-CSS-Reference-Properties-quotes--6f5f37e49e.md)
- [&lt;gradient&gt;](Web-CSS-Reference-Values-gradient--e8134947df.md)
- [image-set()](Web-CSS-Reference-Values-image-image-set--14c423eecc.md)
- [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md)
- [Replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/Replaced%20elements)
- [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) module
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- Browser accessibility panels: [Firefox Accessibility inspector](https://firefox-source-docs.mozilla.org/devtools-user/accessibility_inspector/), [Chrome Accessibility pane](https://developer.chrome.com/docs/devtools/accessibility/reference#pane), and [Safari Accessibility tree](https://university.webflow.com/glossary/accessibility-tree#:~:text=To%20view%20a%20website%E2%80%99s%20accessibility%20tree%20in%20Safari)

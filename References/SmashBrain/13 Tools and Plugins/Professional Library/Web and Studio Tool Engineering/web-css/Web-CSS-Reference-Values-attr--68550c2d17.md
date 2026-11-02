---
title: MDN — `attr()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5ea699222bc703e99ed194d3888cd95414b2c1355a481bf1cc1853f91e7ef517
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1389
---

# MDN — `attr()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: supports() static method](../web-api/Web-API-CSS-supports_static--8a10e3a39c.md) · [Document: startViewTransition() method](../web-api/Web-API-Document-startViewTransition--436016824b.md) · [Using the View Transition API](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS namespaces](Web-CSS-Guides-Namespaces--e14b4fa6cf.md) · [Numeric data types](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/attr/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/attr/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.attr`

## Reference text

> [!NOTE]
> The `attr()` function can be used with any CSS property, but support for properties other than [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) is experimental.

The **`attr()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) is used to retrieve the value of an attribute of the selected element and use it in a property value, similar to how the [var()](Web-CSS-Reference-Values-var--5d74ca948d.md) function substitutes a custom property value. It can also be used with [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md), in which case the attribute's value on the pseudo-element's originating element is returned.

[MDN InteractiveExample — CSS Demo: attr()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

```css interactive-example
blockquote {
  margin: 1em 0;
}

blockquote::after {
  display: block;
  content: " (source: " attr(cite) ") ";
  color: hotpink;
}
```

```html interactive-example
<blockquote cite="https://mozilla.org/en-US/about/">
  Mozilla is working to put control of the internet back in the hands of the
  people using it.
</blockquote>

<blockquote cite="https://web.dev/about/">
  Build beautiful, accessible, fast, and secure websites that work
  cross-browser.
</blockquote>
```

## Syntax

```css
/* Basic usage */
attr(data-count)
attr(href)

/* With type */
attr(data-width px)
attr(data-size rem)
attr(data-name raw-string)
attr(id type(<custom-ident>))
attr(data-count type(<number>))
attr(data-size type(<length> | <percentage>))

/* With fallback */
attr(data-count type(<number>), 0)
attr(data-width px, inherit)
attr(data-something, "default")

/* With namespace */
attr(color|myAttr type(*), red)
```

### Parameters

The `attr()` function's syntax is as follows:

```plain
attr(<attr-name> <attr-type>? , <fallback-value>?)
```

The parameters are:

- `<attr-name>`
  - : The attribute name whose value should be retrieved from the selected HTML element(s).
    - Namespaces
      - : The attribute name can contain a [`namespace`](Web-CSS-Guides-Namespaces--e14b4fa6cf.md) which allows the targeting elements of [XML](https://developer.mozilla.org/en-US/docs/Web/XML)-based markup languages such as [SVG](../web-svg/Web-SVG--08f1599d21.md) or [MathML](../web-mathml/Web-MathML--414559e9bd.md).

        ```css
        @namespace svg url("http://www.w3.org/2000/svg");
        a {
          fill: attr(svg|myAttr type(*), green);
        }
        ```

        > [!NOTE]
        > If no namespace is specified (just an identifier is given, like `attr(foo)`), the null namespace is implied. This is usually what's desired, as namespaced attributes are rare. As with attribute selectors, the case-sensitivity of `<attr-name>` depends on the document language.

- `<attr-type>`
  - : Specifies how the attribute value is parsed into a CSS value. This can be the `raw-string` keyword, a [type()](Web-CSS-Reference-Values-type--a1da9b3e8b.md) function, or a CSS dimension unit (specified using an `<attr-unit>` identifier). When omitted, it defaults to `raw-string`.
    - `raw-string`
      - : The `raw-string` keyword causes the attribute's literal value to be treated as the value of a CSS string, with no CSS parsing performed (including CSS escapes, whitespace removal, comments, etc.). The `<fallback-value>` is only used if the attribute is omitted; specifying an empty value doesn't trigger the fallback.

        ```css
        attr(data-name raw-string, "stranger")
        ```

        > [!NOTE]
        > This keyword was originally named and supported in Chromium browsers as `string`. Both keywords will be supported briefly, for backward compatibility purposes.

    - [type()](Web-CSS-Reference-Values-type--a1da9b3e8b.md)
      - : The `type()` function takes a `<syntax>` as its argument that specifies what data type to parse the value into.
        > [!NOTE]
        > For [security reasons](#limitations_and_security) [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) is not allowed as an `attr()` data type.

    - `<attr-unit>`
      - : The `<attr-unit>` identifier specifies the unit a numeric value should have (if any). It can be the `%` character (percentage) or a [CSS distance unit](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) such as `px`, `rem`, `deg`, `s`, etc.

        ```css
        attr(data-size rem)
        attr(data-width px, inherit)
        attr(data-rotation deg)
        ```

- `<fallback-value>`
  - : The value to be used if the specified attribute is missing or contains an invalid value.

### Return value

The return value of `attr()` is the value of the HTML attribute whose name is `<attr-name>` parsed as the given `<attr-type>` or parsed as a CSS string.

When an `<attr-type>` is set, `attr()` will try to parse the attribute into that specified `<attr-type>` and return it. If the attribute cannot be parsed into the given `<attr-type>`, the `<fallback-value>` will be returned instead. When no `<attr-type>` is set, the attribute will be parsed into a CSS string.

If no `<fallback-value>` is set, the return value will default to an empty string when no `<attr-type>` is set or the [guaranteed-invalid value](https://developer.mozilla.org/en-US/docs/Glossary/guaranteed_invalid_value) when an `<attr-type>` is set.

## Description

### Limitations and security

The `attr()` function can reference attributes that were never intended for styling use and might contain sensitive information (for example, a security token used by scripts on the page). In general, this is fine, but it can become a security threat when used in URLs.

For this reason, you can't use `attr()` to dynamically construct URLs:

```html example-bad
<!-- This won't work! -->
<span data-icon="https://example.org/icons/question-mark.svg">help</span>
```

```css example-bad
span[data-icon] {
  background-image: url(attr(data-icon));
}
```

This restriction also applies to any context that could potentially result in a `<url>` value.
Values that use `attr()` get marked as _`attr()`-tainted_, and using them as or in a `<url>` makes a declaration become ["invalid at computed value time" (IACVT)](https://www.bram.us/2024/02/26/css-what-is-iacvt/).

So, for example, functions like [image-set()](Web-CSS-Reference-Values-image-image-set--14c423eecc.md) that take values that resolve to `<url>` also won't work:

```css example-bad
span[data-icon] {
  background: image-set(attr(data-icon));
}
```

### Backwards compatibility

Generally speaking, the modern `attr()` syntax is backward-compatible because the old way of using it — without specifying an `<attr-type>` — behaves the same as before. Having `attr(data-attr)` in your code is the same as writing `attr(data-attr type(<string>))` or the simpler `attr(data-attr string))`.

However, there are two edge cases where the modern `attr()` syntax behaves differently from the old syntax.

In the following snippet, browsers that don't support the modern `attr()` syntax will discard the second declaration because they cannot parse it. The result in those browsers is `"Hello World"`.

```html
<div text="Hello"></div>
```

```css
div::before {
  content: attr(text) " World";
}
div::before {
  content: attr(text) 1px;
}
```

In browsers with support for the modern syntax, the output will be … nothing. Those browsers will successfully parse the second declaration, but because it is invalid content for the `content` property, the declaration becomes ["invalid at computed value time" or IACVT for short](https://www.bram.us/2024/02/26/css-what-is-iacvt/).

To prevent this kind of situation, [feature detection](#feature_detection) is recommended.

A second edge case is the following:

```html
<div id="parent"><div id="child" data-attr="foo"></div></div>
```

```css
#parent {
  --x: attr(data-attr);
}
#child::before {
  content: var(--x);
}
```

Browsers without support for modern syntax display the text `"foo"`. In browsers with modern `attr()` support there is no output.

This is because `attr()` — similar to custom properties that use the `var()` function — gets substituted at [computed value time](https://www.bram.us/2024/02/26/css-what-is-iacvt/#custom-properties). With the modern behavior, `--x` first tries to read the `data-attr` attribute from the `#parent` element, which results in an empty string because there is no such attribute on `#parent`. That empty string then gets inherited by the `#child` element, resulting in a `content: ;` declaration being set.

To prevent this sort of situation, don't pass inherited `attr()` values onto children unless you explicitly want to.

### Feature detection

You can feature detect support for modern `attr()` syntax using the [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md) at-rule. In the test, try to assign an advanced `attr()` to a (non-custom) CSS property.

For example:

```css
@supports (x: attr(x type(*))) {
  /* Browser has modern attr() support */
}

@supports not (x: attr(x type(*))) {
  /* Browser does not have modern attr() support */
}
```

We can perform the same check in JavaScript with [`CSS.supports()`](../web-api/Web-API-CSS-supports_static--8a10e3a39c.md):

```js
if (CSS.supports("x: attr(x type(*))")) {
  /* Browser has modern attr() support */
}

if (!CSS.supports("x: attr(x type(*))")) {
  /* Browser does not have modern attr() support */
}
```

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

## Examples

### content property

In this example, we prepend the value of the `data-foo` [`data-*`](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md) [global attribute](../web-html/Web-HTML-Reference-Global_attributes--780384c16d.md) to the contents of the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element.

#### HTML

```html
<p data-foo="hello">world</p>
```

#### CSS

```css
[data-foo]::before {
  content: attr(data-foo) " ";
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

### Using a fallback value

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

In this example, we append the value of `data-browser` [`data-*`](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md) [global attribute](../web-html/Web-HTML-Reference-Global_attributes--780384c16d.md) to the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element. If the `data-browser` attribute is missing from the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element, we append the _fallback_ value of "**Unknown**".

#### HTML

```html
<p data-browser="Firefox">My favorite browser is:</p>
<p>Your favorite browser is:</p>
```

#### CSS

```css
p::after {
  content: " " attr(data-browser, "Unknown");
  color: tomato;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

### color value

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

In this example, we set the CSS value of [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) to the value of the `data-background` [`data-*`](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md) [global attribute](../web-html/Web-HTML-Reference-Global_attributes--780384c16d.md) assigned to the [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element.

#### HTML

```html
<div class="background" data-background="lime">
  background expected to be red if your browser does not support advanced usage
  of attr()
</div>
```

#### CSS

```css hidden
.background {
  height: 100vh;
}
```

```css
.background {
  background-color: red;
}

.background[data-background] {
  background-color: attr(data-background type(<color>), red);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

### Using dimension units

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

In this example the `data-rotation` attribute is parsed into a `deg` unit, which specifies the element's rotation.

#### HTML

```html
<div data-rotation="-3">I am rotated by -3 degrees</div>
<div data-rotation="2">And I by 2 degrees</div>
<div>And so am I, using the fallback value of 1.5deg</div>
```

#### CSS

```css hidden
body {
  min-height: 100svh;
  display: grid;
  place-content: center;
  gap: 1em;
}
div {
  margin: 0 auto;
  border: 1px solid;
  border-radius: 0.25em;
  padding: 0.5em;
}
```

```css
div {
  width: fit-content;
  transform-origin: 50% 50%;
  rotate: attr(data-rotation deg, 1.5deg);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

### Parsing `attr()` values as `<custom-ident>`s

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

In this example, the values for the [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) property are derived from the `id` attribute of the element. The attribute gets parsed into a [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md), which is what [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) accepts as a value.

The resulting values for [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) are `card-1`, `card-2`, `card-3`, etc.

#### HTML

The HTML contains four cards with different `id` attributes and a "Shuffle cards" `<button>`, which shuffles the cards.

```html
<div class="cards">
  <div class="card" id="card-1">1</div>
  <div class="card" id="card-2">2</div>
  <div class="card" id="card-3">3</div>
  <div class="card" id="card-4">4</div>
</div>
<button>Shuffle cards</button>
```

```html hidden
<div class="warning">
  <p>
    Your browser does not support advanced <code>attr()</code>. As a result,
    this demo won't do anything.
  </p>
</div>
```

#### CSS

The cards are laid out in a flex container:

```css
.cards {
  display: flex;
  flex-direction: row;
  gap: 1em;
  padding: 1em;
}
```

```css hidden
:root {
  view-transition-name: none;
}
::view-transition {
  pointer-events: none;
}

@supports (x: attr(x type(*))) {
  .warning {
    display: none;
  }
}

@layer layout {
  .card {
    border-radius: 0.25em;
    width: 20vw;
    max-width: 5em;
    aspect-ratio: 1 / 1.6;
    background: lightgrey;

    display: grid;
    place-content: center;
    font-size: 2em;
  }

  * {
    box-sizing: border-box;
  }

  body {
    min-height: 100svh;
    display: grid;
    place-content: center;
  }

  button {
    justify-self: center;
  }
}

@layer warning {
  .warning {
    padding: 1em;
    border: 1px solid #cccccc;
    background: rgb(255 255 205 / 0.8);
    text-align: center;
    order: -1;
    margin: 1em;
  }

  .warning > :first-child {
    margin-top: 0;
  }
  .warning > :last-child {
    margin-bottom: 0;
  }
}
```

On each card, the `attr()` function gets the `id` attribute and parses it into a [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md), which is used as the value for the [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) property. When there is no `id` set on a card, the fallback value `none` is used instead.

```css
.card {
  view-transition-name: attr(id type(<custom-ident>), none);
  view-transition-class: card;
}
```

#### JavaScript

When the `<button>` is pressed, the cards are shuffled. This is done by randomizing the order of an array containing references to all the cards and then updating the [order](Web-CSS-Reference-Properties-order--b618d756a5.md) property of each card to its new array index position.

To animate each card to its new position, [View Transitions](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md) are used. This is done by wrapping the `order` update in a call to [`document.startViewTransition`](../web-api/Web-API-Document-startViewTransition--436016824b.md).

```js
const shuffle = (array) => {
  for (let i = array.length - 1; i >= 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [array[i], array[j]] = [array[j], array[i]];
  }
};

document.querySelector("button").addEventListener("click", (e) => {
  const $cards = Array.from(document.querySelectorAll(".card"));
  shuffle($cards);
  document.startViewTransition(() => {
    $cards.forEach(($card, i) => {
      $card.style.setProperty("order", i);
    });
  });
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/attr)

## See also

- [Attribute selectors](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md)
- [HTML `data-*` attributes](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md)
- [SVG `data-*` attributes](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/data-*)

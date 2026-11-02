---
title: MDN — `font` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0daca616d7b39ac7ec3c48a5467f14521522975d594a67ebd9682a9160c26748
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1095
---

# MDN — `font` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`font-kerning` CSS property](Web-CSS-Reference-Properties-font-kerning--2f4da9f56b.md) · [`font-language-override` CSS property](Web-CSS-Reference-Properties-font-language-override--0ef008fab5.md) · [`font-optical-sizing` CSS property](Web-CSS-Reference-Properties-font-optical-sizing--1cbad0d1e0.md) · [`font-size` CSS property](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.font`

## Reference text

The **`font`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property sets all the different properties of an element's font. Alternatively, it sets an element's font to a system font.

[MDN InteractiveExample — CSS Demo: font](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font)

```css interactive-example-choice
font:
  1.2rem "Fira Sans",
  sans-serif;
```

```css interactive-example-choice
font:
  italic 1.2rem "Fira Sans",
  serif;
```

```css interactive-example-choice
font: italic small-caps bold 16px/2 cursive;
```

```css interactive-example-choice
font: small-caps bold 24px/1 sans-serif;
```

```css interactive-example-choice
font: caption;
```

```html interactive-example
<section id="default-example">
  <q id="example-element">
    Prejudices, it is well known, are most difficult to eradicate from the heart
    whose soil has never been loosened or fertilized by education: they grow
    there, firm as weeds among stones.
  </q>
</section>
```

```css interactive-example
@font-face {
  font-family: "Fira Sans";
  src:
    local("FiraSans-Regular"),
    url("/shared-assets/fonts/FiraSans-Regular.woff2") format("woff2");
  font-weight: normal;
  font-style: normal;
}

@font-face {
  font-family: "Fira Sans";
  src:
    local("FiraSans-Italic"),
    url("/shared-assets/fonts/FiraSans-Italic.woff2") format("woff2");
  font-weight: normal;
  font-style: italic;
}

section {
  margin-top: 10px;
  font-size: 1.1em;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family)
- [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)
- [font-width](https://developer.mozilla.org/en-US/docs/Web/CSS/font-width)
- [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style)
- [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md)
- [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight)
- [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md)

### Reset-only sub-properties

This property resets the following CSS properties to their initial values:

- [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings)
- [font-kerning](Web-CSS-Reference-Properties-font-kerning--2f4da9f56b.md)
- [font-language-override](Web-CSS-Reference-Properties-font-language-override--0ef008fab5.md)
- [font-optical-sizing](Web-CSS-Reference-Properties-font-optical-sizing--1cbad0d1e0.md)
- [font-size-adjust](Web-CSS-Reference-Properties-font-size-adjust--fd95e51551.md)
- [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md)
- [font-variant-caps](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md)
- [font-variant-east-asian](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md)
- [font-variant-emoji](Web-CSS-Reference-Properties-font-variant-emoji--7c46895d78.md)
- [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md)
- [font-variant-numeric](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md)
- [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md)
- [font-variation-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variation-settings)

## Syntax

```css-nolint
/* font-size font-family */
font: 1.2em sans-serif;

/* font-size/line-height font-family */
font: 1.2em/2 "Fira Sans", sans-serif;

/* font-style font-weight font-size font-family */
font: italic bold 1.2em monospace;

/* font-width font-variant font-size font-family */
font: ultra-condensed small-caps 1.2em Montserrat, Helvetica, sans-serif;

/* system font */
font: caption;
```

### Values

The value is either a shorthand specifying the various font-related properties or a single `<system-font-family-name>` keyword:

- `<'font-style'>` *[optional]*
  - : See the [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style) CSS property. Defaults to `normal`.
- `<font-variant-css2>` *[optional]*
  - : Either the `normal` or `small-caps` value of the [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md) property. Defaults to `normal`.
- `<'font-weight'>` *[optional]*
  - : See the [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight) CSS property. Defaults to `normal`.
- `<font-width-css3>` *[optional]*
  - : The keywords supported by the [font-width](https://developer.mozilla.org/en-US/docs/Web/CSS/font-width) CSS property. Defaults to `normal`.
- `<'font-size'>`
  - : See the [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) CSS property.
- `<'line-height'>` *[optional]*
  - : See the [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md) CSS property. Defaults to `normal`.
- `<'font-family'>`
  - : See the [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family) CSS property. Must be the last value.

- `<system-font-family-name>`
  - : A single keyword representing a system font, including:
    - `caption`
      - : The system font used for captioned controls (buttons, drop-downs, etc.).
    - `icon`
      - : The system font used to label icons.
    - `menu`
      - : The system font used in menus (e.g., dropdown menus and menu lists).
    - `message-box`
      - : The system font used in dialog boxes.
    - `small-caption`
      - : The system font used for labeling small controls.
    - `status-bar`
      - : The system font used in window status bars.

    There are several non-standard values implemented with prefixes.

## Description

The `font` property value is either a single keyword representing a system-font-family-name or multiple longhand property values used to set all the different properties of an element's font.

### System font declarations

If `font` is specified as a `<system-font-family-name>` keyword, the full property value must be set to that single, case-insensitive keyword. Valid values include `caption`, `icon`, `menu`, `message-box`, `small-caption`, or `status-bar`.

Browsers also support non-standard prefixed values:

- Chromium implements `-webkit-control`, `-webkit-small-control`, and `-webkit-mini-control`.
- Webkit includes the Chromium values, and adds `-webkit-body`, `-webkit-pictograph`, and `-webkit-ruby-text`, along with several `-apple-system-*` prefixed system font names.
- Gecko implements `-moz-window`, `-moz-document`, `-moz-desktop`, `-moz-info`, `-moz-dialog`, `-moz-button`, `-moz-pull-down-menu`, `-moz-list`, and `-moz-field`.

The system font, or `<system-font-family-name>`, can only be set with the `font` property. Defining a single keyword value, such as `font: icon`, sets the font's family, size, weight, style, etc., to the values the browser defines for the named system font. These values can all be changed with longhand declarations placed _after_ the `font` declaration.

Including any `font` longhand components after the `<system-font-family-name>` keyword within a `font` property value invalidates the declaration. For example, `font: icon small` is invalid.

If a `<system-font-family-name>` keyword appears anywhere in the value other than as the first component, the keyword is treated as an [ident](Web-CSS-Reference-Values-ident--c6a2a30b4d.md) representing a standard `font-family` name. For example, the declaration `font: small icon` sets the `font-family` to a font named `icon`, a non-system font which may or may not exist. This declaration also sets the `font-size` to `small` and resets all the other shorthand component properties to their initial values.

### Shorthand font declarations

If `font` is specified as a shorthand for several font-related properties, then:

- it must include values for:
  - [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)
  - [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family)

- it may optionally include values for:
  - [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style)
  - [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md)
  - [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight)
  - [font-width](https://developer.mozilla.org/en-US/docs/Web/CSS/font-width)
  - [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md)

As with any shorthand property, any of the longhand component properties not specified are set to their initial values, possibly overriding values previously set using non-shorthand properties. In addition, the shorthand resets the following properties to their initial values. The shorthand cannot explicitly set them:

- [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings)
- [font-kerning](Web-CSS-Reference-Properties-font-kerning--2f4da9f56b.md)
- [font-language-override](Web-CSS-Reference-Properties-font-language-override--0ef008fab5.md)
- [font-optical-sizing](Web-CSS-Reference-Properties-font-optical-sizing--1cbad0d1e0.md)
- [font-size-adjust](Web-CSS-Reference-Properties-font-size-adjust--fd95e51551.md)
- [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md)
- [font-variant-caps](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md)
- [font-variant-east-asian](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md)
- [font-variant-emoji](Web-CSS-Reference-Properties-font-variant-emoji--7c46895d78.md)
- [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md)
- [font-variant-numeric](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md)
- [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md)
- [font-variation-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variation-settings)

### Shorthand property order

The order of some of the longhand values within the shorthand `font` declaration must follow a few rules:

- Both the `font-size` and `font-family` components are required (except for [system font declarations](#system_font_declarations)).
- The `font-style`, `font-variant` and `font-weight` components must precede the `font-size` value.
- A `line-height` can only be included if `font-size` is included. If present, the `line-height` must immediately follow the `font-size`, with the two values separated by a forward slash (`/`), for example: `16px / 3`.
- The `font-family` must be the last value specified.

### Components with limited values

For backward compatibility, the valid values of the `font-variant` and `font-width` components do not include all the valid values or the longhand equivalents.

The valid values for the `font-variant` component are limited to `normal` or `small-caps`. While no other values are supported, the shorthand `font` declaration resets all the `font-variant-*` longhand properties to `normal`, including [font-variation-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variation-settings), [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md), [font-variant-emoji](Web-CSS-Reference-Properties-font-variant-emoji--7c46895d78.md), [font-variant-caps](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md), [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md), [font-variant-numeric](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md), [font-variant-east-asian](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md), and [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md).

The valid values for the `font-width` component are limited to keyword values: `normal`, `ultra-condensed`, `extra-condensed`, `condensed`, `semi-condensed`, `semi-expanded`, `expanded`, `extra-expanded`, `ultra-expanded`. The [font-width](https://developer.mozilla.org/en-US/docs/Web/CSS/font-width) longhand property also supports [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values, but they are not valid within the shorthand.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font)

## Examples

### Basic usage

This example defines the `font` for all [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements. We set the `font-size` to `12px` and the `line-height` to `14px`, separating them with a forward slash (`/`). The declaration also sets the `font-family` to `sans-serif`.

```css
p {
  font: 12px / 14px sans-serif;
}
```

```html hidden
<p>
  This is a paragraph of sans-serif text. The font-size is small, at just 12px.
  If this text wraps, the line height is pretty tight at 14px, so this may be
  difficult to read.
</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font)

### Multiple properties

In this example, we set the `font-weight` to `bold`, the `font-style` to `italic`, the `font-size` to `large`, the `line-height` to `1.6`, and the `font-family` to `serif`.

```css
p {
  font: bold italic large / 1.6 serif;
}
```

```html hidden
<p>
  In this example, we set the font weight to bold, the font style to italic, the
  font size to large, the line height to 1.6, and the font family to serif.
</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font)

### System font

This example demonstrates using the `font` property to set a system font.

#### CSS

We set the paragraph's font to have the same `font-family`, `line-height`, `font-size`, etc., as the status bar of the window, then we set the `line-height` to `1.6`.

```css
p {
  font: status-bar;
  line-height: 1.6;
}
```

#### HTML

Our HTML includes a paragraph ([p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md)) containing a link ([a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)) with a convoluted [`href`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) attribute value. When you hover or focus the rendered link, your browser's status bar should display the value of the `href` attribute.

```html
<p>
  <a
    href="/%20The%20font%20should%20be%20the%20same%20
family%20and%20size%20and%20the%20text%20in%20the%20example."
    >Hover or focus this text. The font should be the same family and size and
    the text in your status bar.</a
  >
</p>
```

#### JavaScript

As the URL in our HTML link is not good practice, we include a script that prevents the document from redirecting to a non-existent page when the link is clicked.

```js
const aElem = document.querySelector("a");
aElem.addEventListener("click", (e) => {
  e.preventDefault();
  return false;
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font)

Hover or focus the link. The font should be the same family and size as the text in your status bar at the bottom of your browser window.

### Shorthand declaration creator

In this live demonstration, you can select different radio buttons to generate different shorthand values, while visualizing the effects of the shorthand declarations you create.

```html hidden
<p>
  Change the radio buttons below to see the generated shorthand and its effect.
</p>
<form action="createShortHand()">
  <div class="cf">
    <div class="setPropCont">
      font-style<br />
      <input
        type="radio"
        id="font-style-none"
        name="font_style"
        checked
        value="" />
      <label for="font-style-none">omit value</label><br />
      <input
        type="radio"
        id="font-style-normal"
        name="font_style"
        value="normal" />
      <label for="font-style-normal">normal</label><br />
      <input
        type="radio"
        id="font-style-italic"
        name="font_style"
        value="italic" />
      <label for="font-style-italic">italic</label><br />
      <input
        type="radio"
        id="font-style-oblique"
        name="font_style"
        value="oblique" />
      <label for="font-style-oblique">oblique</label>
    </div>

    <div class="setPropCont">
      font-variant<br />
      <input
        type="radio"
        id="font-variant-none"
        name="font_variant"
        checked
        value=" " />
      <label for="font-variant-none">omit value</label><br />
      <input
        type="radio"
        id="font-variant-normal"
        name="font_variant"
        value="normal" />
      <label for="font-variant-normal">normal</label><br />
      <input
        type="radio"
        id="font-variant-small-caps"
        name="font_variant"
        value="small-caps" />
      <label for="font-variant-small-caps">small-caps</label>
    </div>

    <div class="setPropCont">
      font-weight<br />
      <input type="radio" id="font-weight-none" name="font_weight" value="" />
      <label for="font-weight-none">omit value</label><br />
      <input
        type="radio"
        id="font-weight-normal"
        checked
        name="font_weight"
        value="400" />
      <label for="font-weight-normal">normal</label><br />
      <input
        type="radio"
        id="font-weight-bold"
        name="font_weight"
        value="700" />
      <label for="font-weight-bold">bold</label>
    </div>

    <div class="setPropCont">
      font-size<br />
      <input type="radio" id="font-size-12px" name="font_size" value="12px" />
      <label for="font-size-12px">12px</label><br />
      <input
        type="radio"
        id="font-size-16px"
        name="font_size"
        value="16px"
        checked />
      <label for="font-size-16px">16px</label><br />
      <input type="radio" id="font-size-24px" name="font_size" value="24px" />
      <label for="font-size-24px">24px</label>
    </div>

    <div class="setPropCont">
      line-height<br />
      <input
        type="radio"
        id="line-height-none"
        name="line_height"
        checked
        value="" />
      <label for="line-height-none">omit value</label><br />
      <input
        type="radio"
        id="line-height-1-2"
        name="line_height"
        value="/1.2" />
      <label for="line-height-1-2">1.2</label><br />
      <input type="radio" id="line-height-3" name="line_height" value="/3" />
      <label for="line-height-3">3</label>
    </div>
    <br />

    <div class="setPropCont fontfamily">
      font-family<br />
      <input
        type="radio"
        id="font-family-courier"
        name="font_family"
        checked
        value="courier" />
      <label for="font-family-courier">courier</label><br />
      <input
        type="radio"
        id="font-family-serif"
        name="font_family"
        value="serif" />
      <label for="font-family-serif">serif</label><br />
      <input
        type="radio"
        id="font-family-sans-serif"
        name="font_family"
        value="sans-serif" />
      <label for="font-family-sans-serif">sans-serif</label><br />
      <input
        type="radio"
        id="font-family-arial"
        name="font_family"
        value="arial" />
      <label for="font-family-arial">Arial</label><br />
      <input
        type="radio"
        id="font-family-monospace"
        name="font_family"
        value="monospace" />
      <label for="font-family-monospace">monospace</label><br />
      <input
        type="radio"
        id="font-family-cursive"
        name="font_family"
        value="cursive" />
      <label for="font-family-cursive">cursive</label><br />
      <input
        type="radio"
        id="font-family-fantasy"
        name="font_family"
        value="fantasy" />
      <label for="font-family-fantasy">fantasy</label><br />
      <input
        type="radio"
        id="font-family-system-ui"
        name="font_family"
        value="system-ui" />
      <label for="font-family-system-ui">system-ui</label><br />
    </div>
  </div>

  <div class="cf propInputs">
    <div class="propInputCont tar">font :</div>
    <div class="propInputCont">
      <input type="text" class="curCss" id="input_font_style" /><br />
      font-style <br />
      optional
    </div>
    <div class="propInputCont">
      <input type="text" class="curCss" id="input_font_variant" /> <br />
      font-variant <br />
      optional
    </div>
    <div class="propInputCont">
      <input type="text" class="curCss" id="input_font_weight" /> <br />
      font-weight <br />
      optional
    </div>
    <div class="propInputCont">
      <input type="text" class="curCss mandatory" id="input_font_size" /> <br />
      font-size <br />
      mandatory
    </div>
    <div class="propInputCont">
      <input type="text" class="curCss" id="input_line_height" /> <br />
      line-height <br />
      optional
    </div>
    <div class="propInputCont">
      <input type="text" class="curCss mandatory" id="input_font_family" />
      <br />
      font-family <br />
      mandatory
    </div>
  </div>
</form>

<div class="fontShortHand">
  This is some sample text.<br />
  This is some more sample text.
</div>
```

```css hidden
body,
input {
  font: 14px "Arial";
  overflow: hidden;
}

.propInputCont {
  float: left;
  text-align: center;
  margin-right: 5px;
  width: 80px;
}

.setPropCont {
  float: left;
  margin-right: 5px;
  width: 120px;
}

.propInputs,
.setPropCont {
  margin-bottom: 1em;
}

.curCss {
  border: none;
  border-bottom: 1px solid black;
  text-align: center;
  width: 80px;
}

.mandatory {
  border-bottom-color: red;
}

.cf::before,
.cf::after {
  content: " ";
  display: table;
}

.cf::after {
  clear: both;
}

.tar {
  width: 40px;
  text-align: right;
}
.fontfamily {
  display: inline-block;
}
```

```js hidden
const textAreas = document.getElementsByClassName("curCss");

function getProperties() {
  return (
    `${getCheckedValue("font_style")} ` +
    `${getCheckedValue("font_variant")} ` +
    `${getCheckedValue("font_weight")} ` +
    `${getCheckedValue("font_size")}` +
    `${getCheckedValue("line_height")} ` +
    `${getCheckedValue("font_family")}`
  );
}

function getCheckedValue(radioName) {
  const radios = document.forms[0].elements[radioName];
  for (const radio of radios) {
    if (radio.checked) {
      const curElemName = `input_${radioName}`;
      const curElem = document.getElementById(curElemName);
      curElem.value = radio.value;

      return radio.value;
    }
  }
}

function setCss() {
  injectCss(getProperties());
}

function injectCss(cssFragment) {
  const old = document.body.getElementsByTagName("style");
  if (old.length > 1) {
    old[1].parentElement.removeChild(old[1]);
  }
  css = document.createElement("style");
  css.textContent = `.fontShortHand{font: ${cssFragment}}`;
  document.body.appendChild(css);
}

setCss();

document.querySelectorAll("input[type='radio']").forEach((el) => {
  el.addEventListener("change", setCss);
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font)

## See also

- [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style)
- [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight)
- [System font stack](https://css-tricks.com/snippets/css/system-font-stack/) on CSS-Tricks (2017)

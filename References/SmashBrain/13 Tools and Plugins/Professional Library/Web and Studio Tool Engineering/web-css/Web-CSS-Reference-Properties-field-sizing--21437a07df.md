---
title: MDN — `field-sizing` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/field-sizing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3b599cd273c395a321d2b53fd89946466f580ca38ef82ddbe4f74b8117258187
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1415
---

# MDN — `field-sizing` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML: A good basis for accessibility](../learn_web_development/Learn_web_development-Core-Accessibility-HTML--08ce3ad5cc.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`max-width` CSS property](Web-CSS-Reference-Properties-max-width--b49537626f.md) · [`min-width` CSS property](Web-CSS-Reference-Properties-min-width--d983542a20.md) · [`width` CSS property](Web-CSS-Reference-Properties-width--b5ceaed3be.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/field-sizing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/field-sizing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/field-sizing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.field-sizing`

## Reference text

The **`field-sizing`** [CSS](Web-CSS--2f6ea8623d.md) property enables you to control the sizing behavior of elements that are given a default preferred size, such as form control elements. This property enables you to override the default sizing behavior, allowing form controls to adjust in size to fit their contents.

This property is typically used to style text [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements to allow them to shrinkwrap their content as well as grow when more text is entered into the form control.

## Syntax

```css
/* Keyword values */
field-sizing: content;
field-sizing: fixed;

/* Global values */
field-sizing: inherit;
field-sizing: initial;
field-sizing: revert;
field-sizing: revert-layer;
field-sizing: unset;
```

### Values

This property is specified as one of the following keyword values:

- `content`
  - : Allows the element to adjust its size to fit its contents.
- `fixed`
  - : Sets a fixed size for the element. This is the default value.

## Description

`field-sizing: content` overrides the default preferred sizing of form elements. This setting provides a way to configure text inputs to shrinkwrap their content and grow as more text is entered. They stop expanding when they reach maximum size limits (defined by the size of their containing element or set via CSS), at which point scrolling is required to view all the content.

### Elements affected by `field-sizing: content`

Specifically, `field-sizing` to `content` affects the following elements:

- Form input types that accept direct text input from users. This includes [`email`](../web-html/Web-HTML-Reference-Elements-input-email--fecb80ac4a.md), [`number`](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md), [`password`](../web-html/Web-HTML-Reference-Elements-input-password--27217395f4.md), [`search`](../web-html/Web-HTML-Reference-Elements-input-search--99eaf97e4b.md), [`tel`](../web-html/Web-HTML-Reference-Elements-input-tel--6ea42513f0.md), [`text`](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), and [`url`](../web-html/Web-HTML-Reference-Elements-input-url--05e02f204a.md) types.
  - If no minimum width is set on the control, it will only be as wide as the text cursor.
  - Controls with [`placeholder`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attributes will be rendered large enough to display the placeholder text.
  - The [`size`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute modifies the default preferred size of such `<input>` elements. As a result, `size` has no effect on `<input>` elements with `field-sizing: content` set.
- [`file`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) inputs. Direct text input is not possible; however, the displayed filename changes as the user selects a new file to upload. When `field-sizing: content` is set, the control will change size to shrinkwrap the filename.
- [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) controls. It is worth noting that `<textarea>` elements with `field-sizing: content` set behave much like single-line text controls, with the following additions:
  - If `<textarea>` elements are unable to grow due to a width constraint, they will start to grow in height to display additional rows of content. When a height constraint is then reached, they will then start to show a scrollbar to allow all the content to be viewed.
  - [`rows`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) and [`cols`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attributes modify the default preferred size of a `<textarea>`. As a result, `rows`/`cols` have no effect on `<textarea>` elements with `field-sizing: content` set.
- [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) controls. These behave a bit differently to what you might expect with `field-sizing: content` set. The effect depends on the type of `<select>` control you are creating:
  - Regular drop-down boxes will change their width to always fit the displayed option value as new values are selected. (By default, the drop-down's size is set to be large enough to display the longest option value.)
  - List boxes (`<select>` elements with the [`multiple`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) or [`size`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) attribute) will be large enough to display all the options without needing to scroll. (By default, the drop-down box will require scrolling to view all the option values.)
  - The [`size`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) attribute has very little effect on `<select>` elements that have `field-sizing: content` set. In such cases, the browser checks if the `size` is equal to `1` to determine whether the `<select>` control should appear as a drop-down or a listbox. However, it will always display all the options of a listbox, even if `size` is smaller than the number of options.

### `field-sizing` interaction with other size settings

The sizing flexibility provided to form controls by `field-sizing: content` can be overridden if you use other CSS sizing properties. Avoid setting a fixed [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) and [height](Web-CSS-Reference-Properties-height--40f535d07f.md) when using `field-sizing: content` because they will reimpose a fixed size on the control. However, using properties like [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md) and [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md) alongside `field-sizing: content` is quite effective because they allow the control to grow and shrink with the entered text and also prevent the control from becoming too large or too small.

The [`maxlength`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute causes the control to stop growing in size when the maximum character limit is reached.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/field-sizing)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/field-sizing)

## Examples

### Growing and shrinking text fields

This example illustrates the effect of `field-sizing: content` on single- and multi-line text fields. The fields adjust their size as text is added or removed, effectively shrinkwrapping the contents, until a lower or upper size limit is reached.

#### HTML

The HTML in this example contains four form fields, each with an associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md): three `<input>` elements of types [`text`](../web-html/Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), [`email`](../web-html/Web-HTML-Reference-Elements-input-email--fecb80ac4a.md), and [`tel`](../web-html/Web-HTML-Reference-Elements-input-tel--6ea42513f0.md), and a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element.

```html
<div>
  <label for="name">Enter name:</label>
  <input type="text" id="name" />
</div>
<div>
  <label for="email">Enter email:</label>
  <input type="email" id="email" placeholder="e.g. a@b.com" />
</div>
<div>
  <label for="tel">Enter telephone:</label>
  <input type="tel" id="tel" maxlength="15" />
</div>
<div>
  <label for="comment">Enter comment:</label>
  <textarea id="comment">This is a comment.</textarea>
</div>
```

Note the following points about the HTML:

- The first two fields have no length restrictions set.
- The third field (of type `tel`) has a [`maxlength`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute set, which stops the size of the field from increasing when the character limit is reached.
- The `<textarea>` will grow in the inline direction until the edge of the [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md) constraint (set in the CSS code below) is reached, then start to add new lines in the block direction to contain subsequent characters.
- The `email` input has a placeholder set. This causes the field to render big enough to show the entire placeholder. Once the field is focused and the user starts typing, the field changes size to the `min-width` value. The `text` field, which doesn't have a placeholder, renders initially at `min-width`.

#### CSS

In the CSS, we set `field-sizing: content` on the three form fields, along with a [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md) and [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md) to constrain the input size. It is worth reiterating that, if no minimum width was set on the fields, they would be rendered only as wide as the text cursor.

We also give the `<label>`s some rudimentary styling so that they sit neatly next to the fields.

```css hidden
body {
  box-sizing: border-box;
  padding: 20px;
}

div {
  margin-bottom: 20px;
  display: flex;
}
```

```css
input,
textarea {
  field-sizing: content;
  min-width: 50px;
  max-width: 350px;
}

label {
  width: 150px;
  margin-right: 20px;
  text-align: right;
}
```

#### Result

Try entering and removing text in the fields below to explore the effects of `field-sizing: content` alongside other sizing properties.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/field-sizing)

### Controlling `<select>` element display

This example illustrates the effect of `field-sizing: content` on [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) elements, both drop-down menu types and multiline listbox types.

#### HTML

The HTML contains two sets of `<select>` elements: one with `field-sizing: content` applied, and one without, allowing you to see the difference (though the effect may be less obvious than on text fields). Each set includes one drop-down menu type and one multiline listbox type (with the [`multiple`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) attribute set).

```html
<div class="field-sizing">
  <h2>With <code>field-sizing: content</code></h2>
  <select>
    <option>Bananas</option>
    <option>Strawberries</option>
    <option selected>Apples</option>
    <option>Raspberries</option>
    <option>Pomegranate</option>
  </select>
  <select multiple>
    <option>Bananas</option>
    <option>Strawberries</option>
    <option>Apples</option>
    <option>Raspberries</option>
    <option>Pomegranate</option>
  </select>
</div>
<div>
  <h2>Without <code>field-sizing: content</code></h2>
  <select>
    <option>Bananas</option>
    <option>Strawberries</option>
    <option selected>Apples</option>
    <option>Raspberries</option>
    <option>Pomegranate</option>
  </select>
  <select multiple>
    <option>Bananas</option>
    <option>Strawberries</option>
    <option>Apples</option>
    <option>Raspberries</option>
    <option>Pomegranate</option>
  </select>
</div>
```

> [!NOTE]
> Best practice is to include a [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element for each form control, to associate a meaningful text description with each field for accessibility purposes (see [Use meaningful text labels](../learn_web_development/Learn_web_development-Core-Accessibility-HTML--08ce3ad5cc.md) for more information). We haven't done so in this example, as it focuses purely on aspects of the form controls' visual rendering, but you should make sure you include form labels in production code.

#### CSS

In the CSS, `field-sizing: content` is set only on the first set of `<select>` elements.

```css hidden
body {
  box-sizing: border-box;
  display: flex;
  gap: 20px;
  font-family: sans-serif;
}

h2 {
  margin-top: 0;
  font-size: 1rem;
  text-align: center;
  flex: 1 0 100%;
}

div {
  margin-bottom: 20px;
  flex: 1;
  display: flex;
  align-items: flex-start;
  justify-content: space-around;
  flex-flow: row wrap;
}
```

```css
.field-sizing select {
  field-sizing: content;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/field-sizing)

Note the following effects of `field-sizing: content`:

- The drop-down menu always fits the size of the displayed option, changing size as different options are selected. Without `field-sizing: content`, the size is fixed as wide as the longest option.
- The multi-select list box displays all of the options at once. Without `field-sizing: content`, the user has to scroll the box to view all the options.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/field-sizing)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/field-sizing)

## See also

- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md)
- [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)

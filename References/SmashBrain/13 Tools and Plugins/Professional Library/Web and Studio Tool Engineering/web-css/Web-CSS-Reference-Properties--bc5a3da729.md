---
title: 'MDN — Custom properties (--*): CSS variables'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/--*
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1382f0b11495846e2a55fdbd4f2267bc7679bfafa70d973c3562c4f285499ede
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 329
---

# MDN — Custom properties (--*): CSS variables

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) · [Using CSS custom properties (variables)](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) · [Registering custom properties in CSS](Web-CSS-Guides-Properties_and_values_API-Registering_properties--78e9fb17c1.md) · [`@property` CSS at-rule](Web-CSS-Reference-At-rules--property--403931287f.md) · [`var()` CSS function](Web-CSS-Reference-Values-var--5d74ca948d.md) · [`<li>` HTML list item element](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/--*) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/--_star_/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/--_star_/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.custom-property`

## Reference text

Property names that are prefixed with `--`, like `--example-name`, represent _custom properties_ that contain a value that can be used in other declarations using the [var()](Web-CSS-Reference-Values-var--5d74ca948d.md) function.

Custom properties are scoped to the element(s) they are declared on, and participate in the cascade: the value of such a custom property is that from the declaration decided by the cascading algorithm.

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/--*)

## Syntax

```css
--some-keyword: left;
--some-color: #123456;
--some-complex-value: 3px 6px rgb(20 32 54);
```

- `<declaration-value>`
  - : This value matches any sequence of one or more tokens, so long as the sequence does not contain any disallowed token. It represents the entirety of what a valid declaration can have as its value.

> [!NOTE]
> Custom property names are case sensitive — `--my-color` will be treated as a separate custom property to `--My-color`.

## Example

### Basic example

#### HTML

```html
<p id="firstParagraph">
  This paragraph should have a blue background and yellow text.
</p>
<p id="secondParagraph">
  This paragraph should have a yellow background and blue text.
</p>
<div id="container">
  <p id="thirdParagraph">
    This paragraph should have a green background and yellow text.
  </p>
</div>
```

#### CSS

```css
:root {
  --first-color: #1166ff;
  --second-color: #ffff77;
}

#firstParagraph {
  background-color: var(--first-color);
  color: var(--second-color);
}

#secondParagraph {
  background-color: var(--second-color);
  color: var(--first-color);
}

#container {
  --first-color: #229900;
}

#thirdParagraph {
  background-color: var(--first-color);
  color: var(--second-color);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/--*)

### Registering custom properties with @property

In this example, we use the [@property](Web-CSS-Reference-At-rules--property--403931287f.md) at-rule to register a custom property.

#### HTML

Our HTML includes an ordered list ([ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md)) containing three list items ([li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)).

```html
<ol>
  <li class="one">Item one</li>
  <li class="two">Item two</li>
  <li class="three">Item three</li>
</ol>
```

#### CSS

We use the [@property](Web-CSS-Reference-At-rules--property--403931287f.md) at-rule to register two custom properties.

```css
@property --itemSize {
  syntax: "<length> | <percentage>";
  inherits: true;
  initial-value: 200px;
}

@property --borderWidth {
  syntax: "<length>";
  inherits: false;
  initial-value: 10px;
}
```

We try to override the custom property values. The values set on `.two` are valid while the values set on `.three` are invalid.

```css
ol {
  --itemSize: 100px;
  --borderWidth: 1px;
}
.two {
  --itemSize: initial;
  --borderWidth: inherit;
}
.three {
  --itemSize: large;
  --borderWidth: 3%;
}
```

We use the two custom properties to style the items, setting the border and width for all the items at once:

```css
li {
  width: var(--itemSize);
  border: var(--borderWidth) solid red;
  background-color: yellow;
  margin-bottom: 10px;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/--*)

The `--itemSize` property is inheritable; the `--borderWidth` is not. The properties are set on the `ol` parent, overriding the default values defined in their registration. Item one inherits the size but not the border width from the OL. The global keywords, declared for `.two`, are valid for `<length>`, so are used. The values in `.three` are invalid ("large" is not a `<length-percentage>` and `3%` is not a `<length>`). See

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/--*)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/--*)

## See also

- The [var()](Web-CSS-Reference-Values-var--5d74ca948d.md) function
- [@property](Web-CSS-Reference-At-rules--property--403931287f.md) at-rule
- [Using CSS custom properties (variables)](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) guide
- [Registering CSS custom properties](Web-CSS-Guides-Properties_and_values_API-Registering_properties--78e9fb17c1.md) guide
- [CSS custom properties for cascading variables](Web-CSS-Guides-Cascading_variables--d0a7c59b54.md) module

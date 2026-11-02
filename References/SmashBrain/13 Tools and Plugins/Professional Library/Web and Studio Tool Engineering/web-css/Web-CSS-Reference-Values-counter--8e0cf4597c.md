---
title: MDN — `counter()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/counter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2217753e4449f2b7cfc44f1df8072551c1164aa05e98d82a6ced038d781ac2fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 360
---

# MDN — `counter()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [Using CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) · [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/counter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/counter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/counter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.counter`

## Reference text

The **`counter()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) returns a string representing the current value of the named counter, if there is one.

The `counter()` function is generally used within [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) through the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property but, theoretically, it can be used wherever a [string](Web-CSS-Reference-Values-string--e0166458c2.md) value is supported.

[MDN InteractiveExample — CSS Demo: counter()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/counter)

```css interactive-example
.double-list {
  counter-reset: count -1;
}

.double-list li {
  counter-increment: count 2;
}

.double-list li::marker {
  content: counter(count, decimal) ") ";
}
```

```html interactive-example
<p>Best Dynamic Duos in Sports:</p>
<ol class="double-list">
  <li>Simone Biles + Jonathan Owens</li>
  <li>Serena Williams + Venus Williams</li>
  <li>Aaron Judge + Giancarlo Stanton</li>
  <li>LeBron James + Dwyane Wade</li>
  <li>Xavi Hernandez + Andres Iniesta</li>
</ol>
```

## Syntax

```css
/* Basic usage */
counter(counter-name);

/* changing the counter display */
counter(counter-name, upper-roman)
```

[Counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) have no visible effect by themselves.
The `counter()` and [counters()](Web-CSS-Reference-Values-counters--62b8039616.md) functions are what make counters useful by returning developer-defined strings (or images).

### Values

The `counter()` function accepts up to two parameters. The first parameter is the `<counter-name>`. The optional second parameter is the `<counter-style>`.

- `<counter-name>`
  - : A [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) identifying the counter, which is the same case-sensitive name used with the [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md) and [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md) property values. The counter name cannot start with two dashes and can't be `none`, `unset`, `initial`, or `inherit`.
- `<counter-style>`
  - : A [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) name, [counter-style-name](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style#counter-style-name) or [symbols()](https://developer.mozilla.org/en-US/docs/Web/CSS/symbols) function, where a counter style name is a `numeric`, `alphabetic`, or `symbolic` predefined counter style, a complex longhand east Asian or Ethiopic predefined counter style, or other [predefined counter style](Web-CSS-Guides-Counter_styles--14e515aa8a.md). If omitted, the counter-style defaults to `decimal`.

> [!NOTE]
> To join the counter values when nesting counters, use the [counters()](Web-CSS-Reference-Values-counters--62b8039616.md) function, which provides an additional [string](Web-CSS-Reference-Values-string--e0166458c2.md) parameter.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/counter)

## Examples

### lower-roman compared to lower-alpha

In this example, we display a counter using `lower-roman` and `lower-alpha` list styles.

#### HTML

```html
<ol>
  <li></li>
  <li></li>
  <li></li>
</ol>
```

#### CSS

```css-nolint
ol {
  counter-reset: count;
}
li {
  counter-increment: count;
}
li::after {
  content:
    "[" counter(count, lower-roman) "] == ["
    counter(count, lower-alpha) "]";
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/counter)

### Displaying a counter using three styles

In this example, we use the `counter()` function three times.

#### HTML

```html
<ol>
  <li></li>
  <li></li>
  <li></li>
</ol>
```

#### CSS

We include the `counter()` function with three different counter styles, including the default decimal value. We've added padding to the list to provide space for the long `::marker` string.

```css-nolint
ol {
  counter-reset: listCounter;
  padding-left: 5em;
}
li {
  counter-increment: listCounter;
}
li::marker {
  content:
    "Item #" counter(listCounter) " is: ";
}
li::after {
  content:
    "[" counter(listCounter, decimal-leading-zero) "] == ["
    counter(listCounter, upper-roman) "]";
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/counter)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/counter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/counter)

## See also

- [Using CSS Counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md)
- [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md)
- [counter-set](Web-CSS-Reference-Properties-counter-set--4ef812e0c6.md)
- [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md)
- [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md)
- CSS [`counters()`](Web-CSS-Reference-Values-counters--62b8039616.md) function
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
- [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) module

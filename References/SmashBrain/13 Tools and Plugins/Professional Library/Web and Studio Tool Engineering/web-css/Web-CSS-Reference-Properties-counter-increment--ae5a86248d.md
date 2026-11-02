---
title: MDN — `counter-increment` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-increment
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2d17d435e915ab43ba29538d3d9465669c28b200f29138d12a1a2a91f6755cc6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 445
---

# MDN — `counter-increment` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [Using CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) · [`content` CSS property](Web-CSS-Reference-Properties-content--d4510d39ad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-increment) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/counter-increment/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/counter-increment/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.counter-increment`

## Reference text

The **`counter-increment`** [CSS](Web-CSS--2f6ea8623d.md) property can be used to increase or decrease the value of the named [CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) by the specified values, or to prevent all counters or an individual counter's value from being changed.

If a named counter in the list of space-separated counters and values doesn't exist, it will be created. If no value is provided for a counter in the list of counters, the counter will be increased by `1`.

The counter's value can be reset to any integer value with the [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md) CSS property.

[MDN InteractiveExample — CSS Demo: counter-increment](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-increment)

```css interactive-example-choice
counter-increment: chapter-count;
```

```css interactive-example-choice
counter-increment: chapter-count 0;
```

```css interactive-example-choice
counter-increment: chapter-count 5;
```

```css interactive-example-choice
counter-increment: chapter-count -5;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="chapters">
    <h1>Alice's Adventures in Wonderland</h1>
    <h2>Down the Rabbit-Hole</h2>
    <h2 id="example-element">The Pool of Tears</h2>
    <h2>A Caucus-Race and a Long Tale</h2>
    <h2>The Rabbit Sends in a Little Bill</h2>
  </div>
</section>
```

```css interactive-example
#default-example {
  text-align: left;
  counter-reset: chapter-count;
}

#example-element {
  background-color: lightblue;
  color: black;
}

h2 {
  counter-increment: chapter-count;
  font-size: 1em;
}

h2::before {
  content: "Chapter " counter(chapter-count) ": ";
}
```

## Syntax

```css
/* Increases "my-counter" by 1 */
counter-increment: my-counter;

/* Decreases "my-counter" by 1 */
counter-increment: my-counter -1;

/* Increases "counter1" by 1 and decreases "counter2" by 4 */
counter-increment: counter1 counter2 -4;

/* Increases "page" by 1, "section" by 2, while "chapter" doesn't change */
counter-increment: chapter 0 section 2 page;

/* Do not increment/decrement anything: used to override less specific rules */
counter-increment: none;

/* Global values */
counter-increment: inherit;
counter-increment: initial;
counter-increment: revert;
counter-increment: revert-layer;
counter-increment: unset;
```

### Values

This property is specified as a space-separated list of `<custom-ident>` values, each optionally followed by an `<integer>`, or the keyword `none`:

- [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
  - : Specifies the name of the counter to increase or decrease.
- [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md)
  - : Specifies the value to add to the counter. If the integer is preceded by a `-` sign, the value will be subtracted from the counter. Defaults to `1` if no value is specified.
- `none`
  - : Indicates that no counter must be increased or decreased. This value can also be used to cancel all counters from being increased or decreased in more specific rules. This is the default value of the property.

> [!NOTE]
> Using the `none` value prevents all counters from being increased or decreased for the selected elements where this rule applies. To prevent only specific counters from being increased or decreased, set the `integer` value as `0` on the relevant counter(s).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-increment)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-increment)

## Examples

### Decreasing the counter value

In this example, we display a sequence of numbers counting backward. To do this, we use a counter to display numbers starting from 100 and decreasing by 7 each time.

#### HTML

```html
<div>
  <i></i><i></i><i></i><i></i><i></i><i></i><i></i> <i></i><i></i><i></i><i></i
  ><i></i><i></i><i></i> <i></i><i></i><i></i><i></i><i></i><i></i><i></i>
  <i></i><i></i><i></i><i></i><i></i><i></i><i></i>
</div>
```

#### CSS

We set the initial value of the counter named `sevens` to `100` by using [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md). Then, for each [i](../web-html/Web-HTML-Reference-Elements-i--9ee99add9f.md), we decrease the counter by `7`.

To set the first count at `100`, we target the first `<i>` element by using the [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type) pseudo-class and setting `counter-increment: none;`. Additionally, the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property is used in the [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) pseudo-element to display the value of the counter using the [`counter()`](Web-CSS-Reference-Values-counter--8e0cf4597c.md) function.

```css
div {
  counter-reset: sevens 100;
}
i {
  counter-increment: sevens -7;
}
i:first-of-type {
  counter-increment: none;
}
i::before {
  content: counter(sevens);
}
```

```css hidden
div {
  display: flex;
  flex-direction: column;
  flex-wrap: wrap;
  height: 300px;
  width: 200px;
}
i {
  flex: 0 0 2em;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-increment)

Had we not used `counter-reset` (or [counter-set](Web-CSS-Reference-Properties-counter-set--4ef812e0c6.md)) to create the counter and set the value to `100`, the `sevens` counter would still have been created, but with an initial value `0`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-increment)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-increment)

## See also

- Counter properties: [counter-set](Web-CSS-Reference-Properties-counter-set--4ef812e0c6.md), [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md)
- Counter at-rule: [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md)
- Counter functions: [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md), [counters()](Web-CSS-Reference-Values-counters--62b8039616.md)
- [Using CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) guide
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module

---
title: MDN — `counter-set` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-set
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7188e4b1b5e49aa3f84599e2a16268179c3e9e4a01ef7d81b442297bafb30c6c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 274
---

# MDN — `counter-set` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [Using CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) · [`content` CSS property](Web-CSS-Reference-Properties-content--d4510d39ad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-set) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/counter-set/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/counter-set/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.counter-set`

## Reference text

The **`counter-set`** [CSS](Web-CSS--2f6ea8623d.md) property sets [CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) on the element to the given values.

If the counters don't exist the `counter-set` property creates a new counter for each named counter in the list of space-separated counter and value pairs. However, to create a new counter it is recommended to use the [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md) CSS property.

If a named counter in the list is missing a value, the value of the counter will be set to `0`.

> [!NOTE]
> The counter's value can be incremented or decremented using the [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md) CSS property.

[MDN InteractiveExample — CSS Demo: counter-set](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-set)

```css interactive-example-choice
counter-set: none;
```

```css interactive-example-choice
counter-set: chapter-count 0;
```

```css interactive-example-choice
counter-set: chapter-count;
```

```css interactive-example-choice
counter-set: chapter-count 5;
```

```css interactive-example-choice
counter-set: chapter-count -5;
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
  counter-set: chapter-count;
}

#example-element {
  background-color: #37077c;
  color: white;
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
/* Set "my-counter" to 0 */
counter-set: my-counter;

/* Set "my-counter" to -1 */
counter-set: my-counter -1;

/* Set "counter1" to 1, and "counter2" to 4 */
counter-set: counter1 1 counter2 4;

/* Cancel any counter that could have been set in less specific rules */
counter-set: none;

/* Global values */
counter-set: inherit;
counter-set: initial;
counter-set: revert;
counter-set: revert-layer;
counter-set: unset;
```

### Values

This property is specified as either a space-separated list of `<custom-ident>` values, each optionally followed by an `<integer>`, or the keyword `none`:

- [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
  - : The name of the counter to set.
- [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md)
  - : The value to set the counter to on each occurrence of the element. Defaults to `0` if not specified. If there isn't currently a counter of the given name on the element, the element will create a new counter of the given name with a starting value of `0` (though it may then immediately set or increment that value to something different).
- `none`
  - : No counter set is to be performed. This can be used to override a `counter-set` defined in a less specific rule.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-set)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-set)

## Examples

### Setting named counters

```css
h1 {
  counter-set: chapter section 1 page;
  /* Sets the chapter and page counters to 0,
     and the section counter to 1 */
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-set)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-set)

## See also

- [Using CSS Counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md)
- [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md)
- [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md)
- [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md)
- [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md) and [counters()](Web-CSS-Reference-Values-counters--62b8039616.md) functions
- [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module

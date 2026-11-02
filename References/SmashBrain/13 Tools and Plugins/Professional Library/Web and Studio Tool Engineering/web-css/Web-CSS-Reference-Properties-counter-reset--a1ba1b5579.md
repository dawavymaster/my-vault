---
title: MDN — `counter-reset` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-reset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cfdb872dda956fa6b6ef58eee5e267b1cf7ed2d18d290752bc65f0a225af66b6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 803
---

# MDN — `counter-reset` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [Using CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) · [`content` CSS property](Web-CSS-Reference-Properties-content--d4510d39ad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-reset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/counter-reset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/counter-reset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.counter-reset`

## Reference text

The **`counter-reset`** [CSS](Web-CSS--2f6ea8623d.md) property creates named [CSS counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) and initializes their values. It can create both regular and reversed counters.

[MDN InteractiveExample — CSS Demo: counter-reset](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-reset)

```css interactive-example-choice
counter-reset: none;
```

```css interactive-example-choice
counter-reset: chapter-count 0;
```

```css interactive-example-choice
counter-reset: chapter-count;
```

```css interactive-example-choice
counter-reset: chapter-count 5;
```

```css interactive-example-choice
counter-reset: chapter-count -5;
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
  content: "Chapter " counters(chapter-count, ".") ": ";
}
```

## Syntax

```css
/* Keyword value */
counter-reset: none;

/* Regular counters with default initial values */
counter-reset: my-counter;
counter-reset: another-counter;

/* Regular counters with an initial value */
counter-reset: my-counter -3;
counter-reset: another-counter 15;

/* Reversed counters */
counter-reset: reversed(my-counter);
counter-reset: reversed(my-counter) 3;
counter-reset: reversed(another-counter) 15;

/* Multiple counters */
counter-reset: my-counter -3 another-counter 15;
counter-reset: reversed(pages) items 1 reversed(sections) 4;

/* Global values */
counter-reset: inherit;
counter-reset: initial;
counter-reset: revert;
counter-reset: revert-layer;
counter-reset: unset;
```

### Values

This property is specified as a space-separated list of counter or reversed counter names, each optionally followed by an `<integer>`, or the keyword `none`:

- [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
  - : Specifies the counter name to create and initialize. The `reversed()` functional notation can be used to create a reversed counter.
- [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md)
  - : Specifies the initial value to set on the newly created counter.
    If not specified, defaults to `0` for regular counters. The initial value for reversed counters is calculated automatically.
- `none`
  - : Specifies that no counters are created.

## Description

The `counter-reset` property can be used to create and initialize named [counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) or reversed counters to number elements in ascending or descending order.

The `none` value can be used to override a `counter-reset` declaration in a rule with lower specificity.

> [!WARNING]
> There is [a difference between `counter-reset` and `counter-set` properties](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md). After creating a counter using `counter-reset`, you can adjust its value by using the [counter-set](Web-CSS-Reference-Properties-counter-set--4ef812e0c6.md) property. This is counterintuitive because, despite its name, the `counter-reset` property creates and initializes counters, while the `counter-set` property resets the value of existing counters.

Separate multiple counter names or name-value pairs with spaces. For counter names, regular counters use the format `<counter-name>` and reversed counters use the format `reversed(<counter-name>)`, where `<counter-name>` is a [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) or `list-item` for the built-in [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) counter.

### Default initial values

Declaring regular and reversed counters without including an integer enables you to implement the two most common numbering patterns: counting up from `1` to the number of elements and counting down from the number of elements to `1`, with increments or decrements of `1`. By specifying an initial value for a named counter, you can change its starting value. The increment or decrement can be adjusted by using the [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md) property.

The following example creates three counters. The `chapter` and `page` counters are set to the initial default value of `0`, while `section` is set to `4`:

```css
h1 {
  counter-reset: chapter section 4 page;
}
```

Reversed counters created without an `<integer>` have an automatically calculated initial value. The browser counts the number of elements in the set, with the calculated initial value ensuring that if the `counter-increment` is set to `-1`, thereby decrementing the named counter by `1` for each element, the counter will be at `1` on the last element in the set.

The following example creates two reversed counters, `chapter` and `section`, and a regular counter, `pages`. The `section` counter starts at `10`, and `pages` uses the default initial value of `0`. The initial value of the `chapter` counter is calculated automatically. The counter is decremented by `1` each time an `<h2>` is encountered, so its value is `1` on the last `<h2>`.

```css
h1 {
  counter-reset: reversed(chapter) reversed(section) 10 pages;
}
h2 {
  counter-increment: chapter -1;
}
```

### Built-in `list-item` counter

Ordered lists ([ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md)) come with built-in `list-item` counters that control their numbering. These counters automatically increase or decrease by one with each list item. The `counter-reset` property can be used to reset the `list-item` counters. Like with other counters, you can override the default increment value for `list-item` counters by using the [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md) property.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-reset)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-reset)

## Examples

### Overriding the `list-item` counter

In this example, the `counter-reset` property is used to set a starting value for an implicit `list-item` counter.

#### HTML

We include an ordered list ([ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md)) containing five list items ([li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)).

```html
<ol>
  <li>First</li>
  <li>Second</li>
  <li>Third</li>
  <li>Fourth</li>
  <li>Fifth</li>
</ol>
```

#### CSS

Using `counter-reset`, we set the implicit `list-item` counter to start at a value other than the default `1`:

```css
ol {
  counter-reset: list-item 3;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-reset)

The first item is numbered `4`. This is similar to the effect of writing [`<ol start="4">`](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) in HTML.

### Using a reverse counter

In this example, the `reversed()` function is used to create a reversed counter named `priority` that numbers five tasks.

#### HTML

We include an unordered list ([ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md)) containing five list items ([li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md)).

```html
<ul class="stack">
  <li>Task A</li>
  <li>Task B</li>
  <li>Task C</li>
  <li>Task D</li>
  <li>Task E</li>
</ul>
```

#### CSS

We create a reversed counter named `priority` on the `<ul>` and remove the default bullets. We decrement the counter by `1` on each `<li>`. We then use generated content to display the counter value before each list item's content.

```css
.stack {
  counter-reset: reversed(priority);
  list-style: none;
}
li {
  counter-increment: priority -1;
}
li::before {
  content: counter(priority) ". ";
}
```

```css hidden
@supports not (counter-reset: reversed(priority)) {
  body::before {
    content: "Your browser doesn't support the reversed() function.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1rem 0;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-reset)

The items are numbered in reverse order from `5` to `1`. Notice that we haven't specified the counter's initial value. The browser automatically calculates the initial value at layout time.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-reset)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/counter-reset)

## See also

- [Using CSS Counters](Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) guide
- [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md) property
- [counter-set](Web-CSS-Reference-Properties-counter-set--4ef812e0c6.md) property
- [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) at-rule
- [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md) and [counters()](Web-CSS-Reference-Values-counters--62b8039616.md) functions
- [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property
- [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) pseudo-class
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module

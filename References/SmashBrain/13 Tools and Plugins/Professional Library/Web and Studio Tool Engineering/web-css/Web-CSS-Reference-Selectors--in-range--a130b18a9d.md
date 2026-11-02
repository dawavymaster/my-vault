---
title: MDN — `:in-range` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:in-range
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 330e99a5d5af17f72a707a5df31e4fa3db9ee1736d3a72250804703d54f06bf4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — `:in-range` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Client-side form validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`:invalid` CSS pseudo-class](Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:in-range) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_in-range/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_in-range/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.in-range`

## Reference text

The **`:in-range`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) represents an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element whose current value is within the range limits specified by the [`min`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and [`max`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attributes.

[MDN InteractiveExample — CSS Demo: :in-range](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:in-range)

```css interactive-example
label {
  display: block;
  margin-top: 1em;
}

input:in-range {
  background-color: palegreen;
}
```

```html interactive-example
<label for="amount">How many tickets? (You can buy 2-6 tickets)</label>
<input id="amount" name="amount" type="number" min="2" max="6" value="4" />

<label for="dep">Departure Date: (Whole year 2022 is acceptable)</label>
<input
  id="dep"
  name="dep"
  type="date"
  min="2022-01-01"
  max="2022-12-31"
  value="2025-05-05" />

<label for="ret">Return Date: (Whole year 2022 is acceptable)</label>
<input id="ret" name="ret" type="date" min="2022-01-01" max="2022-12-31" />
```

This pseudo-class is useful for giving the user a visual indication that a field's current value is within the permitted limits.

> [!NOTE]
> This pseudo-class only applies to elements that have (and can take) a range limitation. In the absence of such a limitation, the element can neither be "in-range" nor "out-of-range."

## Syntax

```css
:in-range {
  /* ... */
}
```

## Examples

### HTML

```html
<p>
  <label for="value1">How many toes? Values between 1 and 10 are valid.</label>
  <input
    id="value1"
    name="value1"
    type="number"
    placeholder="1 to 10"
    min="1"
    max="10"
    value="12"
    required />
  <span></span>
</p>
```

### CSS

```css
input {
  border: 1px solid black;
}

input:in-range {
  background-color: rgb(0 255 0 / 25%);
}

input:out-of-range {
  background-color: rgb(255 0 0 / 25%);
  border: 2px solid red;
}

input:in-range + span::after {
  content: "Your value is okay.";
}

input:out-of-range + span::after {
  content: "Your value is out of range!";
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:in-range)

> [!NOTE]
> An empty `<input>` does not count as out of range, and will not be selected using the `:out-of-range` pseudo-class selector. The [:blank](https://developer.mozilla.org/en-US/docs/Web/CSS/:blank) pseudo-class exists to select blank inputs, although at the time of writing this is experimental and not well-supported. You could also use the `required` attribute and the [:invalid](Web-CSS-Reference-Selectors--invalid--297d200ea7.md) pseudo-class to provide more general logic and styling for making inputs mandatory (`:invalid` will style blank _and_ out-of-range inputs).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:in-range)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:in-range)

## See also

- [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range)
- [Form data validation](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)

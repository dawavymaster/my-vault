---
title: MDN — Universal selectors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Universal_selectors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 50481a5d17c497b8b494e6ad9296cbf4b70c707864b301c8f2824aa1fe569c70
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — Universal selectors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic CSS selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) · [`@namespace` CSS at-rule](Web-CSS-Reference-At-rules--namespace--fe9df6c097.md) · [`::before` CSS pseudo-element](Web-CSS-Reference-Selectors--before--6ca277e890.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Universal_selectors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/universal_selectors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/universal_selectors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-selector`
- browser-compat: `css.selectors.universal`

## Reference text

The CSS **universal selector** (`*`) matches elements of any type.

```css
/* Selects all elements */
* {
  color: green;
}
```

The universal selector is a special [type selector](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors) and can therefore be namespaced when using [@namespace](Web-CSS-Reference-At-rules--namespace--fe9df6c097.md). This is useful when dealing with documents containing multiple namespaces such as HTML with inline SVG or MathML, or XML that mixes multiple vocabularies.

- `ns|*` - matches all elements in namespace _ns_
- `*|*` - matches all elements
- `|*` - matches all elements without any declared namespace

> [!NOTE]
> The universal selector (`*`) matches **elements only**.
> It does **not** directly match pseudo-elements by itself.
>
> To match all [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) pseudo-elements on a page, for example, you would have to use a selector like `*::before`. This works because the `*` matches all elements, and the `::before` pseudo-element is available on all elements.

## Syntax

```css
* { style properties }
```

The asterisk is optional with simple selectors. For instance, `*.warning` and `.warning` are equivalent.

## Examples

### CSS

```css
* [lang^="en"] {
  color: green;
}

*.warning {
  color: red;
}

*#maincontent {
  border: 1px solid blue;
}

.floating {
  float: left;
}

/* automatically clear the next sibling after a floating element */
.floating + * {
  clear: left;
}
```

### HTML

```html
<p class="warning">
  <span lang="en-us">A green span</span> in a red paragraph.
</p>
<p id="maincontent" lang="en-gb">
  <span class="warning">A red span</span> in a green paragraph.
</p>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Universal_selectors)

### Namespaces

In this example the selector will only match elements in the example namespace.

```css
@namespace example url("http://www.example.com/");
example|* {
  color: blue;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Universal_selectors)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Universal_selectors)

## See also

- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
- [Learn CSS: Basic selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md)

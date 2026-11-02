---
title: MDN — `revert-rule` CSS keyword
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-rule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5ee2c8d2625105fb5a7af8c2038250fe77ab4b245dd9cb4ee95ba7eb7ba8191a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 510
---

# MDN — `revert-rule` CSS keyword

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Style origin](../glossary/Glossary-Style_origin--860a6e1e3d.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [Introduction to CSS syntax: declarations, rulesets, and statements](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md) · [`@layer` CSS at-rule](Web-CSS-Reference-At-rules--layer--f3dc42e736.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-rule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/revert-rule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/revert-rule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-keyword`
- browser-compat: `css.types.global_keywords.revert-rule`

## Reference text

The **`revert-rule`** [CSS-wide keyword](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) rolls back the cascaded value of a property to the value it would have had if the current [style rule](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md) had not been present. The cascade then determines the value from the remaining declarations — this could be another rule in the same [cascade layer](Web-CSS-Reference-At-rules--layer--f3dc42e736.md), a rule in a different layer, a different [style origin](../glossary/Glossary-Style_origin--860a6e1e3d.md), or a [default value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) (`inherited` or `initial`).

When used inside a [CSS animation](Web-CSS-Guides-Animations--e40e6db0ad.md) (the animation origin), the `revert-rule` keyword behaves like [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md).

This keyword can be applied to any CSS property, including the CSS shorthand property [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md).

## Revert-rule vs. revert-layer vs. revert

The `revert-rule`, [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md), and [revert](Web-CSS-Reference-Values-revert--2246e4698c.md) keywords each roll back the cascade, but at different levels of granularity:

- [revert](Web-CSS-Reference-Values-revert--2246e4698c.md) removes all declarations from the current [style origin](../glossary/Glossary-Style_origin--860a6e1e3d.md), rolling back to the previous origin (for example, from author styles to user-agent styles).
- [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md) removes all declarations from the current [cascade layer](Web-CSS-Reference-At-rules--layer--f3dc42e736.md), rolling back to the previous layer within the same origin.
- `revert-rule` removes only the declarations from the current style rule. Other rules in the same cascade layer still apply.

This makes `revert-rule` useful for conditionally ignoring specific declarations within a rule while still respecting declarations from other rules in the same layer.

## Examples

### Rolling back to the previous rule

In this example, two rules target the same element. The second rule uses `revert-rule` on the `color` property, which causes the cascade to determine the value as if the `p.special` rule were not present, falling back to the value established by the first rule.

#### HTML

```html
<p class="special">This paragraph has special styling.</p>
```

#### CSS

```css hidden
body {
  font-family: system-ui;
}

@supports not (color: revert-rule) {
  body::before {
    content: "Your browser doesn't support the revert-rule keyword yet.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1em;
  }
}
```

```css
p {
  color: blue;
  font-weight: bold;
}

p.special {
  color: revert-rule;
  border: 1px solid currentColor;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-rule)

The paragraph text is blue from the `p` rule because `color: revert-rule` causes the `color` declaration in `p.special` to be ignored. The `font-weight` and `border` declarations are unaffected.

### Reverting from a style attribute

When `revert-rule` is used in a [style attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style), it causes the cascade to act as if the style attribute were not present. This works because the style attribute is treated as its own style rule.

#### HTML

```html
<p style="color: revert-rule">This text uses the stylesheet color.</p>
```

#### CSS

```css hidden
body {
  font-family: system-ui;
}

@supports not (color: revert-rule) {
  body::before {
    content: "Your browser doesn't support the revert-rule keyword yet.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1em;
  }
}
```

```css
p {
  color: green;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-rule)

The paragraph text is green because `revert-rule` causes the cascade to ignore the style attribute's declaration, and the `p` rule takes effect.

### Chaining multiple `revert-rule` values

If multiple rules use `revert-rule` for the same property, the cascade ignores each of them in turn, continuing back through earlier rules until it finds a concrete value.

#### HTML

```html
<p class="a b">This text is styled by a chain of revert-rule values.</p>
```

#### CSS

```css hidden
body {
  font-family: system-ui;
}

@supports not (color: revert-rule) {
  body::before {
    content: "Your browser doesn't support the revert-rule keyword yet.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1em;
  }
}
```

```css
p {
  color: red;
}
p.a {
  color: revert-rule;
}
p.b {
  color: revert-rule;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-rule)

Both the `p.b` and `p.a` rules are ignored by `revert-rule`. The cascade falls through to the `p` rule, so the text is red.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-rule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-rule)

## See also

- [initial](Web-CSS-Reference-Values-initial--d348bd4396.md)
- [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md)
- [revert](Web-CSS-Reference-Values-revert--2246e4698c.md)
- [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md)
- [unset](Web-CSS-Reference-Values-unset--e193069961.md)
- [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md)
- [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) module

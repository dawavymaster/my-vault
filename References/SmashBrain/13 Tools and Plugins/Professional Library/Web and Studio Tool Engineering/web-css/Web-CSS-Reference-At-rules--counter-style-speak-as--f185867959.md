---
title: MDN — `speak-as` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/speak-as
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2a8ecb8ca4aebbe11a29a91d72529736893ae0045d18281677d8a18db2f65ef4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 471
---

# MDN — `speak-as` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) · [`@counter-style` CSS at-rule](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) · [`additive-symbols` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-additive-symbols--d327afaeb0.md) · [`fallback` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-fallback--8a9b7aa94a.md) · [`negative` CSS at-rule descriptor](Web-CSS-Reference-At-rules--counter-style-negative--3ab97d84cc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/speak-as) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@counter-style/speak-as/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@counter-style/speak-as/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.counter-style.speak-as`

## Reference text

The **`speak-as`** descriptor specifies how a counter symbol constructed with a given [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) will be represented in the spoken form. For example, an author can specify a counter symbol to be either spoken as its numerical value or just represented with an audio cue.

## Syntax

```css
/* Keyword values */
speak-as: auto;
speak-as: bullets;
speak-as: numbers;
speak-as: words;
speak-as: spell-out;

/* @counter-style name value */
speak-as: <counter-style-name>;
```

### Values

- `auto`
  - : If the value of `speak-as` is specified as `auto`, then the effective value of `speak-as` will be determined based on the value of the [system](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md) descriptor:
    - If the value of `system` is `alphabetic`, the effective value of `speak-as` will be `spell-out`.
    - If `system` is `cyclic`, the effective value of `speak-as` will be `bullets`.
    - If `system` is `extends`, the value of `speak-as` will be the same as if `speak-as: auto` is specified on the extended style.
    - For all other cases, specifying `auto` has the same effect as specifying `speak-as: numbers`.

- `bullets`
  - : A phrase or an audio cue defined by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) for representing an unordered list item will be read out.
- `numbers`
  - : The numerical value of the counter will be read out in the document language.
- `words`
  - : The user agent will generate a counter value as normal and read it out as a word in the document language.
- `spell-out`
  - : The user agent will generate a counter representation as normal and would read it out letter by letter. If the user agent doesn't know how to read out a particular counter symbol, the user agent might read it out as if the value of `speak-as` was `numbers`.
- `<counter-style-name>`
  - : The name of another counter style, specified as a [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md). If included, the counter will be spoken out in the form specified in that counter style, kind of like specifying the [fallback](Web-CSS-Reference-At-rules--counter-style-fallback--8a9b7aa94a.md) descriptor. If the specified style does not exist, `speak-as` defaults to `auto`.

## Accessibility

Assistive technology support is very limited for the `speak-as` property. Do not rely on it to convey information critical to understanding the page's purpose.

[Let's Talk About Speech CSS | CSS Tricks](https://css-tricks.com/lets-talk-speech-css/) (2017)

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/speak-as)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/speak-as)

## Examples

### Setting the spoken form for a counter

In this example, the counter system is fixed with unintelligible symbols used for the visual markers. However, the `speak-as` descriptor is used to set the list item markers as numbers in the accessibility tree. When supported, numbers rather than visual markers will be read out by screen readers.

To experience the result of the `speak-as` descriptor, use assistive technology such as VoiceOver or another screen reader or view the [accessibility panel](https://firefox-source-docs.mozilla.org/devtools-user/index.html#accessibility-inspector) in the developer tools of a browser that supports `speak-as`.

#### HTML

```html
<ul class="list">
  <li>I had one apple</li>
  <li>I ate two bananas</li>
  <li>I devoured three oranges</li>
  <li>I am not hungry for dinner</li>
  <li>But I'll have five scoops of ice cream for dessert</li>
</ul>
```

#### CSS

```css
@counter-style speak-as-example {
  system: fixed;
  symbols:     ;
  suffix: " ";
  speak-as: numbers;
}

.list {
  list-style: speak-as-example;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/speak-as)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/speak-as)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@counter-style/speak-as)

## See also

- Other [@counter-style](Web-CSS-Reference-At-rules--counter-style--09535adf42.md) descriptors: [system](Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md), [symbols](Web-CSS-Reference-At-rules--counter-style-symbols--a5fb6a2aee.md), [additive-symbols](Web-CSS-Reference-At-rules--counter-style-additive-symbols--d327afaeb0.md), [negative](Web-CSS-Reference-At-rules--counter-style-negative--3ab97d84cc.md), [prefix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/prefix), [suffix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/suffix), [range](Web-CSS-Reference-At-rules--counter-style-range--b8faeb3c5c.md), [pad](Web-CSS-Reference-At-rules--counter-style-pad--827dfe3433.md), and [fallback](Web-CSS-Reference-At-rules--counter-style-fallback--8a9b7aa94a.md)
- [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md), [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md), [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md)
- [symbols()](https://developer.mozilla.org/en-US/docs/Web/CSS/symbols): the functional notation for creating anonymous counter styles.
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module

---
title: MDN — `overscroll-behavior` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d9c8c5282eea722db64fb295bc97c6077e836eaec468f7f8a7951dfb47bb81c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 646
---

# MDN — `overscroll-behavior` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scroll boundary](../glossary/Glossary-Scroll_boundary--fd9c1203e8.md) · [Scroll chaining](../glossary/Glossary-Scroll_chaining--a52aa6adbf.md) · [Scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) · [CSS scroll anchoring](Web-CSS-Guides-Scroll_anchoring--dd77b62b61.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overscroll-behavior/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overscroll-behavior/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.overscroll-behavior`

## Reference text

The **`overscroll-behavior`** [CSS](Web-CSS--2f6ea8623d.md) property controls what happens when scrolling reaches the edge of a [scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md).

[MDN InteractiveExample — CSS Demo: overscroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior)

```css interactive-example-choice
overscroll-behavior: auto;
```

```css interactive-example-choice
overscroll-behavior: contain;
```

```css interactive-example-choice
overscroll-behavior: chain;
```

```css interactive-example-choice
overscroll-behavior: none;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="example-container">
    <div class="box">
      This is a scrollable container. Michaelmas term lately over, and the Lord
      Chancellor sitting in Lincoln's Inn Hall. Implacable November weather. As
      much mud in the streets as if the waters had but newly retired from the
      face of the earth.
      <br /><br />
      Lorem Ipsum has been the industry's standard dummy text ever since the
      1500s, when an unknown printer took a galley of type and scrambled it to
      make a type specimen book. It has survived not only five centuries, but
      also the leap into electronic typesetting, remaining essentially
      unchanged.
    </div>
    <div id="example-element">
      This is the inner container. Focus on this container, scroll to the bottom
      and when you reach the bottom keep scrolling.
      <p>
        If you have
        <code class="language-css">overscroll-behavior: auto;</code> selected
        the outer container will start to scroll.
      </p>
      If you have
      <code class="language-css">overscroll-behavior: contain;</code> selected,
      the outer container will not scroll unless you move your cursor out of the
      inner container and try to perform scroll on the outer container.
    </div>
  </div>
</section>
```

```css interactive-example
.example-container {
  width: 35em;
  height: 18em;
  border: medium dotted;
  padding: 0.75em;
  text-align: left;
  overflow: auto;
  display: flex;
}

.box {
  width: 50%;
}

#example-element {
  width: 50%;
  height: 12em;
  border: medium dotted #1b76c4;
  padding: 0.3em;
  margin: 0 0.3em;
  text-align: left;
  overflow: auto;
  overscroll-behavior: contain;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [overscroll-behavior-x](Web-CSS-Reference-Properties-overscroll-behavior-x--59d7c6ae4d.md)
- [overscroll-behavior-y](Web-CSS-Reference-Properties-overscroll-behavior-y--aa214eaa14.md)

## Syntax

```css
/* Keyword values */
overscroll-behavior: auto; /* default */
overscroll-behavior: chain;
overscroll-behavior: contain;
overscroll-behavior: none;

/* Two values */
overscroll-behavior: auto contain;

/* Global values */
overscroll-behavior: inherit;
overscroll-behavior: initial;
overscroll-behavior: revert;
overscroll-behavior: revert-layer;
overscroll-behavior: unset;
```

### Values

The `overscroll-behavior` property is specified as one or two keywords chosen from the list of values below.

Two keywords specifies the `overscroll-behavior` value on the `x` and `y` axes respectively. If only one value is specified, both x and y are assumed to have the same value.

- `auto`
  - : Allows the default behavior at a scroll boundary. Scrolling may continue in another scroll container.
- `chain`
  - : Allows scrolling to continue outside the scroll container, but prevents overscroll "bounce" effects.
- `contain`
  - : Prevents scrolling from continuing outside the scroll container. "Bounce" effects may still occur.
- `none`
  - : Prevents scrolling from continuing outside the scroll container and also prevents overscroll "bounce" effects.

## Description

By default, mobile browsers tend to provide a "bounce" effect or even a page refresh when the top or bottom of a page (or other scroll area) is reached. You may also have noticed that when you have a dialog box with scrolling content at the top of a page that also has scrolling content, once the dialog box's [scroll boundary](../glossary/Glossary-Scroll_boundary--fd9c1203e8.md) is reached, the underlying page will then start to scroll — this is called [scroll chaining](../glossary/Glossary-Scroll_chaining--a52aa6adbf.md).

In some cases, these behaviors are not desirable. You can use `overscroll-behavior` to get rid of unwanted scroll chaining and the browser's "pull to refresh"-type behavior.

Note that this property applies only to [scroll containers](../glossary/Glossary-Scroll_container--a79b6c362a.md). In particular, since an [`<iframe>`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) is not a scroll container, setting this property on an iframe has no effect. To control scroll chaining from an iframe, set `overscroll-behavior` on both the [`<html>`](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) and the [`<body>`](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) elements of the iframe's document.

A [scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) that has no scrollable overflow, such as an element with `overflow: hidden`, is always considered to be at its [scroll boundary](../glossary/Glossary-Scroll_boundary--fd9c1203e8.md). So setting a non-default `overscroll-behavior` such as `contain` or `none` on it will prevent scroll chaining to ancestor scroll containers. This can be used to prevent background scrolling while a dialog or overlay is open.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior)

## Examples

### `overscroll-behavior` on `<dialog>` elements

In this example there are 4 buttons that launch a dialog, each dialog has a different `overscroll-behavior` value. There is also a `<div>` that forces the content to be larger than the container so that the scroll effect of the page can be seen.

#### HTML

```html
<div class="buttons">
  <button popovertarget="dialog-auto"><code>auto</code></button>
  <button popovertarget="dialog-contain"><code>contain</code></button>
  <button popovertarget="dialog-chain"><code>chain</code></button>
  <button popovertarget="dialog-none"><code>none</code></button>
</div>
<div class="force-scroll"></div>
<dialog id="dialog-auto" popover>
  <code>overscroll-behavior: auto;</code>
  <p>
    Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsa odio
    voluptatum minus dolorem assumenda nemo quos autem culpa, pariatur illo
    deserunt ea nam commodi fugiat ipsum quam alias suscipit facilis?
  </p>
</dialog>
<dialog id="dialog-contain" popover>
  <code>overscroll-behavior: contain;</code>
  <p>
    Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsa odio
    voluptatum minus dolorem assumenda nemo quos autem culpa, pariatur illo
    deserunt ea nam commodi fugiat ipsum quam alias suscipit facilis?
  </p>
</dialog>
<dialog id="dialog-chain" popover>
  <code>overscroll-behavior: chain;</code>
  <p>
    Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsa odio
    voluptatum minus dolorem assumenda nemo quos autem culpa, pariatur illo
    deserunt ea nam commodi fugiat ipsum quam alias suscipit facilis?
  </p>
</dialog>
<dialog id="dialog-none" popover>
  <code>overscroll-behavior: none;</code>
  <p>
    Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsa odio
    voluptatum minus dolorem assumenda nemo quos autem culpa, pariatur illo
    deserunt ea nam commodi fugiat ipsum quam alias suscipit facilis?
  </p>
</dialog>
```

#### CSS

```css hidden
::backdrop {
  backdrop-filter: blur(0.5rem);
}
.buttons {
  display: flex;
  flex-direction: row;
  justify-content: space-around;
  margin: 2vb;
}
.force-scroll {
  width: 20vi;
  height: 200vb;
  margin-inline: auto;
  border: solid 1px black;
  background: linear-gradient(45deg, tomato, olivedrab);
}
```

```css
[popover] {
  width: 30vi;
  height: 10vi;
}
#dialog-auto {
  overscroll-behavior: auto;
}
#dialog-contain {
  overscroll-behavior: contain;
}
#dialog-chain {
  overscroll-behavior: chain;
}
#dialog-none {
  overscroll-behavior: none;
}
```

#### Result

Click one of the buttons to see that behavior applied to the dialog that appears, when you scroll within the dialog:

- `auto`: if you overscroll the dialog you will see the content "bounce" and if you then continue to scroll you will see the background scroll too.
- `contain`: if you overscroll the dialog you will see the content "bounce" and if you then continue to scroll you will see the background does not scroll.
- `chain`: if you overscroll the dialog you will see that the content does not "bounce" and if you then continue to scroll you will see the background scroll too.
- `none`: if you overscroll the dialog you will see that the content does not "bounce" and if you then continue to scroll you will see the background does not scroll.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior)

An alternate example of controlling scroll of "chat" window can be seen on the [`overscroll-behavior-y`](Web-CSS-Reference-Properties-overscroll-behavior-y--aa214eaa14.md) property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overscroll-behavior)

## See also

- [CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) module
- [CSS scroll anchoring](Web-CSS-Guides-Scroll_anchoring--dd77b62b61.md) module
- [Take control of your scroll: customizing pull-to-refresh and overflow effects](https://developer.chrome.com/blog/overscroll-behavior) on developer.chrome.com (2017)

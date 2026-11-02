---
title: MDN — CSS overflow
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Overflow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9566266eb34144ab4273453ac7449de5ae4b43f1447a32953260a528c132c859
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 525
---

# MDN — CSS overflow

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) · [Overflowing content](../learn_web_development/Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md) · [Document: scroll event](../web-api/Web-API-Document-scroll_event--70a73e1bf2.md) · [Element: scroll() method](../web-api/Web-API-Element-scroll--f9f1a15513.md) · [Element: scrollBy() method](../web-api/Web-API-Element-scrollBy--a966e2487c.md) · [Element: scrollHeight property](../web-api/Web-API-Element-scrollHeight--b28b5ce8db.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Overflow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/overflow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/overflow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-overflow/', 'https://drafts.csswg.org/css-overflow-4/', 'https://drafts.csswg.org/css-overflow-5/']`

## Reference text

The **CSS overflow** module properties enable you to handle scrollable overflow in visual media.

Overflow happens when the content in an element box extends past one or more of the box's edges. **Scrollable overflow** is the content that appears outside the element box for which you might want to add a scrolling mechanism. CSS overflow properties let you control what happens when content overflows an element box, including creating carousels without JavaScript.

Painting effects that overflow the content but do not participate in the CSS box model do not affect layout. This type of overflow is also known as [ink overflow](https://developer.mozilla.org/en-US/docs/Glossary/ink%20overflow). Examples of ink overflows include box shadows, border images, text decoration, overhanging glyphs, and outlines. Ink overflows do not extend the scrollable overflow region.

## Overflow in action

Try the following example to see the effects of various `overflow` property values on the content overflow and scrollbars in the adjacent fixed-size box.

The example includes options to change the values for the `overflow-clip-margin` and `width` properties, as well as to programmatically scroll the content if the overflow property creates a [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container). Select `overflow: clip` and see the effect of different `overflow-clip-margin` values. Select `overflow: hidden` or `overflow: scroll` to check out the various `ScrollLeft` and `ScrollTop` slider settings.

```html hidden live-sample___overflow
<article>
  <fieldset>
    <legend>Select options:</legend>
    <label
      ><code>overflow</code>:
      <select id="overflowValue">
        <option>hidden</option>
        <option>clip</option>
        <option>scroll</option>
        <option>auto</option>
        <option selected>visible</option>
        <option>overlay</option>
      </select>
    </label>
    <label>
      <code>overflow-clip-margin</code>:
      <input type="number" id="ocm" value="1" min="0" max="10" />
      <code>em</code>
    </label>
    <label
      ><input type="checkbox" id="wide" /> <code>width</code>:
      <code>20em</code> or <code>40em</code></label
    >
    <fieldset>
      <legend>Scroll programmatically:</legend>
      <label
        >ScrollLeft:
        <input type="range" min="0" max="100" value="0" id="scrollL"
      /></label>
      <label
        >ScrollTop:
        <input type="range" min="0" max="100" value="0" id="scrollT"
      /></label>
    </fieldset>
  </fieldset>
  <pre class="visible">&nbsp;
    Oh, Rubber Duckie, you're the one
    You make bath time lots of fun
    Rubber Duckie, I'm awfully fond of you

    Rubber Duckie, joy of joys
    When I squeeze you, you make noise
    Rubber Duckie, you're my very best friend, it's true

    Oh, every day when I make my way to the tubby
    I find a little fella who's cute and yellow and chubby
    Rub-a-dub-dubby

    <a href="#">Rubber Duckie</a>, you're so fine
    And I'm lucky that you're mine
    Rubber Duckie, I'm awfully fond of you
      </pre>
</article>
```

```css hidden live-sample___overflow
article {
  display: flex;
  gap: 1em;
}

label {
  display: block;
  white-space: nowrap;
}

pre {
  border: 2px dashed crimson;
  height: 150px;
  width: 20em;
  margin-bottom: 3em;
  overflow-clip-margin: 1em;
  text-align: center;
}

.wide {
  width: 40em;
}

::before {
  font-weight: bold;
  color: white;
  background: crimson;
  display: inline-block;
  min-width: 50%;
  padding: 3px 5px;
  box-sizing: border-box;
}

.hidden {
  overflow: hidden;
}
.hidden::before {
  content: "hidden: ";
}

.clip {
  overflow: clip;
}
.clip::before {
  content: "clip: ";
}

.scroll {
  overflow: scroll;
}
.scroll::before {
  content: "scroll: ";
}

.auto {
  overflow: auto;
}
.auto::before {
  content: "auto: ";
}

.overlay {
  overflow: clip;
  overflow: overlay;
}
.overlay::before {
  content: "overlay (or clip if not supported): ";
}

.visible {
  overflow: visible;
}
.visible::before {
  content: "visible: ";
}

article:not(:has(pre.clip)) > fieldset > label:nth-of-type(2),
article:not(:has(pre.hidden, pre.scroll, pre.auto, pre.overlay))
  fieldset
  fieldset {
  opacity: 20%;
  pointer-events: none;
}
```

```js hidden live-sample___overflow
const pre = document.querySelector("pre");
const val = document.getElementById("overflowValue");
const check = document.getElementById("wide");
const ocm = document.getElementById("ocm");
const scrollL = document.getElementById("scrollL");
const scrollT = document.getElementById("scrollT");

val.addEventListener("change", () => {
  if (pre.classList.contains("wide")) {
    pre.className = `wide ${val.value}`;
  } else {
    pre.className = `${val.value}`;
  }
  scrollExample();
  clipMargin();
});

check.addEventListener("change", () => {
  pre.classList.toggle("wide");
  scrollExample();
});

ocm.addEventListener("change", () => {
  clipMargin();
});

scrollL.addEventListener("change", () => {
  scrollExample();
});
scrollT.addEventListener("change", () => {
  scrollExample();
});

function scrollExample() {
  pre.scrollTo({
    top: scrollT.value,
    left: scrollL.value * 2,
    behavior: "smooth",
  });
}

function clipMargin() {
  pre.style.overflowClipMargin = `${ocm.value}em`;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Overflow)

A link is included in the content box above to demonstrate the effects of keyboard focus on overflow and scroll behaviors. Try tabbing to the link or programmatically scrolling the content: the content will scroll only if the enumerated `<overflow>` value creates a scroll container.

## Reference

### Properties

- [line-clamp](Web-CSS-Reference-Properties-line-clamp--b24e6bcd0d.md)
- [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) shorthand
- [overflow-block](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-block)
- [overflow-clip-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-clip-margin)
- [overflow-inline](Web-CSS-Reference-Properties-overflow-inline--e119afdb57.md)
- [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md)
- [overflow-y](Web-CSS-Reference-Properties-overflow-y--347f136cb2.md)
- [scroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-behavior)
- [scroll-marker-group](Web-CSS-Reference-Properties-scroll-marker-group--bfcbc95f43.md)
- [scroll-target-group](Web-CSS-Reference-Properties-scroll-target-group--af334e0950.md)
- [scrollbar-gutter](Web-CSS-Reference-Properties-scrollbar-gutter--7d70e5dd33.md)
- [text-overflow](Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md)

The CSS overflow level 4 module also introduces the `block-ellipsis`, `continue`, `max-lines`, `overflow-clip-margin-block`, `overflow-clip-margin-block-end`, `overflow-clip-margin-block-start`, `overflow-clip-margin-bottom`, `overflow-clip-margin-inline`, `overflow-clip-margin-inline-end`, `overflow-clip-margin-inline-start`, `overflow-clip-margin-left`, `overflow-clip-margin-right`, and `overflow-clip-margin-top` properties. Currently, no browsers support these features.

### Selectors

- [::scroll-button()](Web-CSS-Reference-Selectors--scroll-button--694b611c36.md)
- [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md)
- [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md)
- [:target-after](Web-CSS-Reference-Selectors--target-after--acaa913dfd.md)
- [:target-before](Web-CSS-Reference-Selectors--target-before--6917278054.md)
- [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current)

### Data types

- [&lt;overflow&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) enumerated values

### Glossary terms and definitions

- [Scroll container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll%20container)
- [Scrollport](../glossary/Glossary-Scroll_container--a79b6c362a.md)

## Guides

- [Learn: Overflowing content](../learn_web_development/Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md)
  - : Learn what overflow is and how to manage it.
- [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md)
  - : Create pure-CSS carousel UI features using scroll buttons, scroll markers, and generated columns.
- [Creating a named scroll progress timeline animation](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md)
  - : The CSS scroll timeline [scroll-timeline-name](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md) and [scroll-timeline-axis](Web-CSS-Reference-Properties-scroll-timeline-axis--00f7f7c392.md) properties, along with the [scroll-timeline](Web-CSS-Reference-Properties-scroll-timeline--0919e717cb.md) shorthand, create animations tied to the scroll offset of a scroll container.

## Related concepts

- [::column](Web-CSS-Reference-Selectors--column--a24e0e2325.md)
- [scrollbar-width](Web-CSS-Reference-Properties-scrollbar-width--8d92951414.md) CSS property
- [scrollbar-color](Web-CSS-Reference-Properties-scrollbar-color--f2fa1cd00c.md) CSS property
- [scrollbar-gutter](Web-CSS-Reference-Properties-scrollbar-gutter--7d70e5dd33.md) CSS property
- [scroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-behavior) CSS property
- [scroll-margin](Web-CSS-Reference-Properties-scroll-margin--946a7da856.md) CSS shorthand property
- [scroll-padding](Web-CSS-Reference-Properties-scroll-padding--a01b1a3548.md) CSS shorthand property
- [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md) CSS property
- [scroll-snap-stop](Web-CSS-Reference-Properties-scroll-snap-stop--80e71292bf.md) CSS property
- [scroll-snap-type](Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) CSS property
- [text-overflow](Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md) CSS property
- [::-webkit-scrollbar](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-scrollbar) pseudo-element
- [`scrollbar`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md) ARIA role
- Element [scroll()](../web-api/Web-API-Element-scroll--f9f1a15513.md) method
- Element [scrollBy()](../web-api/Web-API-Element-scrollBy--a966e2487c.md) method
- Element [scrollIntoView()](../web-api/Web-API-Element-scrollIntoView--cbe524ef0a.md) method
- Element [scrollTo()](../web-api/Web-API-Element-scrollTo--1ed48dd90c.md) method
- Element [scrollTop](../web-api/Web-API-Element-scrollTop--36fc8b47d3.md) property
- Element [scrollLeft](../web-api/Web-API-Element-scrollLeft--90816433f1.md) property
- Element [scrollWidth](../web-api/Web-API-Element-scrollWidth--f423a006c0.md) property
- Element [scrollHeight](../web-api/Web-API-Element-scrollHeight--b28b5ce8db.md) property
- Document [scroll](../web-api/Web-API-Document-scroll_event--70a73e1bf2.md) event
- [Scroll container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll%20container) glossary term
- [Ink overflow](https://developer.mozilla.org/en-US/docs/Glossary/Ink%20overflow) glossary term

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Overflow)

## See also

- [CSS scrollbars styling](Web-CSS-Guides-Scrollbars_styling--60180768a3.md) module
- [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) module
- [CSSOM view](Web-CSS-Guides-CSSOM_view--bb376b7a69.md) module
- How to [debug scrollable overflow](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/debug_scrollable_overflow/index.html)

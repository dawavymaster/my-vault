---
title: MDN — CSS multi-column layout
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Multicol_layout
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0523f3bb83e7630c8c2449daf18d7b375481f93ff1ec0f600f33a68a614c3bef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 625
---

# MDN — CSS multi-column layout

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Multiple-column layout](../learn_web_development/Learn_web_development-Core-CSS_layout-Multiple-column_Layout--d5efbbced2.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) · [CSS display](Web-CSS-Guides-Display--e14f15843d.md) · [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Multicol_layout) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/multicol_layout/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/multicol_layout/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-multicol/', 'https://drafts.csswg.org/css-multicol-2/']`

## Reference text

The **CSS multi-column layout** module lets you divide content across multiple columns. By using the properties in this module, you can define the preferred number and width of columns, the gap size between columns, and the visual appearance of the optional column dividing lines (known as column rules). You can also define how content should flow from column to column and how to break content between columns.

## Multi-column layout in action

In this example, the 1967 speech from Canada's centennial, _A Lament for Confederation_, by Chief Dan George, is displayed across multiple columns, similar to the way articles are displayed in printed newspapers. If you have JavaScript enabled, controls enable changing the preferred column number and width, the width of the gap between columns, whether the title and a sample blockquote should be contained in a single column or made to span all columns, and whether breaking within the paragraphs should be avoided.

```html hidden live-sample___multicol
<article>
  <div class="title">
    <h1>A Lament for Confederation</h1>
    <p>&mdash;Chief Dan George, 1967</p>
  </div>
  <p>
    How long have I known you, Oh Canada? A hundred years? Yes, a hundred years.
    And many, many tides more. And today, when you celebrate your hundred years,
    Oh Canada, I am sad for all the Indian people throughout the land.
  </p>
  <p>
    For I have known you when your forests were mine; when they gave me my meat
    and my clothing. I have known you in your fruits and rivers where your fish
    flashed and danced in the sun, where the waters said 'come and eat of my
    abundance.' I have known you in the freedom of your winds. And my spirit,
    like your winds, once roamed this good lands.
  </p>
  <blockquote>
    <p>
      But in long the hundred years since the white man came, I have seen that
      freedom disappear just like the salmon going mysteriously out to sea.
    </p>
  </blockquote>
  <p>
    The white man's strange customs I could not understand, pressed down upon me
    until I could no longer breathe.
  </p>
  <p>
    When I fought to protect my home and my land, I was called a savage. When I
    neither understood nor welcomed this new way of life, I was called lazy.
    When I tried to rule my people, I was stripped of my authority.
  </p>
  <p>
    My nation was ignored in your history textbooks – we were less important in
    the history of Canada than the buffalo that ranged the plains. I was
    ridiculed in your plays and motion pictures, and when I drank your
    fire-water, I got drunk – very, very drunk. And I forgot.
  </p>
  <p>
    Oh Canada, how can I celebrate with you this centenary, this hundred years?
    Shall I thank you for the reserves that are left me of my beautiful forests?
    Shall I thank you for the canned fish of my rivers? Shall I thank you for
    the loss of my pride and authority, even among my own people? For the lack
    of my will to fight back? No! I must forget what is past and gone.
  </p>
  <p>
    Oh God in heaven! Give me the courage of the olden chiefs. Let me wrestle
    with my surroundings. Let me once again, as in the days of old, dominate my
    environment. Let me humbly accept this new culture and through it rise up
    and go on.
  </p>
  <p>
    Oh god, like the thunderbird of old, I shall rise again out of the sea. I
    shall grab the instruments of the white man's success – his education, his
    skills, and with these new tools I shall build my race into the proudest
    segment of your society. And, before I follow the great chiefs who have gone
    before us, I shall see these things come to pass.
  </p>
  <p>
    I shall see our young braves and our chiefs sitting in the house of law and
    government, ruling and being ruled by the knowledge and freedoms of our
    great land. So shall we shatter the barriers of our isolation. So shall the
    next hundred years be the greatest in the proud history of our tribes and
    nations.
  </p>
</article>
<fieldset id="options" class="open">
  <legend>
    <button aria-expanded="true" aria-controls="controls">
      Column options
    </button>
  </legend>
  <div id="controls">
    <p>
      <input type="range" min="0" max="5" value="5" id="colCount" />
      <label for="colCount">Max # of columns:</label>
    </p>
    <p>
      <input type="range" min="2" max="40" value="10" step="2" id="colWidth" />
      <label for="colWidth">Min width of columns:</label>
    </p>
    <p>
      <input type="range" min="0" max="10" value="1" step="0.5" id="gapSize" />
      <label for="gapSize">Gap size:</label>
    </p>
    <p>
      <input type="checkbox" checked id="colSpan" />
      <label for="colSpan">Byline spans all columns</label>
    </p>
    <p>
      <input type="checkbox" id="blockSpan" />
      <label for="blockSpan">Blockquote spans all columns</label>
    </p>
    <p>
      <input type="checkbox" id="colFill" />
      <label for="colFill">Balance columns</label>
    </p>
    <p>
      <input type="checkbox" id="break" />
      <label for="break">Don't break paragraphs</label>
    </p>
  </div>
</fieldset>
```

```js hidden live-sample___multicol
const page = document.querySelector("article");
const title = document.querySelector(".title");
const options = document.querySelector("#options");
const legend = document.querySelector("#options > legend");
const legendBtn = document.querySelector("#options > legend > button");
const blockquote = document.getElementsByTagName("blockquote")[0];

const colCount = document.getElementById("colCount");
const colWidth = document.getElementById("colWidth");
const gapSize = document.getElementById("gapSize");
const colSpan = document.getElementById("colSpan");
const blockSpan = document.getElementById("blockSpan");
const colFill = document.getElementById("colFill");
const breakP = document.getElementById("break");

// make options visible if js is enabled
options.style.display = "revert";

legendBtn.addEventListener("click", () => {
  showAndHideMenu();
});

colCount.addEventListener("change", () => {
  page.style.columnCount = colCount.value;
});

colWidth.addEventListener("change", () => {
  page.style.columnWidth = `${colWidth.value}em`;
});

gapSize.addEventListener("change", () => {
  page.style.gap = `${gapSize.value}em`;
});

colSpan.addEventListener("change", () => {
  setColSpan(colSpan, title);
});

blockSpan.addEventListener("change", () => {
  setColSpan(blockSpan, blockquote);
});

colFill.addEventListener("change", () => {
  if (colFill.checked) {
    page.style.columnFill = "balance";
  } else {
    page.style.columnFill = "auto";
  }
});

breakP.addEventListener("change", () => {
  if (breakP.checked) {
    page.classList.add("breakInside");
  } else {
    page.classList.remove("breakInside");
  }
});

function showAndHideMenu() {
  if (legendBtn.getAttribute("aria-expanded") === "true") {
    // close it
    legendBtn.setAttribute("aria-expanded", "false");
    legend.classList.add("closed");
    legend.classList.remove("open");
  } else {
    // open it
    legendBtn.setAttribute("aria-expanded", "true");
    legend.classList.remove("closed");
    legend.classList.add("open");
  }
}

function setColSpan(control, element) {
  if (control.checked) {
    element.style.columnSpan = "all";
  } else {
    element.style.columnSpan = "none";
  }
}
```

```css hidden live-sample___multicol
article {
  column-count: 5;
  column-width: 8em;
  widows: 3;
  orphans: 3;
  gap: 1em;
  column-rule: 2px dashed #666666;
  height: 50em;
}
.title {
  column-span: all;
  display: flex;
  align-items: baseline;
  gap: 1em;
  flex-wrap: wrap;
}
p {
  margin: 0 0 1em 0;
  line-height: 1.4;
}
.breakInside * {
  break-inside: avoid;
}
#options {
  position: fixed;
  top: 1rem;
  right: 1rem;
  background: white;
  display: none;
}
fieldset p {
  margin-bottom: 0.25em;
}
legend {
  position: relative;
  top: 0;
  transition: 200ms;
}
legend.closed {
  top: 0.75em;
}
legend.closed + #controls {
  display: none;
}
legend {
  background-color: #dedede;
  padding: 0.5em;
}
legend > button {
  all: unset;
  cursor: pointer;
}
legend.closed {
  margin: -1em;
  display: inline-block;
}
blockquote {
  border: 2px dashed red;
  margin: 0 0 0.25em 0;
}
blockquote p {
  margin-bottom: 0;
}
blockquote p::before,
blockquote p::after {
  content: '"';
  font-size: 1.2em;
  vertical-align: baseline;
  color: red;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Multicol_layout)

> [!NOTE]
> Multiple-column layout is closely related to [paged media](Web-CSS-Guides-Paged_media--7933629505.md). Each column box is a fragment, much like each printed page is a fragment of a document. Using the properties defined in the [CSS fragmentation](Web-CSS-Guides-Fragmentation--dbb59003e4.md) module, you can control how content breaks between columns and pages.

## Reference

### Properties

- [column-fill](Web-CSS-Reference-Properties-column-fill--bed88d733a.md)
- [column-span](Web-CSS-Reference-Properties-column-span--8c128a76b8.md)
- [columns](Web-CSS-Reference-Properties-columns--f08c756e97.md) shorthand
  - [column-count](Web-CSS-Reference-Properties-column-count--e0a053e55a.md)
  - [column-height](Web-CSS-Reference-Properties-column-height--938273c6bf.md)
  - [column-width](Web-CSS-Reference-Properties-column-width--53006a8a24.md)
- [column-wrap](Web-CSS-Reference-Properties-column-wrap--ac279ef7ad.md)

> [!NOTE]
> Bear in mind that setting container height and line length can pose challenges for people with visual or cognitive disabilities. [WCAG Success Criterion 1.4.8](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) states that even when the text size is doubled, content should not need to be scrolled.

## Selectors and pseudo-elements

- [::column](Web-CSS-Reference-Selectors--column--a24e0e2325.md)

## Guides

- [Basic concepts of multi-column layouts](Web-CSS-Guides-Multicol_layout-Basic_concepts--7f61303f2e.md)
  - : Overview of the multiple-column layout specification.
- [Using multi-column layouts](Web-CSS-Guides-Multicol_layout-Using--6af1dc6268.md)
  - : Guide to using multi-column properties for laying out text.
- [Styling columns](Web-CSS-Guides-Multicol_layout-Styling_columns--dfd8f19a10.md)
  - : Guide to styling columns and managing spacing between columns.
- [Spanning and balancing](Web-CSS-Guides-Multicol_layout-Spanning_balancing_columns--6b79d4808f.md)
  - : How to make elements span across all columns and control the way columns are filled.
- [Handling overflow in multi-column layout](Web-CSS-Guides-Multicol_layout-Handling_overflow--ea66146548.md)
  - : What happens when an item overflows the column it is in and what happens when there is too much columned content to fit a container.
- [Handling content breaks in multi-column layout](Web-CSS-Guides-Multicol_layout-Handling_content_breaks--73a49654d4.md)
  - : Introduction to the fragmentation specification and how to control where column content breaks.
- [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md)
  - : Create pure-CSS carousel UI features using scroll buttons, scroll markers, and generated columns.
- [Defining CSS gaps](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md)
  - : Understanding and defining gaps in grid, flexbox, and multi-column layouts, including how percentage values are resolved.

## Related concepts

[CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module

- [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md) shorthand
  - [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)
  - [column-rule-style](Web-CSS-Reference-Properties-column-rule-style--b7a3ce85df.md)
  - [column-rule-width](Web-CSS-Reference-Properties-column-rule-width--7227ff008e.md)
- [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) shorthand
  - [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md)
  - [row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md)
- [row-rule](Web-CSS-Reference-Properties-row-rule--66d6bf476d.md)
- [rule](Web-CSS-Reference-Properties-rule--b36613b631.md) shorthand
- [rule-break](Web-CSS-Reference-Properties-rule-break--d88abf6b69.md)
- [rule-color](Web-CSS-Reference-Properties-rule-color--812e428170.md)
- [rule-inset](https://developer.mozilla.org/en-US/docs/Web/CSS/rule-inset)
- [rule-overlap](Web-CSS-Reference-Properties-rule-overlap--859db67066.md)
- [rule-style](Web-CSS-Reference-Properties-rule-style--8d52ab36b7.md)
- [rule-width](Web-CSS-Reference-Properties-rule-width--c4751ddb34.md)

[CSS fragmentation](Web-CSS-Guides-Fragmentation--dbb59003e4.md) module

- [break-after](Web-CSS-Reference-Properties-break-after--72e36d48bb.md)
- [break-before](Web-CSS-Reference-Properties-break-before--dbd41d24f5.md)
- [break-inside](Web-CSS-Reference-Properties-break-inside--f8a550a69b.md)
- [orphans](Web-CSS-Reference-Properties-orphans--9f31580182.md)
- [widows](Web-CSS-Reference-Properties-widows--fb778c46f1.md)

[CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) module

- [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md)

[CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) module

- [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
- [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md)
- [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size)
- [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)
- [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)

[CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module

- [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)
- [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md)
- [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md)
- [Scroll container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll%20container) glossary term

[CSS display](Web-CSS-Guides-Display--e14f15843d.md) module

- [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) guide

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Multicol_layout)

## See also

- [Learn: multiple-column layout](../learn_web_development/Learn_web_development-Core-CSS_layout-Multiple-column_Layout--d5efbbced2.md)
- [CSS fragmentation](Web-CSS-Guides-Fragmentation--dbb59003e4.md) module
- [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module
- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
- [CSS paged media](Web-CSS-Guides-Paged_media--7933629505.md) module

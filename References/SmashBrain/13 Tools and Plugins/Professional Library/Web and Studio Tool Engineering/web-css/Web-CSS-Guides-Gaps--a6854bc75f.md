---
title: MDN — CSS gaps
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Gaps
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 811f83289476518a7900302331eaf597d93a9927f9ccf6b1a8b1e06eae10749b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 657
---

# MDN — CSS gaps

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Grid](../glossary/Glossary-Grid--04d3072cad.md) · [Gutters](../glossary/Glossary-Gutters--6f65fe7c2f.md) · [CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md) · [Box alignment for block, absolutely positioned, and table layouts](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md) · [Box alignment in flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md) · [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Gaps) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/gaps/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/gaps/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-gaps/`

## Reference text

The **CSS gaps** module lets you specify spacing, or "gaps", between items in [multi-column](Web-CSS-Guides-Multicol_layout--8f627d03da.md), [flexbox](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md), and [grid](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) layouts. The [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) module originally defined gaps and rules that control the spacing between columns in multi-column containers. This module expands on these visible separators, called _gap decorations_, extending it to grid and flexbox.

While [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) and [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) specify visual spacing around individual boxes, the properties in this module enable specifying the spacing between adjacent boxes within a given layout context for layouts that have [gutters](../glossary/Glossary-Gutters--6f65fe7c2f.md) and gaps, when the spacing is different between sibling boxes as opposed to between the first box, last box, and the container's edge. You can show rules in every gap or in a subset of gaps, defining fully animatable rule widths, colors, and insets.

Gap decorations are painted within a gap as one or more gap decoration segments, with segments occurring between any two adjacent items.
When all segments are drawn, column and row rules span the entire height and width of the container. The [rule-visibility-items](Web-CSS-Reference-Properties-rule-visibility-items--8e540a1228.md) property defines whether segments are to be drawn around areas that are not occupied by items. The [rule-break](Web-CSS-Reference-Properties-rule-break--d88abf6b69.md) properties determine if lines break when they intersect a gap, while [rule-inset](https://developer.mozilla.org/en-US/docs/Web/CSS/rule-inset) defines where segments start and end when rules do break. If they don't break, the [rule-overlap](Web-CSS-Reference-Properties-rule-overlap--859db67066.md) property defines the painting order of the rules.

## Gaps in action

In this example, the 2021 poem from the USA inauguration, _The Hill We Climb_, by Amanda Gorman, is displayed across multiple columns, similar to the way articles are displayed in printed newspapers. If you have JavaScript enabled, controls enable changing the [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md), [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md), [column-rule-style](Web-CSS-Reference-Properties-column-rule-style--b7a3ce85df.md) and [column-rule-width](Web-CSS-Reference-Properties-column-rule-width--7227ff008e.md) properties, as well as the preferred number of columns and whether the title and a quote should span all of the columns.

```html hidden live-sample___multicol
<article>
  <div class="title">
    <h1>The Hill We Climb</h1>
    <p>&mdash;Amanda Gorman, 2021</p>
  </div>
  <p>
    When day comes, we ask ourselves where can we find light in this never
    ending shade? The loss we carry, a sea we must wade. We braved the belly of
    the beast.
  </p>

  <p>
    We've learned that quiet isn't always peace and the norms and notions of
    what just is, isn't always justice. And yet the dawn is hours before we knew
    it, somehow we do it, somehow we've weathered and witnessed a nation that
    isn't broken but simply unfinished.
  </p>

  <p>
    We, the successors of a country and a time, where a skinny black girl
    descended from slaves and raised by a single mother can dream of becoming
    president, only to find herself reciting for one.
  </p>

  <p>
    And yes, we are far from polished, far from pristine, but that doesn't mean
    we are striving to form a union that is perfect. We are striving to forge
    our union with purpose, to compose a country committed to all cultures,
    colors, characters, and conditions of man. And so we lift our gazes not to
    what stands between us but what stands before us. We close the divide
    because we know to put our future first. We must first put our differences
    aside.
  </p>

  <p>
    We lay down our arms so we can reach out our arms to one another We seek
    harm to none and harmony for all. Let the globe, if nothing else, say this
    is true, that even as we grieved, we grew. That even as we hurt, we hoped.
  </p>

  <p>
    That even as we tired, we tried. That we'll forever be tied together,
    victorious, not because we will never again know defeat, but because we will
    never again sow division.
  </p>

  <p>
    Scripture tells us to envision that everyone shall sit under their own vine
    and fig tree, and no one shall make them afraid.
  </p>

  <p>
    If we’re to live up to our own time, then victory won't lighten the blade
    but in all the bridges we've made, that is the promise to glade, the hill we
    climb if only we dare, it's because being American is more than a pride we
    inherit. It's the past we stepped into and how we repair it.
  </p>

  <blockquote>
    <p>
      We've seen a force that would shatter our nation rather than share it,
      would destroy our country if it meant delaying democracy.
    </p>
  </blockquote>

  <p>
    And this effort very nearly succeeded. But while democracy can be
    periodically delayed, it can never be permanently defeated. In this truth,
    in this faith, we trust. For while we have our eyes on the future, history
    has its eyes on us.
  </p>

  <p>
    This is the era of just redemption. We feared -- at its deception. We did
    not feel prepared to be the heirs of such a terrifying hour, but within it
    we found the power to author a new chapter, to offer hope and laughter to
    ourselves.
  </p>

  <p>
    So, while once we asked, "how could we possibly prevail over catastrophe?",
    now we assert, "how could catastrophe possibly prevail over us?" We will not
    march back to what was, but move to what shall be, a country that is bruised
    but whole, benevolent but bold, fierce and free. We will not be turned
    around or interrupted by intimidation.
  </p>

  <p>
    Because we know our inaction and inertia will be the inheritance of the next
    generation. Our blunders become their burdens. But one thing is certain. If
    we merge mercy with might and might with right, then love becomes our legacy
    and change, our children's birth right.
  </p>

  <p>
    So let us leave behind a country better than one we were left with, every
    breath from my bronze pounded chest, we will raise this wounded world into a
    wondrous one. We will rise through the gold-limbed hills in the west, we
    will rise from the windswept northeast where our forefathers first realized
    revolution. We will rise from the lake-rimmed cities of the Midwestern
    states.
  </p>

  <p>
    We will rise from the sun-baked South. We will rebuild, reconcile, and
    recover, in every known nook of our nation, in every corner called our
    country, our people diverse and beautiful, will emerge battered and
    beautiful.
  </p>

  <p>When day comes, we step out of the shade, aflame and unafraid.</p>

  <p>
    The new dawn blooms as we free it for there is always light if only we're
    brave enough to see it, if only we're brave enough to be it.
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
      <input type="checkbox" checked id="colSpan" />
      <label for="colSpan">Byline spans all columns</label>
    </p>
    <p>
      <input type="checkbox" id="blockSpan" />
      <label for="blockSpan">Blockquote spans all columns</label>
    </p>
    <section>
      <p>
        <label for="colCount">column-count</label>
        <input type="number" min="0" max="5" value="5" id="colCount" />
      </p>
      <p>
        <label for="colHeight">column-height:</label>
        <input
          type="number"
          min="0"
          max="100"
          value="20"
          id="colHeight"
          step="5" /><label for="colHeight">vh</label>
      </p>
      <p>
        <label for="colColor">rule-color:</label>
        <input type="color" id="colColor" value="#FF0000" />
      </p>
      <p>
        <label for="columnRuleStyle">rule-style:</label>
        <select id="columnRuleStyle">
          <option>none</option>
          <option>hidden</option>
          <option>dotted</option>
          <option>dashed</option>
          <option>solid</option>
          <option selected>double</option>
          <option>groove</option>
          <option>ridge</option>
          <option>inset</option>
          <option>outset</option>
          <option></option>
        </select>
      </p>
      <p>
        <input type="range" min="0" max="4" value="1" step="0.5" id="gapSize" />
        <label for="gapSize">gap: </label
        ><output id="gap" class="output">1em</output>
      </p>
      <p>
        <input
          type="range"
          min="0"
          max="3"
          value="0.3"
          step="0.1"
          id="columnRuleWidth" />
        <label for="columnRuleWidth">rule-width: </label
        ><output id="ruleWidth" class="output">0.3em</output>
      </p>
      <p>
        <input
          type="range"
          min="-50"
          max="200"
          value="0"
          step="5"
          id="ruleInset" />
        <label for="ruleInset">rule-inset: </label
        ><output id="inset" class="output">0%</output>
      </p>
    </section>
  </div>
</fieldset>
```

```js hidden live-sample___multicol
const page = document.querySelector("article");
const title = document.querySelector(".title");
const option = document.querySelector("#options");
const legend = document.querySelector("#options > legend");
const legendBtn = document.querySelector("#options > legend > button");
const blockquote = document.getElementsByTagName("blockquote")[0];

const colCount = document.getElementById("colCount");
const colSpan = document.getElementById("colSpan");
const blockSpan = document.getElementById("blockSpan");

const gapSize = document.getElementById("gapSize");
const gap = document.getElementById("gap");
const columnRuleWidth = document.getElementById("columnRuleWidth");
const ruleWidth = document.getElementById("ruleWidth");
const columnRuleStyle = document.getElementById("columnRuleStyle");
const ruleStyle = document.getElementById("ruleStyle");
const columnRuleColor = document.getElementById("colColor");
const colHeight = document.getElementById("colHeight");
const ruleInset = document.getElementById("ruleInset");
const inset = document.getElementById("inset");

// Make options visible if JavaScript is enabled
option.style.display = "revert";

legendBtn.addEventListener("click", () => {
  showAndHideMenu();
});

colCount.addEventListener("change", () => {
  page.style.columnCount = colCount.value;
});

colHeight.addEventListener("input", () => {
  page.style.columnHeight = `${colHeight.value}vh`;
});

gapSize.addEventListener("input", () => {
  page.style.gap = `${gapSize.value}em`;
  gap.innerText = `${gapSize.value}em`;
});
ruleInset.addEventListener("input", () => {
  page.style.ruleInset = `${ruleInset.value}%`;
  inset.innerText = `${ruleInset.value}%`;
});

columnRuleWidth.addEventListener("input", () => {
  page.style.columnRuleWidth = `${columnRuleWidth.value}em`;
  page.style.ruleWidth = `${columnRuleWidth.value}em`;
  ruleWidth.innerText = `${columnRuleWidth.value}em`;
});

columnRuleStyle.addEventListener("input", () => {
  page.style.columnRuleStyle = columnRuleStyle.value;
  page.style.ruleStyle = columnRuleStyle.value;
});

colSpan.addEventListener("change", () => {
  setColSpan(colSpan, title);
});

blockSpan.addEventListener("change", () => {
  setColSpan(blockSpan, blockquote);
});

columnRuleColor.addEventListener("input", () => {
  page.style.columnRuleColor = columnRuleColor.value;
  page.style.ruleColor = columnRuleColor.value;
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
  gap: 1em;
  column-rule: 0.3em double red;
  rule: 0.3em double red;
  column-height: 20vh;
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
blockquote {
  font-weight: bold;
  font-style: italic;
  margin: 0 0 0.25em 0;
}
blockquote p::before,
blockquote p::after {
  content: '"';
  vertical-align: baseline;
  color: red;
}

@layer form {
  #options {
    position: fixed;
    top: 1rem;
    right: 1rem;
    background: white;
    display: none;
    padding: 0.5em 1em;
  }
  section {
    font-family: monospace;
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
  .output {
    display: inline-block;
    width: 2em;
  }
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Gaps)

When the column rule is larger than the column gap, the decorative line appears behind the text; it doesn't change the size of the gap.

## Reference

### Properties

- [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md)
- [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md)
- [column-rule-break](Web-CSS-Reference-Properties-column-rule-break--5b24c437d4.md)
- [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)
- [column-rule-inset](https://developer.mozilla.org/en-US/docs/Web/CSS/column-rule-inset)
- [column-rule-inset-cap](Web-CSS-Reference-Properties-column-rule-inset-cap--7b506df022.md)
- [column-rule-inset-cap-end](Web-CSS-Reference-Properties-column-rule-inset-cap-end--b64298d1a6.md)
- [column-rule-inset-cap-start](Web-CSS-Reference-Properties-column-rule-inset-cap-start--2ba15df186.md)
- [column-rule-inset-end](https://developer.mozilla.org/en-US/docs/Web/CSS/column-rule-inset-end)
- [column-rule-inset-junction](Web-CSS-Reference-Properties-column-rule-inset-junction--e814fb3703.md)
- [column-rule-inset-junction-end](Web-CSS-Reference-Properties-column-rule-inset-junction-end--6777282295.md)
- [column-rule-inset-junction-start](https://developer.mozilla.org/en-US/docs/Web/CSS/column-rule-inset-junction-start)
- [column-rule-inset-start](https://developer.mozilla.org/en-US/docs/Web/CSS/column-rule-inset-start)
- [column-rule-style](Web-CSS-Reference-Properties-column-rule-style--b7a3ce85df.md)
- [column-rule-visibility-items](Web-CSS-Reference-Properties-column-rule-visibility-items--3581aea2b8.md)
- [column-rule-width](Web-CSS-Reference-Properties-column-rule-width--7227ff008e.md)
- [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md)
- [row-gap](Web-CSS-Reference-Properties-row-gap--00c22a8680.md)
- [row-rule](Web-CSS-Reference-Properties-row-rule--66d6bf476d.md)
- [row-rule-break](Web-CSS-Reference-Properties-row-rule-break--18d5cf6196.md)
- [row-rule-color](Web-CSS-Reference-Properties-row-rule-color--aa01d95301.md)
- [row-rule-inset](https://developer.mozilla.org/en-US/docs/Web/CSS/row-rule-inset)
- [row-rule-inset-cap](Web-CSS-Reference-Properties-row-rule-inset-cap--5db752d378.md)
- [row-rule-inset-cap-end](Web-CSS-Reference-Properties-row-rule-inset-cap-end--fa1bec17f5.md)
- [row-rule-inset-cap-start](Web-CSS-Reference-Properties-row-rule-inset-cap-start--de241127aa.md)
- [row-rule-inset-end](https://developer.mozilla.org/en-US/docs/Web/CSS/row-rule-inset-end)
- [row-rule-inset-junction](Web-CSS-Reference-Properties-row-rule-inset-junction--6b9e6e1e0d.md)
- [row-rule-inset-junction-end](https://developer.mozilla.org/en-US/docs/Web/CSS/row-rule-inset-junction-end)
- [row-rule-inset-junction-start](https://developer.mozilla.org/en-US/docs/Web/CSS/row-rule-inset-junction-start)
- [row-rule-inset-start](https://developer.mozilla.org/en-US/docs/Web/CSS/row-rule-inset-start)
- [row-rule-style](Web-CSS-Reference-Properties-row-rule-style--d387e4300a.md)
- [row-rule-visibility-items](Web-CSS-Reference-Properties-row-rule-visibility-items--a33c547a33.md)
- [row-rule-width](Web-CSS-Reference-Properties-row-rule-width--36236e9928.md)
- [rule](Web-CSS-Reference-Properties-rule--b36613b631.md)
- [rule-break](Web-CSS-Reference-Properties-rule-break--d88abf6b69.md)
- [rule-color](Web-CSS-Reference-Properties-rule-color--812e428170.md)
- [rule-inset](https://developer.mozilla.org/en-US/docs/Web/CSS/rule-inset)
- [rule-inset-cap](Web-CSS-Reference-Properties-rule-inset-cap--cda47de571.md)
- [rule-inset-end](https://developer.mozilla.org/en-US/docs/Web/CSS/rule-inset-end)
- [rule-inset-junction](Web-CSS-Reference-Properties-rule-inset-junction--d4f35c817c.md)
- [rule-inset-start](https://developer.mozilla.org/en-US/docs/Web/CSS/rule-inset-start)
- [rule-overlap](Web-CSS-Reference-Properties-rule-overlap--859db67066.md)
- [rule-style](Web-CSS-Reference-Properties-rule-style--8d52ab36b7.md)
- [rule-visibility-items](Web-CSS-Reference-Properties-rule-visibility-items--8e540a1228.md)
- [rule-width](Web-CSS-Reference-Properties-rule-width--c4751ddb34.md)

### Terms and glossary definitions

- [Grid](../glossary/Glossary-Grid--04d3072cad.md)
- [Grid cell](https://developer.mozilla.org/en-US/docs/Glossary/Grid%20cell)
- [Grid column](https://developer.mozilla.org/en-US/docs/Glossary/Grid%20column)
- [Grid lines](https://developer.mozilla.org/en-US/docs/Glossary/Grid%20lines)
- [Grid row](https://developer.mozilla.org/en-US/docs/Glossary/Grid%20row)
- [Gutters](../glossary/Glossary-Gutters--6f65fe7c2f.md)

## Guides

- [Defining CSS gaps](Web-CSS-Guides-Gaps-Defining_gaps--22b608974f.md)
  - : Guide to understanding and defining gaps in grid, flexbox, and multi-column layouts, including how percentage values are resolved.
- [Defining CSS gap rules](Web-CSS-Guides-Gaps-Defining_rules--8d8c7c11ad.md)
  - : Guide to understanding and defining CSS gap rules, including using the `repeat()` function, to define rule colors, widths, and styles.
- [Styling columns](Web-CSS-Guides-Multicol_layout-Styling_columns--dfd8f19a10.md)
  - : Guide to styling columns and managing spacing between columns.
- [Handling content breaks in multi-column layout](Web-CSS-Guides-Multicol_layout-Handling_content_breaks--73a49654d4.md)
  - : Introduction to the fragmentation specification and how to control where column content breaks.
- [Box alignment guides](Web-CSS-Guides-Box_alignment--002ccb327f.md)
  - : How [box alignment](Web-CSS-Guides-Box_alignment-Overview--ea8d6e6f02.md) works in the context of [flexbox](Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md), [grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md), [multiple-column layout](Web-CSS-Guides-Box_alignment-In_multi-column_layout--d3793fa85c.md), and for [block, absolutely positioned and table layout](Web-CSS-Guides-Box_alignment-In_block_abspos_tables--f212c148a9.md).

## Related concepts

[CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) module

- [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md)
- [flex-basis](Web-CSS-Reference-Properties-flex-basis--597d00d7f1.md)
- [flex-direction](Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md)
- [flex-flow](Web-CSS-Reference-Properties-flex-flow--1e67d4559e.md)
- [flex-grow](Web-CSS-Reference-Properties-flex-grow--8353ee1147.md)
- [flex-shrink](Web-CSS-Reference-Properties-flex-shrink--b0bb516728.md)
- [flex-wrap](Web-CSS-Reference-Properties-flex-wrap--7d668a6935.md)

[CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module

- [grid](Web-CSS-Reference-Properties-grid--92e48df561.md)
- [grid-column](Web-CSS-Reference-Properties-grid-column--82eff410d2.md)
- [grid-row](Web-CSS-Reference-Properties-grid-row--9323df9494.md)
- [repeat()](Web-CSS-Reference-Values-repeat--02dbf3c344.md)

[CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) module

- [column-fill](Web-CSS-Reference-Properties-column-fill--bed88d733a.md)
- [column-span](Web-CSS-Reference-Properties-column-span--8c128a76b8.md)
- [columns](Web-CSS-Reference-Properties-columns--f08c756e97.md) shorthand
  - [column-count](Web-CSS-Reference-Properties-column-count--e0a053e55a.md)
  - [column-height](Web-CSS-Reference-Properties-column-height--938273c6bf.md)
  - [column-width](Web-CSS-Reference-Properties-column-width--53006a8a24.md)
- [column-wrap](Web-CSS-Reference-Properties-column-wrap--ac279ef7ad.md)
- [::column](Web-CSS-Reference-Selectors--column--a24e0e2325.md)

[CSS box alignment](Web-CSS-Guides-Box_alignment--002ccb327f.md)

- [align-content](Web-CSS-Reference-Properties-align-content--fd25c475d6.md)
- [justify-content](Web-CSS-Reference-Properties-justify-content--63a1418125.md)

[CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) module

- [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
- [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md)
- [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size)
- [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)
- [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)

[CSS display](Web-CSS-Guides-Display--e14f15843d.md) module

- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
- [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) guide

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Gaps)

## See also

- [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)
- [Aligning items in a flex container](Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md)
- [Box alignment in grid layout](Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)

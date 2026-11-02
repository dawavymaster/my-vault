---
title: MDN — Styling tables
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Tables
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 192967023a4619bd5fad6e694ec7010a87e12be79bd581a6a1ee53c26d1d79a5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1418
---

# MDN — Styling tables

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic HTML syntax](Learn_web_development-Core-Structuring_content-Basic_HTML_syntax--c9aebd792d.md) · [HTML table basics](Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md) · [Sizing items in CSS](Learn_web_development-Core-Styling_basics-Sizing--f19d1d79b9.md) · [CSS values and units](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) · [`caption-side` CSS property](../web-css/Web-CSS-Reference-Properties-caption-side--2aba17ddf8.md) · [`margin` CSS property](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Tables) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/styling_basics/tables/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/styling_basics/tables/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Core/Styling_basics/Test_your_skills/Images](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Tables)

Styling an HTML table isn't the most glamorous job in the world, but sometimes we all have to do it. This article explains how to make HTML tables look good, with some specific table styling techniques highlighted.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        <a href="Learn_web_development-Core-Structuring_content-Basic_HTML_syntax--c9aebd792d.md"
          >Basic HTML syntax</a
        > and <a href="Learn_web_development-Core-Structuring_content-HTML_table_basics--3e6b0fe439.md"
          >HTML tables</a
        >, CSS <a href="Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md">Values and units</a> and <a href="Learn_web_development-Core-Styling_basics-Sizing--f19d1d79b9.md">Sizing</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Learning outcomes:</th>
      <td>
        <ul>
          <li>Handling spacing in tables, including border collapsing.</li>
          <li>Clearly highlighting different table regions including headings, caption, header, body, and footer.</li>
          <li>How to implement zebra striping, and why it is useful.</li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

## A typical HTML table

Let's start by looking at a typical HTML table. Well, I say typical — most HTML table examples are about shoes, or the weather, or employees; we decided to make things more interesting by making it about famous punk bands from the UK. The markup looks like so:

```html live-sample___unstyled live-sample___punk-style live-sample___best-practice-style
<table>
  <caption>
    A summary of the UK's most famous punk bands
  </caption>
  <thead>
    <tr>
      <th scope="col">Band</th>
      <th scope="col">Year formed</th>
      <th scope="col">No. of Albums</th>
      <th scope="col">Most famous song</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Buzzcocks</th>
      <td>1976</td>
      <td>9</td>
      <td>Ever fallen in love (with someone you shouldn't've)</td>
    </tr>
    <tr>
      <th scope="row">The Clash</th>
      <td>1976</td>
      <td>6</td>
      <td>London Calling</td>
    </tr>
    <tr>
      <th scope="row">The Damned</th>
      <td>1976</td>
      <td>10</td>
      <td>Smash it up</td>
    </tr>
    <tr>
      <th scope="row">Sex Pistols</th>
      <td>1975</td>
      <td>1</td>
      <td>Anarchy in the UK</td>
    </tr>
    <tr>
      <th scope="row">Sham 69</th>
      <td>1976</td>
      <td>13</td>
      <td>If The Kids Are United</td>
    </tr>
    <tr>
      <th scope="row">Siouxsie and the Banshees</th>
      <td>1976</td>
      <td>11</td>
      <td>Hong Kong Garden</td>
    </tr>
    <tr>
      <th scope="row">Stiff Little Fingers</th>
      <td>1977</td>
      <td>10</td>
      <td>Suspect Device</td>
    </tr>
    <tr>
      <th scope="row">The Stranglers</th>
      <td>1974</td>
      <td>17</td>
      <td>No More Heroes</td>
    </tr>
  </tbody>
  <tfoot>
    <tr>
      <th scope="row" colspan="2">Total albums</th>
      <td colspan="2">77</td>
    </tr>
  </tfoot>
</table>
```

The table is nicely marked up, easily stylable, and accessible, thanks to features such as [`scope`](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md), [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), etc. Unfortunately, it doesn't look that great. With only the default browser styling it looks cramped, hard to read, and a little boring:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Tables)

We need to use some CSS to fix this up. You can style a table in any way you want using CSS. For example, we created this rather "punk" looking design:

```css hidden live-sample___punk-style
/* font import */
@import "https://fonts.googleapis.com/css2?family=Rock+Salt&display=swap";

/* spacing */
table {
  table-layout: fixed;
  width: 100%;
  border-collapse: collapse;
  border: 3px solid purple;
}

thead th {
  line-height: 1.5;
}

thead th:nth-child(1) {
  width: 30%;
}

thead th:nth-child(2) {
  width: 20%;
}

thead th:nth-child(3) {
  width: 15%;
}

thead th:nth-child(4) {
  width: 35%;
}

th,
td {
  padding: 20px;
}

/* typography */
html {
  font-family: "Helvetica Neue", "Helvetica", "Arial", sans-serif;
}

thead th,
tfoot th {
  font-family: "Rock Salt", cursive;
}

th {
  letter-spacing: 2px;
}

td {
  letter-spacing: 1px;
}

tbody td {
  text-align: center;
}

tfoot th {
  text-align: right;
}

/* graphics */
thead,
tfoot {
  background: url("https://mdn.github.io/learning-area/css/styling-boxes/styling-tables/leopardskin.jpg");
  color: white;
}

thead th,
tfoot th,
tfoot td {
  background: linear-gradient(to bottom, rgb(0 0 0 / 0.1), rgb(0 0 0 / 0.5));
  border: 3px solid purple;
  text-shadow: 1px 1px 1px black;
}

tbody tr:nth-child(odd) {
  background-color: #ff33cc;
}

tbody tr:nth-child(even) {
  background-color: #e495e4;
}

tbody tr {
  background-image: url("https://mdn.github.io/learning-area/css/styling-boxes/styling-tables/noise.png");
}

table {
  background-color: #ff33cc;
}

/* caption */
caption {
  font-family: "Rock Salt", cursive;
  padding: 20px;
  font-style: italic;
  caption-side: bottom;
  color: #666666;
  text-align: right;
  letter-spacing: 1px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Tables)

However, this design is rather garish. In this article, we'll get you to mark it up using some best practices for table design — as outlined in [Web Typography: designing tables to be read not looked at](https://alistapart.com/article/web-typography-tables/).

## Getting started with styling our table

Let's work through styling our table example together.

1. To start with, make a local copy of the sample markup [shown earlier](#a_typical_html_table) and save it in a working directory somewhere on your local computer.
2. Next, create a new file called `style.css` and save it in the same directory as your other files.
3. Link the CSS to the HTML by placing the following line of HTML inside your [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md):

   ```html
   <link href="https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Tables/style.css" rel="stylesheet" />
   ```

Load your HTML into a browser to see how it looks by default.

## Updating the font

Start your CSS off by adding the following rule:

```css
html {
  font-family: "Helvetica", "Arial", sans-serif;
}
```

## Spacing

The first thing we need to do to our table is sort out the spacing — default table styling is so cramped! To do this, add the following CSS to the bottom of your `style.css` file:

```css
table {
  table-layout: fixed;
  width: 90%;
  margin: 10px auto;
  border-collapse: collapse;
}

th,
td {
  padding: 0.6em;
}
```

The most important parts to note are as follows:

- A [table-layout](../web-css/Web-CSS-Reference-Properties-table-layout--46179f3004.md) value of `fixed` is generally a good idea to set on your table, as it makes the table behave a bit more predictably by default. Normally, table columns tend to be sized according to how much content they contain, which produces some strange results. With `table-layout: fixed`, you can size your columns according to the width of their headings, and then deal with their content as appropriate. Chris Coyier discusses this technique in more detail in [Fixed Table Layouts](https://css-tricks.com/fixing-tables-long-strings/).

- We've coupled the fixed layout with a [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) of `90%` and a [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) of `10px auto`. These settings mean that the table will mostly fill the viewport and be centered horizontally.

- A [border-collapse](https://developer.mozilla.org/en-US/docs/Web/CSS/border-collapse) value of `collapse` is standard best practice for any table styling effort. By default, when you set borders on table elements, they will all have spacing between them, as the below image illustrates: [Source image: a 2 by 2 table with default spacing between the borders showing no border collapse](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Tables/no-border-collapse.png) This doesn't look very nice (although it might be the look you want, who knows?). With `border-collapse: collapse;` set, the borders collapse down into one, which looks much better: [Source image: a 2 by 2 table with border-collapse property set to collapse showing borders collapse into one](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Tables/border-collapse.png)
- We've set some [padding](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md) on the [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) and [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) elements — this gives the data items some space to breathe, making the table look a lot more legible.

Save your code and refresh your browser to see the results.

## Alignment

Next up, we'll deal with alignment of the different types of data inside their cells. Best practice dictates that you should align text to the left and numbers to the right; the following CSS will achieve that, so add it to the bottom of your CSS file now.

```css
tr :nth-child(2),
tr :nth-child(3) {
  text-align: right;
  width: 15%;
}

tr :nth-child(1),
tr :nth-child(4) {
  text-align: left;
  width: 35%;
}

tfoot tr :nth-child(1) {
  text-align: right;
}

tfoot tr :nth-child(2) {
  text-align: left;
}
```

We've used the [:nth-child](../web-css/Web-CSS-Reference-Selectors--nth-child--a0883583ca.md) pseudo-class here; a useful selector that allows you to select a specific numbered child of an element, or a specific sequence. Here we are using it to select specific `<td>` elements inside the <th> elements.

Note how we've also set specific widths on the table rows, with the rows containing text being set much wider than the rows containing numbers. This is a good idea — the rows containing more content need more space to give them as much chance as possible to have their content on one line. The rows containing less content don't need as much space to display their data, and in fact if you give them lots of space, the data gets a bit lost in the space and is therefore harder to read.

We should also make sure that our data items are aligned to the top of their cells, rather than the middle. To achieve this, we can use the [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md) property. Update your existing `th, td` rule to the following:

```css
th,
td {
  vertical-align: top;
  padding: 0.3em;
}
```

Again, save and refresh to see the effect of your latest CSS updates.

## Adding borders

The table is looking much better already, but we should add some borders to provide visual separation between the table `<caption>`, the data, and the total row at the bottom. To do this, add the following rules to your CSS:

```css
tfoot {
  border-top: 1px solid #999999;
}
```

Next, update your existing `table` rule to the following:

```css
table {
  table-layout: fixed;
  width: 90%;
  margin: 10px auto;
  border-collapse: collapse;
  border-top: 1px solid #999999;
  border-bottom: 1px solid #999999;
}
```

Save and refresh; your table should be starting to look pretty readable now!

## Zebra striping

We wanted to dedicate a separate section to showing you how to implement **zebra stripes** — alternating rows of color that make the different data rows in your table easier to parse and read. Add the following CSS to the bottom of your `style.css` file:

```css
tbody tr:nth-child(odd) {
  background-color: #dddddd;
}
```

Earlier on you saw the [:nth-child](../web-css/Web-CSS-Reference-Selectors--nth-child--a0883583ca.md) selector being used to select specific child elements. It can also be given a formula as a parameter, so it will select a sequence of elements. The formula `2n+1` would select all the odd numbered children (1, 3, 5, etc.) and the formula `2n` would select all the even numbered children (2, 4, 6, etc.) We've used the `odd` keyword in our code, which is a shortcut for the `2n+1` formula (`even` is shorthand for `2n`).

Again, don't forget to save and refresh to see the result.

## Styling the caption

There is one last thing to do with our table — style the caption. To do this, add the following to the bottom of your `style.css` file:

```css
caption {
  padding: 1em;
  font-style: italic;
  caption-side: bottom;
  letter-spacing: 1px;
}
```

There is nothing remarkable here, except for the [caption-side](../web-css/Web-CSS-Reference-Properties-caption-side--2aba17ddf8.md) property, which has been given a value of `bottom`. This causes the caption to be positioned on the bottom of the table.

## Finished table

Your finished table design should look like so:

```css hidden live-sample___best-practice-style
html {
  font-family: "Helvetica", "Arial", sans-serif;
}

table {
  table-layout: fixed;
  width: 90%;
  margin: 10px auto;
  border-collapse: collapse;
  border-top: 1px solid #999999;
  border-bottom: 1px solid #999999;
}

th,
td {
  vertical-align: top;
  padding: 0.6em;
}

tr :nth-child(2),
tr :nth-child(3) {
  text-align: right;
  width: 15%;
}

tr :nth-child(1),
tr :nth-child(4) {
  text-align: left;
  width: 35%;
}

tfoot tr :nth-child(1) {
  text-align: right;
}

tfoot tr :nth-child(2) {
  text-align: left;
}

tfoot {
  border-top: 1px solid #999999;
}

tbody tr:nth-child(odd) {
  background-color: #dddddd;
}

caption {
  padding: 1em;
  font-style: italic;
  caption-side: bottom;
  letter-spacing: 1px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Tables)

## Table styling quick tips

Before moving on, we thought we'd provide you with a quick list of the most useful points illustrated above:

- Make your table markup as simple as possible, and keep things flexible.
- Use [table-layout: fixed](../web-css/Web-CSS-Reference-Properties-table-layout--46179f3004.md) to create a more predictable table layout that allows you to easily set column widths by setting [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) on their headings ([th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md)).
- Use [border-collapse: collapse](https://developer.mozilla.org/en-US/docs/Web/CSS/border-collapse) to make table elements borders collapse into each other, producing a neater and easier to control look.
- Use [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md), [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), and [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) to break up your table into logical chunks and provide extra places to apply CSS to, so it is easier to layer styles on top of one another if required.
- Use zebra striping to make alternative rows easier to read.
- Use [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) to line up your [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md) and [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) text, to make things neater and easier to follow.

## Summary

With styling tables now behind us, we need something else to occupy our time. The next article explores debugging CSS — how to solve problems such as layouts not looking like they should, or properties not applying when you think they should. This includes information on using browser DevTools to find solutions to your problems.

[MDN PreviousMenuNext — Learn_web_development/Core/Styling_basics/Test_your_skills/Images](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Tables)

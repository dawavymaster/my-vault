---
title: MDN — What is CSS?
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa82599ce9f4dafbc0fe935ede4f0835c3d2d59a774fb691963de468eaa68edb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1436
---

# MDN — What is CSS?

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [SVG](../glossary/Glossary-SVG--c3ad06a176.md) · [CSS grid layout](Learn_web_development-Core-CSS_layout-Grids--edaf7ad79c.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [CSS values and units](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/styling_basics/what_is_css/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/styling_basics/what_is_css/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN NextMenu — Learn_web_development/Core/Styling_basics/Getting_started](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS)

**[CSS](../glossary/Glossary-CSS--1deefa136a.md)** (Cascading Style Sheets) allows you to create great-looking web pages, but how does it work under the hood? This article explains what CSS is, what the basic syntax looks like, and how your browser applies CSS to HTML to style it.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        <a
          href="Learn_web_development-Getting_started-Environment_setup-Installin--1c1ca8c770.md"
          >Basic software installed</a
        >, basic knowledge of
        <a
          href="Learn_web_development-Getting_started-Environment_setup-Dealing_w--984cd23977.md"
          >working with files</a
        >, and HTML familiarity (study the
        <a href="Learn_web_development-Core-Structuring_content--5f44fc4322.md"
          >Structuring content with HTML</a
        > module.)
      </td>
    </tr>
    <tr>
      <th scope="row">Learning outcomes:</th>
      <td>
        <ul>
          <li>The purpose of CSS.</li>
          <li>That HTML has nothing to do with styling.</li>
          <li>The concept of default browser styles.</li>
          <li>What CSS code looks like.</li>
          <li>How CSS is applied to HTML.</li>
        <ul>
      </td>
    </tr>
  </tbody>
</table>

## Browser default styles

In the [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) module, we covered what HTML is and how it is used to mark up documents. These documents will be readable in a web browser. Headings will look larger than regular text, paragraphs break onto a new line and have space between them. Links are colored and underlined to distinguish them from the rest of the text.

What you are seeing are the browser's default styles — very basic styling that the browser applies to HTML to make sure that the page will be readable even if no explicit styling is specified by the author of the page. These styles are defined in default CSS stylesheets contained within the browser — they have nothing to do with HTML.

[Source image: The default styles used by a browser](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS/html-example.png)

The web would be a boring place if all websites looked like that. This is why you need to learn about CSS.

## What is CSS for?

Using CSS, you can control exactly how HTML elements look in the browser, presenting your documents to your users with whatever design and layout you like.

- A **document** is usually a text file structured using a markup language, most commonly [HTML](../glossary/Glossary-HTML--e5274ed210.md) (these are termed _HTML documents_). You may also come across documents written in other markup languages such as [SVG](../glossary/Glossary-SVG--c3ad06a176.md) or [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML). An HTML document contains a web page's content and specifies its structure.
- **Presenting** a document to a user means converting it into a form usable by your audience. [Browsers](https://developer.mozilla.org/en-US/docs/Glossary/browser) like [Firefox](https://developer.mozilla.org/en-US/docs/Glossary/Mozilla%20Firefox), [Chrome](https://developer.mozilla.org/en-US/docs/Glossary/Google%20Chrome), [Safari](https://developer.mozilla.org/en-US/docs/Glossary/Apple_Safari), and [Edge](https://developer.mozilla.org/en-US/docs/Glossary/Microsoft%20Edge) are designed to present documents visually, for example, on a computer screen, projector, mobile device, or printer. In a web context, this is generally referred to as _rendering_; we provided a simplified description of the process by which a web page is rendered in [How browsers load websites](Learn_web_development-Getting_started-Web_standards-How_browsers_--e5ee8ac4d1.md).

> [!NOTE]
> A browser is sometimes called a [user agent](https://developer.mozilla.org/en-US/docs/Glossary/User%20agent), which basically means a computer program that represents a person inside a computer system.

CSS can be used for many purposes related to the look and feel of your web page, for example:

- Text styling, including changing the [color](../web-css/Web-CSS-Reference-Values-color_value--d48afe8bad.md) and [size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) of headings and links.
- Creating layouts, such as [grid layouts](Learn_web_development-Core-CSS_layout-Grids--edaf7ad79c.md) or [multiple-column layouts](../web-css/Web-CSS-How_to-Layout_cookbook-Column_layouts--b93aabf083.md).
- Special effects such as [animation](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md).

The CSS language is organized into _modules_ that contain related functionality. For example, take a look at the MDN reference pages for the [Backgrounds and Borders](../web-css/Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module to find out what its purpose is and the properties and features it contains. In our module pages, you will also find links to _Specifications_ that define the technologies.

## CSS syntax basics

CSS is a rule-based language — you define rules by specifying groups of styles that should be applied to a particular element or groups of elements on your web page.

For example, you might decide to style the main heading on your page as large red text. The following code shows a very simple CSS rule that would achieve this:

```css
h1 {
  color: red;
  font-size: 2.5em;
}
```

- In the above example, the CSS rule opens with a [selector](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20Selector). This _selects_ the HTML elements that we are going to style. In this case, we are styling level one headings (`{{htmlelement("Heading_Elements", "&lt;h1>")}}`).
- We then include a set of curly braces (`{ }`) to create a **declaration block**.
- The declaration block contains one or more **declarations**, which take the form of **property** and **value** pairs. We specify the property (for example, `color` in the above example) before the colon, and we specify the value of the property after the colon (`red` is the value being set for the `color` property).
- This example contains two declarations, one for `color` and another for `font-size`.

Different CSS [properties](https://developer.mozilla.org/en-US/docs/Glossary/property/CSS) have different allowable values. In our example, we have the `color` property, which can take various [color values](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md). We also have the `font-size` property. This property can take various [size units](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) as a value.

A CSS stylesheet contains many such rules, written one after the other.

```css
h1 {
  color: red;
  font-size: 2.5em;
}

p {
  color: aqua;
  padding: 5px;
  background: midnightblue;
}
```

You will find that you quickly learn some values, whereas others you will need to look up. The individual property pages on MDN give you a quick way to look up properties and their values.

> [!NOTE]
> You can find links to all the CSS property pages (along with other CSS features) listed on the MDN [CSS reference](../web-css/Web-CSS-Reference--80e800cf7b.md). Alternatively, you should get used to searching for "mdn _css-feature-name_" in your favorite search engine whenever you need to find out more information about a CSS feature. For example, try searching for "mdn color" or "mdn font-size"!

## How is CSS applied to HTML?

As explained in [How browsers load websites](Learn_web_development-Getting_started-Web_standards-How_browsers_--e5ee8ac4d1.md), when you navigate to a web page, the browser first receives the HTML document containing the web page content and converts it to a **DOM tree**.

After that, any CSS rules found in the web page (either inserted directly in the HTML, or in referenced external `.css` files) are sorted into different "buckets", based on the different elements they will be applied to (as specified by their selectors). The CSS rules are then applied to the DOM tree, resulting in a **render tree**, which is then painted to the browser window.

Let's look at an example. First of all, we'll define an HTML snippet that the CSS could be applied to:

```html
<h1>CSS is great</h1>

<p>You can style text.</p>

<p>And create layouts and special effects.</p>
```

Now, our CSS, repeated from the previous section:

```css
h1 {
  color: red;
  font-size: 2.5em;
}

p {
  color: aqua;
  padding: 5px;
  background: midnightblue;
}
```

This CSS:

- Selects all `<h1>` elements on the page, coloring their text red and making them bigger than their default size. Since there is only one `<h1>` in our example HTML, only that element will get the styling.
- Selects all `<p>` elements on the page, giving them a custom text and background color and some spacing around the text. There are two `<p>` elements in our example HTML, and they both get the styling.

When the CSS is applied to the HTML, the rendered output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS)

## Play with some CSS

Try playing with the above example. To do so, press the "Play" button in the top-right corner to load it in our MDN Playground editor.

Do the following:

1. Add another paragraph of text below the two existing ones, and note how the second CSS rule is automatically applied to the new paragraph.
2. Add an `<h2>` subheading somewhere below the `<h1>`, maybe after one of the paragraphs.
3. Try giving the `<h2>` elements a different color by adding a new rule to the CSS. Make a copy of the `h1` rule, change the selector to `h2`, and change the `color` value from `red` to `purple`, for example.
4. If you are feeling adventurous, try looking up some new CSS properties and values in the MDN [CSS reference](../web-css/Web-CSS-Reference--80e800cf7b.md) to add to your rules!

For some additional practice with CSS basics, see [Write your first lines of CSS!](https://scrimba.com/learn-html-and-css-c0p/~0j?via=mdn) from Scrimba <sup>[_MDN learning partner_](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Learning_content#partner_links_and_embeds)</sup>. This scrim gives a useful rundown of basic CSS syntax, and provides an interactive challenge where you can get some more practice with writing CSS declarations.

## Summary

Now that you have some understanding of what CSS is and how it works, let's move on to giving you some practice with writing CSS yourself and explaining the syntax in more detail.

[MDN NextMenu — Learn_web_development/Core/Styling_basics/Getting_started](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS)

---
title: MDN — CSS Custom Highlight API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS_Custom_Highlight_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d21b484cdb29f81792929b0c60642d03d94087351f6159c3f3970ecbdfe526a1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 652
---

# MDN — CSS Custom Highlight API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Highlight](Web-API-Highlight--e905df009d.md) · [HighlightRegistry](Web-API-HighlightRegistry--c038f8c5b8.md) · [Range](Web-API-Range--ab92e795b9.md) · [CSS custom highlight API](../web-css/Web-CSS-Guides-Custom_highlight_API--4e3de5a51c.md) · [`::selection` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--selection--16da9fd676.md) · [`<mark>` HTML mark text element](../web-html/Web-HTML-Reference-Elements-mark--a3c626a1f4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Custom_Highlight_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_custom_highlight_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_custom_highlight_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.Highlight', 'api.HighlightRegistry', 'css.selectors.highlight']`
- spec-urls: `https://drafts.csswg.org/css-highlight-api-1/`

## Reference text

[MDN DefaultAPISidebar — CSS Custom Highlight API](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Custom_Highlight_API)

The CSS Custom Highlight API provides a mechanism for styling arbitrary text ranges on a document by using JavaScript to create the ranges, and CSS to style them.

## Concepts and usage

Styling text ranges on a webpage can be very useful. For example, text editing web apps highlight spelling or grammar errors, and code editors highlight syntax errors.

The CSS Custom Highlight API extends the concept of other highlight pseudo-elements such as [::selection](../web-css/Web-CSS-Reference-Selectors--selection--16da9fd676.md), [::spelling-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::spelling-error), [::grammar-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::grammar-error), and [::target-text](https://developer.mozilla.org/en-US/docs/Web/CSS/::target-text) by providing a way to create and style arbitrary [Range](Web-API-Range--ab92e795b9.md) objects, rather than being limited to browser-defined ranges.

Using the CSS Custom Highlight API, you can programmatically create text ranges and highlight them without affecting the DOM structure in the page.

There are four steps to style text ranges on a webpage using the CSS Custom Highlight API:

1. Creating [Range](Web-API-Range--ab92e795b9.md) objects.
2. Creating [Highlight](Web-API-Highlight--e905df009d.md) objects for these ranges.
3. Registering the highlights using the [HighlightRegistry](Web-API-HighlightRegistry--c038f8c5b8.md).
4. Styling the highlights using the [::highlight()](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight) pseudo-element.

### Create ranges

The first step is to define the text ranges that you want to style by creating [Range](Web-API-Range--ab92e795b9.md) objects in JavaScript. For example:

```js
const parentNode = document.getElementById("foo");

const range1 = new Range();
range1.setStart(parentNode, 10);
range1.setEnd(parentNode, 20);

const range2 = new Range();
range2.setStart(parentNode, 40);
range2.setEnd(parentNode, 60);
```

### Create highlights

The second step is to instantiate [Highlight](Web-API-Highlight--e905df009d.md) objects for your text ranges.

Multiple ranges can be associated to one highlight. If you want to highlight multiple pieces of text the same way, you need to create a single highlight and initialize it with the corresponding ranges.

```js
const highlight = new Highlight(range1, range2);
```

But you can also create as many highlights as you need. For example, if you are building a collaborative text editor where each user gets a different text color, then you can create one highlight per user, as seen in the code snippet below:

```js
const user1Highlight = new Highlight(user1Range1, user1Range2);
const user2Highlight = new Highlight(user2Range1, user2Range2, user2Range3);
```

Each highlight can be styled differently.

### Register highlights

Once highlights have been created, register them by using the [HighlightRegistry](Web-API-HighlightRegistry--c038f8c5b8.md) available as [CSS.highlights](https://developer.mozilla.org/en-US/docs/Web/API/CSS/highlights_static).

The registry is a [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)-like object used to register highlights by names, as seen below:

```js
CSS.highlights.set("user-1-highlight", user1Highlight);
CSS.highlights.set("user-2-highlight", user2Highlight);
```

In the above code snippet, the `user-1-highlight` and `user-2-highlight` strings are custom identifiers that can be used in CSS to apply styles to the registered highlights.

You can register as many highlights as you need in the registry, as well as remove highlights and clear the entire registry.

```js
// Remove a single highlight from the registry.
CSS.highlights.delete("user-1-highlight");

// Clear the registry.
CSS.highlights.clear();
```

### Style highlights

The final step is to style the registered highlights. This is done by using the [::highlight()](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight) pseudo-element. For example, to style the `user-1-highlight` highlight registered in the previous step:

```css
::highlight(user-1-highlight) {
  background-color: yellow;
  color: black;
}
```

### Accessibility

The custom highlights do not inherently provide semantic meaning in the document structure. The [type](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/type) attribute exposes semantics (such as spelling or grammar errors) to assistive technologies, but support may vary across platforms and the type used.

If compatibility with assistive technologies is a concern, consider using semantic HTML elements such as [mark](../web-html/Web-HTML-Reference-Elements-mark--a3c626a1f4.md) or providing additional accessible cues for highlights that communicate important information.

## Interfaces

- [Highlight](Web-API-Highlight--e905df009d.md)
  - : This interface is used to represent a collection of ranges to be styled on a document.
- [HighlightRegistry](Web-API-HighlightRegistry--c038f8c5b8.md)
  - : Accessible via [CSS.highlights](https://developer.mozilla.org/en-US/docs/Web/API/CSS/highlights_static), this [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)-like object is used to register highlights with custom identifiers.

## Examples

### Highlighting search results

This example shows how to use the CSS Custom Highlight API to highlight search results.

#### HTML

The HTML code snippet below defines a search field and an article with a few paragraphs of text:

```html
<label>Search within text <input id="query" type="text" /></label>
<article>
  <p>
    Maxime debitis hic, delectus perspiciatis laborum molestiae labore,
    deleniti, quam consequatur iure veniam alias voluptas nisi quo. Dolorem
    eaque alias, quo vel quas repudiandae architecto deserunt quidem, sapiente
    laudantium nulla.
  </p>
  <p>
    Maiores odit molestias, necessitatibus doloremque dolor illum reprehenderit
    provident nostrum laboriosam iste, tempore perferendis! Ab porro neque esse
    voluptas libero necessitatibus fugiat, ex, minus atque deserunt veniam
    molestiae tempora? Vitae.
  </p>
  <p>
    Dolorum facilis voluptate eaque eius similique ducimus dignissimos assumenda
    quos architecto. Doloremque deleniti non exercitationem rerum quam alias
    harum, nisi obcaecati corporis temporibus vero sapiente voluptatum est
    quibusdam id ipsa.
  </p>
</article>
```

#### JavaScript

JavaScript is used to listen to the `input` event on the search field. When the event is fired, the code locates matches for the input text in the article text. It then creates ranges for the matches, and uses the CSS Custom Highlight API to create and register a `search-results` highlight object:

```js
const query = document.getElementById("query");
const article = document.querySelector("article");

// Find all text nodes in the article. We'll search within
// these text nodes.
const treeWalker = document.createTreeWalker(article, NodeFilter.SHOW_TEXT);
const allTextNodes = [];
let currentNode = treeWalker.nextNode();
while (currentNode) {
  allTextNodes.push(currentNode);
  currentNode = treeWalker.nextNode();
}

// Listen to the input event to run the search.
query.addEventListener("input", () => {
  // If the CSS Custom Highlight API is not supported,
  // display a message and bail-out.
  if (!CSS.highlights) {
    article.textContent = "CSS Custom Highlight API not supported.";
    return;
  }

  // Clear the HighlightRegistry to remove the
  // previous search results.
  CSS.highlights.clear();

  // Clean-up the search query and bail-out if
  // if it's empty.
  const str = query.value.trim().toLowerCase();
  if (!str) {
    return;
  }

  // Iterate over all text nodes and find matches.
  const ranges = allTextNodes
    .map((el) => ({ el, text: el.textContent.toLowerCase() }))
    .map(({ text, el }) => {
      const indices = [];
      let startPos = 0;
      while (startPos < text.length) {
        const index = text.indexOf(str, startPos);
        if (index === -1) break;
        indices.push(index);
        startPos = index + str.length;
      }

      // Create a range object for each instance of
      // str we found in the text node.
      return indices.map((index) => {
        const range = new Range();
        range.setStart(el, index);
        range.setEnd(el, index + str.length);
        return range;
      });
    });

  // Create a Highlight object for the ranges.
  const searchResultsHighlight = new Highlight(...ranges.flat());

  // Register the Highlight object in the registry.
  CSS.highlights.set("search-results", searchResultsHighlight);
});
```

#### CSS

Finally, the `::highlight()` pseudo-element is used in CSS to style the highlights:

```css
::highlight(search-results) {
  background-color: #ff0066;
  color: white;
}
```

#### Result

The result is shown below. Type text within the search field to highlight matches in the article:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Custom_Highlight_API)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Custom_Highlight_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Custom_Highlight_API)

## See also

- HTML [`contentEditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute
- CSS [pseudo-elements](https://developer.mozilla.org/en-US/docs/Web/CSS/pseudo-elements)
- [CSS custom highlight API](../web-css/Web-CSS-Guides-Custom_highlight_API--4e3de5a51c.md) module
- [CSS Custom Highlight API: The Future of Highlighting Text Ranges on the Web](https://css-tricks.com/css-custom-highlight-api-early-look/) via CSS-Tricks (2022)

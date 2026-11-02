---
title: 'MDN — HighlightRegistry: highlightsFromPoint() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/highlightsFromPoint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2e02e7caeac27724aabed15148b95b7aac211c9cafa595084410c9984a2a9ddb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 881
---

# MDN — HighlightRegistry: highlightsFromPoint() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md) · [CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md) · [Element: keydown event](Web-API-Element-keydown_event--7523c4fd47.md) · [Highlight](Web-API-Highlight--e905df009d.md) · [HighlightRegistry](Web-API-HighlightRegistry--c038f8c5b8.md) · [Range](Web-API-Range--ab92e795b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/highlightsFromPoint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/highlightregistry/highlightsfrompoint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/highlightregistry/highlightsfrompoint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HighlightRegistry.highlightsFromPoint`

## Reference text

The **`highlightsFromPoint()`** method of the [HighlightRegistry](Web-API-HighlightRegistry--c038f8c5b8.md) interface returns an array of objects representing the custom highlights applied at a specific point within the viewport.

## Syntax

```js-nolint
highlightsFromPoint(x, y)
highlightsFromPoint(x, y, options)
```

### Parameters

- `x`
  - : The x-coordinate of the point within the viewport from which to return custom highlight information.
- `y`
  - : The y-coordinate of the point within the viewport from which to return custom highlight information.
- `options` *[optional]*
  - : An object containing options, which can include:
    - `shadowRoots`
      - : An array of [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) objects. Custom highlights that exist at the specified point inside shadow roots in the array will also be included in the return value, in addition to those present in the light DOM. By default, highlights inside shadow roots are not returned.

### Return value

An array of objects representing the custom highlights applied at the point in the viewport specified by the `x` and `y` parameters.

Each object contains the following properties:

- `highlight`
  - : A [Highlight](Web-API-Highlight--e905df009d.md) object representing the applied custom highlight.
- `ranges`
  - : An array of [AbstractRange](Web-API-AbstractRange--8f0fb9eb09.md) objects representing the ranges to which the custom highlight is applied.

If no custom highlights are applied at the specified point, or the specified point is outside the viewport, the method returns an empty array.

## Examples

### Retrieving custom highlights applied at the mouse pointer position

This example demonstrates how to use the `highlightsFromPoint()` method to return the content of all custom highlights located at the mouse pointer coordinates of a user's double-click.

In this example, multiple custom highlights can be created on a paragraph of text, and the highlights can overlap. When the user presses the <kbd>h</kbd> key after selecting some text, a new [Highlight](Web-API-Highlight--e905df009d.md) is named and registered. This example supports up to three custom highlights at a time. When the user double-clicks within the highlighted area, the content of all highlights at that point, if any, is displayed in the output area.

#### HTML

The markup includes a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element and a [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) element. The `<section>` serves as the output area where the content of the double-clicked highlights are displayed.

```html live-sample___highlights-from-point-example
<h1>highlightsFromPoint() demo</h1>
<h2>Highlightable content</h2>
<p class="highlightable-text">
  Select a portion of text, and then press the "h" key. The selected text gets a
  custom highlight, colored yellow, red, or blue, in that order. After the third
  highlight, each new one replaces the oldest, cycling through the colors in the
  same order. Next, double-click any highlighted text. The highlighted text will
  appear in the output. If multiple highlights overlap a section, you'll see
  multiple text sections in the output.
</p>
<h2>Text in double-clicked highlights</h2>
<section></section>
```

#### CSS

In the CSS, we define styling for three custom highlights named `highlight1`, `highlight2`, and `highlight3`. We target each custom highlight using the [::highlight()](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight) pseudo-element, making their backgrounds semi-transparent yellow, red, and blue, respectively. Where highlights overlap, the semi-transparent backgrounds combine to show a mixed color.

```css live-sample___highlights-from-point-example
::highlight(highlight1) {
  background-color: rgb(255 255 0 / 0.75);
}

::highlight(highlight2) {
  background-color: rgb(255 0 0 / 0.3);
}

::highlight(highlight3) {
  background-color: rgb(0 0 255 / 0.3);
}
```

```css hidden live-sample___highlights-from-point-example
* {
  box-sizing: border-box;
}

body {
  background-color: white;
  color: #333333;
  font:
    1em / 1.4 "Helvetica Neue",
    "Helvetica",
    "Arial",
    sans-serif;
  padding: 1em;
  max-width: 800px;
  margin: 0 auto;
}

section {
  display: flex;
  gap: 10px;
}

.highlightable-text,
article {
  padding: 10px;
  background-color: #eeeeee;
  border: 2px solid #dddddd;
  border-radius: 5px;
}
```

#### JavaScript

This example has two distinct areas of functionality. We first enable the creation of custom highlights when the user clicks the <kbd>h</kbd> key after selecting some text. We then enable writing the highlighted content to the page when the user double-clicks one or more custom highlights.

##### Creating and applying custom highlights

To create custom highlights, we start by grabbing references to the `<p>` element and its contained text node. We also create a variable called `highlightCount`, initially set to `1`, which is used to specify which custom highlight to apply later on.

```js live-sample___highlights-from-point-example
const pElem = document.querySelector(".highlightable-text");
const textNode = pElem.firstChild;
let highlightCount = 1;
```

When the user presses the <kbd>h</kbd> key after selecting some text, we need to register and name a new [Highlight](Web-API-Highlight--e905df009d.md) object, supporting up to three custom highlights at a time. To do this, we define a [`keydown`](Web-API-Element-keydown_event--7523c4fd47.md) event handler that applies a custom highlight to any selected text if <kbd>h</kbd> is pressed on the keyboard. Inside, we start by grabbing the selected text using [Window.getSelection()](Web-API-Window-getSelection--952de4a51e.md) and converting it to a [Range](Web-API-Range--ab92e795b9.md) using [Selection.getRangeAt()](https://developer.mozilla.org/en-US/docs/Web/API/Selection/getRangeAt).

We check that the `selectedRange` object's [`startContainer`](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange/startContainer) and [`endContainer`](https://developer.mozilla.org/en-US/docs/Web/API/AbstractRange/endContainer) are both equal to the paragraph `textNode`, to make sure we don't allow any cross-container highlights. If so, we set the custom `highlightName` we want to apply to the `selectedRange` using `highlight${highlightCount++}`. Since we are incrementing `highlightCount` but only have three highlights, when counter reaches `4` we set it back to `1`, effectively cycling through the available highlights in the order they are set.

Finally, for the `keydown` event handler, we create a new `highlight` object using the [Highlight()](https://developer.mozilla.org/en-US/docs/Web/API/Highlight/Highlight) constructor, passing it the `selectedRange` we created earlier. We then apply the chosen custom highlight referenced in `highlightName` to `highlight` using the [HighlightRegistry.set()](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/set) method.

```js live-sample___highlights-from-point-example
window.addEventListener("keydown", (event) => {
  if (event.key === "h") {
    const selection = window.getSelection();
    const selectedRange = selection.getRangeAt(0);
    if (
      selectedRange.startContainer === textNode &&
      selectedRange.endContainer === textNode
    ) {
      const highlightName = `highlight${highlightCount++}`;
      if (highlightCount === 4) {
        highlightCount = 1;
      }
      const highlight = new Highlight(selectedRange);
      CSS.highlights.set(highlightName, highlight);
    }
  }
});
```

##### Returning custom highlights from a point

Now that we can create and apply custom highlights, we can use the `highlightsFromPoint()` method to return the custom highlights applied at a specific point.

We grab a reference to our `<section>` element, then define a [`dblclick`](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event) event handler function to handle outputting the highlighted text at the mouse cursor position when the event fires. Inside the handler, we pass the current mouse coordinates into a `highlightsFromPoint()` call, clear the contents of the `<section>` element, then loop through each highlight in the `highlights` array.

For each `highlight`, we grab the first range in the [`ranges`](#ranges) array (there is only ever one range in each highlight, in this case), then get the exact highlighted string using [Range.toString()](https://developer.mozilla.org/en-US/docs/Web/API/Range/toString) and add it to the `<section>` element's `innerHTML`, inside an `<article>` element.

```js live-sample___highlights-from-point-example
const section = document.querySelector("section");

pElem.addEventListener("dblclick", (event) => {
  const highlights = CSS.highlights.highlightsFromPoint(
    event.clientX,
    event.clientY,
  );

  section.innerHTML = "";
  for (highlight of highlights) {
    const range = highlight.ranges[0];
    const textSelection = range.toString();
    section.innerHTML += `<article>${textSelection}</article>`;
  }
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/highlightsFromPoint)

To create a highlight, press <kbd>h</kbd> after selecting some text. You can create up to three highlights. Double-click on the highlights you created, preferably where they overlap, to write the content of the clicked highlights to the page.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/highlightsFromPoint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HighlightRegistry/highlightsFromPoint)

## See also

- [CSS Custom Highlight API](Web-API-CSS_Custom_Highlight_API--65cfd81756.md)
- [CSS custom highlight API](../web-css/Web-CSS-Guides-Custom_highlight_API--4e3de5a51c.md) module

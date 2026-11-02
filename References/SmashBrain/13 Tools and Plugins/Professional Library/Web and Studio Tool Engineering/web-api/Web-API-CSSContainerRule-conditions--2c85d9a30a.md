---
title: 'MDN — CSSContainerRule: conditions property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSContainerRule/conditions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 06fe2cd3855364cc54f91914c4b731257673be136b1d5640cc5549b5377e9283
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 436
---

# MDN — CSSContainerRule: conditions property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSContainerRule](Web-API-CSSContainerRule--bde2b8342a.md) · [CSSContainerRule: containerName property](Web-API-CSSContainerRule-containerName--4e941c0714.md) · [CSSContainerRule: containerQuery property](Web-API-CSSContainerRule-containerQuery--91aade57e3.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [HTMLStyleElement](Web-API-HTMLStyleElement--5cb618ea4a.md) · [CSS containment](../web-css/Web-CSS-Guides-Containment--7e7f415270.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSContainerRule/conditions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csscontainerrule/conditions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csscontainerrule/conditions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.CSSContainerRule.conditions`

## Reference text

The read-only **`conditions`** property of the [CSSContainerRule](Web-API-CSSContainerRule--bde2b8342a.md) interface represents an associated CSS [@container](../web-css/Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule as an array of objects, where each object represents a single container condition.

## Value

An array of objects where each object has the form:

```js
({ name: "<container-name>", query: "<container-query>" });
```

Either the `name` or `query` may be the empty string, but not both.

## Description

The **`conditions`** property represents an associated CSS [@container](../web-css/Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule as an array of objects.

Each object represents a container condition as a `name` string property and a `query` string property, either of which may be the empty string if not defined.
The `name` represents the name of a container, and the `query` string represents the set of feature tests that must be true for the particular container condition to match.

For example, given the following [@container](../web-css/Web-CSS-Reference-At-rules--container--a7e66e5148.md):

```css
@container sidebar (width >= 700px), (height >= 400px) {
  /* Styles */
}
```

The `conditions` would be an array like this:

```js
[
  { name: "sidebar", query: "(width >= 700px)" },
  { name: "", query: "(height >= 400px)" },
];
```

## Examples

See also [Examples](Web-API-CSSContainerRule--bde2b8342a.md) in `CSSContainerRule`.

### Basic usage

The example shows how multiple container conditions are represented in the `conditions` property.

Note that we've hidden the logging code, as it is not relevant.

```html hidden
<pre id="log"></pre>
```

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```css hidden
#log {
  height: 100px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### HTML

First, we define the HTML for a `card` contained within a `post`.
These are represented by two nested [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements.

```html
<div class="post">
  <div class="card">
    <h2>Card title</h2>
    <p>Card content</p>
  </div>
</div>
```

#### CSS

The CSS for the container element specifies the type of the container, and may also specify a name.
The card has a default font size, which is overridden when it is contained inside a `sidebar` `@container` when its width is greater than or equal to `700px`, or when it is inside a container named `other-name`.
Note that this condition is contrived to demonstrate how multiple conditions are represented (`other-name` doesn't actually do anything).

```html
<style id="example-styles">
  .post {
    container-type: inline-size;
    container-name: sidebar;
  }

  /* Default heading styles for the card title */
  .card h2 {
    font-size: 1em;
  }

  @container sidebar (width >= 700px), other-name {
    .card {
      font-size: 2em;
    }
  }
</style>
```

#### JavaScript

The code below gets the [HTMLStyleElement](Web-API-HTMLStyleElement--5cb618ea4a.md) associated with the example using its `id`, and then uses its `sheet` property to get the [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md).
From the `CSSStyleSheet` we get the set of `cssRules` added to the sheet.
Since we added the `@container` as the third rule above, we can access the associated `CSSContainerRule` using the third entry (index "2") in the `cssRules`.

```js
const exampleStylesheet = document.getElementById("example-styles").sheet;
const exampleRules = exampleStylesheet.cssRules;
const containerRule = exampleRules[2]; // a CSSContainerRule representing the container rule.
```

We then use the `containerRule` to log the value of the `conditions` property.

```js
if ("conditions" in CSSContainerRule.prototype) {
  log("CSSContainerRule.conditions:");
  containerRule.conditions.forEach((item) => {
    const jsonString = JSON.stringify(item);
    log(`  ${jsonString}`);
  });
} else {
  log("CSSContainerRule.conditions is not supported.");
}
```

> [!NOTE]
> On browsers that don't support `conditions`, you may be able to use [CSSContainerRule.containerName](Web-API-CSSContainerRule-containerName--4e941c0714.md) and [CSSContainerRule.containerQuery](Web-API-CSSContainerRule-containerQuery--91aade57e3.md), provided that the `@container` only specifies one container condition.
> For more information, see the [Feature testing](Web-API-CSSContainerRule--bde2b8342a.md) example in `CSSContainerRule`.

#### Results

The example output is shown below.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSContainerRule/conditions)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSContainerRule/conditions)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSContainerRule/conditions)

## See also

- CSS [container](../web-css/Web-CSS-Reference-Properties-container--bc8d4ea37b.md) shorthand property
- [CSS containment module](../web-css/Web-CSS-Guides-Containment--7e7f415270.md)
- [Container queries](../web-css/Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)
- [Using container size and style queries](../web-css/Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)

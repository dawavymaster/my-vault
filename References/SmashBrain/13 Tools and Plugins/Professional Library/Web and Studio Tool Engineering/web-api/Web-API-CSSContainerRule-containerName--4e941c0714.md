---
title: 'MDN — CSSContainerRule: containerName property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSContainerRule/containerName
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1c6d61e4b578ae0bb5ce6e93c5dfdc916f9388cc5fc08865c1b6d2a0dd356a99
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 703
---

# MDN — CSSContainerRule: containerName property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSContainerRule](Web-API-CSSContainerRule--bde2b8342a.md) · [CSSContainerRule: conditions property](Web-API-CSSContainerRule-conditions--2c85d9a30a.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [HTMLStyleElement](Web-API-HTMLStyleElement--5cb618ea4a.md) · [CSS containment](../web-css/Web-CSS-Guides-Containment--7e7f415270.md) · [CSS container queries](../web-css/Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSContainerRule/containerName) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csscontainerrule/containername/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csscontainerrule/containername/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.CSSContainerRule.containerName`

## Reference text

The read-only **`containerName`** property of the [CSSContainerRule](Web-API-CSSContainerRule--bde2b8342a.md) interface represents the name of the container condition for a container rule that only defines one container condition.
If there are multiple container conditions, the value is set to the empty string.

## Value

A string that contains the name of the container condition defined in a container rule, but only if it has just one container condition defined.

If no name is defined, or if the rule defines multiple container conditions, this is the empty string (`""`).

## Description

This property reflects the value of the name part of the container condition in a corresponding [@container](../web-css/Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule that has just one container condition.

For example, the value of `containerName` for the [@container](../web-css/Web-CSS-Reference-At-rules--container--a7e66e5148.md) below is `sidebar`:

```css
@container sidebar (width >= 700px) {
  /* Styles */
}
```

> [!NOTE]
> The `containerName` value has been superseded by [CSSContainerRule.conditions](Web-API-CSSContainerRule-conditions--2c85d9a30a.md), which should be used in supporting browsers.
> Browsers that do not support `conditions` cannot parse `@container` definitions with multiple container conditions.

## Examples

### Basic usage

The example below defines a [@container](../web-css/Web-CSS-Reference-At-rules--container--a7e66e5148.md) rule with a single container condition, and displays the properties of the associated [CSSContainerRule](Web-API-CSSContainerRule--bde2b8342a.md).
The CSS is very similar to that in the `@container` example [Creating named container contexts](../web-css/Web-CSS-Reference-At-rules--container--a7e66e5148.md).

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

The CSS for the container element specifies the type of the container along with a name.
The card has a default font size, which is overridden for the `@container` named `sidebar` if its `width` is greater than or equal to `700px`.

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

  @container sidebar (width >= 700px) {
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

We then use `containerRule` to log the name of the first container condition.
If the browser supports `CSSContainerRule.conditions`, we show the name and query from that as well.

```js
log(`CSSContainerRule.containerName: "${containerRule.containerName}"`);

if ("conditions" in CSSContainerRule.prototype) {
  log("CSSContainerRule.conditions:");
  containerRule.conditions.forEach((item) => {
    const jsonString = JSON.stringify(item);
    log(`  ${jsonString}`);
  });
}
```

#### Results

The example output is shown below.
The log section lists the name of the only container condition using `containerName`.
It also shows the name and query using the `conditions` property, if supported.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSContainerRule/containerName)

Note that the text in the card `<div>` should double in size as the container `width` reaches `700px`, and will halve again as the `width` goes back down below `700px`.

### Multiple container conditions

The example below is almost exactly the same as the previous example except that the CSS specifies multiple container conditions.

Note that we've hidden the HTML because it is the same as in the previous example.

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

```html hidden
<div class="post">
  <div class="card">
    <h2>Card title</h2>
    <p>Card content</p>
  </div>
</div>
```

#### CSS

The card has a default font size, which is overridden for the `@container` named `sidebar` if its `width` is greater than `700px` or if the container has the name `other-name`.
Note that this condition is contrived to demonstrate the effect of multiple conditions (it does not affect the behavior of the example).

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

The code is slightly different from the previous case because if multiple container conditions are not supported by the browser, the `containerRule` will be `undefined`.
We therefore only log the value of `containerName` if the browser supports multiple container conditions — it will be the empty string.

```js
if (!containerRule) {
  // Browser doesn't support multiple container conditions
  log(
    "No CSSContainerRule was created. This browser doesn't support @container with multiple conditions.",
  );
} else {
  log(`CSSContainerRule.containerName: "${containerRule.containerName}"`);
}

if ("conditions" in CSSContainerRule.prototype) {
  log("CSSContainerRule.conditions:");
  containerRule.conditions.forEach((item) => {
    const jsonString = JSON.stringify(item);
    log(`  ${jsonString}`);
  });
}
```

See [Feature testing](Web-API-CSSContainerRule--bde2b8342a.md) in `CSSContainerRule` for more information/examples.

#### Results

The example output is shown below.
Note that the rule doesn't exist at all if the browser doesn't support multiple container conditions.
If it does, then the value of `containerName` is the empty string.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSContainerRule/containerName)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSContainerRule/containerName)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSContainerRule/containerName)

## See also

- CSS [container](../web-css/Web-CSS-Reference-Properties-container--bc8d4ea37b.md) shorthand property
- [CSS containment module](../web-css/Web-CSS-Guides-Containment--7e7f415270.md)
- [Container queries](../web-css/Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)
- [Using container size and style queries](../web-css/Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)

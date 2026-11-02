---
title: 'MDN — Element: checkVisibility() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/checkVisibility
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 647c5df622971cf0cc6a8cd0986a90e87fc248223a63c7167346660289694757
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 657
---

# MDN — Element: checkVisibility() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [`content-visibility` CSS property](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) · [`display` CSS property](../web-css/Web-CSS-Reference-Properties-display--50b77cc262.md) · [`visibility` CSS property](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/checkVisibility) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/checkvisibility/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/checkvisibility/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.checkVisibility`

## Reference text

The **`checkVisibility()`** method of the [Element](Web-API-Element--269bf6482f.md) interface checks whether the element is potentially visible.

The method returns `false` in either of the following situations:

- The element doesn't have an associated box, for example because the CSS [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property is set to [`none`](../web-css/Web-CSS-Reference-Properties-display--50b77cc262.md) or [`contents`](../web-css/Web-CSS-Reference-Properties-display--50b77cc262.md).
- The element is not being rendered because the element or an ancestor element sets the [content-visibility](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property to [`hidden`](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md).

The optional parameter enables additional checks to test for other interpretations of what "visible" means.
For example, you can further check whether an element has an opacity of `0`, if the value of the element [visibility](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md) property makes it invisible, or if the element [content-visibility](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property has a value of [`auto`](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) and its rendering is currently being skipped.

Note that a return value of `true` does not guarantee the element is visible to the user, just that it may be visible.
Elements outside the viewport or occluded by other content may still return `true`.

## Syntax

```js-nolint
checkVisibility(options)
```

### Parameters

- `options` *[optional]*
  - : An object indicating additional checks to run.
    The possible options are:
    - `contentVisibilityAuto`
      - : `true` to check if the element [content-visibility](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property has (or inherits) the value [`auto`](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md), and it is currently skipping its rendering.
        `false` by default.
    - `opacityProperty`
      - : `true` to check if the element [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) property has (or inherits) a value of `0`.
        `false` by default.
    - `visibilityProperty`
      - : `true` to check if the element is invisible due to the value of its [visibility](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md) property.
        `false` by default.

        > [!NOTE]
        > Invisible elements include those that have [`visibility: hidden`](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md), and some element types that have [`visibility: collapse`](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md).

    - `checkOpacity`
      - : A historic alias for [`opacityProperty`](#opacityproperty).
    - `checkVisibilityCSS`
      - : A historic alias for [`visibilityProperty`](#visibilityproperty).

### Return value

`false` if any of the following conditions are met, otherwise `true`:

- The element doesn't have an associated box.
- The element [content-visibility](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property has (or inherits) a value of [`hidden`](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md).
- `opacityProperty` (or `checkOpacity`) is `true` and the element [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) property has (or inherits) a value of `0`.
- `visibilityProperty` (or `checkVisibilityCSS`) is `true` and the element is invisible due to the value of its [visibility](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md) property.
- `contentVisibilityAuto` is `true`, the [content-visibility](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property has (or inherits) a value of [`auto`](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md), and element rendering is being skipped.

## Examples

### Test checkVisibility() with varied CSS

The following example allows you to test how the result of `checkVisibility()` might change with different values for `display`, `content-visibility`, `visibility`, and `opacity` CSS properties.

#### HTML

The HTML defines a `<select>` element for the CSS properties that affect the results of `checkVisibility()`.
The first (default selected) values should result in `checkVisibility()` returning `true` when applied to an element, while the other values affect the visibility.

```html
<select id="css_display" name="css_display">
  <option value="block" selected>display: block</option>
  <option value="none">display: none</option>
  <option value="contents">display: contents</option>
</select>

<select id="css_content_visibility" name="css_content_visibility">
  <option value="visible" selected>content-visibility: visible</option>
  <option value="hidden">content-visibility: hidden</option>
  <option value="auto">content-visibility: auto</option>
</select>

<select id="css_opacity" name="css_opacity">
  <option value="1" selected>opacity: 1</option>
  <option value="0">opacity: 0</option>
</select>

<select id="css_visibility" name="css_visibility">
  <option value="visible" selected>visibility: visible</option>
  <option value="hidden">visibility: hidden</option>
  <option value="collapse">visibility: collapse</option>
</select>
```

Next we have a `<pre>` that is used to output the result of the `checkVisibility()` check when no options are passed in the parameter, and for each separate option value.
At the end we have the element that will be tested (to which we will apply the selected CSS property values).

```html
<pre id="output_result"></pre>
<div id="test_element">The element to be checked for visibility.</div>
```

#### CSS

The CSS just highlights the element to be tested.

```css
#test_element {
  border: solid;
  border-color: blue;
}
```

#### JavaScript

The code below gets each of the `<select>` elements.
The `updateCSS()` method is called on start and whenever the select elements change in order to apply the selected CSS to the target element,

```js
const displayCssSelect = document.getElementById("css_display");
const contentVisibilityCssSelect = document.getElementById(
  "css_content_visibility",
);
const displayCssOpacity = document.getElementById("css_opacity");
const displayCssVisibility = document.getElementById("css_visibility");

const outputResult = document.getElementById("output_result");
const elementToCheck = document.getElementById("test_element");

updateCSS();

const cssSelectors = document.querySelectorAll("select");
cssSelectors.forEach((select) => {
  select.addEventListener("change", (event) => {
    updateCSS();
  });
});

function updateCSS() {
  // Apply selected CSS properties to target element
  elementToCheck.style.display = displayCssSelect.value;
  elementToCheck.style.contentVisibility = contentVisibilityCssSelect.value;
  elementToCheck.style.opacity = displayCssOpacity.value;
  elementToCheck.style.visibility = displayCssVisibility.value;

  // Call checkVisibility() on element using default and each of options
  const defaultVisibilityCheck = elementToCheck.checkVisibility();
  const opacityVisibilityCheck = elementToCheck.checkVisibility({
    opacityProperty: true,
  });
  const cssVisibilityCheck = elementToCheck.checkVisibility({
    visibilityProperty: true,
  });
  const contentVisibilityAutoCheck = elementToCheck.checkVisibility({
    contentVisibilityAuto: true,
  });

  // Output the results of the tests
  outputResult.innerText = `Checks on element below (may be hidden):
- Result of checkVisibility(): ${defaultVisibilityCheck}
- Result of checkVisibility({opacityProperty: true}): ${opacityVisibilityCheck}
- Result of checkVisibility({visibilityProperty: true}): ${cssVisibilityCheck}
- Result of checkVisibility({contentVisibilityAuto: true}): ${contentVisibilityAutoCheck}`;
}
```

#### Result

The results are shown below.
If you change the selection the results will be applied to the test element (blue outline) and the results of the `checkVisibility()` for each setting should be displayed.
So for example, if you set the `opacity: 0` that test (only) should indicate `false`.
However if you set `display: none` then all tests should return `false`.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/checkVisibility)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/checkVisibility)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/checkVisibility)

---
title: MDN — Customizable select listboxes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select_listboxes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7467593d214c21685f5f3782da08d16b8c701ee3838342bb86de6e0a7047731f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1809
---

# MDN — Customizable select listboxes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Customizable select elements](Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [UI pseudo-classes](Learn_web_development-Extensions-Forms-UI_pseudo-classes--e698237db2.md) · [Element: input event](../web-api/Web-API-Element-input_event--250b05ab6d.md) · [HTMLElement: change event](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [HTMLSelectElement: selectedOptions property](../web-api/Web-API-HTMLSelectElement-selectedOptions--9fc4575ebc.md) · [`appearance` CSS property](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select_listboxes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/customizable_select_listboxes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/customizable_select_listboxes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Extensions/Forms/Customizable_select](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select_listboxes)

This article follows on from the previous one, and looks at how to style customizable listbox [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) elements.

One of the major advantages of customizable `<select>` listboxes over "classic" select listboxes is that you can fully style all parts of the control, and you can include a much wider variety of child elements inside them, which means greater flexibility in terms of design and functionality.

## Select listboxes vs dropdown selects

In the previous article we talked about "dropdown" `<select>` elements, which are controls that have a button that, when pressed, shows a dropdown picker from which you can select an option. These are specified using basic HTML such as `<select>`.

"Listbox" `<select>` elements by contrast are controls featuring a box that shows multiple options at once, from which you can select one or multiple options. You opt into rendering a "listbox" select by specifying the `multiple` attribute (to allow multiple selections) and/or a `size` value of more than `1`. For example, `<select multiple>` or `<select size="3">`.

The following live example illustrates the difference:

```html hidden live-sample___select-comparison
<p>
  <label for="pet-select">Select pet dropdown:</label><br />
  <select id="pet-select">
    <option value="cat">Cat</option>
    <option value="dog">Dog</option>
    <option value="chicken">Chicken</option>
    <option value="fish">Fish</option>
    <option value="Hamster">Hamster</option>
  </select>
</p>
<p>
  <label for="pet-select2">Select pets listbox:</label><br />
  <select id="pet-select2" multiple>
    <option value="cat">Cat</option>
    <option value="dog">Dog</option>
    <option value="chicken">Chicken</option>
    <option value="fish">Fish</option>
    <option value="hamster">Hamster</option>
  </select>
</p>
```

```css hidden live-sample___select-comparison
select,
::picker(select) {
  appearance: base-select;
}

form {
  display: flex;
  gap: 100px;
  justify-content: center;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select_listboxes)

> [!NOTE]
> The `multiple` attribute, as well as any `size` value greater than `1`, opts the `<select>` element into listbox mode.

### How do customizable listboxes compare to customizable dropdowns?

A customizable listbox `<select>` is easier to style than the dropdown variant:

- There is no dropdown picker, so you don't need to worry about styling it with the [::picker(select)](../web-css/Web-CSS-Reference-Selectors--picker--632a8466e4.md) pseudo-element or its [:open](../web-css/Web-CSS-Reference-Selectors--open--2f985f79c4.md) and closed states.
- You don't need to worry about styling the select button's icon using [::picker-icon](../web-css/Web-CSS-Reference-Selectors--picker-icon--64747071f7.md), or manipulating how the currently selected `<option>` is displayed inside the button using the [selectedcontent](../web-html/Web-HTML-Reference-Elements-selectedcontent--a2fcf6420d.md) element.
- There is only a single container involved; you don't need to worry about the position of the picker relative to the button.

## A basic customized listbox

Let's walk through a basic example to show how a customized listbox is implemented. The markup for this example looks like so:

```html live-sample___basic-listbox live-sample___expanding-listbox
<p>
  <label for="pet-select">Select pets:</label><br />
  <select id="pet-select" multiple>
    <option value="cat">Cat</option>
    <option value="dog">Dog</option>
    <option value="chicken">Chicken</option>
    <option value="fish">Fish</option>
    <option value="hamster">Hamster</option>
  </select>
</p>
```

There is nothing remarkable here. Note that we are rendering our listbox using `<select multiple>` rather than `<select size="3">`. The only difference is that we can select multiple options rather than a single option. The styling works in exactly the same way.

We begin our styling by opting the `<select>` into custom styling with an [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md) value of `base-select`:

```css hidden live-sample___basic-listbox live-sample___expanding-listbox live-sample___horizontal-listbox
* {
  box-sizing: border-box;
}

html {
  font-family: "Arial", sans-serif;
}
```

```css live-sample___basic-listbox live-sample___expanding-listbox live-sample___horizontal-listbox
select {
  appearance: base-select;
}
```

With that done, we can now style our [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) and [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements however we want.

Our basic styles look like this:

```css live-sample___basic-listbox live-sample___expanding-listbox live-sample___horizontal-listbox
select {
  border: 2px solid #dddddd;
  border-radius: 8px;
  background: #eeeeee;
  width: 200px;
  height: 130px;
}

option {
  background: #eeeeee;
  padding: 10px;
  height: 40px;
  outline: none;
}

option:nth-of-type(odd) {
  background: white;
}
```

Next, we set an [order](../web-css/Web-CSS-Reference-Properties-order--b618d756a5.md) value of `1` on the [::checkmark](../web-css/Web-CSS-Reference-Selectors--checkmark--484255a519.md) pseudo-element to make the checkmark for selected options appear on the right rather than the left, and set a custom checkmark icon using the [content](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) property.

```css live-sample___basic-listbox live-sample___expanding-listbox
option::checkmark {
  order: 1;
  margin-left: auto;
  content: "☑️";
}
```

Finally, we set a `bold` [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight) on [:checked](../web-css/Web-CSS-Reference-Selectors--checked--8db3775ace.md) options, and a custom [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) color for option [:hover](../web-css/Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) and [:focus](../web-css/Web-CSS-Reference-Selectors--focus--326e3930ee.md) states so that you always know which option you have hovered or focused.

```css live-sample___basic-listbox live-sample___expanding-listbox
option:checked {
  font-weight: bold;
}

option:hover,
option:focus {
  background: plum;
}
```

This example renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select_listboxes)

## Listbox style variations

Because customized listboxes are just standard HTML elements, you can style them however you want. In this section we show you a couple of variations on the previous example. They both use the same or similar markup; we've added a bit of extra CSS to significantly change the look and feel.

### Expanding listbox

In this example, we present the listbox at the [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) of a single option by default, hiding the [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) this creates, and adding a [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md) to smoothly animate the `<select>` height when its state changes. We also set an [interpolate-size](../web-css/Web-CSS-Reference-Properties-interpolate-size--bb359bfec0.md) value of `allow-keywords` to opt the browser in to animating between lengths and keywords.

```css live-sample___expanding-listbox
select {
  height: 44px;
  overflow: hidden;
  transition: 0.6s height;
  interpolate-size: allow-keywords;
}
```

We change the `height` to `fit-content` when the `<select>` is hovered or focused so that it expands to its full height. Note that when you tab into a customized select, the first `<option>` receives the focus rather than the `<select>` itself. As a result, we had to use `select:has(option:focus)` to select the `<select>` when an `<option>` is focused, rather than just `select:focus`.

```css live-sample___expanding-listbox
select:hover,
select:has(option:focus) {
  height: fit-content;
}
```

The example now renders like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select_listboxes)

### Horizontal listbox

In this example, we present the listbox options horizontally rather than vertically.

The HTML is the same as the previous examples, except that we've included an extra wrapper `<div>` to allow us to set a `width` on the `<select>` and then a different `width` on the wrapper so that all the `<option>` elements can be kept on one line and scrolled when the `<select>` becomes too narrow to fit them all.

```html live-sample___horizontal-listbox
<p>
  <label for="pet-select">Select pets:</label><br />
  <select id="pet-select" multiple>
    <div class="wrapper">
      <option value="cat">Cat</option>
      <option value="dog">Dog</option>
      <option value="chicken">Chicken</option>
      <option value="fish">Fish</option>
      <option value="hamster">Hamster</option>
      <option value="gerbil">Gerbil</option>
      <option value="guinea">Guinea pig</option>
    </div>
  </select>
</p>
```

In the CSS, we start by setting the containing [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element's [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) and [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) so that the demo will be centered horizontally in the viewport and take up most of the width. We then size the `<select>` to take up the full width of its parent and only be as tall as the `<option>` elements. The `.wrapper` `<div>` is given a [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) value of `flex`, causing the `<option>` elements to be laid out horizontally in a row; we then set its `width` so that it is always as wide as the `<option>` elements.

```css live-sample___horizontal-listbox
p {
  width: 90%;
  margin: 0 auto;
}

select {
  width: 100%;
  height: fit-content;
}

.wrapper {
  display: flex;
  width: fit-content;
}
```

Next, we give the `<option>` elements some extra padding to space them out horizontally, and a [position](../web-css/Web-CSS-Reference-Properties-position--eb23718820.md) value of relative so we can position their descendants relative to them.

```css live-sample___horizontal-listbox
option {
  padding: 10px 30px;
  position: relative;
}
```

Finally, we absolutely position the option checkmarks and give them a custom look.

```css live-sample___horizontal-listbox
option::checkmark {
  position: absolute;
  top: -2px;
  left: 2px;
  font-size: 1.5rem;
  color: red;
  text-shadow: 1px 1px 1px black;
}
```

```css hidden live-sample___horizontal-listbox
option:hover,
option:focus {
  background: plum;
}
```

Our second variation renders like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select_listboxes)

## A more complex listbox

In this section we'll walk through a more complex example, which provides a contact picker listbox with a built-in filter field and a link to access a (fictional) contact editing mode.

### HTML

In the markup, we include a heading and a wrapper [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md). Inside the wrapper, we include three more `<div>` elements that respectively contain a text [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) representing our filter field, a listbox [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), and a link. The `<select>` will be populated with [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements representing our contact choices via JavaScript.

```html live-sample___complex-listbox
<h2>Contact select</h2>
<div class="wrapper">
  <div class="filter">
    <input
      type="text"
      aria-label="Filter contacts"
      placeholder="Filter by name, e.g. amara" />
  </div>
  <div class="options">
    <select
      multiple
      name="contact-select"
      aria-label="Select contacts"></select>
  </div>
  <div class="edit">
    <a href="#">Edit contacts</a>
  </div>
</div>
```

### CSS

We start our CSS by opting the `<select>` element into custom styling, as before:

```css hidden live-sample___complex-listbox
* {
  box-sizing: border-box;
}

html {
  font-family: "Arial", sans-serif;
}
```

```css live-sample___complex-listbox
select {
  appearance: base-select;
}
```

Most of the styling is fairly rudimentary, but we'll run through it, pointing out anything significant along the way. First of all, we style the `.wrapper` `<div>`, giving it a fixed [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) that controls the horizontal sizing of the entire control.

```css live-sample___complex-listbox
.wrapper {
  border: 2px solid #dddddd;
  border-radius: 8px;
  background: #dddddd;
  width: 250px;
}
```

Next, we style the filter `<input>`, the `.options` `<div>` and the contained `<select>`, and the `.edit` `<div>` containing the link. Most notably, we give the `<select>` a fixed [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) and an [overflow-y](../web-css/Web-CSS-Reference-Properties-overflow-y--347f136cb2.md) value of `scroll` so that the contained `<option>` elements will scroll inside it.

```css live-sample___complex-listbox
.filter input {
  display: block;
  padding: 5px;
  border-radius: 5px;
  border: 1px solid #bbbbbb;
  width: 95%;
  margin: 8px auto;
}

.options {
  padding: 0 5px;
  background: #dddddd;
}

select {
  height: 200px;
  overflow-y: scroll;
  width: 100%;
  border: 1px solid #bbbbbb;
}

.edit {
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
}
```

We style our `<option>` elements in a similar manner to earlier examples, giving them zebra-striping, and clear `:hover` and `:focus` styles:

```css live-sample___complex-listbox
option {
  background: #eeeeee;
  padding: 10px;
}

option:nth-of-type(odd) {
  background: white;
}

option:checked {
  font-weight: bold;
}

option:hover,
option:focus {
  background: plum;
}
```

Our next step is to get rid of the default focus outline for the `<input>`, `<option>`, and `<a>` elements. We already provided alternative styling for the `<option>` elements in the previous code block; here, we provide more subtle alternatives for the `<input>` and `<a>` elements.

```css live-sample___complex-listbox
input,
option,
a {
  outline: none;
}

input:hover,
input:focus {
  border: 1px solid #999999;
  background: #eeeeff;
}

.edit a {
  color: #333333;
}

a:hover,
a:focus {
  outline: 2px dotted #666666;
}
```

Finally, we provide custom styling for the checkmarks of selected options via the `::checkmark` pseudo-element:

```css live-sample___complex-listbox
option::checkmark {
  order: 1;
  margin-left: auto;
  content: "☑️";
}
```

### JavaScript

The last addition our example needs is some JavaScript to power the option populating and filtering functionality.

In a real site you will probably pull in an up-to-date contacts list from a server, but in this case we've provided the data in a static `contacts` object (we've hidden most of the contacts for brevity). For each contact, we store a name and a boolean indicating if they were selected in the `<select>` element.

```js
const contacts = [
  { name: "Aisha Khan", selected: false },
  // …
];
```

```js hidden live-sample___complex-listbox
const contacts = [
  { name: "Aisha Khan", selected: false },
  { name: "Aisyah Rahman", selected: false },
  { name: "Amara Okafor", selected: false },
  { name: "Ananya Sharma", selected: false },
  { name: "Andrei Popescu", selected: false },
  { name: "Anh Nguyen", selected: false },
  { name: "Arjun Patel", selected: false },
  { name: "Arun Prasetyo", selected: false },
  { name: "Aya Nakamura", selected: false },
  { name: "Benjamin Brown", selected: false },
  { name: "Carlos Mendez", selected: false },
  { name: "Chloe Dubois", selected: false },
  { name: "Clara Fischer", selected: false },
  { name: "Daniel Kim", selected: false },
  { name: "Daniel Muller", selected: false },
  { name: "Diego Alvarez", selected: false },
  { name: "Ethan Williams", selected: false },
  { name: "Fatima Al-Farsi", selected: false },
  { name: "Freya Andersen", selected: false },
  { name: "Gabriel Costa", selected: false },
  { name: "Hannah Cohen", selected: false },
  { name: "Hiroshi Tanaka", selected: false },
  { name: "Isabella Martinez", selected: false },
  { name: "Jakub Novak", selected: false },
  { name: "Jonas Schmidt", selected: false },
  { name: "Kanya Chaiyaporn", selected: false },
  { name: "Kwame Mensah", selected: false },
  { name: "Leila Haddad", selected: false },
  { name: "Lena Gruber", selected: false },
  { name: "Liam O'Connor", selected: false },
  { name: "Liam Silva", selected: false },
  { name: "Lucas Silva", selected: false },
  { name: "Maria Santos", selected: false },
  { name: "Mariam Said", selected: false },
  { name: "Mateo Garcia", selected: false },
  { name: "Maya Chen", selected: false },
  { name: "Maya Nguyen", selected: false },
  { name: "Mohamed Salah", selected: false },
  { name: "Nadia Rahman", selected: false },
  { name: "Nathan Lee", selected: false },
  { name: "Nguyen Minh", selected: false },
  { name: "Noah Kim", selected: false },
  { name: "Oliver Smith", selected: false },
  { name: "Omar Hassan", selected: false },
  { name: "Ravi Reddy", selected: false },
  { name: "Samuel Johnson", selected: false },
  { name: "Sofia Rossi", selected: false },
  { name: "Thomas Anderson", selected: false },
  { name: "Valentina Ivanova", selected: false },
  { name: "Yusuf Demir", selected: false },
];
```

We start by grabbing references to our `.filter` `<input>` and `<select>` elements:

```js live-sample___complex-listbox
const filterInput = document.querySelector(".filter input");
const select = document.querySelector("select");
```

Next, we define a function called `populateOptions()`, which takes an array of objects as a parameter. Inside the function we first empty the contents of the `<select>` element. We then loop through the input array and create an `<option>` element for each object in the array, setting its `textContent` and `selected` properties to equal the object's `name` and `selected` properties. Each `<option>` element is appended to the DOM as a child of the `<select>`.

```js live-sample___complex-listbox
function populateOptions(array) {
  select.innerHTML = "";

  array.forEach((obj) => {
    const option = document.createElement("option");
    option.textContent = obj.name;
    option.selected = obj.selected;
    select.appendChild(option);
  });
}
```

Now we define another function, `filterOptions()`, which takes a filter string and an array of objects as parameters. We check if the string is equal to the empty string or one or more spaces by comparing the return value of its [trim()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/trim) method to `""`. If this returns `true`, we run the `populateOptions()` function, passing it the full array so that the `<select>` is populated with all `<option>` elements. If it returns `false`, we filter the input array using its [filter()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-filter--f1799c653f.md) method to include only objects whose `name` property [startsWith()](../web-javascript/Web-JavaScript-Reference-Global_Objects-String-startsWith--3c5a43f8c4.md) the `filter` string, then we pass the filtered array to the `populateOptions()` function so that the `<select>` is populated with a filtered set of `<option>` elements.

```js live-sample___complex-listbox
function filterOptions(filter, array) {
  if (filter.trim() === "") {
    populateOptions(array);
  } else {
    const filteredArray = array.filter((obj) =>
      obj.name.toLowerCase().startsWith(filter.toLowerCase()),
    );
    populateOptions(filteredArray);
  }
}
```

> [!NOTE]
> We convert both the object `name` and the `filter` string to lowercase using [toLowerCase()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toLowerCase) so that the filter matching is case-insensitive.

Next, we add an [input](../web-api/Web-API-Element-input_event--250b05ab6d.md) event listener to the `.filter` `<input>` element so that when its value is edited, it runs the `filterOptions()` function to filter the displayed `<option>` elements. We pass it the `<input>`'s current value as the filter string, and the `contacts` array as the input array.

```js live-sample___complex-listbox
filterInput.addEventListener("input", () => {
  filterOptions(filterInput.value, contacts);
});
```

The next bit of code adds a [change](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md) event listener to the `<select>` element so that every time an `<option>` is selected or deselected, the `selected` status of the objects in the `contacts` array is synchronized with the selected status of the currently displayed `<option>` objects. This is required because every time we apply a new filter to our `<select>` element, the displayed `<option>` elements are freshly generated from the `contacts` array, which includes their selected state. If we didn't do this, we would lose our selected options each time we changed the filter.

There is no way to detect exactly which `<option>` has been changed each time one is toggled, so we have solved the problem like this:

1. Get an array of all the currently displayed `<option>` values by creating an array from the [select.options](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/options) collection using [Array.from](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md), then mapping it using its [map()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md) method to replace each `<option>` in the array with its value.
2. Get an array of all the currently selected `<option>` values using the same methodology, except that this time we create the input array from the [select.selectedOptions](../web-api/Web-API-HTMLSelectElement-selectedOptions--9fc4575ebc.md) collection.
3. For each contact object in the `contacts` array, check whether the contact `name` property value is included in the `allCurrentValues` array using the [includes()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-includes--7ef95d791a.md) method. If not, ignore it, so that we don't end up toggling the selected status of the contacts that aren't even displayed. If so, set the contact `selected` property to the result of checking whether the `currentSelectedValues` array [includes()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-includes--7ef95d791a.md) the contact `name` — if this is the case, set the object property to `true`, or `false` otherwise.

```js live-sample___complex-listbox
select.addEventListener("change", () => {
  const allCurrentValues = Array.from(select.options).map(
    (option) => option.value,
  );
  const currentSelectedValues = Array.from(select.selectedOptions).map(
    (option) => option.value,
  );

  contacts.forEach((contact) => {
    if (allCurrentValues.includes(contact.name)) {
      contact.selected = currentSelectedValues.includes(contact.name);
    }
  });
});
```

Finally, we run the `populateOptions()` function, passing it the `contacts` array, so that on page load the full list of contacts is displayed.

```js live-sample___complex-listbox
populateOptions(contacts);
```

### Result

The example renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select_listboxes)

```css hidden live-sample___basic-listbox live-sample___expanding-listbox live-sample___horizontal-listbox live-sample___complex-listbox
@supports not (appearance: base-select) {
  body::before {
    content: "Your browser does not support `appearance: base-select`.";
    color: black;
    background-color: wheat;
    position: fixed;
    left: 0;
    right: 0;
    top: 40%;
    text-align: center;
    padding: 1rem 0;
    z-index: 1;
  }
}
```

## Next up

In the next article of this module, we will explore the different [UI pseudo-classes](Learn_web_development-Extensions-Forms-UI_pseudo-classes--e698237db2.md) available to us in modern browsers for styling forms in different states.

## See also

- [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md), [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md), [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md)
- [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md)
- [::checkmark](../web-css/Web-CSS-Reference-Selectors--checkmark--484255a519.md)
- [:checked](../web-css/Web-CSS-Reference-Selectors--checked--8db3775ace.md)
- [Customizable select elements](Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md)

[MDN PreviousMenuNext — Learn_web_development/Extensions/Forms/Customizable_select](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select_listboxes)

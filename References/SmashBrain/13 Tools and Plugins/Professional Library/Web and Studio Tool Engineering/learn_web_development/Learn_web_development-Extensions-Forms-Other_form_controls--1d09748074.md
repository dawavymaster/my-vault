---
title: MDN — Other form controls
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Other_form_controls
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 87aa8953f9238ce4c5152a93a002893e06efaf92193eafc54abbd29dfb9d9463
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2107
---

# MDN — Other form controls

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [Handling different text directions](Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md) · [Styling web forms](Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md) · [`resize` CSS property](../web-css/Web-CSS-Reference-Properties-resize--3ee7927915.md) · [`size` HTML attribute](../web-html/Web-HTML-Reference-Attributes-size--bbfb12b4a4.md) · [`<datalist>` HTML data list element](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Other_form_controls) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/other_form_controls/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/other_form_controls/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Extensions/Forms/HTML5_input_types](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Other_form_controls)

We now look at the functionality of non-`<input>` form elements in detail, from other control types such as drop-down lists and multi-line text fields, to other useful form features such as the [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) element (which we saw in action in the previous article), and progress bars.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        A basic
        <a href="Learn_web_development-Core-Structuring_content--5f44fc4322.md"
          >understanding of HTML</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>
        To understand the non-<code>&#x3C;input></code> form features, and how
        to implement them using HTML.
      </td>
    </tr>
  </tbody>
</table>

## Multi-line text fields

A multi-line text field is specified using a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element, rather than using the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element.

```html
<textarea cols="30" rows="8"></textarea>
```

This renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Other_form_controls)

The main difference between a `<textarea>` and a regular single-line text field is that users are allowed to include hard line breaks (i.e., pressing return) that will be included when the data is submitted.

`<textarea>` also takes a closing tag; any default text you want it to contain should be put between the opening and closing tags. In contrast, the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) is a [void element](https://developer.mozilla.org/en-US/docs/Glossary/void%20element) with no closing tag — any default value is put inside the [`value`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute.

Note that even though you can put anything inside a `<textarea>` element (including other HTML elements, CSS, and JavaScript), because of its nature, it is all rendered as if it was plain text content. (Using [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) on non-form controls provides an API for capturing HTML/"rich" content instead of plain text).

Visually, the text entered wraps and the form control is by default resizable. Most browsers provide a drag handle that you can drag to increase/decrease the size of the text area.

### Controlling multi-line rendering

[textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) accepts three attributes to control its rendering across several lines:

- [`cols`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
  - : Specifies the visible width (columns) of the text control, measured in average character widths. This is effectively the starting width, as it can be changed by resizing the `<textarea>`, and overridden using CSS. The default value if none is specified is 20.
- [`rows`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
  - : Specifies the number of visible text rows for the control. This is effectively the starting height, as it can be changed by resizing the `<textarea>`, and overridden using CSS. The default value if none is specified is 2.
- [`wrap`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
  - : Specifies how the control wraps text. The values are `soft` (the default value), which means the text submitted is not wrapped but the text rendered by the browser is wrapped; `hard` (the `cols` attribute must be specified when using this value), which means both the submitted and rendered texts are wrapped, and `off`, which stops wrapping.

### Controlling textarea resizability

The ability to resize a `<textarea>` is controlled with the CSS `resize` property. Its possible values are:

- `both`: The default — allows resizing horizontally and vertically.
- `horizontal`: Allows resizing only horizontally.
- `vertical`: Allows resizing only vertically.
- `none`: Allows no resizing.
- `block` and `inline`: Experimental values that allow resizing in the `block` or `inline` direction only (this varies depending on the directionality of your text; read [Handling different text directions](Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md) if you want to find out more.)

Play with the interactive example at the top of the [resize](../web-css/Web-CSS-Reference-Properties-resize--3ee7927915.md) reference page for a demonstration of how these work.

## Drop-down controls

Drop-down controls are a simple way to let users select from many options without taking up much space in the user interface. HTML has two types of drop-down controls: the **select box** and the **autocomplete box**. The interaction is the same in both the types of drop-down controls — after the control is activated, the browser displays a list of values the user can select from.

### Select box

A simple select box is created with a [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element with one or more [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements as its children, each of which specifies one of its possible values.

#### Basic example

```html
<select id="simple" name="simple">
  <option>Banana</option>
  <option selected>Cherry</option>
  <option>Lemon</option>
</select>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Other_form_controls)

If required, the default value for the select box can be set using the [`selected`](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) attribute on the desired [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) element — this option is then preselected when the page loads.

#### Using optgroup

The [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements can be nested inside [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md) elements to create visually associated groups of values:

```html
<select id="groups" name="groups">
  <optgroup label="fruits">
    <option>Banana</option>
    <option selected>Cherry</option>
    <option>Lemon</option>
  </optgroup>
  <optgroup label="vegetables">
    <option>Carrot</option>
    <option>Eggplant</option>
    <option>Potato</option>
  </optgroup>
</select>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Other_form_controls)

On the [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md) element, the value of the [`label`](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md) attribute is displayed before the values of the nested options. The browser usually sets them visually apart from the options (i.e., by being bolded and at a different nesting level) so they are less likely to be confused for actual options.

#### Using the value attribute

If an [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) element has an explicit `value` attribute set on it, that value is sent when the form is submitted with that option selected. If the `value` attribute is omitted, as with the examples above, the content of the [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) element is used as the value. So `value` attributes are not needed, but you might find a reason to want to send a shortened or different value to the server than what is visually shown in the select box.

For example:

```html
<select id="simple" name="simple">
  <option value="banana">Big, beautiful yellow banana</option>
  <option value="cherry">Succulent, juicy cherry</option>
  <option value="lemon">Sharp, powerful lemon</option>
</select>
```

By default, the height of the select box is enough to display a single value. The optional [`size`](../web-html/Web-HTML-Reference-Attributes-size--bbfb12b4a4.md) attribute provides control over how many options are visible when the select does not have focus.

### Multiple choice select box

By default, a select box lets a user select only one value. By adding the [`multiple`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) attribute to the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element, you can allow users to select several values. Users can select multiple values by using the default mechanism provided by the operating system (e.g., on the desktop, multiple values can be clicked while holding down <kbd>Cmd</kbd>/<kbd>Ctrl</kbd> keys).

```html
<select id="multi" name="multi" multiple size="3">
  <optgroup label="fruits">
    <option>Banana</option>
    <option selected>Cherry</option>
    <option>Lemon</option>
  </optgroup>
  <optgroup label="vegetables">
    <option>Carrot</option>
    <option>Eggplant</option>
    <option>Potato</option>
  </optgroup>
</select>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Other_form_controls)

> [!NOTE]
> In the case of multiple choice select boxes, you'll notice that the select box no longer displays the values as drop-down content — instead, all values are displayed at once in a list, with the optional [`size`](../web-html/Web-HTML-Reference-Attributes-size--bbfb12b4a4.md) attribute determining the height of the widget.

> [!NOTE]
> All browsers that support the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element also support the [`multiple`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) attribute.

### Autocomplete box

You can provide suggested, automatically-completed values for form widgets using the [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md) element with child [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements to specify the values to display. The `<datalist>` needs to be given an `id`.

The data list is then bound to an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element (e.g., a `text` or `email` input type) using the [`list`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, the value of which is the `id` of the data list to bind.

Once a data list is affiliated with a form widget, its options are used to auto-complete text entered by the user; typically, this is presented to the user as a drop-down box listing possible matches for what they've typed into the input.

#### Basic example

Let's look at an example.

```html
<label for="myFruit">What's your favorite fruit?</label>
<input type="text" name="myFruit" id="myFruit" list="mySuggestion" />
<datalist id="mySuggestion">
  <option>Apple</option>
  <option>Banana</option>
  <option>Blackberry</option>
  <option>Blueberry</option>
  <option>Lemon</option>
  <option>Lychee</option>
  <option>Peach</option>
  <option>Pear</option>
</datalist>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Other_form_controls)

#### Less obvious datalist uses

According to [the HTML specification](https://html.spec.whatwg.org/multipage/input.html#attr-input-list), the [`list`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute and the [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md) element can be used with any kind of widget requiring a user input. This leads to some uses of it that might seem a little non-obvious.

For example, in browsers that support `{{htmlelement("datalist")}}` on `range` input types, a small tick mark will be displayed above the range for each datalist `{{htmlelement("option")}}` value. You can see an implementation [example of this on the `<input type="range">` reference page](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md).

And browsers that support [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md)s and [`<input type="color">`](../web-html/Web-HTML-Reference-Elements-input-color--1d5881e49e.md) should display a customized palette of colors as the default, while still making the full color palette available.

In this case, different browsers behave differently from case to case, so consider such uses as progressive enhancement, and ensure they degrade gracefully.

## Other form features

There are a few other form features that are not as obvious as the ones we have already mentioned, but still useful in some situations, so we thought it would be worth giving them a brief mention.

### Meters and progress bars

Meters and progress bars (created using the [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) and [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) elements) are visual representations of numeric values.

#### Meter

A meter bar represents a fixed value in a range delimited by [`max`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) and [`min`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) values. This value is visually rendered as a bar, and to know how this bar looks, we compare the value to some other set values:

- The [`low`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) and [`high`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) values divide the range into the following three parts:
  - The lower part of the range is between the [`min`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) and [`low`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) values, inclusive.
  - The medium part of the range is between the [`low`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) and [`high`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) values, exclusive.
  - The higher part of the range is between the [`high`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) and [`max`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) values, inclusive.

- The [`optimum`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) value defines the optimum value for the [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) element. In conjunction with the [`low`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) and [`high`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) value, it defines which part of the range is preferred:
  - If the [`optimum`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) value is in the lower part of the range, the lower range is considered to be the preferred part, the medium range is considered to be the average part, and the higher range is considered to be the worst part.
  - If the [`optimum`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) value is in the medium part of the range, the lower range is considered to be an average part, the medium range is considered to be the preferred part, and the higher range is considered to be average as well.
  - If the [`optimum`](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) value is in the higher part of the range, the lower range is considered to be the worst part, the medium range is considered to be the average part and the higher range is considered to be the preferred part.

All browsers that implement the [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) element use those values to change the color of the meter bar:

- If the current value is in the preferred part of the range, the bar is green.
- If the current value is in the average part of the range, the bar is yellow.
- If the current value is in the worst part of the range, the bar is red.

Such a bar is created by using the [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) element. This is for implementing any kind of meter; for example, a bar showing the total space used on a disk, which turns red when it starts to get full.

```html
<meter min="0" max="100" value="75" low="33" high="66" optimum="0">75</meter>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Other_form_controls)

The content inside the [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md) element is a fallback for browsers that don't support the element and for assistive technologies to vocalize it.

#### Progress

A progress bar represents a value that changes over time up to a maximum value specified by the [`max`](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) attribute. Such a bar is created using a [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) element.

```html
<progress max="100" value="75">75/100</progress>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Other_form_controls)

This is for implementing anything requiring progress reporting, such as the percentage of total files downloaded, or the number of questions filled in on a questionnaire.

The content inside the [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) element is a fallback for browsers that don't support the element and for screen readers to vocalize it.

## Summary

As you'll have seen in the last few articles, there are many types of form controls. You don't need to remember all of these details at once, and can return to these articles as often as you like to check up on details.

Now that you have a grasp of the HTML behind the different available form controls, we'll take a look at [Styling them](Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md).

[MDN PreviousMenuNext — Learn_web_development/Extensions/Forms/HTML5_input_types](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Other_form_controls)

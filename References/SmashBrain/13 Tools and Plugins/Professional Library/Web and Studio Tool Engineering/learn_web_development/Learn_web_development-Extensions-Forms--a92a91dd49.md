---
title: MDN — Web forms
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b73ebc49a6374af78463b24c95b59dcaae349f204b1fe3e51ad2a2267bbce2b3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1157
---

# MDN — Web forms

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Dynamic scripting with JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [CSS styling basics](Learn_web_development-Core-Styling_basics--fe237d2fbc.md) · [Advanced form styling](Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md) · [Basic native form controls](Learn_web_development-Extensions-Forms-Basic_native_form_controls--7fdd31855d.md) · [Customizable select elements](Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module`

## Reference text

[MDN NextMenu — Learn_web_development/Extensions/Forms/Your_first_form](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms)

This module provides a series of articles that will help you master the essentials of web forms. Web forms are a very powerful tool for interacting with users — most commonly they are used for collecting data from users, or allowing them to control a user interface. However, for historical and technical reasons, it's not always obvious how to use them to their full potential. In the articles listed below, we'll cover all the essential aspects of Web forms including marking up their HTML structure, styling form controls, validating form data, and submitting data to the server.

## Prerequisites

Before starting this module, you should at least work through our [Introduction to HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md). At this point you should find the [Introductory tutorials](#introductory_tutorials) easy to understand, and also be able to make use of our [Basic native form controls](Learn_web_development-Extensions-Forms-Basic_native_form_controls--7fdd31855d.md) tutorial.

Mastering forms however requires more than just HTML knowledge — you also need to learn some specific techniques to style form controls, and some scripting knowledge is required to handle things like validation and creating custom form controls. Therefore, before you look at the other sections listed below we'd recommend that you go away and learn some [CSS](Learn_web_development-Core-Styling_basics--fe237d2fbc.md) and [JavaScript](Learn_web_development-Core-Scripting--fd7e44438f.md) first.

The above text is a good indicator as to why we've put web forms into its own standalone module, rather than trying to mix bits of it into the HTML, CSS, and JavaScript topic areas — form elements are more complex than most other HTML elements, and they also require a close marriage of related CSS and JavaScript techniques to get the most out of them.

> [!NOTE]
> If you are working on a computer, tablet, or another device where you can't create files, you can try running the code in an online editor such as [CodePen](https://codepen.io/) or [JSFiddle](https://jsfiddle.net/).

## Introductory tutorials

- [Your first form](Learn_web_development-Extensions-Forms-Your_first_form--9e46b7c0ea.md)
  - : The first article in our series provides your very first experience of creating a web form, including designing a simple form, implementing it using the right HTML elements, adding some very simple styling via CSS, and how data is sent to a server.
- [How to structure a web form](Learn_web_development-Extensions-Forms-How_to_structure_a_web_for--78bab7b535.md)
  - : With the basics out of the way, we now look in more detail at the elements used to provide structure and meaning to the different parts of a form.

## The different form controls

- [Basic native form controls](Learn_web_development-Extensions-Forms-Basic_native_form_controls--7fdd31855d.md)
  - : We start off this section by looking at the functionality of the original HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) types in detail, looking at what options are available to collect different types of data.
- [The HTML5 input types](Learn_web_development-Extensions-Forms-HTML5_input_types--a1aa37e7d9.md)
  - : Here we continue our deep dive into the `<input>` element, looking at the additional input types provided when HTML5 was released, and the various UI controls and data collection enhancements they provide. Additionally, we look at the [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) element.
- [Other form controls](Learn_web_development-Extensions-Forms-Other_form_controls--1d09748074.md)
  - : Next we take a look at all the non-`<input>` form controls and associated tools, such as [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), [meter](../web-html/Web-HTML-Reference-Elements-meter--b17168a103.md), and [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md).

## Form styling tutorials

- [Styling web forms](Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md)
  - : This article provides an introduction to styling forms with CSS, including all the basics you might need to know for basic styling tasks.
- [Advanced form styling](Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md)
  - : Here we look at some more advanced form styling techniques that need to be used when trying to deal with some of the more difficult-to-style form elements.
- [Customizable select elements](Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md)
  - : This article explains how to use dedicated, modern HTML and CSS features together to create fully-customized `<select>` elements. This includes having full control over styling the select button, drop-down picker, arrow icon, current selection checkmark, and each individual `<option>` element.
- [Customizable select listboxes](Learn_web_development-Extensions-Forms-Customizable_select_listbo--8bc5900bf5.md)
  - : This article follows on from the previous one, looking at how to style customizable listbox `<select>` elements.
- [UI pseudo-classes](Learn_web_development-Extensions-Forms-UI_pseudo-classes--e698237db2.md)
  - : An introduction to the UI pseudo-classes enabling HTML form controls to be targeted based on their current state.

## Validating and submitting form data

- [Client-side form validation](Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
  - : Sending data is not enough — we also need to make sure that the data users enter into forms is in the correct format to process it successfully, and that it won't break our applications. We also want to help our users to fill out our forms correctly and not get frustrated when trying to use our apps. Form validation helps us achieve these goals — this article tells you what you need to know.
- [Sending form data](Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md)
  - : This article looks at what happens when a user submits a form — where does the data go, and how do we handle it when it gets there? We also look at some of the security concerns associated with sending form data.

## Additional tutorials

The following articles aren't included in the learning pathway, but they'll prove interesting and useful when you've mastered the above techniques and want to know more.

- [How to build custom form controls](Learn_web_development-Extensions-Forms-How_to_build_custom_form_c--a240e4c175.md)
  - : You'll come across some cases where the native form widgets just don't provide what you need, e.g., because of styling or functionality. In such cases, you may need to build your own form widget out of raw HTML. This article explains how you'd do this and the considerations you need to be aware of when doing so, with a practical case study.
- [Sending forms through JavaScript](Learn_web_development-Extensions-Forms-Sending_forms_through_Java--5a18be903d.md)
  - : This article looks at ways to use a form to assemble an HTTP request and send it via custom JavaScript, rather than standard form submission. It also looks at why you'd want to do this, and the implications of doing so. (See also [Using FormData objects](../web-api/Web-API-XMLHttpRequest_API-Using_FormData_Objects--0ed3fab177.md).)
- [HTML forms in legacy browsers](Learn_web_development-Extensions-Forms-HTML_forms_in_legacy_brows--bdac03657d.md)
  - : This article provides tips and tricks to help ease the pain if, and when, you need to support legacy browsers with your HTML forms.
- [User input methods and controls](Learn_web_development-Extensions-Forms-User_input_methods--2ed4ef1d50.md)
  - : This article shows the different ways that users interact with forms and other web content, and provides recommendations for managing user input, real-world examples, and links to further information.

## See also

- [HTML forms element reference](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md)
- [HTML \<input> types reference](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [HTML attribute reference](../web-html/Web-HTML-Reference-Attributes--abac20c47e.md)

[MDN NextMenu — Learn_web_development/Extensions/Forms/Your_first_form](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms)

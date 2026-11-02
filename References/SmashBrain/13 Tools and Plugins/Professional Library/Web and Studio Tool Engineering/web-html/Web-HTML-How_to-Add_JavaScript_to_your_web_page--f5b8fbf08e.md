---
title: MDN — Add JavaScript to your web page
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/How_to/Add_JavaScript_to_your_web_page
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f0104f4dd94adf58570e7057b52901784cf05e9ab989dd09da76b5341c9b720b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 845
---

# MDN — Add JavaScript to your web page

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md) · [Creating links](../learn_web_development/Learn_web_development-Core-Structuring_content-Creating_links--9975a3db83.md) · [Lists](../learn_web_development/Learn_web_development-Core-Structuring_content-Lists--a495ee5743.md) · [Your first website](../learn_web_development/Learn_web_development-Getting_started-Your_first_website--6f77292e46.md) · [JavaScript: Adding interactivity](../learn_web_development/Learn_web_development-Getting_started-Your_first_website-Adding_i--9e33f946bd.md) · [What is a URL?](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/How_to/Add_JavaScript_to_your_web_page) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/how_to/add_javascript_to_your_web_page/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/how_to/add_javascript_to_your_web_page/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `how-to`

## Reference text

Take your webpages to the next level by harnessing JavaScript. Learn in this article how to trigger JavaScript right from your HTML documents.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        You need to be familiar with how to
        <a href="../learn_web_development/Learn_web_development-Getting_started-Your_first_website--6f77292e46.md"
          >create a basic HTML document</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>
        Learn how to trigger JavaScript in your HTML file, and learn the most
        important best practices for keeping JavaScript accessible.
      </td>
    </tr>
  </tbody>
</table>

## About JavaScript

[JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md) is a programming language mostly used client-side to make webpages interactive. You _can_ create amazing webpages without JavaScript, but JavaScript opens up a whole new level of possibilities.

> [!NOTE]
> In this article we're going over the HTML code you need to make JavaScript take effect. If you want to learn JavaScript itself, you can start with our [JavaScript basics](../learn_web_development/Learn_web_development-Getting_started-Your_first_website-Adding_i--9e33f946bd.md) article. If you already know something about JavaScript or if you have a background with other programming languages, we suggest you jump directly into our [JavaScript Guide](../web-javascript/Web-JavaScript-Guide--4706ca351b.md).

## How to trigger JavaScript from HTML

Within a browser, JavaScript doesn't do anything by itself. You run JavaScript from inside your HTML webpages. To call JavaScript code from within HTML, you need the [script](Web-HTML-Reference-Elements-script--95b9671d49.md) element. There are two ways to use `script`, depending on whether you're linking to an external script or embedding a script right in your webpage.

### Linking an external script

Usually, you'll be writing scripts in their own .js files. If you want to execute a .js script from your webpage, just use [script](Web-HTML-Reference-Elements-script--95b9671d49.md) with an `src` attribute pointing to the script file, using its [URL](../learn_web_development/Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md):

```html
<script src="path/to/my/script.js"></script>
```

### Writing JavaScript within HTML

You may also add JavaScript code between `<script>` tags rather than providing an `src` attribute.

```html
<script>
  console.log("Some code");
</script>
```

That's convenient when you just need a small bit of JavaScript, but if you keep JavaScript in separate files you'll find it easier to

- focus on your work
- write self-sufficient HTML
- write structured JavaScript applications

> [!NOTE]
> For both inline scripts and external scripts without the [`defer`](Web-HTML-Reference-Elements-script--95b9671d49.md) or [`async`](Web-HTML-Reference-Elements-script--95b9671d49.md) attributes, the script is executed immediately when the browser encounters the `<script>` element while parsing the HTML. This means that the script cannot access any HTML elements that appear later in the document. To access such elements, consider moving the script to the end of the document body (just before the closing `</body>` tag), or use the `defer` attribute on external scripts.

## Use scripting accessibly

Accessibility is a major issue in any software development. JavaScript can make your website more accessible if you use it wisely, or it can become a disaster if you use scripting without care. To make JavaScript work in your favor, it's worth knowing about certain best practices for adding JavaScript:

- **Make all content available as (structured) text.** Rely on HTML for your content as much as possible. For example, if you've implemented a nice JavaScript progress bar, make sure to supplement it with matching text percentages inside the HTML. Likewise, your drop-down menus should be structured as [unordered lists](../learn_web_development/Learn_web_development-Core-Structuring_content-Lists--a495ee5743.md) of [links](../learn_web_development/Learn_web_development-Core-Structuring_content-Creating_links--9975a3db83.md).
- **Make all functionality accessible from the keyboard.**
  - Let users Tab through all controls (e.g., links and form input) in a logical order.
  - If you use pointer events (like mouse events or touch events), duplicate the functionality with keyboard events.
  - Test your site using a keyboard only.

- **Don't set nor even guess time limits.** It takes extra time to navigate with the keyboard or hear content read out. You can hardly ever predict just how long it will take for users or browsers to complete a process (especially asynchronous actions such as loading resources).
- **Keep animations subtle and brief with no flashing.** Flashing is annoying and can [cause seizures](https://www.w3.org/TR/UNDERSTANDING-WCAG20/seizure-does-not-violate.html). Additionally, if an animation lasts more than a couple seconds, give the user a way to cancel it.
- **Let users initiate interactions.** That means, don't update content, redirect, or refresh automatically. Don't use carousels or display popups without warning.
- **Have a plan B for users without JavaScript.** People may have JavaScript turned off to improve speed and security, and users often face network issues that prevent loading scripts. Moreover, third-party scripts (ads, tracking scripts, browser extensions) might break your scripts.
  - At a minimum, leave a short message with [noscript](Web-HTML-Reference-Elements-noscript--18c4c531f6.md) like this: `<noscript>To use this site, please enable JavaScript.</noscript>`
  - Ideally, replicate the JavaScript functionality with HTML and server-side scripting when possible.
  - If you're only looking for simple visual effects, CSS can often get the job done even more intuitively.
  - _Since almost everybody **does** have JavaScript enabled, `<noscript>` is no excuse for writing inaccessible scripts._

## Learn more

- [script](Web-HTML-Reference-Elements-script--95b9671d49.md)
- [noscript](Web-HTML-Reference-Elements-noscript--18c4c531f6.md)
- [Writing JavaScript with Accessibility in Mind](https://www.sitepoint.com/writing-javascript-with-accessibility-in-mind/) by Manuel Matuzovic (2017)
- [Accessibility guidelines from W3C](https://w3c.github.io/wcag/guidelines/22/)

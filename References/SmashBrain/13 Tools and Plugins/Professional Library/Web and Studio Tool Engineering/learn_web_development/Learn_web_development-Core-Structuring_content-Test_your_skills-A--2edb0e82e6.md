---
title: 'MDN — Test your skills: Advanced HTML text'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Advanced_HTML_text
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 055d2b4f1b15c9ba4fddffec122ad0524de15e61dfdb3107ef778b02c89bebfc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 203
---

# MDN — Test your skills: Advanced HTML text

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Learn web development](Learn_web_development--c53438955b.md) · [Accessibility on the web](Learn_web_development-Core-Accessibility--7907b908f5.md) · [Advanced text features](Learn_web_development-Core-Structuring_content-Advanced_text_feat--db58b75a28.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Advanced_HTML_text) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/structuring_content/test_your_skills/advanced_html_text/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/structuring_content/test_your_skills/advanced_html_text/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-assessment`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Core/Structuring_content/Advanced_text_features](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Advanced_HTML_text)

The aim of this skill test is to help you assess whether you understand how to use [lesser-known HTML elements to mark up advanced semantic features](Learn_web_development-Core-Structuring_content-Advanced_text_feat--db58b75a28.md).

> [!NOTE]
> To get help, read our [Test your skills](Learn_web_development--c53438955b.md) usage guide. You can also reach out to us using one of our [communication channels](https://developer.mozilla.org/en-US/docs/MDN/Community/Communication_channels).

## Advanced text 1

In this task, we want you to add some semantics to the provided HTML.

To complete this task:

1. Turn the second paragraph into a block-level quote, and semantically indicate that the quote is taken from [Accessibility](Learn_web_development-Core-Accessibility--7907b908f5.md).
2. Semantically mark up "HTML" and "CSS" as acronyms, providing expansions as tooltips.
3. Use subscript and superscript to provide correct semantics for the chemical formulae and dates, and make them display correctly.
4. Semantically associate machine-readable dates with the dates in the text.

The starting point of the task looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Advanced_HTML_text)

Here's the underlying code for this starting point:

```html live-sample___advanced-text
<h1>Advanced text semantics</h1>

<p>Let's start with a quote:</p>

<p>
  HTML, Hypertext Markup Language is by default accessible, if used correctly.
</p>

<p>CSS can also be used to make web pages more, or less, accessible.</p>

<p>Chemical Formulae: H2O (Water), C2H6O (Ethanol).</p>

<p>
  Dates: December 25th 2019 (Christmas Day), November 2nd 2019 (Día de los
  Muertos).
</p>
```

```css hidden live-sample___advanced-text live-sample___advanced-text-solution
body {
  background-color: white;
  color: #333333;
  font:
    1em / 1.4 "Helvetica Neue",
    "Helvetica",
    "Arial",
    sans-serif;
  padding: 1em;
  margin: 0;
}

h1 {
  font-size: 2rem;
  margin: 0;
  color: purple;
}

p {
  margin: 0.5em 0;
}

abbr,
time {
  color: green;
}
```

The updated content should look like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Advanced_HTML_text)

<details>
<summary>Click here to show the solution</summary>

Your finished HTML should look like this:

```html live-sample___advanced-text-solution
<h1>Advanced text semantics</h1>

<p>Let's start with a quote:</p>

<blockquote cite="https://developer.mozilla.org/en-US/docs/Learn/Accessibility">
  <p>
    <abbr title="HyperText Markup Language">HTML</abbr>, Hypertext Markup
    Language is by default accessible, if used correctly.
  </p>
</blockquote>

<p>
  <abbr title="Cascading Style Sheets">CSS</abbr>, Cascading Style Sheets, can
  also be used to make web pages more, or less, accessible.
</p>

<p>
  Chemical Formulae: H<sub>2</sub>O (Water), C<sub>2</sub>H<sub>6</sub>O
  (Ethanol).
</p>

<p>
  Dates:
  <time datetime="2019-12-25">December 25<sup>th</sup> 2019</time>
  (Christmas Day),
  <time datetime="2019-11-02">November 2<sup>nd</sup> 2019</time> (Día de los
  Muertos).
</p>
```

</details>

[MDN PreviousMenuNext — Learn_web_development/Core/Structuring_content/Advanced_text_features](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Test_your_skills/Advanced_HTML_text)

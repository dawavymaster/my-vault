---
title: MDN — HTML cheatsheet for syntax and common tasks
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a486a2e581acbeb7340bdde06fcba3fef02d8d65c58b7aff6bfaded44259b8db
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1313
---

# MDN — HTML cheatsheet for syntax and common tasks

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [Structuring content with HTML](../learn_web_development/Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [HTML elements reference](Web-HTML-Reference-Elements--6f3a470c29.md) · [`<h1>–<h6>` HTML section heading elements](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<a>` HTML anchor element](Web-HTML-Reference-Elements-a--07936cb586.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/guides/cheatsheet/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/guides/cheatsheet/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

While using [HTML](../glossary/Glossary-HTML--e5274ed210.md) it can be very handy to have an easy way to remember how to use HTML tags properly and how to apply them. MDN provides you with extended [HTML reference documentation](Web-HTML-Reference-Elements--6f3a470c29.md) as well as a deep instructional [set of HTML guides](../learn_web_development/Learn_web_development-Core-Structuring_content--5f44fc4322.md). However, in many cases we just need some quick hints as we go. That's the whole purpose of the cheat sheet, to give you some quick accurate ready to use code snippets for common usages.

> [!NOTE]
> HTML tags must be used for their semantic value, not their appearance. It's always possible to totally change the look and feel of a given tag using [CSS](../glossary/Glossary-CSS--1deefa136a.md) so, when using HTML, take the time to focus on the meaning rather than the appearance.

## Inline elements

An "element" is a single part of a webpage. Some elements are large and hold smaller elements like containers. Some elements are small and are "nested" inside larger ones. By default, "inline elements" appear next to one another in a webpage. They take up only as much width as they need in a page and fit together horizontally like words in a sentence or books shelved side-by-side in a row. All inline elements can be placed within the `<body>` element.

<table class="standard-table">
  <caption>Inline elements: usage and examples</caption>
  <thead>
    <tr>
      <th scope="col">Usage</th>
      <th scope="col">Element</th>
      <th scope="col">Example</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>A link</td>
      <td>[a](Web-HTML-Reference-Elements-a--07936cb586.md)</td>
      <td id="a-example">
        <pre class="brush: html">
&#x3C;a href="https://example.org">
A link to example.org&#x3C;/a>.</pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>An image</td>
      <td>[img](Web-HTML-Reference-Elements-img--54b84efd38.md)</td>
      <td id="img-example">
        <pre class="brush: html">&#x3C;img src="https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet/beast.png" width="50" /></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>An inline container</td>
      <td>[span](Web-HTML-Reference-Elements-span--e51ef2d8e2.md)</td>
      <td id="span-example">
        <pre class="brush: html">
Used to group elements: for example,
to &#x3C;span style="color:blue">style
them&#x3C;/span>.</pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Emphasize text</td>
      <td>[em](Web-HTML-Reference-Elements-em--dea393b1c3.md)</td>
      <td id="em-example">
        <pre class="brush: html">&#x3C;em>I'm posh&#x3C;/em>.</pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Italic text</td>
      <td>[i](Web-HTML-Reference-Elements-i--9ee99add9f.md)</td>
      <td id="i-example">
        <pre class="brush: html">
Mark a phrase in &#x3C;i>italics&#x3C;/i>.</pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Bold text</td>
      <td>[b](Web-HTML-Reference-Elements-b--2011e44237.md)</td>
      <td id="b-example">
        <pre class="brush: html">Bold &#x3C;b>a word or phrase&#x3C;/b>.</pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Important text</td>
      <td>[strong](Web-HTML-Reference-Elements-strong--5d2550fe8b.md)</td>
      <td id="strong-example">
        <pre class="brush: html">&#x3C;strong>I'm important!&#x3C;/strong></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Highlight text</td>
      <td>[mark](Web-HTML-Reference-Elements-mark--a3c626a1f4.md)</td>
      <td id="mark-example">
        <pre class="brush: html">&#x3C;mark>Notice me!&#x3C;/mark></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Strikethrough text</td>
      <td>[s](Web-HTML-Reference-Elements-s--4b1b2d64f0.md)</td>
      <td id="s-example">
        <pre class="brush: html">&#x3C;s>I'm irrelevant.&#x3C;/s></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Subscript</td>
      <td>[sub](Web-HTML-Reference-Elements-sub--107e6b3ef8.md)</td>
      <td id="sub-example">
        <pre class="brush: html">H&#x3C;sub>2&#x3C;/sub>O</pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Small text</td>
      <td>[small](Web-HTML-Reference-Elements-small--afd7a1e5d5.md)</td>
      <td id="small-example">
        <pre class="brush: html">
Used to represent the &#x3C;small>small
print &#x3C;/small>of a document.</pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Address</td>
      <td>[address](Web-HTML-Reference-Elements-address--cc58e83935.md)</td>
      <td id="address-example">
        <pre class="brush: html">
&#x3C;address>Main street 67&#x3C;/address></pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Textual citation</td>
      <td>[cite](Web-HTML-Reference-Elements-cite--0d62321336.md)</td>
      <td id="cite-example">
        <pre class="brush: html">
For more monsters,
see &#x3C;cite>The Monster Book of Monsters&#x3C;/cite>.</pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Superscript</td>
      <td>[sup](Web-HTML-Reference-Elements-sup--00a10e9fd8.md)</td>
      <td id="sup-example">
        <pre class="brush: html">x&#x3C;sup>2&#x3C;/sup></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Inline quotation</td>
      <td>[q](Web-HTML-Reference-Elements-q--7e021ee412.md)</td>
      <td id="q-example">
        <pre class="brush: html">&#x3C;q>Me?&#x3C;/q>, she said.</pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>A line break</td>
      <td>[br](Web-HTML-Reference-Elements-br--35cca3ccf8.md)</td>
      <td id="br-example">
        <pre class="brush: html">Line 1&#x3C;br />Line 2</pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>A possible line break</td>
      <td>[wbr](Web-HTML-Reference-Elements-wbr--1562e44e71.md)</td>
      <td id="wbr-example">
        <pre class="brush: html">
&#x3C;div style="width: 200px">
  Llanfair&#x3C;wbr />pwllgwyngyll&#x3C;wbr />gogerychwyrndrobwllllantysiliogogogoch.
&#x3C;/div></pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Date</td>
      <td>[time](Web-HTML-Reference-Elements-time--7f69c771f9.md)</td>
      <td id="time-example">
        <pre class="brush: html">
Used to format the date. For example:
&#x3C;time datetime="2020-05-24">
published on 23-05-2020&#x3C;/time>.</pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Code format</td>
      <td>[code](Web-HTML-Reference-Elements-code--e62b37f4b3.md)</td>
      <td id="code-example">
        <pre class="brush: html">
This text is in normal format,
but &#x3C;code>this text is in code
format&#x3C;/code>.</pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Audio</td>
      <td>[audio](Web-HTML-Reference-Elements-audio--6720109902.md)</td>
      <td id="audio-example">
        <pre class="brush: html">
&#x3C;audio controls>
  &#x3C;source src="https://developer.mozilla.org/shared-assets/audio/t-rex-roar.mp3" type="audio/mpeg" />
&#x3C;/audio>
        </pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Video</td>
      <td>[video](Web-HTML-Reference-Elements-video--d2898f71cf.md)</td>
      <td id="video-example">
        <pre class="brush: html">
&#x3C;video controls width="250"
  src="https://developer.mozilla.org/shared-assets/videos/flower.webm" >
  &#x3C;a href="https://developer.mozilla.org/shared-assets/videos/flower.webm">Download WebM video&#x3C;/a>
&#x3C;/video></pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
  </tbody>
</table>

## Block elements

"Block elements," on the other hand, take up the entire width of a webpage. They also take up a full line of a webpage; they do not fit together side-by-side. Instead, they stack like paragraphs in an essay or toy blocks in a tower.

> [!NOTE]
> Because this cheat sheet is limited to a few elements representing specific structures or having special semantics, the [`div`](Web-HTML-Reference-Elements-div--54711d13fa.md) element is intentionally not included — because the `div` element doesn't represent anything and doesn't have any special semantics.

<table class="standard-table">
  <thead>
    <tr>
      <th scope="col">Usage</th>
      <th scope="col">Element</th>
      <th scope="col">Example</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>A simple paragraph</td>
      <td>[p](Web-HTML-Reference-Elements-p--efd25df974.md)</td>
      <td id="p-example">
        <pre class="brush: html">
&#x3C;p>I'm a paragraph&#x3C;/p>
&#x3C;p>I'm another paragraph&#x3C;/p></pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>An extended quotation</td>
      <td>[blockquote](Web-HTML-Reference-Elements-blockquote--506412081b.md)</td>
      <td id="blockquote-example">
        <pre class="brush: html">
They said:
&#x3C;blockquote>The blockquote element indicates
an extended quotation.&#x3C;/blockquote></pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Additional information</td>
      <td>[details](Web-HTML-Reference-Elements-details--dfab6d31e7.md)</td>
      <td id="details-example">
        <pre class="brush: html">
&#x3C;details>
  &#x3C;summary>HTML Cheat Sheet&#x3C;/summary>
  &#x3C;p>Inline elements&#x3C;/p>
  &#x3C;p>Block elements&#x3C;/p>
&#x3C;/details></pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>An unordered list</td>
      <td>[ul](Web-HTML-Reference-Elements-ul--e22f246f51.md)</td>
      <td id="ul-example">
        <pre class="brush: html">&#x3C;ul>
  &#x3C;li>I'm an item&#x3C;/li>
  &#x3C;li>I'm another item&#x3C;/li>
&#x3C;/ul></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>An ordered list</td>
      <td>[ol](Web-HTML-Reference-Elements-ol--d71f44885f.md)</td>
      <td id="ol-example">
        <pre class="brush: html">&#x3C;ol>
  &#x3C;li>I'm the first item&#x3C;/li>
  &#x3C;li>I'm the second item&#x3C;/li>
&#x3C;/ol></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>A definition list</td>
      <td>[dl](Web-HTML-Reference-Elements-dl--762f20a7df.md)</td>
      <td id="dl-example">
        <pre class="brush: html">&#x3C;dl>
  &#x3C;dt>A Term&#x3C;/dt>
  &#x3C;dd>Definition of a term&#x3C;/dd>
  &#x3C;dt>Another Term&#x3C;/dt>
  &#x3C;dd>Definition of another term&#x3C;/dd>
&#x3C;/dl></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>A horizontal rule</td>
      <td>[hr](Web-HTML-Reference-Elements-hr--77f78e7360.md)</td>
      <td id="hr-example">
        <pre class="brush: html">before&#x3C;hr />after</pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
    <tr>
      <td>Text Heading</td>
      <td>
        [&lt;h1&gt;-&lt;h6&gt;](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md)
      </td>
      <td id="h1-h6-example">
        <pre class="brush: html">
&#x3C;h1> This is Heading 1 &#x3C;/h1>
&#x3C;h2> This is Heading 2 &#x3C;/h2>
&#x3C;h3> This is Heading 3 &#x3C;/h3>
&#x3C;h4> This is Heading 4 &#x3C;/h4>
&#x3C;h5> This is Heading 5 &#x3C;/h5>
&#x3C;h6> This is Heading 6 &#x3C;/h6></pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Cheatsheet)
      </td>
    </tr>
  </tbody>
</table>

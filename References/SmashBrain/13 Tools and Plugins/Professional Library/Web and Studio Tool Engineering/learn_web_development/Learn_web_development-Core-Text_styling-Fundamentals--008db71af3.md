---
title: MDN — Fundamental text and font styling
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 13bed85ab141a99956ab98d5039a53fa9057e1de1b28ee6aceba28537310dd4d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 4056
---

# MDN — Fundamental text and font styling

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [Structuring content with HTML](Learn_web_development-Core-Structuring_content--5f44fc4322.md) · [CSS styling basics](Learn_web_development-Core-Styling_basics--fe237d2fbc.md) · [The box model](Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [CSS values and units](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) · [Web fonts](Learn_web_development-Core-Text_styling-Web_fonts--a6cb462abe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/text_styling/fundamentals/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/text_styling/fundamentals/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN NextMenu — Learn_web_development/Core/Text_styling/Styling_lists](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)

In this article we'll start you on your journey towards mastering text styling with [CSS](../glossary/Glossary-CSS--1deefa136a.md). Here we'll go through all the basic fundamentals of text/font styling in detail, including setting font weight, family and style, font shorthand, text alignment and other effects, and line and letter spacing.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        <a href="Learn_web_development-Core-Structuring_content--5f44fc4322.md"
          >Structuring content with HTML</a
        > and
        <a href="Learn_web_development-Core-Styling_basics--fe237d2fbc.md">CSS Styling basics</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Learning outcomes:</th>
      <td>
        <ul>
          <li>Understanding the concepts of font families, font stacks, and web-safe fonts.</li>
          <li>Setting font color, weight, size, and style.</li>
          <li>Setting text alignment, transform, and decoration.</li>
          <li>Setting line height.</li>
          <li>Knowing that there are several other font and text styling properties, and being encouraged to explore them.</li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

## What is involved in styling text in CSS?

Text inside an element is laid out inside the element's [content box](Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md). It starts at the top left of the content area (or the top right, in the case of RTL language content), and flows towards the end of the line. Once it reaches the end, it goes down to the next line and flows to the end again. This pattern repeats until all the content has been placed in the box. Text content effectively behaves like a series of inline elements, being laid out on lines adjacent to one another, and not creating line breaks until the end of the line is reached, or unless you force a line break manually using the [br](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md) element.

> [!NOTE]
> If the above paragraph leaves you feeling confused, then no matter — go back and review our [Box model](Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) article to brush up on the box model theory before carrying on.

The CSS properties used to style text generally fall into two categories, which we'll look at separately in this article:

- **Font styles**: Properties that affect a text's font, e.g., which font gets applied, its size, and whether it's bold, italic, etc.
- **Text layout styles**: Properties that affect the spacing and other layout features of the text, allowing manipulation of, for example, the space between lines and letters, and how the text is aligned within the content box.

> [!NOTE]
> Bear in mind that the text inside an element is all affected as one single entity. You can't select and style subsections of text unless you wrap them in an appropriate element (such as a [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) or [strong](../web-html/Web-HTML-Reference-Elements-strong--5d2550fe8b.md)), or use a text-specific pseudo-element like [::first-letter](../web-css/Web-CSS-Reference-Selectors--first-letter--b51f54cb53.md) (selects the first letter of an element's text), [::first-line](../web-css/Web-CSS-Reference-Selectors--first-line--ac44483be4.md) (selects the first line of an element's text), or [::selection](../web-css/Web-CSS-Reference-Selectors--selection--16da9fd676.md) (selects the text currently highlighted by the cursor).

## Fonts

Let's move straight on to look at properties for styling fonts. In this example, we'll apply some CSS properties to the following HTML sample:

```html live-sample___0unstyled live-sample___1color live-sample___2fonts live-sample___3font-style live-sample___4shadows live-sample___5text-align live-sample___6line-height live-sample___7letter-word-spacing
<h1>Tommy the cat</h1>

<p>Well I remember it as though it were a meal ago…</p>

<p>
  Said Tommy the Cat as he reeled back to clear whatever foreign matter may have
  nestled its way into his mighty throat. Many a fat alley rat had met its
  demise while staring point blank down the cavernous barrel of this awesome
  prowling machine. Truly a wonder of nature this urban predator — Tommy the cat
  had many a story to tell. But it was a rare occasion such as this that he did.
</p>
```

### Color

The [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property sets the color of the foreground content of the selected elements, which is usually the text, but can also include a couple of other things, such as an underline or overline placed on text using the [text-decoration](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) property.

`color` can accept any [CSS color unit](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md), for example:

```css live-sample___1color live-sample___2fonts live-sample___3font-style live-sample___4shadows live-sample___5text-align live-sample___6line-height live-sample___7letter-word-spacing
p {
  color: red;
}
```

This will cause the paragraphs to become red, rather than the standard browser default of black, like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)

### Font families

To set a different font for your text, you use the [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family) property — this allows you to specify a font (or list of fonts) for the browser to apply to the selected elements. The browser will only apply a font if it is available on the machine the website is being accessed on; if not, it will just use a browser [default font](#default_fonts). A simple example looks like so:

```css
p {
  font-family: "Arial";
}
```

This would make all paragraphs on a page adopt the Arial font, which is found on any computer.

> [!NOTE]
> Scrimba's [Web-safe fonts](https://scrimba.com/learn-html-and-css-c0p/~01r?via=mdn) <sup>[_MDN learning partner_](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Learning_content#partner_links_and_embeds)</sup> scrim provides an interactive guide to why fonts are important, web-safe fonts, and how to specify fonts in CSS — along with a challenge to test your knowledge.

#### Web safe fonts

Speaking of font availability, there are only a certain number of fonts that are generally available across all systems and can therefore be used without much worry. These are the so-called **web safe fonts**.

Most of the time, as web developers we want to have more specific control over the fonts used to display our text content. The problem is to find a way to know which font is available on the computer used to see our web pages. There is no way to know this in every case, but the web safe fonts are known to be available on nearly all instances of the most used operating systems (Windows, macOS, the most common Linux distributions, Android, and iOS).

The list of actual web safe fonts will change as operating systems evolve, but it's reasonable to consider the following fonts web safe, at least for now (many of them have been popularized thanks to the Microsoft _[Core fonts for the Web](https://en.wikipedia.org/wiki/Core_fonts_for_the_Web)_ initiative in the late 90s and early 2000s):

<table class="standard-table no-markdown">
  <thead>
    <tr>
      <th scope="col">Name</th>
      <th scope="col">Generic type</th>
      <th scope="col">Notes</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Arial</td>
      <td>sans-serif</td>
      <td>
        It's often considered best practice to also add <em>Helvetica</em> as a
        preferred alternative to <em>Arial</em> as, although their font faces
        are almost identical, <em>Helvetica</em> is considered to have a nicer
        shape, even if <em>Arial</em> is more broadly available.
      </td>
    </tr>
    <tr>
      <td>Courier New</td>
      <td>monospace</td>
      <td>
        Some OSes have an alternative (possibly older) version of the
        <em>Courier New</em> font called <em>Courier</em>. It's considered best
        practice to use both with <em>Courier New</em> as the preferred
        alternative.
      </td>
    </tr>
    <tr>
      <td>Georgia</td>
      <td>serif</td>
      <td></td>
    </tr>
    <tr>
      <td>Times New Roman</td>
      <td>serif</td>
      <td>
        Some OSes have an alternative (possibly older) version of the
        <em>Times New Roman</em> font called <em>Times</em>. It's considered
        best practice to use both with <em>Times New Roman</em> as the preferred
        alternative.
      </td>
    </tr>
    <tr>
      <td>Trebuchet MS</td>
      <td>sans-serif</td>
      <td>
        You should be careful with using this font — it isn't widely available
        on mobile OSes.
      </td>
    </tr>
    <tr>
      <td>Verdana</td>
      <td>sans-serif</td>
      <td></td>
    </tr>
  </tbody>
</table>

> [!NOTE]
> Among various resources, the [cssfontstack.com](https://www.cssfontstack.com/) website maintains a list of web safe fonts available on Windows and macOS operating systems, which can help you make your decision about what you consider safe for your usage.

> [!NOTE]
> There is a way to download a custom font along with a webpage, to allow you to customize your font usage in any way you want: **web fonts**. This is a little bit more complex, and we will discuss it in a [separate article](Learn_web_development-Core-Text_styling-Web_fonts--a6cb462abe.md) later on in the module.

#### Default fonts

CSS defines five generic names for fonts: `serif`, `sans-serif`, `monospace`, `cursive`, and `fantasy`. These are very generic and the exact font face used from these generic names can vary between each browser and each operating system that they are displayed on. It represents a _worst case scenario_ where the browser will try its best to provide a font that looks appropriate. `serif`, `sans-serif`, and `monospace` are quite predictable and should provide something reasonable. On the other hand, `cursive` and `fantasy` are less predictable and we recommend using them very carefully, testing as you go.

The five names are defined as follows:

<table class="standard-table no-markdown">
  <thead>
    <tr>
      <th scope="col">Term</th>
      <th scope="col">Definition</th>
      <th scope="col">Example</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>serif</code></td>
      <td>
        Fonts that have serifs (the flourishes and other small details you see
        at the ends of the strokes in some typefaces).
      </td>
      <td id="serif-example">
        <pre class="brush: html hidden">My big red elephant</pre>
        <pre class="brush: css hidden">
body {
  font-family: serif;
}</pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)
      </td>
    </tr>
    <tr>
      <td><code>sans-serif</code></td>
      <td>Fonts that don't have serifs.</td>
      <td id="sans-serif-example">
        <pre class="brush: html hidden">My big red elephant</pre>
        <pre class="brush: css hidden">
body {
  font-family: sans-serif;
}</pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)
      </td>
    </tr>
    <tr>
      <td><code>monospace</code></td>
      <td>
        Fonts where every character has the same width, typically used in code
        listings.
      </td>
      <td id="monospace-example">
        <pre class="brush: html hidden">My big red elephant</pre>
        <pre class="brush: css hidden">
body {
  font-family: monospace;
}</pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)
      </td>
    </tr>
    <tr>
      <td><code>cursive</code></td>
      <td>
        Fonts that are intended to emulate handwriting, with flowing, connected
        strokes.
      </td>
      <td id="cursive-example">
        <pre class="brush: html hidden">My big red elephant</pre>
        <pre class="brush: css hidden">
body {
  font-family: cursive;
}</pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)
      </td>
    </tr>
    <tr>
      <td><code>fantasy</code></td>
      <td>Fonts that are intended to be decorative.</td>
      <td id="fantasy-example">
        <pre class="brush: html hidden">My big red elephant</pre>
        <pre class="brush: css hidden">
body {
  font-family: fantasy;
}</pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)
      </td>
    </tr>
  </tbody>
</table>

#### Font stacks

Since you can't guarantee the availability of the fonts you want to use on your webpages (even a web font _could_ fail for some reason), you can supply a **font stack** so that the browser has multiple fonts it can choose from. This involves a `font-family` value consisting of multiple font names separated by commas, e.g.,

```css
p {
  font-family: "Trebuchet MS", "Verdana", sans-serif;
}
```

In such a case, the browser starts at the beginning of the list and looks to see if that font is available on the machine. If it is, it applies that font to the selected elements. If not, it moves on to the next font, and so on.

It is a good idea to provide a suitable generic font name at the end of the stack so that if none of the listed fonts are available, the browser can at least provide something approximately suitable. To emphasize this point, paragraphs are given the browser's default serif font if no other option is available — which is usually Times New Roman — this is no good for a sans-serif font!

> [!NOTE]
> While you can use font family names that contain a space, such as `Trebuchet MS`, without quoting the name, to avoid mistakes in escaping, it is recommended to quote font family names that contain white space, digits, or punctuation characters other than hyphens.

> [!WARNING]
> Any font family name which could be misinterpreted as a generic family name or a CSS-wide keyword must be quoted. While the font-family names can be included as a [custom-ident](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) or a [string](../web-css/Web-CSS-Reference-Values-string--e0166458c2.md), font family names that happen to be the same as a CSS-wide property value, like `initial`, or `inherit`, or CSS have the same name as one to the generic font family names, like `sans-serif` or `fantasy`, must be included as a quoted string. Otherwise, the font family name will be interpreted as being the equivalent CSS keyword or generic family name. When used as keywords, the generic font family names —`serif`, `sans-serif`, `monospace`, `cursive`, and `fantasy` — and the global CSS keywords MUST NOT be quoted, as strings are not interpreted as CSS keywords.

#### A font-family example

Let's add to our previous example, giving the paragraphs a sans-serif font:

```css live-sample___2fonts live-sample___3font-style live-sample___4shadows live-sample___5text-align live-sample___6line-height live-sample___7letter-word-spacing
p {
  color: red;
  font-family: "Helvetica", "Arial", sans-serif;
}
```

This gives us the following result:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)

### Font size

In our previous module's [CSS values and units](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) article, we reviewed length and size units. Font size (set with the [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) property) can take values measured in most of these units (and others, such as [percentages](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md)); however, the most common units you'll use to size text are:

- `px` (pixels): The number of pixels high you want the text to be. This is an absolute unit — it results in the same final computed value for the font on the page in pretty much any situation.
- `em`s: 1 `em` is equal to the font size set on the parent element of the current element we are styling (more specifically, the width of a capital letter M contained inside the parent element). This can become tricky to work out if you have a lot of nested elements with different font sizes set, but it is doable, as you'll see below. Why bother? It is quite natural once you get used to it, and you can use `em` to size everything, not just text. You can have an entire website sized using `em`, which makes maintenance easy.
- `rem`s: These work just like `em`, except that 1 `rem` is equal to the font size set on the root element of the document (i.e., [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md)), not the parent element. This makes doing the math to work out your font sizes much easier.

The `font-size` of an element is inherited from that element's parent element. This all starts with the root element of the entire document — [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) — the standard `font-size` of which is set to `16px` across browsers. Any paragraph (or another element that doesn't have a different size set by the browser) inside the root element will have a final size of `16px`. Other elements may have different default sizes. For example, an [h1](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) element has a size of `2em` set by default, so it will have a final size of `32px`.

Things become more tricky when you start altering the font size of nested elements. For example, if you had an [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md) element in your page, and set its `font-size` to 1.5 `em` (which would compute to 24 `px` final size), and then wanted the paragraphs inside the `<article>` elements to have a computed font size of 20 `px`, what `em` value would you use?

```html
<!-- document base font-size is 16px -->
<article>
  <!-- If my font-size is 1.5em -->
  <p>My paragraph</p>
  <!-- How do I compute to 20px font-size? -->
</article>
```

You would need to set its `em` value to 20/24, or 0.83333333 `em`. The math can be complicated, so you need to be careful about how you style things. It is best to use `rem` where you can to keep things simple, and avoid setting the `font-size` of container elements where possible.

### Font style, font weight, text transform, and text decoration

CSS provides four common properties to alter the visual weight/emphasis of text:

- [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style): Used to turn italic text on or off. Possible values are as follows (you'll rarely use this, unless you want to turn some italic styling off for some reason):
  - `normal`: Sets the text to the normal font (turns existing italics off).
  - `italic`: Sets the text to use the italic version of the font, if available; if not, it will simulate italics with oblique instead.
  - `oblique`: Sets the text to use a simulated version of an italic font, created by slanting the normal version.

- [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight): Sets how bold the text is. This has many values available in case you have many font variants available (such as _-light_, _-normal_, _-bold_, _-extrabold_, _-black_, etc.), but realistically you'll rarely use any of them except for `normal` and `bold`:
  - `normal`, `bold`: Normal and bold font weight.
  - `lighter`, `bolder`: Sets the current element's boldness to be one step lighter or heavier than its parent element's boldness.
  - `100` – `900`: Numeric boldness values that provide finer grained control than the above keywords, if needed.

- [text-transform](../web-css/Web-CSS-Reference-Properties-text-transform--7f83027f0e.md): Allows you to set your font to be transformed. Values include:
  - `none`: Prevents any transformation.
  - `uppercase`: Transforms all text to capitals.
  - `lowercase`: Transforms all text to lower case.
  - `capitalize`: Transforms all words to have the first letter capitalized.
  - `full-width`: Transforms all glyphs to be written inside a fixed-width square, similar to a monospace font, allowing aligning of, e.g., Latin characters along with Asian language glyphs (like Chinese, Japanese, Korean).

- [text-decoration](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md): Sets/unsets text decorations on fonts (you'll mainly use this to unset the default underline on links when styling them). Available values are:
  - `none`: Unsets any text decorations already present.
  - `underline`: Underlines the text.
  - `overline`: Gives the text an overline.
  - `line-through`: Puts a strikethrough over the text.

  You should note that [text-decoration](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) can accept multiple values at once if you want to add multiple decorations simultaneously, for example, `text-decoration: underline overline`. Also note that [text-decoration](../web-css/Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) is a shorthand property for [text-decoration-line](../web-css/Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md), [text-decoration-style](../web-css/Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md), and [text-decoration-color](../web-css/Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md). You can use combinations of these property values to create interesting effects, for example: `text-decoration: line-through red wavy`.

Let's look at adding a couple of these properties to our example:

```css live-sample___3font-style live-sample___4shadows live-sample___5text-align live-sample___6line-height live-sample___7letter-word-spacing
html {
  font-size: 10px;
}

h1 {
  font-size: 5rem;
  text-transform: capitalize;
}

h1 + p {
  font-weight: bold;
}

p {
  font-size: 1.5rem;
  color: red;
  font-family: "Helvetica", "Arial", sans-serif;
}
```

Our new result is like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)

### Text drop shadows

You can apply drop shadows to your text using the [text-shadow](../web-css/Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md) property. This takes up to four values, as shown in the example below:

```css
text-shadow: 4px 4px 5px red;
```

The four properties are as follows:

1. The horizontal offset of the shadow from the original text — this can take most available CSS [length and size units](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md), but you'll most commonly use `px`; positive values move the shadow right, and negative values left. This value has to be included.
2. The vertical offset of the shadow from the original text. This behaves similarly to the horizontal offset, except that it moves the shadow up/down, not left/right. This value has to be included.
3. The blur radius: a higher value means the shadow is dispersed more widely. If this value is not included, it defaults to 0, which means no blur. This can take most available CSS [length and size units](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md).
4. The base color of the shadow, which can take any [CSS color unit](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md). If not included, it defaults to [`currentColor`](../web-css/Web-CSS-Reference-Values-color_value--d48afe8bad.md), i.e., the shadow's color is taken from the element's [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property.

#### Multiple shadows

You can apply multiple shadows to the same text by including multiple shadow values separated by commas, for example:

```css live-sample___4shadows live-sample___5text-align live-sample___6line-height live-sample___7letter-word-spacing
h1 {
  text-shadow:
    1px 1px 1px red,
    2px 2px 1px red;
}
```

If we applied this to the [&lt;h1&gt;](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) element in our Tommy The Cat example, we'd end up with this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)

> [!NOTE]
> You can see more interesting examples of `text-shadow` usage in the Sitepoint article [Moonlighting with CSS text-shadow](https://www.sitepoint.com/moonlighting-css-text-shadow/).

## Text layout

With basic font properties out of the way, let's have a look at properties we can use to affect text layout.

### Text alignment

The [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) property is used to control how text is aligned within its containing content box. The available values are listed below. They work in pretty much the same way as they do in a regular word processor application:

- `left`: Left-justifies the text.
- `right`: Right-justifies the text.
- `center`: Centers the text.
- `justify`: Makes the text spread out, varying the gaps in between the words so that all lines of text are the same width. You need to use this carefully — it can look terrible, especially when applied to a paragraph with lots of long words in it. If you are going to use this, you should also think about using something else along with it, such as [hyphens](../web-css/Web-CSS-Reference-Properties-hyphens--589522cf6e.md), to break some of the longer words across lines.

If we applied `text-align: center;` to the [&lt;h1&gt;](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) in our example, we'd end up with this:

```css hidden live-sample___5text-align live-sample___6line-height live-sample___7letter-word-spacing
h1 {
  text-align: center;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)

### Line height

The [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) property sets the height of each line of text. This property can not only take most [length and size units](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md), but can also take a unitless value, which acts as a multiplier and is generally considered the best option. With a unitless value, the [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) gets multiplied and results in the `line-height`. Body text generally looks nicer and is easier to read when the lines are spaced apart. The recommended line height is around 1.5 – 2 (double spaced). To set our lines of text to 1.6 times the height of the font, we'd use:

```css live-sample___6line-height live-sample___7letter-word-spacing
p {
  line-height: 1.6;
}
```

Applying this to the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements in our example would give us this result:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)

### Letter and word spacing

The [letter-spacing](../web-css/Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md) and [word-spacing](../web-css/Web-CSS-Reference-Properties-word-spacing--59776ec869.md) properties allow you to set the spacing between letters and words in your text. You won't use these very often, but might find a use for them to obtain a specific look, or to improve the legibility of a particularly dense font. They can take most [length units](Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md).

To illustrate, we could apply some word- and letter-spacing to the first line of each [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element in our HTML sample with:

```css live-sample___7letter-word-spacing
p::first-line {
  letter-spacing: 4px;
  word-spacing: 4px;
}
```

This renders our HTML as:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)

### Other properties worth looking at

The above properties give you an idea of how to start styling text on a webpage, but there are many more properties you could use. We just wanted to cover the most important ones here. Once you've become used to using the above, you should also explore the following:

Font styles:

- [font-variant](../web-css/Web-CSS-Reference-Properties-font-variant--9504f1f345.md): Switch between small caps and normal font alternatives.
- [font-kerning](../web-css/Web-CSS-Reference-Properties-font-kerning--2f4da9f56b.md): Switch font kerning options on and off.
- [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings): Switch various [OpenType](https://en.wikipedia.org/wiki/OpenType) font features on and off.
- [font-variant-alternates](../web-css/Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md): Control the use of alternate glyphs for a given font-face.
- [font-variant-caps](../web-css/Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md): Control the use of alternate capital glyphs.
- [font-variant-east-asian](../web-css/Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md): Control the usage of alternate glyphs for East Asian scripts, like Japanese and Chinese.
- [font-variant-ligatures](../web-css/Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md): Control which ligatures and contextual forms are used in text.
- [font-variant-numeric](../web-css/Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md): Control the usage of alternate glyphs for numbers, fractions, and ordinal markers.
- [font-variant-position](../web-css/Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md): Control the usage of alternate glyphs of smaller sizes positioned as superscript or subscript.
- [font-size-adjust](../web-css/Web-CSS-Reference-Properties-font-size-adjust--fd95e51551.md): Adjust the visual size of the font independently of its actual font size.
- [font-stretch](https://developer.mozilla.org/en-US/docs/Web/CSS/font-stretch): Switch between possible alternative stretched versions of a given font.
- [text-underline-position](../web-css/Web-CSS-Reference-Properties-text-underline-position--8aab502cd2.md): Specify the position of underlines set using the `text-decoration-line` property `underline` value.
- [text-rendering](../web-css/Web-CSS-Reference-Properties-text-rendering--4298df587c.md): Try to perform some text rendering optimization.

Text layout styles:

- [text-indent](../web-css/Web-CSS-Reference-Properties-text-indent--8619154971.md): Specify how much horizontal space should be left before the beginning of the first line of the text content.
- [text-overflow](../web-css/Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md): Define how overflowed content that is not displayed is signaled to users.
- [white-space](../web-css/Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md): Define how whitespace and associated line breaks inside the element are handled.
- [word-break](../web-css/Web-CSS-Reference-Properties-word-break--45e6101ba1.md): Specify whether to break lines within words.
- [direction](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md): Define the text direction. (This depends on the language and usually it's better to let HTML handle that part as it is tied to the text content.)
- [hyphens](../web-css/Web-CSS-Reference-Properties-hyphens--589522cf6e.md): Switch on and off hyphenation for supported languages.
- [line-break](../web-css/Web-CSS-Reference-Properties-line-break--85a49a38dd.md): Relax or strengthen line breaking for Asian languages.
- [text-align-last](../web-css/Web-CSS-Reference-Properties-text-align-last--e0b2826560.md): Define how the last line of a block or a line, right before a forced line break, is aligned.
- [text-orientation](../web-css/Web-CSS-Reference-Properties-text-orientation--583f162597.md): Define the orientation of the text in a line.
- [overflow-wrap](../web-css/Web-CSS-Reference-Properties-overflow-wrap--018d7c483b.md): Specify whether or not the browser may break lines within words in order to prevent overflow.
- [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md): Define whether lines of text are laid out horizontally or vertically and the direction in which subsequent lines flow.

## Font shorthand

Many font properties can also be set through the shorthand property [font](../web-css/Web-CSS-Reference-Properties-font--e07e78ca0d.md). These are written in the following order: [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style), [font-variant](../web-css/Web-CSS-Reference-Properties-font-variant--9504f1f345.md), [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight), [font-stretch](https://developer.mozilla.org/en-US/docs/Web/CSS/font-stretch), [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md), [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md), and [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family).

Among all those properties, only `font-size` and `font-family` are required when using the `font` shorthand property.

A forward slash has to be put in between the [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) and [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) properties.

A full example would look like this:

```css
font:
  italic normal bold normal 3em/1.5 "Helvetica",
  "Arial",
  sans-serif;
```

## Playing with styling text

OK, it's your turn. For this task, we don't have any specific exercises for you to do. We'd just like you to have a good play with some font/text layout properties. See for yourself what you can come up with!

1. Click **"Play"** in the code block below to edit the example in the MDN Playground.
2. Add some declarations to the provided empty `p { }` rule to change the styling of the provided text. Be as creative as you want.

If you make a mistake, you can clear your work using the _Reset_ button in the MDN Playground. Refer to the previous sections in the article to find more information on the font and text styles you can set.

```html live-sample___fonts_text
<p>Some sample text for your delight</p>
```

```css-nolint live-sample___fonts_text
p {

}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)

## Summary

We hope you enjoyed playing with text in this article! The next article will provide you with all you need to know about styling HTML lists.

## See also

- [All about the CSS font-family property](https://explainers.dev/font-family/), explainers.dev
- [Web-safe fonts](https://scrimba.com/the-frontend-developer-career-path-c0j/~02b?via=mdn), Scrimba <sup>[_MDN learning partner_](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Learning_content#partner_links_and_embeds)</sup>

[MDN NextMenu — Learn_web_development/Core/Text_styling/Styling_lists](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Text_styling/Fundamentals)

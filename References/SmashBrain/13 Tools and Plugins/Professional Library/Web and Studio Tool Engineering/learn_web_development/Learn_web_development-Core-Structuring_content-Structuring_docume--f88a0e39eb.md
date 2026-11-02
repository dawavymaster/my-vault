---
title: MDN — Structuring documents
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Structuring_documents
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0f0d4d820066c3bb135d16a47e2459e155343d2385dea3cca3aaf51ca19b140e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2562
---

# MDN — Structuring documents

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md) · [SEO](../glossary/Glossary-SEO--6229f46bcc.md) · [Accessibility on the web](Learn_web_development-Core-Accessibility--7907b908f5.md) · [Basic HTML syntax](Learn_web_development-Core-Structuring_content-Basic_HTML_syntax--c9aebd792d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Structuring_documents) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/structuring_content/structuring_documents/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/structuring_content/structuring_documents/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `tutorial-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Core/Structuring_content/Marking_up_a_letter](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Structuring_documents)

In addition to defining individual parts of your page (such as "a paragraph" or "an image"), [HTML](../glossary/Glossary-HTML--e5274ed210.md) also boasts a number of block level elements used to define areas of your website such as "the header", "the navigation menu", or "the main content column". This article looks into how to plan a basic website structure, and write the HTML to represent this structure.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        Basic HTML familiarity, as covered in
        <a href="Learn_web_development-Core-Structuring_content-Basic_HTML_syntax--c9aebd792d.md"
          >Basic HTML Syntax</a
        >. Text-level semantics such as <a href="Learn_web_development-Core-Structuring_content-Headings_and_parag--91e0674571.md"
          >headings and paragraphs</a
        > and <a href="Learn_web_development-Core-Structuring_content-Lists--a495ee5743.md"
          >lists</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Learning outcomes:</th>
      <td>
        <ul>
          <li>The common HTML semantic structural elements, for example <code>&lt;main&gt;</code>, <code>&lt;section&gt;</code>, <code>&lt;article&gt;</code>, <code>&lt;header&gt;</code>, <code>&lt;nav&gt;</code>, and <code>&lt;footer&gt;</code>, and how to use them correctly.</li>
          <li>The need to use semantic elements in appropriate places, rather than just using <code>&lt;div&gt;</code> elements wherever a block-level container is required, and the benefits of this (such as improved accessibility).</li>
        </ul>
      </td>
    </tr>
  </tbody>
</table>

## Basic sections of a document

Webpages can and will look pretty different from one another, but they all tend to share similar standard components, unless the page is displaying a fullscreen video or game, is part of some kind of art project, or is just badly structured:

- header:
  - : Usually a big strip across the top with a big heading, logo, and perhaps a tagline. This usually stays the same from one page of a website to another.
- navigation bar:
  - : Links to the site's main sections; usually represented by menu buttons, links, or tabs. Like the header, this content usually remains consistent from one webpage to another — having inconsistent navigation on your website will just lead to confused, frustrated users. Many web designers consider the navigation bar to be part of the header rather than an individual component, but that's not a requirement; in fact, some also argue that having the two separate is better for [accessibility](Learn_web_development-Core-Accessibility--7907b908f5.md), as screen readers can read the two features better if they are separate.
- main content:
  - : A big area in the center that contains most of the unique content of a given webpage, for example, the video you want to watch, or the main story you're reading, or the map you want to view, or the news headlines, etc. This is the one part of the website that definitely will vary from page to page!
- sidebar:
  - : Some peripheral info, links, quotes, ads, etc. Usually, this is contextual to what is contained in the main content (for example on a news article page, the sidebar might contain the author's bio, or links to related articles) but there are also cases where you'll find some recurring elements like a secondary navigation system.
- footer:
  - : A strip across the bottom of the page that generally contains fine print, copyright notices, or contact info. It's a place to put common information (like the header) but usually, that information is not critical or secondary to the website itself. The footer is also sometimes used for [SEO](../glossary/Glossary-SEO--6229f46bcc.md) purposes, by providing links for quick access to popular content.

A "typical website" could be structured something like this:

[Source image: a simple website structure example featuring a main heading, navigation menu, main content, side bar, and footer.](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Structuring_documents/sample-website.png)

> [!NOTE]
> The image above illustrates the main sections of a document, which you can define with HTML. However, the _appearance_ of the page shown here — including the layout, colors, and fonts — is achieved by applying [CSS](Learn_web_development-Core-Styling_basics--fe237d2fbc.md) to the HTML.

## HTML for structuring content

The example shown above isn't pretty, but it is perfectly fine for illustrating a typical website layout example. Some websites have more columns, some are a lot more complex, but you get the idea. With the right CSS, you could use pretty much any elements to wrap around the different sections and get it looking how you wanted, but as discussed before, we need to respect semantics and **use the right element for the right job**.

This is because visuals don't tell the whole story. We use color and font size to draw sighted users' attention to the most useful parts of the content, like the navigation menu and related links, but what about visually impaired people for example, who might not find concepts like "pink" and "large font" very useful?

> [!NOTE]
> [Roughly 8% of men and 0.5% of women](https://www.color-blindness.com/) are colorblind; or, to put it another way, approximately 1 in every 12 men and 1 in every 200 women. Blind and visually impaired people represent roughly 4-5% of the world population (in 2015 there were [940 million people with some degree of vision loss](https://en.wikipedia.org/wiki/Visual_impairment), while the total population was [around 7.5 billion](https://en.wikipedia.org/wiki/World_human_population#/media/File:World_population_history.svg)).

In your HTML code, you can mark up sections of content based on their _functionality_ — you can use elements that represent the sections of content described above unambiguously, and assistive technologies like screen readers can recognize those elements and help with tasks like "find the main navigation", or "find the main content." As we mentioned earlier in the course, there are a number of [consequences of not using the right element structure and semantics for the right job](Learn_web_development-Core-Structuring_content-Headings_and_parag--91e0674571.md).

To implement such semantic mark up, HTML provides dedicated tags that you can use to represent such sections, for example:

- **header:** [header](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md).
- **navigation bar:** [nav](../web-html/Web-HTML-Reference-Elements-nav--d0fb363bf0.md).
- **main content:** [main](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md), with various content subsections represented by [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md), [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md), and [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements.
- **sidebar:** [aside](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md); often placed inside [main](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md).
- **footer:** [footer](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md).

### Exploring the code for our example

The example seen above is represented by the following code (you can also [find the code in our GitHub repository](https://github.com/mdn/learning-area/blob/main/html/introduction-to-html/document_and_website_structure/index.html), and [view the example live](https://mdn.github.io/learning-area/html/introduction-to-html/document_and_website_structure/)). We'd like you to look at the listing below to see what parts make up each section of the visual output.

```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width" />

    <title>My page title</title>
    <link
      href="https://fonts.googleapis.com/css?family=Open+Sans+Condensed:300|Sonsie+One"
      rel="stylesheet" />
    <link rel="stylesheet" href="style.css" />
  </head>

  <body>
    <!-- The main header used across all the pages of our website -->

    <header>
      <h1>Header</h1>
    </header>

    <nav>
      <ul>
        <li><a href="#">Home</a></li>
        <li><a href="#">Our team</a></li>
        <li><a href="#">Projects</a></li>
        <li><a href="#">Contact</a></li>
      </ul>

      <!-- A Search form: another common non-linear
           way to navigate through a site. -->

      <form>
        <input type="search" name="q" placeholder="Search query" />
        <input type="submit" value="Go!" />
      </form>
    </nav>

    <!-- Our page's main content -->
    <main>
      <!-- An article -->
      <article>
        <h2>Article heading</h2>

        <p>
          Lorem ipsum dolor sit amet, consectetur adipisicing elit. Donec a diam
          lectus. Set sit amet ipsum mauris. Maecenas congue ligula as quam
          viverra nec consectetur ant hendrerit. Donec et mollis dolor. Praesent
          et diam eget libero egestas mattis sit amet vitae augue. Nam tincidunt
          congue enim, ut porta lorem lacinia consectetur.
        </p>

        <section>
          <h3>Subsection</h3>

          <p>
            Donec ut librero sed accu vehicula ultricies a non tortor. Lorem
            ipsum dolor sit amet, consectetur adipisicing elit. Aenean ut
            gravida lorem. Ut turpis felis, pulvinar a semper sed, adipiscing id
            dolor.
          </p>

          <p>
            Pelientesque auctor nisi id magna consequat sagittis. Curabitur
            dapibus, enim sit amet elit pharetra tincidunt feugiat nist
            imperdiet. Ut convallis libero in urna ultrices accumsan. Donec sed
            odio eros.
          </p>
        </section>

        <section>
          <h3>Another subsection</h3>

          <p>
            Donec viverra mi quis quam pulvinar at malesuada arcu rhoncus. Cum
            soclis natoque penatibus et manis dis parturient montes, nascetur
            ridiculus mus. In rutrum accumsan ultricies. Mauris vitae nisi at
            sem facilisis semper ac in est.
          </p>

          <p>
            Vivamus fermentum semper porta. Nunc diam velit, adipscing ut
            tristique vitae sagittis vel odio. Maecenas convallis ullamcorper
            ultricied. Curabitur ornare, ligula semper consectetur sagittis,
            nisi diam iaculis velit, is fringille sem nunc vet mi.
          </p>
        </section>
      </article>

      <!-- the aside content can also be nested within the main content -->
      <aside>
        <h2>Related</h2>

        <ul>
          <li><a href="#">Oh I do like to be beside the seaside</a></li>
          <li><a href="#">Oh I do like to be beside the sea</a></li>
          <li><a href="#">Although in the North of England</a></li>
          <li><a href="#">It never stops raining</a></li>
          <li><a href="#">Oh well…</a></li>
        </ul>
      </aside>
    </main>

    <!-- The footer that is used across all the pages of our website -->

    <footer>
      <p>©Copyright 2050 by nobody. All rights reversed.</p>
    </footer>
  </body>
</html>
```

Take some time to look over the code and understand it — the comments inside the code should also help you to understand it. We aren't asking you to do much else in this article, because the key to understanding document layout is writing a sound HTML structure, and then laying it out with CSS. We'll wait for this until you start to study CSS layout as part of the CSS topic.

## HTML layout elements in more detail

It's good to understand the overall meaning of all the HTML sectioning elements in detail — this is something you'll work on gradually as you start to get more experience with web development. You can find a lot of detail by reading our [HTML element reference](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md). For now, these are the main definitions that you should try to understand:

- [main](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md) is for content _unique to this page._ Use `<main>` only _once_ per page, and put it directly inside [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md). Ideally this shouldn't be nested within other elements.
- [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md) encloses a block of related content that makes sense on its own without the rest of the page (for example, a single blog post).
- [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) is similar to `<article>`, but it is more for grouping together a single part of the page that constitutes one single piece of functionality (like a mini map, or a set of article headlines and summaries), or a theme. It's considered best practice to begin each section with a [heading](Learn_web_development-Core-Structuring_content-Headings_and_parag--91e0674571.md); also note that you can break `<article>`s up into different `<section>`s, or `<section>`s up into different `<article>`s, depending on the context.
- [aside](../web-html/Web-HTML-Reference-Elements-aside--187f1b8086.md) contains content that is not directly related to the main content but can provide additional information indirectly related to it (glossary entries, author biography, related links, etc.).
- [header](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md) represents a group of introductory content. If it is a child of [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) it defines the global header of a webpage, but if it's a child of an [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md) or [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) it defines a specific header for that section (try not to confuse this with [titles and headings](Learn_web_development-Core-Structuring_content-Webpage_metadata--974c723f31.md)).
- [nav](../web-html/Web-HTML-Reference-Elements-nav--d0fb363bf0.md) contains the main navigation functionality for the page. Secondary links, etc., would not go in the navigation.
- [footer](../web-html/Web-HTML-Reference-Elements-footer--d78e1b741e.md) represents a group of end content for a page.

Each of the aforementioned elements can be clicked on to read the corresponding article in the "HTML element reference" section, providing more detail about each one.

### Non-semantic wrappers

Sometimes you'll come across a situation where you can't find an ideal semantic element to group some items together or wrap some content. Sometimes you might want to just group a set of elements together to affect them all as a single entity with some [CSS](../glossary/Glossary-CSS--1deefa136a.md) or [JavaScript](../glossary/Glossary-JavaScript--f7bd363848.md). For cases like these, HTML provides the [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) and [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements. You should use these preferably with a suitable [`class`](../web-html/Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md) attribute, to provide some kind of label for them so they can be easily targeted.

[span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) is an inline non-semantic element, which you should only use if you can't think of a better semantic text element to wrap your content, or don't want to add any specific meaning. For example:

```html
<p>
  The King walked drunkenly back to his room at 01:00, the beer doing nothing to
  aid him as he staggered through the door.
  <span class="editor-note">
    [Editor's note: At this point in the play, the lights should be down low].
  </span>
</p>
```

In this case, the editor's note is supposed to merely provide extra direction for the director of the play; it is not supposed to have extra semantic meaning. For sighted users, CSS would perhaps be used to distance the note slightly from the main text.

[div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) is a block level non-semantic element, which you should only use if you can't think of a better semantic block element to use, or don't want to add any specific meaning. For example, imagine a shopping cart widget that you could choose to pull up at any point during your time on an e-commerce site:

```html-nolint
<div class="shopping-cart">
  <h2>Shopping cart</h2>
  <ul>
    <li>
      <p>
        <a href=""><strong>Silver earrings</strong></a>: $99.95.
      </p>
      <img src="../products/3333-0985/thumb.png" alt="Silver earrings" />
    </li>
    <li>…</li>
  </ul>
  <p>Total cost: $237.89</p>
</div>
```

This isn't really an `<aside>`, as it doesn't necessarily relate to the main content of the page (you want it viewable from anywhere). It doesn't even particularly warrant using a `<section>`, as it isn't part of the main content of the page. So a `<div>` is fine in this case. We've included a heading as a signpost to aid screen reader users in finding it.

> [!WARNING]
> Divs are so convenient to use that it's easy to use them too much. As they carry no semantic value, they just clutter your HTML code. Take care to use them only when there is no better semantic solution and try to reduce their usage to the minimum otherwise you'll have a hard time updating and maintaining your documents.

> [!NOTE]
> Scrimba's [Semantic HTML](https://scrimba.com/learn-accessible-web-design-c031/~0b?via=mdn) <sup>[_MDN learning partner_](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Learning_content#partner_links_and_embeds)</sup> interactive tutorial provides a useful recap of semantic markup and why you should use it, plus a challenge that tests your ability to improve an HTML codebase with semantic elements.

### Line breaks and horizontal rules

Two elements that you'll use occasionally and will want to know about are [br](../web-html/Web-HTML-Reference-Elements-br--35cca3ccf8.md) and [hr](../web-html/Web-HTML-Reference-Elements-hr--77f78e7360.md).

#### \<br>: the line break element

`<br>` creates a line break in a paragraph; it is the only way to force a rigid structure in a situation where you want a series of fixed short lines, such as in a postal address or a poem. For example:

```html
<p>
  There once was a man named O'Dell<br />
  Who loved to write HTML<br />
  But his structure was bad, his semantics were sad<br />
  and his markup didn't read very well.
</p>
```

Without the `<br>` elements, the paragraph would just be rendered in one long line (as we said earlier in the course, [HTML ignores most whitespace](Learn_web_development-Core-Structuring_content-Basic_HTML_syntax--c9aebd792d.md)); with `<br>` elements in the code, the markup renders like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Structuring_documents)

#### \<hr>: the thematic break element

`<hr>` elements create a horizontal rule in the document that denotes a thematic change in the text (such as a change in topic or scene). Visually it just looks like a horizontal line. As an example:

```html
<p>
  Ron was backed into a corner by the marauding netherbeasts. Scared, but
  determined to protect his friends, he raised his wand and prepared to do
  battle, hoping that his distress call had made it through.
</p>
<hr />
<p>
  Meanwhile, Harry was sitting at home, staring at his royalty statement and
  pondering when the next spin off series would come out, when an enchanted
  distress letter flew through his window and landed in his lap. He read it
  hazily and sighed; "better get back to work then", he mused.
</p>
```

Would render like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Structuring_documents)

## Structuring a basic website

The next stage after planning out the structure of a single webpage is to plan out the structure of a whole multi-page website, including how they should be arranged and link to one another for the best possible user experience. This is called [Information architecture](https://developer.mozilla.org/en-US/docs/Glossary/Information%20architecture).

In a large, complex website, a lot of planning can go into this process, but for a basic website with a few pages, it can be a quick and fun exercise.

The process might look like this:

1. You'll have a few elements common to most (if not all) pages — such as the navigation menu, and the footer content. If your site is for a business, for example, it's a good idea to have your contact information available in the footer on each page. Note down what you want to have common to every page. For example:
   - Header:
     - Title and logo
     - Site language chooser
   - Navigation menu
   - Footer:
     - Copyright notice
     - Link to terms and conditions, contact details, and accessibility policy

2. Next, draw a rough sketch of what you might want the structure of each page to look like (it might look like our simple website above). Note what each block is going to be.[Source image: A simple diagram of a sample site structure, with a header, main content area, two optional sidebars, and footer](https://developer.mozilla.org/shared-assets/images/diagrams/learn/structuring-documents/site-structure.svg)
3. Now, brainstorm all the other (not common to every page) content you want to have on your website. For example:
   - Flights
   - Accommodation
   - Transport
   - Things to do
   - Special offers
   - Popular holiday packages, for example winter sun, skiing
   - Search results
   - Reviews
   - Visa/entry requirements
   - Currency
   - Languages and culture
   - Buy holidays

4. Next, try to sort all these content items into groups, to give you an idea of what parts might live together on different pages. This is very similar to a technique called [Card sorting](https://developer.mozilla.org/en-US/docs/Glossary/Card%20sorting).
   - Search
     - Flights
     - Accommodation
     - Transport
     - Things to do
   - Special offers
     - Popular holidays
     - Winter sun
     - Skiing
   - Search results
     - Reviews
     - Country-specific info
       - Visa/entry requirements
       - Currency
       - Languages and culture
   - Buy holidays

5. Now try to sketch a rough sitemap — have a box for each page on your site, and draw lines to show the typical workflow between pages. The homepage will probably be in the top or at the center, and link to most if not all of the others. Most of the pages in a small site should be available from the main navigation, although there are exceptions. You might also want to include notes about how things might be presented.[Source image: A map of the site showing the homepage, country page, search results, specials page, and checkout and purchase flow](https://developer.mozilla.org/shared-assets/images/diagrams/learn/structuring-documents/site-map.svg)

Try carrying out the above exercise for a website of your own creation. What would you like to make a site about? As a stretch goal, use the HTML knowledge you've gained so far to create a few of the pages on the site. You could use our [basic HTML template](https://github.com/mdn/learning-area/blob/main/html/introduction-to-html/getting-started/index.html) as a starting point.

## Summary

At this point, you should have a better idea about how to structure a web page/site. In the next article of this module, we'll look at how to create hyperlinks, one of the fundamental features of the web.

[MDN PreviousMenuNext — Learn_web_development/Core/Structuring_content/Marking_up_a_letter](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/Structuring_documents)

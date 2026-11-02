---
title: MDN — What are hyperlinks?
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_are_hyperlinks
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 73c122549a17d10452a0a7a5a85489704f0796c5308686938213d2b81cff0c85
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 993
---

# MDN — What are hyperlinks?

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) · [Creating links](Learn_web_development-Core-Structuring_content-Creating_links--9975a3db83.md) · [Browsing the web](Learn_web_development-Getting_started-Environment_setup-Browsing_--6370c67013.md) · [How does the Internet work?](Learn_web_development-Howto-Web_mechanics-How_does_the_Internet_w--7a85b15978.md) · [What is a URL?](Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_are_hyperlinks) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/web_mechanics/what_are_hyperlinks/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/web_mechanics/what_are_hyperlinks/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-faq`

## Reference text

In this article, we'll go over what hyperlinks are and why they matter.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        You should know
        <a href="Learn_web_development-Howto-Web_mechanics-How_does_the_Internet_w--7a85b15978.md"
          >how the Internet works</a
        >
        and be familiar with <a
          href="Learn_web_development-Getting_started-Environment_setup-Browsing_--6370c67013.md"
        >
          the difference between a webpage, a website, a web server, and a
          search engine</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>Learn about links on the web and why they matter.</td>
    </tr>
  </tbody>
</table>

## Summary

Hyperlinks, usually called links, are a foundational concept behind the Web. To explain what links are, we need to step back to the very basics of Web architecture.

Back in 1989, Tim Berners-Lee, the Web's inventor, spoke of the three pillars on which the Web stands:

1. [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL), an address system that keeps track of Web documents
2. [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md), a transfer protocol to find documents when given their URLs
3. [HTML](../glossary/Glossary-HTML--e5274ed210.md), a document format allowing for embedded _hyperlinks_

As you can see in the three pillars, everything on the Web revolves around documents and how to access them. The Web's original purpose was to provide an easy way to reach, read, and navigate through text documents. Since then, the Web has evolved to provide access to images, videos, and binary data, but these improvements have hardly changed the three pillars.

Before the Web, it was quite hard to access documents and move from one to another. Being human-readable, URLs already made things easier, but it's hard to type a long URL whenever you want to access a document. This is where hyperlinks revolutionized everything. Links can correlate any text string with a URL, such that the user can instantly reach the target document by activating the link.

Links stand out from the surrounding text by being underlined and in blue text. Tap or click a link to activate it, or if you use a keyboard, press Tab until the link is in focus and hit Enter or Spacebar.

[Source image: Example of a basic display and effect of a link in a web page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_are_hyperlinks/link-1.png)

Links are the breakthrough that made the Web so useful and successful. In the rest of this article, we discuss the various types of links and their importance to modern Web design.

## Deeper dive

As we said, a link is a text string tied to a URL, and we use links to allow easy jumping from one document to another. That said, there are some nuances worth considering:

### Types of links

- Internal link
  - : A link between two webpages, where both webpages belong to the same website, is called an internal link. Without internal links, there's no such thing as a website (unless, of course, it's a one-page website).
- External link
  - : A link from your webpage to someone else's webpage. Without external links, there is no Web, since the Web is a network of webpages. Use external links to provide information besides the content available through your webpage.
- Incoming links
  - : A link from someone else's webpage to your site. It's the opposite of an external link. Note that you don't have to link back when someone links to your site.

When you're building a website, focus on internal links, since those make your site usable. Find a good balance between having too many links and too few. We'll talk about designing website navigation in another article, but as a rule, whenever you add a new webpage, make sure at least one of your other pages links to that new page. On the other hand, if your site has more than about ten pages, it's counter-productive to link to every page from every other page.

When you're starting out, you don't have to worry about external and incoming links as much, but they are very important if you want search engines to find your site (see below for more details).

### Anchors

Most links tie two webpages together. **Anchors** tie two sections of one document together. When you follow a link pointing to an anchor, your browser jumps to another part of the current document instead of loading a new document. However, you make and use anchors the same way as other links.

[Source image: Example of a basic display and effect of an anchor in a web page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_are_hyperlinks/link-2.png)

### Links and Search Engines

Links matter both to users and search engines. Every time search engines crawl a webpage, they index the website by following the links available on the webpage. Search engines not only follow links to discover the various pages of the website, but they also use the link's visible text to determine which search queries are appropriate for reaching the target webpage.

Links influence how readily a search engine will link to your site. The trouble is, it's hard to measure search engines' activities. Companies naturally want their sites to rank highly in search results. We know the following about how search engines determine a site's rank:

- A link's _visible text_ influences which search queries will find a given URL.
- The more _incoming links_ a webpage can boast of, the higher it ranks in search results.
- _External links_ influence the search ranking both of source and target webpages, but it is unclear by how much.

[SEO](https://en.wikipedia.org/wiki/Search_engine_optimization) (search engine optimization) is the study of how to make websites rank highly in search results. Improving a website's use of links is one helpful SEO technique.

## Next steps

Now you'll want to set up some webpages with links.

- To get some more theoretical background, learn about [URLs and their structure](Learn_web_development-Howto-Web_mechanics-What_is_a_URL--62aa68bb08.md), since every link points to a URL.
- Want something a bit more practical? Our [Creating links](Learn_web_development-Core-Structuring_content-Creating_links--9975a3db83.md) tutorial explains how to implement links in detail.

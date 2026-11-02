---
title: 'MDN — Express Tutorial Part 5: Displaying library data'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs/Displaying_data
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 09224f36306f7e68185138cc97bfa28ee14530e09fc0d01f518d114dde1cd111
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 699
---

# MDN — Express Tutorial Part 5: Displaying library data

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Author detail page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--fa2a869756.md) · [Author list page and Genre list page challenge](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--112f1522f4.md) · [BookInstance detail page and challenge](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--9154c7517c.md) · [BookInstance list page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--3339bf583e.md) · [Book detail page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--883d346c2a.md) · [Book list page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--d85776b809.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs/Displaying_data) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/server-side/express_nodejs/displaying_data/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/server-side/express_nodejs/displaying_data/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Extensions/Server-side/Express_Nodejs/routes](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs/Displaying_data)

We're now ready to add the pages that display the [LocalLibrary](Learn_web_development-Extensions-Server-side-Express_Nodejs-Tutor--9ede620783.md) website books and other data. The pages will include a home page that shows how many records we have of each model type and list and detail pages for all of our models. Along the way, we'll gain practical experience in getting records from the database, and using templates.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        Complete previous tutorial topics (including <a href="Learn_web_development-Extensions-Server-side-Express_Nodejs-route--38494aebcc.md">Express Tutorial Part 4: Routes and controllers</a>).
      </td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>
        To understand how to perform asynchronous database operations using <code>async</code>/<code>await</code>, how to use the Pug template language, and how to get data from the URL in our controller functions.
      </td>
    </tr>
  </tbody>
</table>

## Overview

In our previous tutorial articles, we defined [Mongoose models](Learn_web_development-Extensions-Server-side-Express_Nodejs-mongo--fea5f3622c.md) that we can use to interact with a database and created some initial library records. We then [created all the routes](Learn_web_development-Extensions-Server-side-Express_Nodejs-route--38494aebcc.md) needed for the LocalLibrary website, but with "dummy controller" functions (these are skeleton controller functions that just return a "not implemented" message when a page is accessed).

The next step is to provide proper implementations for the pages that _display_ our library information (we'll look at implementing pages featuring forms to create, update, or delete information in later articles). This includes updating the controller functions to fetch records using our models and defining templates to display this information to users.

We will start by providing overview/primer topics explaining how to manage asynchronous operations in controller functions and how to write templates using Pug. Then we'll provide implementations for each of our main "read-only" pages with a brief explanation of any special or new features that they use.

At the end of this article, you should have a good end-to-end understanding of how routes, asynchronous functions, views, and models work in practice.

## Displaying library data tutorial subarticles

The following subarticles go through the process of adding the different features required for us to display the required website pages.
You need to read and work through each one of these in turn, before moving on to the next one.

1. [Template primer](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--220630e801.md)
2. [The LocalLibrary base template](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--d56e6da1c0.md)
3. [Home page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--0515fd469e.md)
4. [Book list page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--d85776b809.md)
5. [BookInstance list page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--3339bf583e.md)
6. [Date formatting using luxon](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--6eda907caa.md)
7. [Author list page and Genre list page challenge](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--112f1522f4.md)
8. [Genre detail page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--5751b85840.md)
9. [Book detail page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--883d346c2a.md)
10. [Author detail page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--fa2a869756.md)
11. [BookInstance detail page and challenge](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--9154c7517c.md)

## Summary

We've now created all the "read-only" pages for our site: a home page that displays counts of instances of each of our models, and list and detail pages for our books, book instances, authors, and genres. Along the way, we've gained a lot of fundamental knowledge about controllers, managing flow control when using asynchronous operations, creating views using _Pug_, querying the site's database using models, passing information to a view, and creating and extending templates. The challenges will also have taught readers a little about date handling using _Luxon_.

In our next article, we'll build on our knowledge, creating HTML forms and form handling code to start modifying the data stored by the site.

## See also

- [Using Template engines with Express](https://expressjs.com/en/guide/using-template-engines/) (Express docs)
- [Pug](https://pugjs.org/api/getting-started.html) (Pug docs)
- [Luxon](https://moment.github.io/luxon/#/) (Luxon docs)

[MDN PreviousMenuNext — Learn_web_development/Extensions/Server-side/Express_Nodejs/routes](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs/Displaying_data)

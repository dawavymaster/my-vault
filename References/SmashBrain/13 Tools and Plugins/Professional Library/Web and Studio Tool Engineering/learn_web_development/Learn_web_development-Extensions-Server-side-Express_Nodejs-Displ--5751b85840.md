---
title: MDN — Genre detail page
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs/Displaying_data/Genre_detail_page
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f60511e9d15faee3ae089c3031fc5ebecb2a3b6fa05905f80befb9b31ef58443
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 581
---

# MDN — Genre detail page

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Express Tutorial Part 5: Displaying library data](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--182d68fce9.md) · [Book detail page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--883d346c2a.md) · [Home page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--0515fd469e.md) · [Express/Node introduction](Learn_web_development-Extensions-Server-side-Express_Nodejs-Intro--be171a5981.md) · [Express Tutorial Part 4: Routes and controllers](Learn_web_development-Extensions-Server-side-Express_Nodejs-route--38494aebcc.md) · [Express Tutorial Part 2: Creating a skeleton website](Learn_web_development-Extensions-Server-side-Express_Nodejs-skele--97557e0c01.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs/Displaying_data/Genre_detail_page) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/server-side/express_nodejs/displaying_data/genre_detail_page/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/server-side/express_nodejs/displaying_data/genre_detail_page/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`

## Reference text

The genre _detail_ page needs to display the information for a particular genre instance, using its automatically generated `_id` field value as the identifier.
The ID of the required genre record is encoded at the end of the URL and extracted automatically based on the route definition (**/genre/:id**).
It is then accessed within the controller via the request parameters: `req.params.id`.

The page should display the genre name and a list of all books in the genre with links to each book's details page.

## Controller

Open **/controllers/genreController.js** and require the `Book` module at the top of the file (the file should already `require()` the `Genre` module).

```js
const Book = require("../models/book");
```

Find the exported `genre_detail()` controller method and replace it with the following code.

```js
// Display detail page for a specific Genre.
exports.genre_detail = async (req, res, next) => {
  // Get details of genre and all associated books (in parallel)
  const [genre, booksInGenre] = await Promise.all([
    Genre.findById(req.params.id).exec(),
    Book.find({ genre: req.params.id }, "title summary").exec(),
  ]);
  if (genre === null) {
    // No results.
    const err = new Error("Genre not found");
    err.status = 404;
    return next(err);
  }

  res.render("genre_detail", {
    title: "Genre Detail",
    genre,
    genre_books: booksInGenre,
  });
};
```

We first use `Genre.findById()` to get Genre information for a specific ID, and `Book.find()` to get all books records that have that same associated genre ID.
Because the two requests do not depend on each other, we use `Promise.all()` to run the database queries in parallel (this same approach for running queries in parallel was demonstrated in the [home page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--0515fd469e.md)).

We `await` on the returned promise, and once it settles we check the results.
If the genre does not exist in the database (i.e., it may have been deleted) then `findById()` will return successfully with no results.
In this case we want to display a "not found" page, so we create an `Error` object and pass it to the `next` middleware function in the chain.

> [!NOTE]
> Errors passed to the `next` middleware function propagate through to our error handling code (this was set up when we [generated the app skeleton](Learn_web_development-Extensions-Server-side-Express_Nodejs-skele--97557e0c01.md). For more information, see [Handling Errors](Learn_web_development-Extensions-Server-side-Express_Nodejs-Intro--be171a5981.md) and [Handling errors and exceptions in the route functions](Learn_web_development-Extensions-Server-side-Express_Nodejs-route--38494aebcc.md)).

If the `genre` is found, then we call `render()` to display the view.
The view template is **genre_detail** (.pug).
The values for the title, `genre` and `booksInGenre` are passed into the template using the corresponding keys (`title`, `genre` and `genre_books`).

## View

Create **/views/genre_detail.pug** and fill it with the text below:

```pug
extends layout

block content

  h1 Genre: #{genre.name}

  div(style='margin-left:20px;margin-top:20px')

    h2(style='font-size: 1.5rem;') Books
    if genre_books.length
      dl
        each book in genre_books
          dt
            a(href=book.url) #{book.title}
          dd #{book.summary}
    else
      p This genre has no books.
```

The view is very similar to all our other templates. The main difference is that we don't use the `title` passed in for the first heading (though it is used in the underlying **layout.pug** template to set the page title).

## What does it look like?

Run the application and open your browser to `http://localhost:3000/`. Select the _All genres_ link, then select one of the genres (e.g., "Fantasy"). If everything is set up correctly, your page should look something like the following screenshot.

[Source image: Genre Detail Page - Express Local Library site](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs/Displaying_data/Genre_detail_page/locallibary_express_genre_detail.png)

> [!NOTE]
> You might get an error similar to the one below if `req.params.id` (or any other ID) cannot be cast to a [`mongoose.Types.ObjectId()`](https://mongoosejs.com/docs/api/mongoose.html#Mongoose.prototype.Types).
>
> ```bash
> Cast to ObjectId failed for value " 59347139895ea23f9430ecbb" at path "_id" for model "Genre"
> ```
>
> The most likely cause is that the ID being passed into the mongoose methods is not actually an ID.
> [`Mongoose.prototype.isValidObjectId()`](https://mongoosejs.com/docs/api/mongoose.html#Mongoose.prototype.isValidObjectId()) can be used to check whether a particular ID is valid.

## Next steps

- Return to [Express Tutorial Part 5: Displaying library data](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--182d68fce9.md).
- Proceed to the next subarticle of part 5: [Book detail page](Learn_web_development-Extensions-Server-side-Express_Nodejs-Displ--883d346c2a.md).

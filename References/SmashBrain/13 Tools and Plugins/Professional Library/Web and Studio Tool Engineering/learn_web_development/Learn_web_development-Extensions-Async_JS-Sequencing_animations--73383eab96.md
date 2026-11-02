---
title: 'MDN — Challenge: Sequencing animations'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS/Sequencing_animations
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a4e21ac0980e8fbe06b20c6b6c306050d4ef412ea26c36738f2b26113fb25674
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 549
---

# MDN — Challenge: Sequencing animations

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Functions — reusable blocks of code](Learn_web_development-Core-Scripting-Functions--f8b0077a3a.md) · [Introducing asynchronous JavaScript](Learn_web_development-Extensions-Async_JS-Introducing--23cf0cee6e.md) · [How to use promises](Learn_web_development-Extensions-Async_JS-Promises--daf1059462.md) · [Animation](../web-api/Web-API-Animation--17408d4e35.md) · [Element: animate() method](../web-api/Web-API-Element-animate--327b01fe89.md) · [Web Animations API](../web-api/Web-API-Web_Animations_API--b6261b54ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS/Sequencing_animations) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/async_js/sequencing_animations/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/async_js/sequencing_animations/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-assessment`

## Reference text

[MDN PreviousMenu — Learn_web_development/Extensions/Async_JS/Introducing_workers](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS/Sequencing_animations)

In this challenge you'll update a page to play a series of animations in a sequence. To do this you'll use some of the techniques we learned in the [How to use Promises](Learn_web_development-Extensions-Async_JS-Promises--daf1059462.md) article.

<table>
  <tbody>
    <tr>
      <th scope="row">Prerequisites:</th>
      <td>
        A reasonable understanding of JavaScript
        fundamentals, how to use promise-based APIs.
      </td>
    </tr>
    <tr>
      <th scope="row">Objective:</th>
      <td>To test understanding of how to use promise-based APIs.</td>
    </tr>
  </tbody>
</table>

## Starting point

Make a local copy of the files at <https://github.com/mdn/learning-area/tree/main/javascript/asynchronous/sequencing-animations/start>. It contains four files:

- alice.svg
- index.html
- main.js
- style.css

The only file you'll need to edit is "main.js".

If you open "index.html" in a browser you'll see three images arranged diagonally:

[Source image: Screenshot of sequencing-animations challenge page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS/Sequencing_animations/sequencing-animations.png)

The images are taken from our guide to [Using the Web Animations API](../web-api/Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md).

> [!NOTE]
> If you get stuck, you can reach out to us in one of our [communication channels](https://developer.mozilla.org/en-US/docs/MDN/Community/Communication_channels).

## Project brief

We want to update this page so we apply an animation to all three images, one after the other. So when the first has finished we animate the second, and when the second has finished we animate the third.

The animation is already defined in "main.js": it just rotates the image and shrinks it until it disappears.

To give you more of an idea of how we want the page to work, [have a look at the finished example](https://mdn.github.io/learning-area/javascript/asynchronous/sequencing-animations/finished/). Note that the animations only run once: to see them run again, reload the page.

## Steps to complete

### Animating the first image

We're using the [Web Animations API](../web-api/Web-API-Web_Animations_API--b6261b54ec.md) to animate the images, specifically the [element.animate()](../web-api/Web-API-Element-animate--327b01fe89.md) method.

Update "main.js" to add a call to `alice1.animate()`, like this:

```js
const aliceTumbling = [
  { transform: "rotate(0) scale(1)" },
  { transform: "rotate(360deg) scale(0)" },
];

const aliceTiming = {
  duration: 2000,
  iterations: 1,
  fill: "forwards",
};

const alice1 = document.querySelector("#alice1");
const alice2 = document.querySelector("#alice2");
const alice3 = document.querySelector("#alice3");

alice1.animate(aliceTumbling, aliceTiming);
```

Reload the page, and you should see the first image rotate and shrink.

### Animating all the images

Next, we want to animate `alice2` when `alice1` has finished, and `alice3` when `alice2` has finished.

The `animate()` method returns an [Animation](../web-api/Web-API-Animation--17408d4e35.md) object. This object has a `finished` property, which is a `Promise` that is fulfilled when the animation has finished playing. So we can use this promise to know when to start the next animation.

We'd like you to try a few different ways to implement this, to reinforce different ways of using promises.

1. First, implement something that works, but has the promise version of the "callback hell" problem we saw in our [discussion of using callbacks](Learn_web_development-Extensions-Async_JS-Introducing--23cf0cee6e.md).

2. Next, implement it as a [promise chain](Learn_web_development-Extensions-Async_JS-Promises--daf1059462.md). Note that there are a few different ways you can write this, because of the different forms you can use for an [arrow function](Learn_web_development-Core-Scripting-Functions--f8b0077a3a.md). Try some different forms. Which is the most concise? Which do you find the most readable?

3. Finally, implement it using [`async` and `await`](Learn_web_development-Extensions-Async_JS-Promises--daf1059462.md).

Remember that `element.animate()` does _not_ return a `Promise`: it returns an `Animation` object with a `finished` property that is a `Promise`.

[MDN PreviousMenu — Learn_web_development/Extensions/Async_JS/Introducing_workers](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS/Sequencing_animations)

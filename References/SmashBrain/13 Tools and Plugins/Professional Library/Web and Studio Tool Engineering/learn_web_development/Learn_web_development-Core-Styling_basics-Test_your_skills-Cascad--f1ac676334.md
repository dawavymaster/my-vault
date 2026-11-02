---
title: 'MDN — Test your skills: The Cascade'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Test_your_skills/Cascade
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9f56145ca119216c6e666373bf3c0221c91af5c4821296c9956a45aac0ad8e17
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 456
---

# MDN — Test your skills: The Cascade

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Learn web development](Learn_web_development--c53438955b.md) · [Cascade layers](Learn_web_development-Core-Styling_basics-Cascade_layers--8c9c6a1a87.md) · [Handling conflicts](Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Test_your_skills/Cascade) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/styling_basics/test_your_skills/cascade/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/core/styling_basics/test_your_skills/cascade/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-assessment`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Core/Styling_basics/Handling_conflicts](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Test_your_skills/Cascade)

The aim of this skill test is to help you assess whether you understand universal property values for [controlling inheritance in CSS](Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md).

> [!NOTE]
> To get help, read our [Test your skills](Learn_web_development--c53438955b.md) usage guide. You can also reach out to us using one of our [communication channels](https://developer.mozilla.org/en-US/docs/MDN/Community/Communication_channels).

## Cascade 1

In this task, we want you to use one of the special values we looked at in the [controlling inheritance](Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md) section.

To complete the task, write a declaration in a new rule that will reset the background color back to white, without using an actual color value.

The starting point of the task looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Test_your_skills/Cascade)

Here's the underlying code for this starting point:

```html live-sample___cascade1-start live-sample___cascade1-finish
<div class="container" id="outer">
  <div class="container" id="inner">
    <ul>
      <li class="nav"><a href="#">One</a></li>
      <li class="nav"><a href="#">Two</a></li>
    </ul>
  </div>
</div>
```

```css live-sample___cascade1-start live-sample___cascade1-finish
#outer div ul .nav a {
  background-color: powderblue;
  padding: 5px;
  display: inline-block;
  margin-bottom: 10px;
}

div div li a {
  color: rebeccapurple;
}
```

The updated styling should look like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Test_your_skills/Cascade)

<details>
<summary>Click here to show the solution</summary>

One possible solution is as follows:

```css live-sample___cascade1-finish
#outer #inner a {
  background-color: inherit;
}
```

There are two things you need to do in this task. First, write a selector for the `a` element which is more specific than the selector used to turn the background powderblue. In this solution, this is achieved by using the `id` selector, which has very high specificity.

Then you need to remember there are special keyword values for all properties. In this case, using `inherit` sets the background color back to be the same as its parent element.

</details>

## Cascade 2

To complete this task, manipulate the cascade layer order to color the links `rebeccapurple`. No editing the `lightgreen` declaration!

This task is a stretch goal — it requires knowledge of cascade layers, which we didn't cover in the [Handling conflicts](Learn_web_development-Core-Styling_basics-Handling_conflicts--9c6edff36c.md) article. You can find the information you need to attempt this task at [Cascade layers > Determining the precedence based on the order of layers](Learn_web_development-Core-Styling_basics-Cascade_layers--8c9c6a1a87.md).

The starting point of the task looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Test_your_skills/Cascade)

Here's the underlying code for this starting point:

```html live-sample___cascade2-start live-sample___cascade2-finish
<div class="container" id="outer">
  <div class="container" id="inner">
    <ul>
      <li class="nav"><a href="#">One</a></li>
      <li class="nav"><a href="#">Two</a></li>
    </ul>
  </div>
</div>
```

```css live-sample___cascade2-start
@layer yellow, purple, green;

@layer yellow {
  #outer div ul .nav a {
    padding: 5px;
    display: inline-block;
    margin-bottom: 10px;
  }
}
@layer purple {
  div div li a {
    color: rebeccapurple;
  }
}
@layer green {
  a {
    color: lightgreen;
  }
}
```

The updated styling should look like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Test_your_skills/Cascade)

<details>
<summary>Click here to show the solution</summary>

One possible solution is as follows:

```css live-sample___cascade2-finish
@layer yellow, green, purple;
```

```css hidden live-sample___cascade2-finish
@layer yellow {
  #outer div ul .nav a {
    padding: 5px;
    display: inline-block;
    margin-bottom: 10px;
  }
}
@layer purple {
  div div li a {
    color: rebeccapurple;
  }
}
@layer green {
  a {
    color: lightgreen;
  }
}
```

There is one thing you need to do in this task: change the order of precedence so the declaration for the desired color is in the last declared layer, which is what this solution shows.

You need to remember that unlayered normal styles take precedence over layered normal styles. But, if all styles are within layers — as in the case of this task — styles in later declared layers take precedence over styles declared in earlier layers. Moving the purple layer to the end means it has precedence over the green and yellow layers.

</details>

[MDN PreviousMenuNext — Learn_web_development/Core/Styling_basics/Handling_conflicts](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Test_your_skills/Cascade)

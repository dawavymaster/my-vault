---
title: MDN — CSS animation triggers
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animation_triggers
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4be6f78789ad3e352ba64f5127432d747d79eb5e5eef9dfcb5120c0ba9c58d5a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 492
---

# MDN — CSS animation triggers

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using CSS scroll-triggered animations](Web-CSS-Guides-Animation_triggers-Using_scroll-triggered_animatio--b272298429.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) · [Understanding timeline insets](Web-CSS-Guides-Scroll-driven_animations-Timeline_insets--7907399121.md) · [Understanding timeline range names](Web-CSS-Guides-Scroll-driven_animations-Timeline_range_names--257879f121.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animation_triggers) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/animation_triggers/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/animation_triggers/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/animation-triggers-1/`

## Reference text

The **CSS animation triggers** module provides functionality to trigger standard time-based [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) when a specific timeline trigger occurs.

**Scroll-triggered animations** allow you to control when a regular time-based animation starts, pauses, or stops based on when a trigger activates or deactivates, without using JavaScript. This could include when a scrolling element enters or leaves a [timeline range](Web-CSS-Guides-Scroll-driven_animations-Timeline_insets--7907399121.md).

These ranges normally come from [view progress timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md), enabling, for example, an animation to start when an element enters a scrollport and pause when it leaves the scrollport. Properties let you change the timeline range and control the active and activation ranges. Triggers can specify different actions when entering versus exiting the timeline range, allowing control over animation playback.

The animation triggers module also defines **event triggers**. When supported, these will activate timeline-based animations when specific DOM events occur.

## Animation triggers in action

This example demonstrates [scroll-triggered animations](Web-CSS-Guides-Animation_triggers-Using_scroll-triggered_animatio--b272298429.md). Scroll the box up and down — the appearance of the "bouncer" text will trigger the ball's animation, and its disappearance will trigger the same animation in reverse. Scroll further, and the same process will repeat when the "another bouncer" text appears and then disappears from the scrollport.

```html hidden live-sample___in-action
<section>
  <div>
    <p>scroll down</p>
    <p id="trigger">bouncer</p>
    <p>keep scrolling</p>
    <p>keep scrolling</p>
    <p>keep scrolling</p>
    <p id="trigger2">another bouncer</p>
    <p>scroll up</p>
  </div>
</section>

<span id="ball"><span></span></span>
```

```css hidden live-sample___in-action
#ball,
#ball span {
  animation:
    move-right 2s 1 ease-out both,
    move-right 2s 1 ease-out forwards;
  animation-trigger:
    --t play-forwards play-backwards,
    --t2 play-forwards play-backwards;
}
#ball span {
  animation-name: bounce, bounce;
}

#trigger {
  timeline-trigger-name: --t;
  timeline-trigger-source: view();
}
#trigger2 {
  timeline-trigger-name: --t2;
  timeline-trigger-source: view();
}

html {
  font-family: sans-serif;
  font-size: 1.3rem;
}

* {
  box-sizing: border-box;
}

@layer scroller {
  section {
    border: solid;
    width: 200px;
    height: 250px;
    margin-top: 50px;
    overflow: scroll;
  }
  p {
    text-align: center;
    font-size: 1.5rem;
    margin: 100% 0;
  }
  #trigger,
  #trigger2 {
    padding: 0;
    color: red;
  }
}

@layer animation-setup {
  #ball {
    position: fixed;
    top: 96vh;
  }
  #ball span {
    background: red;
    border-radius: 50%;
    height: 5vw;
    display: block;
    aspect-ratio: 1/1;
  }

  @keyframes move-right {
    from {
      transform: translateX(0);
    }
    to {
      transform: translateX(90vw);
    }
  }

  @keyframes bounce {
    9%,
    24%,
    35%,
    44%,
    51%,
    58%,
    63%,
    68%,
    72%,
    76%,
    100% {
      transform: translateY(0);
      animation-timing-function: ease-out;
    }
    0%,
    17%,
    30%,
    40%,
    48%,
    55%,
    61%,
    66%,
    70%,
    74% {
      animation-timing-function: ease-in;
    }
    0% {
      transform: translateY(-96vh);
    }
    17% {
      transform: translateY(-57.6vh);
    }
    30% {
      transform: translateY(-34.56vh);
    }
    40% {
      transform: translateY(-20.74vh);
    }
    48% {
      transform: translateY(-12.44vh);
    }
    55% {
      transform: translateY(-7.46vh);
    }
    61% {
      transform: translateY(-4.48vh);
    }
    66% {
      transform: translateY(-2.69vh);
    }
    70% {
      transform: translateY(-1.61vh);
    }
    74% {
      transform: translateY(-0.97vh);
    }
  }
}
```

```css hidden live-sample___in-action
@supports not (timeline-trigger-source: view()) {
  body::before {
    content: "Your browser does not support scroll-triggered animations.";
    background-color: wheat;
    text-align: center;
    padding: 1rem 0;

    z-index: 1;
    position: fixed;
    inset: 40% 0 auto;
  }
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animation_triggers)

We defined the animation triggers by specifying a [timeline-trigger-name](Web-CSS-Reference-Properties-timeline-trigger-name--b2b13c8b30.md) and [timeline-trigger-source](Web-CSS-Reference-Properties-timeline-trigger-source--ae60c6272a.md) on the "bouncer" elements. The ball has a bouncing [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) set on it twice. It also has an [animation-trigger](Web-CSS-Reference-Properties-animation-trigger--6d11e8831d.md) property set: this references the names of both triggers and the actions to perform when the animations are activated and deactivated. Activation and deactivation are caused by the "bouncer" elements coming into and out of view.

## Reference

### Properties

- [animation-trigger](Web-CSS-Reference-Properties-animation-trigger--6d11e8831d.md)
- [timeline-trigger](Web-CSS-Reference-Properties-timeline-trigger--577a34f692.md) shorthand
- [timeline-trigger-activation-range](Web-CSS-Reference-Properties-timeline-trigger-activation-range--c074713b2c.md) shorthand
  - [timeline-trigger-activation-range-end](Web-CSS-Reference-Properties-timeline-trigger-activation-range-en--28b93db090.md)
  - [timeline-trigger-activation-range-start](Web-CSS-Reference-Properties-timeline-trigger-activation-range-st--74ba35db3c.md)
- [timeline-trigger-active-range](Web-CSS-Reference-Properties-timeline-trigger-active-range--a0fdc045ba.md) shorthand
  - [timeline-trigger-active-range-end](Web-CSS-Reference-Properties-timeline-trigger-active-range-end--f8fd25557a.md)
  - [timeline-trigger-active-range-start](Web-CSS-Reference-Properties-timeline-trigger-active-range-start--bd66cdcd03.md)
- [timeline-trigger-name](Web-CSS-Reference-Properties-timeline-trigger-name--b2b13c8b30.md)
- [timeline-trigger-source](Web-CSS-Reference-Properties-timeline-trigger-source--ae60c6272a.md)
- [trigger-scope](Web-CSS-Reference-Properties-trigger-scope--7fd2e947ce.md)

The CSS animation triggers module also introduces the `event-trigger`, `event-trigger-name`, and `event-trigger-source` properties. Currently, no browsers support these features.

### Data types and values

- [&lt;animation-action&gt;](Web-CSS-Reference-Values-animation-action--3fbd51da30.md)

## Guides

- [Using CSS scroll-triggered animations](Web-CSS-Guides-Animation_triggers-Using_scroll-triggered_animatio--b272298429.md)
  - : An introduction to implementing CSS scroll-triggered animations.
- [Timeline range names](Web-CSS-Guides-Scroll-driven_animations-Timeline_range_names--257879f121.md)
  - : The [timeline-range-name](Web-CSS-Reference-Values-timeline-range-name--65e16fa8c0.md) data type: Understanding the various timeline range names.
- [Understanding timeline insets](Web-CSS-Guides-Scroll-driven_animations-Timeline_insets--7907399121.md)
  - : Understanding the animation attachment range syntax used to inset scroll-driven and scroll-triggered animations.

## Related concepts

- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module
  - [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md)
  - [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) at-rule
  - [`<keyframe-selector>`](Web-CSS-Reference-Selectors-Keyframe_selectors--11635bdc40.md)
- [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) module
  - [animation-range](Web-CSS-Reference-Properties-animation-range--7fffec50d3.md) shorthand
    - [animation-range-end](Web-CSS-Reference-Properties-animation-range-end--8f7d069d9b.md)
    - [animation-range-start](Web-CSS-Reference-Properties-animation-range-start--d9eab1ea60.md)
  - [scroll-timeline](Web-CSS-Reference-Properties-scroll-timeline--0919e717cb.md) shorthand
    - [scroll-timeline-axis](Web-CSS-Reference-Properties-scroll-timeline-axis--00f7f7c392.md)
    - [scroll-timeline-name](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md)
  - [timeline-scope](Web-CSS-Reference-Properties-timeline-scope--32dc8db018.md)
  - [view-timeline](Web-CSS-Reference-Properties-view-timeline--5a332c60f7.md) shorthand
    - [view-timeline-axis](Web-CSS-Reference-Properties-view-timeline-axis--b41e8b938b.md)
    - [view-timeline-inset](Web-CSS-Reference-Properties-view-timeline-inset--35bc0095a2.md)
    - [view-timeline-name](Web-CSS-Reference-Properties-view-timeline-name--44cf5d55f6.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animation_triggers)

## See also

- [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- [Using scroll driven animations](Web-CSS-Guides-Animation_triggers-Using_scroll-triggered_animatio--b272298429.md)
- [CSS scroll-driven animation timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md)
- [CSS scroll-triggered animations are coming!](https://developer.chrome.com/blog/scroll-triggered-animations) on developer.chrome.com (2025)

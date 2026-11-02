---
title: MDN — 2D breakout game using Phaser
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 323437b3c5c7c9eac2b539490b86799828a5e7e2cb245a07aa30e49553e4cb49
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 419
---

# MDN — 2D breakout game using Phaser

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animations and tweens](Games-Tutorials-2D_breakout_game_Phaser-Animations_and_tweens--66a22db654.md) · [Bounce off the walls](Games-Tutorials-2D_breakout_game_Phaser-Bounce_off_the_walls--a0482bb58a.md) · [Build the brick field](Games-Tutorials-2D_breakout_game_Phaser-Build_the_brick_field--ba6786d515.md) · [Buttons](Games-Tutorials-2D_breakout_game_Phaser-Buttons--d7c3262ab3.md) · [Extra lives](Games-Tutorials-2D_breakout_game_Phaser-Extra_lives--646087faa7.md) · [Game over](Games-Tutorials-2D_breakout_game_Phaser-Game_over--521d5d79c2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/games/tutorials/2d_breakout_game_phaser/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/games/tutorials/2d_breakout_game_phaser/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN Next — Games/Tutorials/2D_breakout_game_Phaser/Initialize_the_framework](https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser)

In this step-by-step tutorial, we create a simple mobile **MDN Breakout** game written in JavaScript, using the [Phaser](https://phaser.io/) framework.

Every step has editable, live samples available to play with, so you can see what the intermediate stages should look like. You will learn the basics of using the Phaser framework to implement fundamental game mechanics like rendering and moving images, collision detection, control mechanisms, framework-specific helper functions, animations and tweens, and winning and losing states.

To get the most out of this series of articles, you should already have basic to intermediate [JavaScript](../learn_web_development/Learn_web_development-Getting_started-Your_first_website-Adding_i--9e33f946bd.md) knowledge. After working through this tutorial, you should be able to build your own basic Web games with Phaser.

[Source image: Gameplay screen from the game MDN Breakout created with Phaser where you can use your paddle to bounce the ball and destroy the brick field, with keeping the points and lives.](https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser/mdn-breakout-phaser.png)

> [!NOTE]
> This guide has a sister guide: [2D breakout game using pure JavaScript](Games-Tutorials-2D_breakout_game_pure_JavaScript--2c73ca8566.md). They follow essentially the same steps and arrive at visually identical results.

We have chosen Phaser for this project because it has good browser support, an active community, and a good set of plugins. Frameworks speed up development time and help take care of the boring parts, allowing you to concentrate on the fun stuff. However, frameworks are not always perfect, so if something unexpected happens or you want to write some functionality that the framework does not provide, you will need some pure JavaScript knowledge.

## Lesson details

1. [Initialize the framework](Games-Tutorials-2D_breakout_game_Phaser-Initialize_the_framework--e5b918d5d3.md)
2. [Move the ball](Games-Tutorials-2D_breakout_game_Phaser-Move_the_ball--42ecf851b5.md)
3. [Physics](Games-Tutorials-2D_breakout_game_Phaser-Physics--1ad10cc6e9.md)
4. [Bounce off the walls](Games-Tutorials-2D_breakout_game_Phaser-Bounce_off_the_walls--a0482bb58a.md)
5. [Player paddle and controls](Games-Tutorials-2D_breakout_game_Phaser-Player_paddle_and_control--9c0e8a6f2a.md)
6. [Game over](Games-Tutorials-2D_breakout_game_Phaser-Game_over--521d5d79c2.md)
7. [Build the brick field](Games-Tutorials-2D_breakout_game_Phaser-Build_the_brick_field--ba6786d515.md)
8. [Track the score and win](Games-Tutorials-2D_breakout_game_Phaser-Track_the_score_and_win--1e3e42766d.md)
9. [Extra lives](Games-Tutorials-2D_breakout_game_Phaser-Extra_lives--646087faa7.md)
10. [Animations and tweens](Games-Tutorials-2D_breakout_game_Phaser-Animations_and_tweens--66a22db654.md)
11. [Buttons](Games-Tutorials-2D_breakout_game_Phaser-Buttons--d7c3262ab3.md)
12. [Randomizing gameplay](Games-Tutorials-2D_breakout_game_Phaser-Randomizing_gameplay--d3c6377b0e.md)

## Next steps

Ok, let us get started! Head to the first part of the series—[Initialize the framework](Games-Tutorials-2D_breakout_game_Phaser-Initialize_the_framework--e5b918d5d3.md).

[MDN Next — Games/Tutorials/2D_breakout_game_Phaser/Initialize_the_framework](https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser)

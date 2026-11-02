---
title: MDN — Bounce off the walls
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser/Bounce_off_the_walls
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e328b4a10051b97f28d50acd8d1693e1b253a054ee82c065af69524ae0f56ea6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 244
---

# MDN — Bounce off the walls

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [2D breakout game using Phaser](Games-Tutorials-2D_breakout_game_Phaser--f848cf79f5.md) · [Player paddle and controls](Games-Tutorials-2D_breakout_game_Phaser-Player_paddle_and_control--9c0e8a6f2a.md) · [`<canvas>` HTML graphics canvas element](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser/Bounce_off_the_walls) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/games/tutorials/2d_breakout_game_phaser/bounce_off_the_walls/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/games/tutorials/2d_breakout_game_phaser/bounce_off_the_walls/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN PreviousNext — Games/Tutorials/2D_breakout_game_Phaser/Physics](https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser/Bounce_off_the_walls)

This is the **4th step** out of 12 of the [creating a Breakout game using Phaser tutorial](Games-Tutorials-2D_breakout_game_Phaser--f848cf79f5.md). Now that physics have been introduced, we can start implementing collision detection into the game—first we'll look at the walls.

## Bouncing off the world boundaries

The easiest way to get our ball bouncing off the walls is to tell the framework that we want to treat the boundaries of the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element as walls and not let the ball move past them. In Phaser, this can be easily accomplished using the `setCollideWorldBounds()` method. Add this line right after the existing `this.ball.body.setVelocity()` method call:

```js
this.ball.body.setCollideWorldBounds(true, 1, 1);
```

The `true` tells Phaser to enable collision detection with the world bounds, while the two `1`s are the bounce factor on the x and y axes, respectively. This means that when the ball hits a wall, it will bounce back with the same speed it had before hitting the wall. Try reloading index.html again—now you should see the ball bouncing off all the walls and moving inside the canvas area.

## Compare your code

Here's what you should have so far, running live. To view its source code, click the "Play" button.

```html hidden
<script src="https://cdnjs.cloudflare.com/ajax/libs/phaser/3.90.0/phaser.js"></script>
```

```css hidden
* {
  padding: 0;
  margin: 0;
}
```

```js hidden
class ExampleScene extends Phaser.Scene {
  ball;

  preload() {
    this.load.setBaseURL(
      "https://mdn.github.io/shared-assets/images/examples/2D_breakout_game_Phaser",
    );

    this.load.image("ball", "ball.png");
  }
  create() {
    this.ball = this.add.sprite(50, 50, "ball");
    this.physics.add.existing(this.ball);
    this.ball.body.setVelocity(150, 150);
    this.ball.body.setCollideWorldBounds(true, 1, 1);
  }
  update() {}
}

const config = {
  type: Phaser.CANVAS,
  width: 480,
  height: 320,
  scene: ExampleScene,
  scale: {
    mode: Phaser.Scale.FIT,
    autoCenter: Phaser.Scale.CENTER_BOTH,
  },
  backgroundColor: "#eeeeee",
  physics: {
    default: "arcade",
  },
};

const game = new Phaser.Game(config);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser/Bounce_off_the_walls)

## Next steps

This is starting to look more like a game now, but we can't control it in any way—it's high time we introduced the [player paddle and controls](Games-Tutorials-2D_breakout_game_Phaser-Player_paddle_and_control--9c0e8a6f2a.md).

[MDN PreviousNext — Games/Tutorials/2D_breakout_game_Phaser/Physics](https://developer.mozilla.org/en-US/docs/Games/Tutorials/2D_breakout_game_Phaser/Bounce_off_the_walls)

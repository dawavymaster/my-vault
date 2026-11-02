---
title: Performance optimization — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: performance-optimization/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/performance-optimization/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Performance optimization

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/performance-optimization/index.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Performance optimization is the process of building and iterating on a game to improve frame rate, memory usage, and load times. Players expect games to perform well, so taking the time to understand and improve your game's performance can be critical to its success.

The first step in performance optimization is to [design for performance](design.md), which means following a set of best practices **as you build** a new game. After you publish a game, the optimization process follows a common cycle:

<GridContainer numColumns="2">


1. [Identify performance Issues](identify.md) - Use Roblox's built-in tools to find performance problems and identify root causes.
1. [Improve performance](improve.md) - After you find an issue, see if it's a common one and how you might mitigate it. You might also want to take proactive action.
1. [Monitor performance](monitor.md) - Use analytics tools to monitor the impact of your changes and watch for indicators of any performance issues.




  [Upstream media: A diagram showing the flow from designing, identifying, improving, and monitoring performance.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/Perf-Flow.png)


</GridContainer>

## Why performance matters

To put it simply, performant games are more fun. When a game has a consistent, smooth frame rate, even basic actions like running and jumping feel more precise and enjoyable. Aiming can go from feeling impossible to feeling completely natural. A game with a small memory footprint and fast load times might always have plenty of other people to play with.

Performance optimization also lets you expand your ambitions. If your game runs well, you might be able to make it more expansive or beautiful or add new systems to it.

From a business perspective, performant games often have higher user engagement, better user retention, and make more money.

## Measure performance

- **Frame rate** is the number of unique frames that the client presents to the user, measured in frames per second (FPS). The cause of low frame rates is typically expensive computational operations—in other words, overtaxing the CPU, GPU, or both.

  Because the server doesn't render frames, it doesn't _technically_ have a frame rate, but server heartbeat is essentially the same thing: the number of times per second that the server updates its simulation of the world. A low server heartbeat reduces the frame rate for all clients and increases latency.

  On the client, low or inconsistent frame rates reduce the smoothness and responsiveness of the game. By default, Roblox games target 60 FPS, which is one frame every 16.67 milliseconds with proper frame pacing.

- **Memory usage** is the amount of RAM or swap that your game uses. Even if a game has low starting memory usage, memory leaks can cause that amount to increase over time.

  On the server, excessive memory usage can cause crashes, which disconnect all players from the game.

  Excessive memory usage causes client crashes, too, but it also prevents users on lower-end devices from playing your game in the first place. Reducing memory usage can greatly expand your addressable audience, especially on mobile.

- **Join time** is the total time from when a player clicks the play button to when the world is rendered and they can move.

  Long join times hurt user acquisition and retention—players may leave before ever entering your experience.

Related: [Subject index](../../Indexes/performance-optimization.md) · [Reference home](../../INDEX.md)

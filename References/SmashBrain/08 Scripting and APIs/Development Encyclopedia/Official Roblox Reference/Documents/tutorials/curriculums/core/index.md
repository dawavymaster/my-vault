---
title: Core curriculum — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: tutorials/curriculums/core/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/core/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Core curriculum

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/tutorials/curriculums/core/index.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

<>






<div class="container"
style={{position: "relative", paddingBottom: "56.25%", height: 0}}>



</div>







The core curriculum helps you learn many essential Studio features across
technical and creative disciplines.

You'll learn how to recreate a simple [3D platformer
game](https://www.roblox.com/games/14238807008) where players collect
coins to trade for jump power. Players jump to navigate progressively taller
platforms until they reach a flare on top of the highest platform.

This course is intended for readers who are familiar
with general coding concepts but are new to Roblox. If you need help learning
how to code, try the [absolute basics](../../first-experience/index.md) of working in Studio and
[coding fundamentals](../../fundamentals/coding-1/coding-fundamentals.md).





</>

## Course contents

The core curriculum is split into three chapters, each with a
corresponding place file. You can go through the steps for each chapter or
inspect the place files if you want to see the end result of each chapter.

   <BaseAccordion>
   

      
Chapter 1 - Build a greybox

   

   


    - [Create a project](building/create-a-project.md) - Learn how to create a `.rbxl` file that represents your game on the Roblox platform.
    - [Create an environment with terrain](building/create-an-environment-with-terrain.md) - Learn how to create the island where players spawn using Studio's terrain tools.
    - [Greybox a playable area](building/greybox-a-playable-area.md) - Learn how to use solid modeling tools to plan out the basic shape of your platforms.

        <a href="https://www.roblox.com/games/14239096301/Island-Jump-Building">
        <Button
          color="primary"
          size="medium"
          variant="contained">
          Get the place file
        </Button>
        </a>

   

   </BaseAccordion>

   <BaseAccordion>
   

      
Chapter 2 - Script the gameplay

   

   


    - [Create a coin collection mechanic](scripting/script-game-behavior.md) - Learn how to track and store players' coin collecting.
    - [Record and display player data](scripting/record-and-display-player-data.md) - Learn how to store, retrieve, and display individual player data visually through a leaderboard.
    - [Create player hazards](scripting/create-player-hazards.md) - Learn how to create a hazard in the water by modifying player behavior and creating a player life cycle.
    - [Script an upgrade button](scripting/script-an-upgrade-button.md) - Learn how to upgrade player jump power by communicating with the Roblox server and handling GUI interactions.

        <a href="https://www.roblox.com/games/14239042199/Island-Jump-Scripting">
        <Button
          color="primary"
          size="medium"
          variant="contained">
          Get the place file
        </Button>
        </a>

   

   </BaseAccordion>

   <BaseAccordion>
   

      
Chapter 3 - Polish the game

   

   


    - [Create basic visual effects](building/create-basic-visual-effects.md) - Learn how to create two different kinds of visual effect using particle emitters.
    - [Customize global lighting](building/customize-global-lighting.md) - Learn how to use global lighting settings to refine the look and feel of your game.
    - [Apply polished assets](building/apply-polished-assets.md) - Learn how to finish your scene by replacing simple parts with complex, imported models.

        <a href="https://www.roblox.com/games/14238807008/Island-Jump-Completed-Sample">
        <Button
          color="primary"
          size="medium"
          variant="contained">
          Get the place file
        </Button>
        </a>

   

   </BaseAccordion>

## Why build with Assistant?

Unlike many game development workflows that rely on multiple third-party tools, Roblox provides the engine, networking, asset marketplace, publishing pipeline, and AI-powered Assistant in a single platform. This allows you to build, test, and publish a multiplayer game without integrating additional tools or services.

Assistant runs inside Studio, so it can create instances, configure properties, and generate scripts in your project. This means you can complete common development tasks without switching between Studio and external tools. For creators who are new to Roblox, Assistant can help reduce the amount of Studio functionality you need to learn before you can start building games.

Throughout this curriculum, you'll find **Build with Assistant** and **Build it Yourself** options. You can follow either workflow. Completing the manual steps can help you understand how Studio works, while using Assistant can help you complete routine tasks more quickly and efficiently.

<table>
  <thead>
    <tr>
      <th>Assistant can help with</th>
      <th>You'll still want to do yourself</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Creating and organizing instances such as folders, models, and parts</td>
      <td>Sculpting terrain and building environments</td>
    </tr>
    <tr>
      <td>Configuring properties and positioning objects according to specific requirements</td>
      <td>Choosing colors, lighting, and visual style</td>
    </tr>
    <tr>
      <td>Generating boilerplate code, including event handlers, leaderboards, RemoteFunctions, and GUI logic</td>
      <td>Designing gameplay and deciding where objects should be placed</td>
    </tr>
    <tr>
      <td>Following detailed tutorial instructions without repetitive copy-pasting</td>
      <td>Playtesting, balancing, and refining the player experience</td>
    </tr>
  </tbody>
</table>

Related: [Subject index](../../../../Indexes/tutorials.md) · [Reference home](../../../../INDEX.md)

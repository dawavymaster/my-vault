---
title: Console development guidelines — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/publishing/console-guidelines.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/publishing/console-guidelines.md
license: CC-BY-4.0 prose; MIT code samples
---

# Console development guidelines

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/publishing/console-guidelines.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

With 200M+ Xbox and PlayStation players, consoles present a major opportunity for you to attract more players. Compared to regular devices, designing for controllers and the 10-foot UI experience of consoles has some special guidelines that you can follow to help your game succeed on consoles.



Games designed for consoles always need to provide [content maturity information](../promotion/content-maturity.md) to ensure smooth releases and minimize the risk of being removed from consoles.



## Build for the 10ft experience

When on consoles, players are typically sitting 8–10 feet away from the screen.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/console/10ft-Experience.png)



Implement your UI using relative sizes and relative positions to measure everything as percentages of a frame. Incorporate a scale factor to all UI sizes by:

- Developing for lower resolutions first.
- Using relative positions and [UISizeConstraint](../../reference/engine/classes/UISizeConstraint.md) to scale the UI.
- Creating designs that take into consideration large screen sizes, based on [GuiService.ViewportDisplaySize](../../reference/engine/classes/GuiService.md), where [Large](../../reference/engine/enums/DisplaySize.md) represents most TVs or larger.
- Implementing [ScrollingFrame](../../reference/engine/classes/ScrollingFrame.md) to reduce clutter on screen as the UI scales up.

Note that some TVs will not show content fully to the edges of the screen due to historical and technical limitations, so you should put UI elements in TV‑safe areas to ensure important game elements are always visible.



[Upstream media: An example illustration showing the dimensions of the TV-safe and unsafe zone.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/console/TV-Safe-Area.png)

The blue area represents the TV-unsafe zone




## Design for controllers

Console games receive commands from players through input controllers, which require special designs for smooth interactions.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/console/UI-Navigation.png)



Apply the following concepts to simplify the UI design for consoles:

- **Accessible navigation control** — Baseline navigation, including the four directions, select, and back, controls how players get around and interact with your content on consoles. Make sure players can reach all UI elements using these basic navigation controls, so they can easily access every interactive part of your game.

- **Default controller navigation** — Roblox provides both directional selection and virtual cursor as out‑of‑the‑box solutions, but if you have specific UI layouts, it's recommended that you think about bespoke controller navigation.

- **Minimal controller input complexity** — Unlike tappable or clickable input methods, console players navigate by pressing one button at a time, so an action that takes one move on other devices might take extra moves with a controller. Make sure that key actions in your game only take a few moves to access.

- **No chat window** — Regardless of how you customize the chat system, [disable the chat window](../../chat/chat-window.md#chat-window-configuration) for console games.



As controllers aren't just for consoles and VR but also are available on devices such as desktop and mobile, minimizing the number of moves needed can enhance the UI for all devices and input types in addition to PlayStation and Xbox.



### Add supplemental control

Unlike mobiles and desktops, navigation is always sequential on consoles, so players can't jump between far away elements as quickly as on other devices. To enhance the speed of navigation, consider adding additional buttons and shortcuts for essential in-game actions.

### Accommodate dynamic button icons

As your game expands to more platforms, be sure to show button icons that match different devices.



If you're showing bindings from the [Input Action System](../../input/input-action-system.md), use [InputActionLabel](../../reference/engine/classes/InputActionLabel.md) for a no-code way to keep button icons in sync across devices. See [displaying bindings](../../input/input-action-system.md#displaying-bindings) for details.



For other input hints, [UserInputService](../../reference/engine/classes/UserInputService.md) has two methods available that can achieve this:

- [UserInputService:GetStringForKeyCode()](../../reference/engine/classes/UserInputService.md) can convert the US query key codes to console keyboard layouts. It's helpful for showing your custom assets as button icons to match the look and feel of your game.

- [UserInputService:GetImageForKeyCode()](../../reference/engine/classes/UserInputService.md) returns Roblox default icons for the requested [KeyCode](../../reference/engine/enums/KeyCode.md) as easy drop-in replacements.

  <table>
  <thead>
    <tr>
      <th>Key Code</th>
      <th>Xbox Image</th>
      <th>PlayStation Image</th>
      <th>String</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[KeyCode.ButtonA](../../reference/engine/enums/KeyCode.md)</td>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/ButtonA-Xbox.png)</td>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/ButtonA-PS.png)</td>
      <td>`ButtonA`</td>
    </tr>
    <tr>
      <td>[KeyCode.ButtonX](../../reference/engine/enums/KeyCode.md)</td>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/ButtonX-Xbox.png)</td>
      <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/cross-platform/ButtonX-PS.png)</td>
      <td>`ButtonX`</td>
    </tr>
    <tr>
      <td>[KeyCode.One](../../reference/engine/enums/KeyCode.md)</td>
      <td>n/a</td>
      <td>n/a</td>
      <td>`1`</td>
    </tr>
    <tr>
      <td>[KeyCode.Five](../../reference/engine/enums/KeyCode.md)</td>
      <td>n/a</td>
      <td>n/a</td>
      <td>`5`</td>
    </tr>
  </tbody>
  </table>

## Provide haptic feedback

One unique advantage of controllers is the capability of providing haptic feedback by physically vibrating the controller to engage players' sense of touch. You can use [HapticEffects](../../reference/engine/classes/HapticEffect.md) to enhance player immersion and provide useful feedback.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/console/Haptic-Feedback.png)

Examples that can be more immersive with haptic feedback include:

- Physically dramatic events, such as explosions or collisions.
- Events that require player attention, such as a doorbell ring or a new customer entering the shop.
- UI action notifications, such as scrolling to the end of a list or clicking on a disabled button.

[HapticEffects](../../reference/engine/classes/HapticEffect.md) also allow you to control the position and radius of vibrations for different purposes and to maintain the consistency with which actions trigger feedback. Design haptics carefully and avoid overuse, as players might find constant vibrations unpleasant and annoying.

## Adapt progressive disclosure

Progressive disclosure defers advanced or rarely used features to a secondary screen. It's one of the best ways to declutter your UI and make it easy to use. For the console UX, it's common and faster to have the player go in and out of screens rather than fitting everything onto one screen like designing for desktops.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/console/Progressive-Disclosure.png)

## Provide audio feedback

Unlike desktop or mobile interfaces, on which interactions are typically silent or rely on subtle haptic feedback, you can add sound effects to improve console interactions. When players navigate through the UI using a controller, consider incorporating sound effects to confirm selections or signal menu traversal, which can elevate the overall game.

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)

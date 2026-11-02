---
title: Emergency Response interface
tags: [research, reference, ui, figma]
date: 2026-10-14
reference_id: R098
---
# Emergency Response interface

Reference image: **2414 × 1362 pixels**. [Original image](../Media/R098/reference.jpeg) · [Coordinate review grid](../Media/R098/coordinate_grid.jpg). Creator/source: chenami. [Source context](https://devforum.roblox.com/t/chenami-user-interface-portfolio-uiux/455344). Source page/screenshot date: 2025-08-08T03:22:16.080Z.

Review scope: inspected static image; no interaction or animation playback inferred. Pixel dimensions are measured from the saved file. Layout descriptions are visual observations, not recovered Figma values. Proposed behavior and construction below are design analysis.

![Emergency Response interface](../Media/R098/reference.jpeg)

## Visible team-selection scene
The Emergency Response portfolio image shows a dark full-screen team-selection overlay above a dimmed city environment. Across the top are tabs for Teams, Players, Cash, Servers, and Tutorial. Teams has a gold underline and warmer text, making it the active section. A currency amount sits at the upper right beside a cash symbol and a close control. Below, a large Choose a team heading is followed by a sentence explaining that different teams have different roles in Emergency Response: Liberty County.

Five tall cards form a single row. Their visible labels are Civilian, Sheriff, Firefighter, Police, and DOD. Each has a short placeholder description and a large Roblox character render. The civilian wears sunglasses and casual clothes; the sheriff has a brimmed hat, glasses, and a pale uniform; the firefighter has a helmet, face protection, reflective clothing, and a red tool or nozzle; the police character wears a blue uniform; the final construction-style character wears a yellow hardhat and reflective workwear. Small occupancy fractions sit near several lower edges, while a padlock appears on the Sheriff card. The final acronym is recorded as visible text rather than silently corrected to an assumed department name.

## Character rendering and appeal
The strongest feature is the use of actual stylized character bodies as the primary category illustration. The costumes and props explain roles faster than the short text. Each figure extends close to the card edges, creating a sense of presence. The civilian's relaxed expression, the sheriff's hand gesture, and the firefighter's forward-facing equipment give the cards different personalities. This supports an important project preference: real Roblox renders can be expressive and premium when pose, crop, lighting, and costume are handled deliberately.

The dark background keeps attention on the figures, but several card edges and costume shadows merge together. The cards are not equally readable in silhouette. The firefighter is separated by bright reflective strips, while the police figure partly blends into the adjacent panel and dark world. A production pass should test each render against the actual card background, not only against a neutral modeling viewport. Edge lights can help, but they should reinforce form rather than produce a glowing sticker around every character.

## Role clarity and missing states
The card titles are easy to scan because they share a strong size and position. The descriptions are visibly generic placeholders, so the screenshot does not demonstrate how well players understand the differences between roles. Occupancy fractions imply capacity, but the meaning of the denominator and the behavior of a full team are not shown. The lock on one card signals restricted access without explaining the unlock condition. These are content and state gaps, not cosmetic problems that can be solved by adding more gradients.

For SMASH hero selection, a similar card row could introduce a small starter roster or a mode-specific class choice. Each card should pair a recognizable character with a concise role statement and an honest availability state. If a hero is locked, say how to unlock it. If a team is full, show that state explicitly and offer a useful next action. Do not use a generic lock to cover every kind of unavailability, because ownership, match restrictions, cooldowns, and capacity require different responses.

## Camera and pose design
The reference demonstrates how portrait cameras can communicate personality without a cinematic sequence. A slight torso turn, a prop angled toward the viewer, and a readable face can make a static card feel alive. For SMASH, define camera height, focal length or field of view, target point, and crop margins for each portrait family. Avoid using one rigid crop for every body type. A large armored character may need more shoulder room, while a small character may need a closer camera to remain identifiable.

Keep the pose within the character's believable range. A heavy hero should not be balanced on an implausible toe merely to fill the card diagonally. Hands should contact props correctly, and weapons should not pass through the frame's text region. Capes and long accessories can create useful negative space, but they should not hide the face or status label. The card is a communication asset: its pose should answer who this is and what they feel like before it demonstrates animation complexity.

## Interaction proposal
Selecting a team or hero should produce an immediate stable focus state. A restrained border change and a slightly clearer portrait can be enough. If a preview animation plays, it should not change the card's hit area or push neighboring cards. The action that commits the choice should be labeled clearly, especially if selecting a card only opens details. Controller focus needs a visible route across the row, and a locked card should remain inspectable if its unlock information is useful.

On smaller screens, the row should become a controlled horizontal list or a grid with fewer columns. Preserve the face and role label before decorative body area. If the player scrolls, keep the selected card in view and maintain its relative position after returning from details. A full-screen overlay should also manage input focus consistently, so a click intended for a card does not activate the world behind it. These are proposed interaction requirements; the still cannot establish the original behavior.

## Production test
In Figma, use a card component with separate portrait, role text, availability, and capacity slots. Test long descriptions, full capacity, locked access, loading portraits, and unavailable server data. Use the current project's typography and rarity rules rather than copying the source's labels or historical economy. Then validate in a real Roblox viewport with bright and dark world backgrounds. Ask a new player to identify each role, explain why one is unavailable, and make a selection using touch and controller. The reference is valuable for expressive Roblox portrait direction and a clear top-level choice. Its placeholder descriptions and unexplained availability markers show why visual polish must be accompanied by complete state design.

Related: [Reference index](../Reference%20index.md), [UI creation](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/UI%20creation%20and%20Figma.md).

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Responsive HUD and input continuity](../../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md)
- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md)

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->

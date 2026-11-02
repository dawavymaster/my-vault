---
title: What makes game UI look authored, not generated
tags: [ui, graphic-design, art-direction]
date: 2026-10-25
---
# What makes game UI look authored

## Purpose
Name the positive qualities of professional game UI so Claude designs toward something, not just away from AI tells.

## Mechanism
Evidence from the games studied:
- **A concept drives every choice.** Persona's UI lead Masayoshi Suto treated UI as "graphical entertainment"; Persona 5's red/black/white palette and ransom-note type come from its rebel theme. He prefers filled shapes over gradients (Famitsu interview as reported).
- **Hierarchy by size, colour and placement**: Persona 5's selected item grows and turns blue against red; battle actions surround the active character with secondary info in corners (Mechanics of Magic analysis).
- **Function over decoration where it matters**: Guilty Gear Strive's team moved the Burst icon to follow the draining health bar to reduce eye travel, shrank the R.I.S.C. gauge for newcomers, and enlarged the hit counter because models hid it. They also said the beta UI wasn't "rock" enough: style must match the game's identity, and roughly 80% of beta complaints were about UI.
- **A documented visual language**: Riot/Respawn job postings ask designers to work within an established visual language and readability standard; Apex uses a core template with modular components for its cosmetic browser.
- **Consistency**: Roblox's own UI guidance: same colours for the same stat everywhere, one close-button style and position, one warning colour, a written style guide.

## Application to SMASH
Inked Steel already is the concept: "real materials underneath, comic ink on top". Authored qualities to enforce:
1. Every screen has **one big idea** (Shop: today's featured skin large, others smaller).
2. Materials: gunmetal plates, bevelled gold trims, halftone in shadow zones only.
3. Ink: 3 px outlines and a soft bottom-right shadow on every panel.
4. Angles: cut corners, slanted bars and tags (level/cash parallelograms in the owner's reference).
5. Comic moments are rare (Bangers, starbursts: max one on screen).
6. Function: HP numbers unified, no debug text, nothing under the bottom nav.

## Failure checklist
- [ ] Screen has no clear focal element.
- [ ] Style elements without a reason in the Inked Steel concept.
- [ ] Decorative effects on information that must be read fast (combat HUD).
- [ ] Inconsistent close buttons or currency displays across screens.
- [ ] AI-look tell: interchangeable with any mobile game template.

## Sources
- DTNext article on Suto's menus (search summary), https://www.dtnext.in/amp/story/edit/exuberant-video-game-menus-designed-with-da-vinci-in-mind-807823. Secondary.
- Segabits, Famitsu interview with Persona 5 leads (search summary), https://segabits.com/?p=54918. Secondary translation.
- Mechanics of Magic, "Visual Design of Games: Persona 5", https://mechanicsofmagic.com/2022/04/23/visual-design-of-games-persona-5/ (read). Analysis blog.
- EventHubs, Strive developers on UI, https://eventhubs.com/news/2020/jun/02/our-team-discussing-critical-user-interface-issues-create-finalized-design-guilty-gear-strive-developers-address-concerns-ui (read). Developer quotes via press.
- Roblox UI/UX design, https://create.roblox.com/docs/production/game-design/ui-ux-design (read). Official.
- EA/Respawn Apex UI intern posting (search summary), https://ea.gr8people.com/jobs/180156/ui-design-intern-apex-legends. Job posting.

## Evidence limits
No primary Valorant/Apex/Fortnite UI art-direction talks were found; claims about them are limited to job postings and third-party notes.

## Next exercise
Write one sentence "big idea" per SMASH screen (lobby, heroes, collection, shop, profile, settings, quests, HUD, loading) in the UI note.

Related: [INDEX](INDEX.md) · [UI anti-AI-look checklist](29%20UI%20anti-AI-look%20checklist.md) · [Persona 5 lessons](34%20Persona%205%20stylised%20UI%20lessons.md) · [Fighting-game HUD lessons](35%20Fighting-game%20HUD%20lessons.md)

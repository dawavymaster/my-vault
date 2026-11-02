---
title: Diegetic, spatial and meta UI options for SMASH
tags: [ui, diegetic, spatial, hud, theory]
date: 2026-10-25
---
# Diegetic, spatial and meta UI for SMASH

## Purpose
Use the standard four-way UI classification to decide where SMASH information should live.

## Mechanism
Fagerholt and Lorentzon's framework crosses two questions: is it part of the story world (diegetic)? is it placed in 3D space (spatial)?
- **Non-diegetic**: classic HUD, outside the world (health bars).
- **Diegetic**: an object in the world the character could see (Dead Space's spine health bar, Metro's watch).
- **Spatial**: in 3D space but not a world object (Left 4 Dead outlines, Fable 3 trail).
- **Meta**: screen-space effect that represents the fiction (blood on the screen in Modern Warfare 2).
The Game Developer overview advises using diegetic/spatial/meta where the fiction allows and non-diegetic when legibility or consistency requires.

## Application to SMASH
| Info | Best type | Why |
|---|---|---|
| HP, ult, abilities | Non-diegetic HUD | must be fast and constant in a fighter |
| Enemy names/HP over heads | Spatial (BillboardGui) | ties info to the body; avoid overlap (audit found overlapping tags) |
| Low HP | Meta (red ink vignette with halftone at edges) | comic-themed feedback without numbers |
| KO, ULTIMATE READY | Non-diegetic comic callout (Bangers starburst) | big moment, max one at a time |
| Lobby info (roster status podium, quest boards) | Diegetic (SurfaceGui on Hall of Justice props) | the lobby already has roster podiums in captures |
| Round countdown | Non-diegetic plate above nav | Inked Steel layout rule |

## Failure checklist
- [ ] Combat-critical info only diegetic (too slow to read).
- [ ] Overhead tags overlapping each other.
- [ ] Meta effects covering the action.
- [ ] Diegetic screens with unreadable text at play distance.

## Sources
- Game Developer, "User interface design in video games", https://www.gamedeveloper.com/design/user-interface-design-in-video-games (read). Secondary article.
- O'Reilly/Packt "Four game interface types" (search summary), https://www.oreilly.com/library/view/mastering-ui-development/9781787125520/78296d1f-f5be-4af9-8ed6-b47ece9c8bda.xhtml. Book excerpt.
- Original thesis (Fagerholt and Lorentzon 2009, "Beyond the HUD") not opened.

## Evidence limits
Framework from secondary summaries; the original thesis was not read.

## Next exercise
Mock the low-HP meta vignette in Figma (halftone red edge) and test readability over a combat capture.

Related: [INDEX](INDEX.md) · [Fighting-game HUD lessons](35%20Fighting-game%20HUD%20lessons.md) · [Mobile and safe areas](42%20Mobile%20and%20safe%20areas%20in%20Roblox%20UI.md)

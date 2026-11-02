---
title: Studio lessons - Riot Valorant
tags: [research, claude-campaign, track-o, studios, riot, valorant, art-direction]
date: 2026-10-25
---
# Studio lessons - Riot Valorant

## Purpose
Translate Riot's stated Valorant art direction into modelling and texturing rules for SMASH, a game that also has to run on weak hardware and stay readable in fast combat.

## Mechanism
From the Inverse interview with art director Moby Francke (secondary, read):
- The style is "illustrative": between realism and cel-shaded animation, built on clean lines, simple gradients and angular forms. The angular, graphic approach is a fixed foundation.
- Readability of lighting, characters, weapons and abilities on any hardware was critical; the goal was a game everyone can play, not the most beautiful game. Francke's shorthand: it has to run on low-end machines in places like Brazil's favelas.
- Hands were enlarged so weapons read clearly.
- Character design communicates role at a glance.
- Environment detail comes from signage, graffiti, materials and architecture.
- Skins have limits on how much they can change a character's silhouette.

From a Cog Connected report (seen as a search summary): fidelity would only be raised if readability and performance targets were met.

Track E already used Riot's League "clarity" article (skin changes as a shared bucket) ([What earns a 3D piece](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/18%20What%20earns%20a%203D%20piece.md)).

## Application to Smash Universe
1. **Readability and performance are gates, fidelity is optional.** Don't raise triangle counts or texture sizes until a prop reads at gameplay distance and stays in budget.
2. **Simple gradients, clean shapes.** Valorant's "simple gradients" matches Valve's value gradient: one broad gradient per material beats noisy detail.
3. **Enlarge what must be read.** R6 has no hands; enlarge weapon heads, gems and emblems rather than detailing them ([Prop scale on a blocky R6 body](21%20Prop%20scale%20on%20a%20blocky%20R6%20body.md)).
4. **Skins must not break the silhouette contract.** A skin's props should keep the hero's identity silhouette (shield stays a shield-sized shape) unless the owner asks otherwise.
5. **Environment storytelling without text.** Valorant uses signage and graffiti; SMASH can't put text in textures, so tell stories with props, materials, wear and shapes.

## Failure checklist
- [ ] Added detail before passing readability at gameplay distance.
- [ ] Skin prop silhouette unrecognisable as the hero's.
- [ ] Noisy textures where one gradient would do.
- [ ] Environment storytelling relying on text signage.

## Sources
- [secondary] Inverse, "We're not trying to make the most beautiful game ever" (Moby Francke interview), https://inverse.com/gaming/valorant-art-style-interview-moby-francke. Read via fetch.
- [secondary] Cog Connected, Riot Games talks about developing Valorant, https://cogconnected.com/2020/06/riot-games-talks-developing-valorant-black-licorice-culture/. Search summary only.
- [lead] Rookies portfolio pieces imitating Valorant style (hand-painted, value separation), https://www.therookies.co/entries/51102 and https://www.therookies.co/entries/27014. Search summaries only; fan work, not Riot.
- [vault] E 18 (Riot clarity article). Read.

## Evidence limits
No Riot primary source (dev blog or talk) was read this session; the interview is a journalist's report with quotes.

## Next exercise
Look for Riot's own Valorant art dev blog posts via link-following from playvalorant.com news pages in a later session and update this note.

Related: [Track O index](INDEX.md) · [Studio lessons - Blizzard and Overwatch](62%20Studio%20lessons%20-%20Blizzard%20and%20Overwatch.md) · [Shape language for hero props](20%20Shape%20language%20for%20hero%20props.md) · [Triangle budgets by asset class](26%20Triangle%20budgets%20by%20asset%20class.md)

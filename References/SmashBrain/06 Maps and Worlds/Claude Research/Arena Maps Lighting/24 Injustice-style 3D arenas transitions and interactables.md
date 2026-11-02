---
title: Injustice-style 3D arenas, transitions and interactables
tags: [maps, injustice, dc, arena, cinematic, research, track-n]
date: 2026-10-25
---
# Injustice-style 3D arenas, transitions and interactables

## Purpose
The owner's summary of SMASH is "Injustice: Gods Among Us in Roblox form". This note looks at how Injustice stages are built: DC locations, interactables, transitions and a hyper-real cinematic look. It then sorts which parts carry over to a free-roaming Roblox battlegrounds arena and which don't.

## Mechanism (own words)
- **Locations:** Injustice stages are iconic DC places (Batcave, Metropolis, Fortress of Solitude, Arkham, Swamp Thing's swamp). Each has several connected sections.
- **Transitions:** a heavy attack near a corner launches the opponent through a scripted transition animation into the next section. These are cinematic set pieces, since the fight is played on a 2.5D line ("fightline").
- **Interactables:** each section has objects used differently by class. Power characters lift and throw; gadget characters rig or use them. Both systems can be switched off.
- **Visual style:** Atomhawk, which worked on Injustice 2 for over three years, describes a hyper-real target with cinematic lenses and realistic rendering. Key shots and cinematics set a location's mood without the fightline's limits.
- **Fightline concept art:** Atomhawk produced it for locations from Arkham Asylum to the Fortress of Solitude, and "breakouts" (renders of usable objects) for the interactables.

## Application to Smash Universe
| Injustice feature | Carries over? | SMASH adaptation |
|---|---|---|
| Iconic DC location per stage | **Yes**, already done | Metropolis, Gotham, Kahndaq, Watchtower, Hall of Justice lobby, Batcave |
| Multi-section stages | **Partly** | SMASH arenas are free-roaming, so "sections" are pockets. They're joined by routes, not scripted cuts |
| Stage transitions | **Rarely** | A scripted cut would take control from 4 other FFA fighters. Possible only in Duels, as a G-ultimate-like moment, or as part of a hero's G cutscene that throws the victim through a wall |
| Class-based interactables | **Yes, small** | One prop type per map, used differently by heavy, gadget and speedster archetypes ([12](12%20Interactables%20and%20destructible%20props.md)) |
| Toggle for interactables | **Yes** | A server attribute ([22](22%20Competitive%20variants%20and%20hazard%20toggles.md)) |
| Hyper-real lighting | **Adapted** | SMASH's blocky R6 and Inked Steel UI call for "comic-ish but realistic-ish": Realistic LightingStyle with readable, slightly stylised values, not photoreal grading |
| Cinematic key shots | **Yes, for cutscenes** | Each map gets 2 to 3 "hero shots" (camera positions) for MVP and ultimate cutscenes, planned during layout. Ties to [MVP cutscene](../../../01%20Cutscenes/SMASH%20Production/MVP%20cutscene.md) and track J |

**Why it matters for art direction:** Injustice keeps a DC location recognisable mainly through **landmark set pieces placed in the background** (the Daily Planet globe, the Batcomputer) while the fight band stays clean. That matches the Smash three-band rule ([20](20%20Smash%20stage%20design%20philosophy.md)).

## Failure checklist
- [ ] Building a scripted transition into FFA, which takes control from bystanders.
- [ ] Interactables added without the toggle.
- [ ] Photoreal grading that fights blocky R6 characters.
- [ ] Iconic landmarks placed in the fight band, where they block lanes, instead of the mid band.
- [ ] No planned camera positions for cutscenes in a new map.

## Sources (what was read)
- Wikipedia, [Injustice: Gods Among Us](https://en.wikipedia.org/wiki/Injustice:_Gods_Among_Us): gameplay section, first 100k characters fetched.
- Atomhawk, [Injustice 2 project page](https://atomhawk.com/project/injustice-2/): read via a summary fetch.
- Search leads only, not read: an ArtStation Magazine "NetherRealm Injustice 2 art blast" and an Italian interview with Atomhawk.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) ("Injustice in Roblox form", Inked Steel).

## Evidence limits
- No NetherRealm environment-art talk was found. Details are from encyclopaedic and outsource-studio pages.

## Next exercise
For Metropolis, choose 3 cutscene camera positions with clear sky and landmark framing. Write them as CFrames in the map note, to be verified in Studio by a later session.

Related: [12 Interactables and destructible props](12%20Interactables%20and%20destructible%20props.md) · [27 Art direction pillars](27%20Art%20direction%20pillars%20for%20a%20superhero%20arena%20roster.md) · [28 Metropolis art direction](28%20Metropolis%20art%20direction.md) · [INDEX](INDEX.md)

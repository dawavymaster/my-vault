---
title: Track D source ledger and gaps
tags: [vfx, sources, ledger, research-record]
date: 2026-10-25
---
# Track D source ledger and gaps

## Purpose
Record exactly what this track read, at what depth, and what it couldn't reach, so later sessions don't over-trust these notes or repeat the work.

## Mechanism (own words): evidence states
- **Read:** fetched and summarised by a reading model.
- **Snippet:** search-result summary only.
- **Local import:** the vault's pinned Roblox creator-docs snapshot (commit 70a0110, imported 2026-10-17), read directly.
- No video was watched and no Studio, Blender or Forge operation was performed in this track.

## Ledger
| Source | URL / path | State | Used for |
|---|---|---|---|
| VFX Apprentice: 10 League VFX style-guide tips | https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips | read | hierarchy, value, colour, timing, duration |
| VFX Apprentice: timing | https://www.vfxapprentice.com/blog/the-soul-of-effects-what-is-timing-in-vfx | read | phases, heartbeat pacing |
| VFX Apprentice: Riot head of creative | https://www.vfxapprentice.com/blog/riot-games-head-creative-vfx-artist-needs | read | shape, timing |
| VFX Apprentice: flipbooks | https://www.vfxapprentice.com/blog/what-are-flipbooks-in-games | read | flipbook authoring |
| VFX Apprentice: Genshin breakdown | https://www.vfxapprentice.com/blog/genshin-impact-stylized-vfx-breakdown | read | anime layering, impact frames |
| VFX Apprentice: AoE | https://www.vfxapprentice.com/blog/area-of-effect-aoe-in-games | read | telegraphs, perspective |
| Riot portfolio guidance | https://www.riotgames.com/en/portfolio-and-reel-suggestions | read | fundamentals |
| League dev: VFX updates | https://www.leagueoflegends.com/en-au/news/dev/dev-behind-the-scenes-of-vfx-updates/ | read | readability over theme |
| League Nexus VFX style guide (2017) | nexus.leagueoflegends.com/en-us/2017/10/dev-leagues-vfx-style-guide | snippet (redirects) | goals and levers |
| Realtime VFX lightning critique | https://realtimevfx.com/t/lightning-strike-stylized-what-do-you-guys-think-update/1972 | read (community) | punch checklist, lightning |
| Realtime VFX GDC 2017 bootcamp announcement | https://realtimevfx.com/t/announcing-the-first-ever-vfx-boot-camp-at-gdc-2017/1205 | read | speaker landscape |
| Game Developer: combat impact | https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games | read | hit-stop, trails, shake |
| Wave Motion Cannon: Mob Psycho flames | https://wavemotioncannon.com/2016/09/18/articulating-mob-psychos-flames/ | read | anime effects motion |
| Yutaka Nakamura (Wikipedia), Animetudes Kanada style | https://en.wikipedia.org/wiki/Yutaka_Nakamura · https://animetudes.com/2021/07/09/the-kanada-style-now/ | snippet | debris and smoke style |
| GG Xrd GDC 2015 talk | https://gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The | snippet (PDF host refused connection) | context only |
| GDC 2018 VFX bootcamp (Lyndon, Woodward) | https://gdcvault.com/play/1025301 | snippet (vault under maintenance) | context only |
| Hit-stop practitioner posts | https://sonichurricane.com/?p=1043 · https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ | snippet | freeze lengths |
| Elemental Magic (Gilland) | https://www.oreilly.com/library/view/elemental-magic/9780240811635/ | snippet | effects animation curriculum |
| Roblox ParticleEmitter, Beam, Trail, Attachment, BloomEffect, ColorCorrectionEffect, PointLight references | `08 Scripting and APIs/Development Encyclopedia/Official Roblox Reference/Documents/reference/engine/classes/` | local import | engine facts |
| Roblox guides: particle emitters, beams, post-processing, performance (improve) | same `Documents/effects/`, `environment/`, `performance-optimization/` | local import | caps, costs, shapes |
| Roblox tutorials: explosions, custom particles, laser beams, basic VFX curriculum | `Documents/tutorials/...` and https://create.roblox.com/docs/tutorials/use-case-tutorials/vfx/use-particles-for-explosions | local import + read | official example values |
| Roblox lighting docs | https://create.roblox.com/docs/environment/lighting | read | LightingStyle |
| DevForum: Highlights to 255 (2025-11-10) | https://devforum.roblox.com/t/lights-camera-more-highlights/4061534 | read (official staff post) | engine change |
| DevForum: Creator Roadmap 2025 Summer | https://devforum.roblox.com/t/creator-roadmap-2025-summer-update/3880746 | read | roadmap check |
| DevForum: release notes 690; robloxapi Lighting changelog | https://devforum.roblox.com/t/release-notes-for-690/3930113 · https://robloxapi.github.io/ref-temp/class/Lighting.html | snippet | light culling, security change |
| DevForum: Intro to VFX particles (VisuallyFX) | https://devforum.roblox.com/t/introduction-to-vfx-particles/2068650 | read (community) | ZOffset layering |
| DevForum: Breakdown on how VFX work | https://devforum.roblox.com/t/breakdown-on-how-vfx-work/1827443 | read (community) | Emit pattern |
| DevForum: Emit() not running | https://devforum.roblox.com/t/emit-not-running/2851677 | read (community) | same-frame emit issue |
| DevForum: Lightning Beams v1.1 | https://devforum.roblox.com/t/843534 | read (community) | lightning construction |
| DevForum: Sine VFX plugin (2026-08-11) | https://devforum.roblox.com/t/plugin-sine-vfx-a-vfx-plugin-for-roblox-studio/4803771 | read (community) | tool landscape |
| VFX Forge itch page, particle and beam docs | https://zilibobi.itch.io/vfx-forge · https://docs.zilibobi.dev/vfx-forge/effects/particle/ · https://docs.zilibobi.dev/vfx-forge/effects/beam/ | read | Forge mapping |

Totals: 24 web pages read in full, about 12 sources used from search snippets only, and 14 local official-doc files read.

## Gaps (honest)
- **Search budget exhausted** partway through (shared session limit). No YouTube or TikTok creator tutorials, no battlegrounds-game VFX breakdowns (Jujutsu Shenanigans, Strongest Battlegrounds), and no r/robloxgamedev threads were reached. Community battlegrounds technique in these notes (ground-flat ring via VelocityPerpendicular, for example) is labelled as such and still needs verifying.
- No Overwatch-specific or Valorant-specific VFX talk was found. GDC Vault was in maintenance.
- No anime footage, reference clips or Studio tests in this track. All recipes are untested proposals.
- The 2025-26 Roblox release-note sweep is incomplete ([engine changes](27%20Engine%20changes%202025-2026%20for%20VFX.md)).
- No ice-, gold- or lantern-specific AAA source. Those recipes lean on general principles plus vault studies.

## Evidence limits
Reading-model summaries can drop detail; the key numbers were taken from summaries of the fetched pages.

## Next test
A follow-up session with fresh search budget should: (1) find 3-5 Roblox battlegrounds VFX creator tutorials and log techniques with timestamps; (2) sweep the 2025-26 release notes; (3) build and capture the punch, haymaker and aura recipes.

Related: [Track index](INDEX.md) · [Claude VFX prompt and self-review pack](40%20Claude%20VFX%20prompt%20and%20self-review%20pack.md)

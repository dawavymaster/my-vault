---
title: Studio practice source boundaries and access status
date: 2026-10-24
tags: [smash, professional-library, sources, community, evidence]
type: source-register
implementation: false
---

# Source boundaries and access status

The 52 studies are original production exercises. Primary technical sources establish bounded capability context; historical studio sources supply professional context; community posts supply unverified reports and research questions. These categories are not interchangeable. No source quotations are reproduced. Short factual summaries are centralized here to avoid repeating a source across many notes. The [source manifest](source-manifest.json) records URLs, read modes, reuse, and discovery limits.

## New primary and creator-authored readings

**A — [Roblox AnimationPriority](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/AnimationPriority.yaml).** Full enum description read in the official repository. Concurrent tracks are evaluated per joint by priority and weight, with same-priority contributions blended according to their weights. The priority ordering is not the numeric ordering of the enum values. This is technical context for experiments, not a diagnosis of any current SMASH defect.

**B — [Roblox particle emitters](https://create.roblox.com/docs/effects/particle-emitters).** Article body read. The documentation describes particles as customizable 2D images emitted into the world, with controls for appearance, motion, emission, and flipbooks. It identifies screen coverage, overlap, quality settings, and texture memory as relevant considerations. The studies propose visual and profiling checks rather than copying numeric limits into universal budgets.

**C — [Roblox Beam](https://create.roblox.com/docs/reference/engine/classes/Beam).** API surface and published examples read. The examples demonstrate attachment-based endpoints and controls for curve, width, texture, and camera-facing presentation. Some generated page descriptions were sparse; no undocumented property behavior is inferred. The notes do not claim that a particular visual reference uses beams.

**D — [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve).** Script computation, memory, and physics sections read. The guidance discusses expensive repeated work, retained references and connections, and simulation complexity, with measurement-oriented tools and mitigations. No SMASH profiling was performed for this library; every optimization protocol remains a proposed experiment until measured in the actual project.

**E — [Roblox client-server boundary guidance](https://github.com/Roblox/creator-docs/blob/main/content/en-us/scripting/security/client-server-boundary.md).** Official repository text read through input validation, weapon-targeting guidance, and rate-limiting examples. It requires server-side validation appropriate to client-triggered operations, including context, types, values, and frequency. The studies apply this as defensive design context; no live security testing or complete implementation is claimed.

**F — [Microsoft XAG 117](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117).** Guideline body read, including motion settings and UI movement discussion; embedded media not viewed. The guidance addresses optional visual distractions and camera-related motion controls, with scope distinctions for core gameplay. The proposed equivalents are not accessibility certification or medical assurances.

**L — [Plebarae portfolio](https://plebarae.com/).** Creator-authored page text read; three published still images were downloaded and visually inspected. The page describes a brief, blockout, polish, and delivery process and presents named VFX examples. Credits and performance claims remain creator claims. No embedded video, audio, frame timing, or runtime cost was reviewed. See [the still-image record](REFERENCE%20STILLS.md) for exact evidence boundaries.

## Reused primary reading from the preceding studio expansion

These sources were read in the preceding pass. Their bounded factual capsules remain in [the preceding source register](../../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/Second%20Pass/Player%20Experience%20and%20Production/SOURCES.md); this library adds no second synopsis. Their methods are historical examples, not guarantees of current Roblox behavior or commercial success.

- **G:** [Patrick Miller, Riot, 2XKO Live Balance Philosophy](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/), 2025-11-17; article body read.
- **H:** [Capcom Street Fighter 6 account](https://www.capcom.co.jp/ir/english/data/pdf/annual/2023/annual_2023_teach.pdf), 2023; two-page extracted report text read.
- **I:** [Mike Ambinder, Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf), 2009; all 68 slides' extracted text previously read.
- **J:** [Derek Lieu, Tell, Show, Repeat](https://www.derek-lieu.com/blog/2023/4/9/tell-show-repeat-the-2nd-easiest-game-trailer-to-make), 2023-04-09; article body read, embedded trailers unviewed.
- **K:** [Supergiant Olympic Update account](https://www.supergiantgames.com/blog/hades2-olympic-update/), 2024-10-16; article body read, embedded trailer unviewed.

## Community evidence read

**R1 — [R6 Animating Problem, r/robloxgamedev](https://www.reddit.com/r/robloxgamedev/comments/1c4f5sx/r6_animating_problem/).** Original post and relevant replies read. Participants discuss an authoring problem and proposed rig-related fixes; one reply reports that the suggested root condition already holds without solving the problem. This is anecdotal diagnostic context, not verified engine behavior. Images were not inspected.

**R2 — [Animation Bug, r/RobloxDevelopers](https://www.reddit.com/r/RobloxDevelopers/comments/1uldnue/animation_bug/).** Original report read. Its author attributes a successful correction to a PrimaryPart change. No independent reproduction was performed. The report is retained to teach hypothesis formation, not to prescribe a universal fix.

**R3 — [Eclipse discussion, r/Robloxanimation](https://www.reddit.com/r/Robloxanimation/comments/1x73zpw/how_do_you_feel_about_eclipse_animator/).** Selected substantive post and replies read. Participants describe learning friction, workflow differences, and alleged camera issues or fixes. Those statements are unverified. Relative dates and pricing discussion were inconsistent across retrieval views, so no current price, installed-version behavior, or official capability is inferred. Embedded media was not viewed.

## Discovery and access limitations

- [DevForum R6 walk-animation tutorial](https://devforum.roblox.com/t/how-to-fix-this-r6-walk-animation-bug/2226262): search metadata/snippet discovered; direct body request returned a JavaScript verification page. Code and full tutorial were not read or adopted.
- [Eclipse official tutorial candidate](https://www.youtube.com/watch?v=kBKwmw2hcSk): linked from community discussion; YouTube title/URL discovered, player body unavailable to web retrieval. Not watched here; publisher identity and current instructions require verification before use.
- [Santa Monica GDC 2023 presentations](https://sms.playstation.com/stories/gdc-2023-presentations/media/999): search metadata discovered; direct page required JavaScript. No linked deck or talk was reviewed in this batch.
- [TikTok search](https://www.tiktok.com/search?q=roblox%20vfx%20showcase): web tool could not access it. The parent agent successfully accessed authenticated in-app-browser search. This is a tool-specific failure, **not a claim that TikTok is inaccessible**.

TikTok discoveries supplied by the parent agent are metadata-only: [Haymaker](https://www.tiktok.com/@fadewhizz/video/7685500646224678157), [Santonixs cutscene](https://www.tiktok.com/@santonixs/video/7699065647984020768), [Blovica cutscene](https://www.tiktok.com/@blovica/video/7690294293059161357), [Solodev M1-related preview](https://www.tiktok.com/@solodev_t/video/7695863541395442977), [Solodev power preview](https://www.tiktok.com/@solodev_t/video/7695102365577252128), [JJS VFX template](https://www.tiktok.com/@ein_mayo/video/7691303818155298050), [orb effect](https://www.tiktok.com/@crep_vfx/video/7630571325895036182), and [Vexx_Dev effect](https://www.tiktok.com/@vexxdev1/video/7699539631083212064). The player auto-advanced during the parent's attempt; no stable timing study resulted. No video is credited as continuously viewed or analyzed here.

Independent Eclipse guide sites and video aggregators also appeared in search. They were not promoted to technical authority. No feature, keybind, price, or installation instruction from those sites was adopted into these studies.

Related:
- [Applicability hub](INDEX.md)
- [Competence benchmarks](BENCHMARKS.md)
- [Source manifest](source-manifest.json)
- [Validation](validation.json)

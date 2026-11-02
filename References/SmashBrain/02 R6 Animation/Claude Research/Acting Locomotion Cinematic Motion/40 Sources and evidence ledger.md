---
title: "Track B sources and evidence ledger"
tags: [research, sources, evidence, ledger, claude-campaign, track-b]
date: 2026-10-25
---

# Track B sources and evidence ledger

**Purpose:** one place that records every external source this track used, how deeply it was accessed, and what it can support. Use it to avoid re-fetching dead routes and to keep claims at the right evidence level.

## Evidence levels used

- **Fetched**: the page text was retrieved and read (via a summarising fetch).
- **Snippet**: only search-engine summaries or snippets were seen.
- **Failed**: access was attempted and blocked (403 or gated). Do not retry without a new route.
- **Not accessed**: named as a lead only.

No video, film footage or GDC recording was watched in this track. No Studio, Blender or game file was touched.

## Ledger

| Source | URL | Level | Supports |
|---|---|---|---|
| CG Spectrum, Spider-Verse look | https://cgspectrum.com/blog/spider-man-into-the-spider-verse-how-they-got-that-mind-blowing-look | Fetched | Twos, ones-bake-then-step, no motion blur, smears ≤2 frames, mixed-key checks |
| Screen Global Production, Hobie frame rates | https://screenglobalproduction.com/news/2023/06/16/how-spider-man-into-the-spider-verse-animators-made-hobie-stand-out | Fetched | Per-part rates as personality (Hawkins via The Credits) |
| VFX Voice, Spider-Verse | https://vfxvoice.com/?p=5908138 | Snippet | "Twos" not literal; shots shift rates |
| Marila Jane Substack | https://marilajane.substack.com/p/into-the-spider-verse-animation-techniques | Snippet | Fan claim: Miles twos / Peter ones (secondary) |
| The Credits / MPA, LEGO Movie | https://www.motionpictures.org/2014/02/how-the-lego-movie-got-its-stop-motion-look/ | Fetched | Rigid-limb rules, hidden intersections, twos/threes, no blur |
| VFX Voice, LEGO Movie 2 | https://vfxvoice.com/the-building-blocks-behind-the-lego-movie-2/ | Fetched | No motion blur; minifigure range |
| LEGO.com article | https://www.lego.com/categories/adults-welcome/article/was-the-lego-movie-stop-motion | Snippet | Stop-motion rules with exceptions (nod) |
| Animation Magazine, Minecraft Movie | https://animationmagazine.net/2025/03/blocking-the-exciting-visuals-of-a-minecraft-movie | Failed (403); snippet | No elbows or knees |
| AWN, Digital Domain Minecraft | https://awn.com/vfxworld/digital-domain-gets-combat-ready-minecraft-movie | Failed (403); snippet | Two-rectangle arm compromises |
| AWN, Hooks "Acting vs Moving Illustrations" | https://www.awn.com/blog/acting-vs-moving-illustrations | Failed (403); snippet | Acting vs illustration |
| ArtStation Magazine, Hooks | https://magazine.artstation.com/2020/01/acting-for-animators-with-ed-hooks/ | Failed (403) | — |
| USW Hooks masterclass listing | https://pure.southwales.ac.uk/en/activities/masterclass-ed-hooks-acting-for-animators-part-i-and-part-ii/ | Snippet | Topic list (status, empathy, psychological gesture) |
| British Library record, Hooks 5th ed. | https://eld.bl.uk/catalog/020985586 | Snippet | Chapter topics |
| Routledge, Hooks book | https://www.routledge.com/Acting-for-Animators/Hooks/p/book/9781032266473 | Snippet | Edition and description |
| AWN book announcement | https://www.awn.com/news/acting-animators-book-arrives-stores | Snippet | Thinking-action and thinking-emotion links |
| Naughty Dog GDC 2017 blog | https://www.naughtydog.com/blog/naughty_dog_gdc_2017 | Fetched | Workflow, prototyping, interactive cinematics, physics layer, reconform editing |
| 80.lv, TLOU mocap | https://80.lv/articles/the-motion-capture-pipeline-of-the-last-of-us/ | Fetched (thin) | Mocap tooling topic only |
| GDC Vault, Pinto (God of War) | https://gdcvault.com/play/1026390/Keyframes-and-Cardboard-Props-The | Snippet (gated) | Cardboard previs, no-cut camera |
| Game Anim, Arazi summary | https://www.gameanim.com/2021/08/17/creating-a-deeper-emotional-connection-the-cinematography-of-god-of-war/ | Fetched (thin) | No-cut camera, emotional aim |
| 80.lv, GoW workflow panel | https://80.lv/articles/the-animation-workflow-behind-god-of-war-explained | Fetched (thin) | Previs, editing, rigging topics |
| Gnomon, Making of GoW | https://origin.thegnomonworkshop.com/blog/the-making-of-god-of-war-with-santa-monica-studio | Fetched (thin) | Event listing only |
| Game Informer, Uncharted 2 | https://gameinformer.com/b/news/archive/2010/03/12/behind-the-scenes-uncharted-2s-unique-cinematic-production-process | Snippet | Casting and no storyboards |
| Game Developer, Rosen talk | https://gamedeveloper.com/design/video-an-indie-approach-to-procedural-animation | Fetched (summary) | Few keys plus procedural philosophy |
| TAMU Overgrowth reimplementation | https://people.engr.tamu.edu/sueda/courses/CSC474/2016W/demos/ismithgr/index.html | Fetched | 4-key walk/run; transition from the current pose |
| Unity / jMonkey forum threads | https://discussions.unity.com/t/an-indie-approach-to-procedural-animation-gdc-video-talk/538228 · https://hub.jmonkeyengine.org/t/dynamic-procedural-character-animation-system/29460 | Snippet | Community: 13 keys, spring interpolation |
| Game Anim, ILM Iron Man | https://www.gameanim.com/2008/12/31/ilm-on-building-iron-man/ | Fetched | Favreau takeoff/landing contrast; FK flight |
| JustSketchMe flying pose | https://justsketch.me/create-a-flying-pose/ | Fetched | Motivation, capes, speed lines |
| Fab superheroine flight pack | https://www.fab.com/listings/ecab9538-137f-447a-8bb6-790b0aa40462 | Snippet | Flight state structure |
| Fab Dynamic Locomotion | https://www.fab.com/listings/b532e0fe-b769-45ae-b587-82315ba4b2c8 | Snippet | Start/stop by lead foot; lean turns |
| Epic Pose Warping docs | https://dev.epicgames.com/documentation/en-us/unreal-engine/pose-warping-in-unreal-engine | Fetched | Stride, orientation and slope warping |
| Epic Distance Matching API | https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/AnimDistanceMatchingLibrary | Snippet | Play-rate clamp 0.75–1.25 |
| Roblox Animation Editor docs | https://create.roblox.com/docs/animation/editor | Fetched | 30 fps timeline, easing, priorities, looping |
| Roblox AnimationTrack reference | https://create.roblox.com/docs/reference/engine/classes/AnimationTrack | Fetched | Fade/weight/speed defaults, markers |
| Wikipedia, twelve principles | https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation | Fetched | Principle summaries |
| UW CSE 458 posing | https://courses.cs.washington.edu/courses/cse458/20au/content/projects/project6_animation_a/index.html | Fetched | Line of action, silhouette, twinning, stepped posing |
| Animator Island physics pt 4 | https://www.animatorisland.com/principles-of-animation-physics-part-4/ | Fetched | CoG, base of support, contrapposto, jump arc |
| Autodesk Maya layers on mocap | https://help.autodesk.com/cloudhelp/ENU/MayaCRE-Animation/files/GUID-C97668C6-6D9C-49E2-BF3F-FC88BE9269D1.htm | Fetched | Override layer, IK-blend pin |
| Animetudes, Kanada style | https://animetudes.com/2021/03/06/the-kanada-style-in-context/ | Fetched | Irregular timing, impact frames, holds |
| Bordwell, intensified continuity | https://davidbordwell.net/blog/2007/05/27/intensified-continuity-revisited/ | Fetched | Shot lengths; two-shots and whole-body acting |
| VFX Voice, Arcane S2 | https://vfxvoice.com/riot-games-and-fortiche-get-revolutionary-with-arcane-season-2/ | Fetched | Medium planning at concept; props before storyboards |
| 3DVF, Fortiche VIEW | https://3dvf.com/en/fortiche-production-shares-the-secrets-behind-arcane-season-2-at-view-conference/ | Fetched | Hybrid FX; topology reuse |
| DevForum feedback threads | https://devforum.roblox.com/t/feedback-on-animation/1778632 · https://devforum.roblox.com/t/tips-on-smooth-animation/1025384 · https://devforum.roblox.com/t/r6-walk-animation-feedback/2047160 | Fetched | Community critique patterns |
| Walk-cycle guides (AnimSchool, Pluralsight, Animost) | https://blog.animschool.edu/?p=588 · https://www.pluralsight.com/blog/tutorials/12-steps-walk-cycle-animation · https://animost.com/tutorials/tips-for-animating-walk-cycles/ | Snippet | Contact/down/passing/up; personality |
| Know Your Meme, impact frames; CG Wire smears; Yutapon pages | https://knowyourmeme.com/memes/cultures/impact-frames · https://blog.cg-wire.com/smear-frames/ · https://en.wikipedia.org/wiki/Yutaka_Nakamura · https://devforum.roblox.com/t/how-to-create-yutapon-cubes/2884716 | Snippet | Terminology and leads |
| Adobe / Morphic / Wolfcrow (180 rule) | https://www.adobe.com/creativecloud/video/discover/what-is-the-180-degree-rule · https://morphic.com/es/ai-glossary/over-the-shoulder-shot-ots · https://wolfcrow.com/how-to-use-180-degree-rule-with-one-character-two-characters-and-three-and-more-characters/ | Snippet | Axis and OTS conventions |

**Computed in this session (not a source):** R6 joint geometry from default Motor6D values, foot-drift worked examples, crouch drop, stride/speed table and jump airtimes. All were verified with a short Python calculation. Not tested in Studio.

## Gaps (open)

1. No primary Hooks text, Williams book or Thomas and Johnston text was read. The concepts are restated from listings plus general knowledge.
2. No GDC video watched (gated). AAA pipeline claims rest on session descriptions.
3. No footage viewed: Spider-Verse, LEGO, Arcane, anime sakuga, Roblox shorts. The reference-first rule requires inspecting vault media before authoring.
4. r/Robloxanimation and YouTube/TikTok Roblox creators: not reachable through search in this session. Only DevForum was sampled.
5. Pixar/Disney animator acting talks: only listings found (Navone, Gordon); no content.
6. Every R6 numeric proposal is untested on SMASH rigs.

## Next exercise

Close gap 3 first. Pick the 5 most relevant vault clips (sakuga impact, real deceleration, hit reaction, flight takeoff, two-character standoff), review each at normal speed and frame-stepped, and annotate the matching notes here with observed frame counts.

Related: [Track B index](INDEX.md) · [Prompt pack](38%20Claude%20animation%20acting%20and%20cutscene%20prompt%20pack.md) · [Studio Mastery sources and limits](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/Sources%20and%20evidence%20limits.md) · [Campaign index](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md)

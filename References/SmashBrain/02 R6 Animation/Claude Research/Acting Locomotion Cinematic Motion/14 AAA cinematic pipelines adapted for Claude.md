---
title: "AAA cinematic pipelines adapted for Claude"
tags: [research, animation, cutscene, pipeline, aaa, claude-campaign, track-b]
date: 2026-10-25
---

# AAA cinematic pipelines adapted for Claude

**Purpose:** Naughty Dog, Santa Monica and Insomniac do not jump straight to final keys. They stage several cheap passes, each of which can be rejected cheaply. Claude's weak cutscenes often skip straight to polished-looking keys. This note maps the public descriptions of AAA pipelines onto a Claude-sized one.

## What the studios describe (own words, from public session descriptions)

- **Naughty Dog, GDC 2017 (Jeremy Yates and Almudena Soria, Uncharted 4):** the pipeline runs from concept to console. It covers previs, motion capture, seamless transitions, asset tracking and *feedback communication*. A second part covers animators building **prototypes** so design and programming decisions are easier to make.
- **Naughty Dog, GDC 2017 (Jonathan Cooper):** interactive cinematic sequences go **previs → prototype → assembly**, keeping action "on the stick" where possible.
- **Naughty Dog, GDC 2017 (Michal Mach):** a physics layer was added on top of animation for momentum. The page records the lesson that players tend to prefer responsiveness over reality.
- **Naughty Dog, GDC 2017 (Ryan James, editing):** performances are captured and then **reconformed** as the game changes. Editing is a continuous process, not a final step.
- **Naughty Dog, GDC 2015 (Damon Shelton, The Last of Us):** a mocap pipeline with tools to clean raw data, convert it to curves and retarget it to skeletons.
- **Santa Monica, GDC 2019 (Erica Pinto, God of War):** "Keyframes and Cardboard Props". Live-action previs with cardboard props and foam swords turns into finished cutscenes. It covers developing the documentary-style no-cut camera and stresses communication across disciplines.
- **Santa Monica, GDC 2019 (Dori Arazi, director of photography):** the cinematography aimed at deeper emotion, including the no-cut camera.
- **Uncharted 2 (Game Informer, 2010):** actors were cast for both mocap and voice, and the team skipped storyboards for cinematics, working from staged performance instead.

## Common pattern

1. **Cheap physical previs first** (cardboard props, rough capture, stand-ins). It answers staging and timing before any polish.
2. **Prototype the hard part** before committing the whole sequence.
3. **Edit continuously.** Timing gets re-cut as content changes.
4. **Layer systems** (physics, cleanup) on top of a performance and never replace it.
5. **Structured feedback** at defined review points.

## Claude-sized pipeline for a 40-second SMASH cutscene

| Pass | Output | Reject if… | Typical share of effort |
|---|---|---|---|
| 0. Intent | Beat sheet: verbs, obstacles, turn, ending (see [beats](15%20Beats%20structure%20for%20a%2040-second%20hero%20cutscene.md)) | Any beat has no verb | 5% |
| 1. Reference packet | Exact vault footage excerpts with timestamps, as required by the reference-first workflow | No actual media inspected | 10% |
| 2. Layout / "cardboard" | Grey proxies plus camera only. Positions, shot list, durations. No acting. | Axis breaks, unreadable geography | 10% |
| 3. Stepped blocking | Key poses only, held (Constant easing), on the real rig at the real camera | Silhouettes fail; the story does not read with holds | 25% |
| 4. Breakdowns and splines | Breakdown keys, easing, contact ledger solved | Foot drift over the limit; twitch windows | 25% |
| 5. Polish | Overlap cascade, moving holds, secondary action | — | 15% |
| 6. VFX / sound / letterbox | Non-mesh effects keyed to animation markers | Effects hide broken motion | 10% |

Each pass ends with an **export and normal-speed review** of the actual candidate (owner visual-acceptance rule). Pass 3 is where AAA teams spend their critique time. Claude should present pass 3 stills plus a stepped playblast before splining whenever the owner is reviewing.

**Reconform rule (from editing practice):** when a shot's duration changes, re-time from the beat sheet, not by scaling keys globally. The vault's retiming notes cover why scaling breaks contacts.

## Failure checklist

- [ ] Was any pass skipped (especially 2 and 3)?
- [ ] Are pass-3 holds readable as a slideshow? If not, splining will not fix it.
- [ ] Was each pass reviewed as an exported candidate, not just as code that ran?
- [ ] Are physics or procedural layers adding on top of an approved performance rather than replacing it?
- [ ] Was a retime done by global scale? Not allowed.

## Sources and what was read

- Naughty Dog GDC 2017 blog: https://www.naughtydog.com/blog/naughty_dog_gdc_2017. Fetched.
- 80.lv on Shelton's TLOU mocap talk: https://80.lv/articles/the-motion-capture-pipeline-of-the-last-of-us/. Fetched (summary-level only).
- GDC Vault, Pinto "Keyframes and Cardboard Props": https://gdcvault.com/play/1026390/Keyframes-and-Cardboard-Props-The. Description only, via search. The video is gated.
- Game Developer, GDC 2019 God of War talks overview: https://www.gamedeveloper.com/audio/-boy-does-gdc-2019-offer-more-great-i-god-of-war-i-talks-than-you-can-shake-an-axe-at-. Search summary.
- Game Informer, Uncharted 2 cinematic process: https://gameinformer.com/b/news/archive/2010/03/12/behind-the-scenes-uncharted-2s-unique-cinematic-production-process. Search summary.

## Evidence limits

None of the GDC videos were watched; they are gated. Claims come from session descriptions and secondary write-ups. The Claude pipeline table is an original adaptation and its effort shares are proposals.

## Next exercise

Run passes 0–3 only for the next queued cutscene and deliver them as a review packet (beat sheet, layout stills, stepped playblast). Record how many issues were caught before splining.

Related: [Track B index](INDEX.md) · [Block stepped then spline](17%20Block%20stepped%20then%20spline%20without%20losing%20poses.md) · [Director and animator production prompt](../../Directed%20Production/Eclipse%20and%20Animation/10%20Director%20and%20animator%20production%20prompt.md) · [Reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

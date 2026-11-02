---
title: "Track A: R6 combat animation craft"
tags: [index, research, animation, r6, combat, campaign]
date: 2026-10-25
status: research-complete-implementation-false
---

# Track A: R6 combat animation craft

This track turns professional fighting-game and action-animation practice into concrete numbers for six-part R6 characters:

- Smash/Street Fighter/Tekken frame data and hitstop;
- Guilty Gear Xrd limited animation;
- God of War hit reactions and target suction;
- Hi-Fi Rush beat-locked keys;
- Roblox animation APIs.

It adds exact R6 joint geometry, foot-drift math, eight worked pose ledgers and a prompt pack.

It builds on, and does not repeat, the [2026-10-17 R6 research](../../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md) and the [Studio Mastery cinematics lane](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/INDEX.md). Nothing here changes the live game. All angles and timings are proposals until keyed and reviewed.

**Start here for an authoring task:** [P1 prompt pack](P1%20Claude%20R6%20combat%20animation%20prompt%20pack.md) → the matching pose ledger → [numerical checks](34%20Numerical%20motion%20checks%20for%20keyframe%20data.md).

## Foundations: rig, time, phases

- [R6 joint map and rotation axes for combat posing](01%20R6%20joint%20map%20and%20rotation%20axes.md): read before writing any joint angle or Transform code.
- [Frame budgets across 30 and 60 fps and real fighting-game frame data](02%20Frame%20budgets%20and%20fighting-game%20frame%20data.md): read when choosing move lengths or converting owner timings.
- [Startup, active and recovery as a body contract](03%20Startup%20active%20recovery%20as%20a%20body%20contract.md): read when the body and gameplay phases disagree.
- [Anticipation inside a responsive move](04%20Anticipation%20inside%20a%20responsive%20move.md): read when a move needs a wind-up without input lag.

## Impact and feel

- [Hitstop and hit vibration on rigid R6](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md): read when hits feel weightless.
- [Camera shake with a trauma model](06%20Camera%20shake%20with%20a%20trauma%20model.md): read before adding any shake.
- [Contact holds and impact frames](07%20Contact%20holds%20and%20impact%20frames.md): read when deciding hold, freeze or flash.
- [Smears on rigid limbs with non-mesh carriers](08%20Smears%20with%20non-mesh%20carriers.md): read when fast arcs need visual connection.
- [Stepped keys and limited animation, for accents only](09%20Stepped%20keys%20for%20accents%20only.md): read before using Constant keys or an "anime frame-rate" look.
- [Easing and spacing choices that stop rigid-limb twitch](10%20Easing%20and%20spacing%20that%20stop%20limb%20twitch.md): read when picking easing styles.

## Body mechanics on six blocks

- [Successive breaking and overlap across five R6 joints](11%20Successive%20breaking%20across%20five%20joints.md): read for "stiff" or statue-like strikes.
- [Faking hip-shoulder separation with RootJoint and hip counter-rotation](12%20Faking%20hip-shoulder%20separation.md): read whenever the torso twists with feet planted.
- [Weight shift and balance over the support foot](13%20Weight%20shift%20over%20the%20support%20foot.md): read when kicks look like leg raises.
- [Rigid-leg reach geometry for steps, lunges and kicks](14%20Rigid-leg%20reach%20geometry.md): read for stances, crouches and kick height.
- [Root motion versus in-place animation on Roblox](15%20Root%20motion%20versus%20in-place%20on%20Roblox.md): read for lunges, dashes and anything that travels.
- [Whole-arm lever arcs for punches](16%20Whole-arm%20lever%20arcs%20for%20punches.md): read so jab, cross, hook and uppercut differ.
- [Head and gaze during strikes and spins](17%20Head%20and%20gaze%20during%20strikes.md): read for intent and spotting.
- [Off-arm, guard and chamber purpose](18%20Off-arm%20guard%20and%20chamber%20purpose.md): read when the free limb looks limp.
- [Squash and stretch on R6 without scaling parts](24%20Squash%20and%20stretch%20without%20scale.md): read for "elasticity" requests.
- [Spins: keys per revolution and axis control](23%20Spins%20keys%20per%20revolution%20and%20axis%20control.md): read before any spin or tumble.
- [Weapon and prop arcs without a wrist](32%20Weapon%20and%20prop%20arcs%20without%20a%20wrist.md): read for sword, mace and axe heroes.
- [Character weight classes as timing multipliers](33%20Character%20weight%20classes%20as%20timing%20multipliers.md): read to differentiate speedsters from heavies.

## Two-actor outcomes

- [Hit reaction tiers and the first-frame flinch](19%20Hit%20reaction%20tiers%20and%20the%20first-frame%20flinch.md): read when victims look flat.
- [Knockback, knockdown and get-up on R6](20%20Knockback%20knockdown%20and%20get-up.md): read for launches and G knockdowns.
- [Block, guard impact and parry outcomes](21%20Block%20guard%20impact%20and%20parry%20outcomes.md): read when defensive outcomes look alike.
- [Motion warping and target alignment for melee](22%20Motion%20warping%20and%20target%20alignment.md): read when strikes miss moving targets visually.
- [Combo strings and repetition control](25%20Combo%20strings%20and%20repetition%20control.md): read for M1 strings.
- [Beat-locked timing for cinematic barrages](26%20Beat-locked%20timing%20for%20cinematic%20barrages.md): read for cutscene flurries.

## Roblox pipeline, diagnosis and QA

- [Readability from the gameplay camera](27%20Readability%20from%20the%20gameplay%20camera.md): read before approving any key pose.
- [Battlegrounds-genre conventions as community leads](28%20Battlegrounds-genre%20conventions%20as%20leads.md): read for genre comparisons (weakest evidence; leads only).
- [Fault tree for stiff or twitchy R6 combat animation](29%20Fault%20tree%20for%20stiff%20or%20twitchy%20R6%20combat.md): read first when the owner reports stiffness or twitching.
- [Layering, priorities, weights and fades on Roblox](30%20Layering%20priorities%20weights%20and%20fades.md): read for punch-while-running and track conflicts.
- [Markers and hit-frame synchronization](31%20Markers%20and%20hit-frame%20synchronization.md): read when VFX or sound misses the contact frame.
- [Numerical motion checks for keyframe data](34%20Numerical%20motion%20checks%20for%20keyframe%20data.md): read before claiming a clip is clean.

## Worked pose ledgers (60 fps)

- [Pose ledger: jab chain (4-hit M1 string)](L1%20Pose%20ledger%20-%20jab%20chain.md): template for M1 strings.
- [Pose ledger: heavy haymaker (grounded and jump-spin variants)](L2%20Pose%20ledger%20-%20heavy%20haymaker.md): template for charged punches and Spider-Man's X punch skeleton.
- [Pose ledger: spinning back kick](L3%20Pose%20ledger%20-%20spinning%20kick.md): template that passes the owner kick standard.
- [Pose ledger: aerial double-fist slam](L4%20Pose%20ledger%20-%20aerial%20slam.md): template for jump attacks and landings.
- [Pose ledger: grab and throw (paired)](L5%20Pose%20ledger%20-%20grab%20and%20throw.md): template for X/C/V grabs within the 0.35 s cap.
- [Pose ledger: dash-strike](L6%20Pose%20ledger%20-%20dash-strike.md): template for lunges without skating.
- [Pose ledger: block and parry (both actors)](L7%20Pose%20ledger%20-%20block%20and%20parry.md): template for defensive outcomes.
- [Pose ledger: hit reaction and knockdown](L8%20Pose%20ledger%20-%20hit%20reaction%20and%20knockdown.md): template for victim states.

## Prompts

- [Claude R6 combat animation prompt pack](P1%20Claude%20R6%20combat%20animation%20prompt%20pack.md): copy-paste authoring prompts, rubrics and the report template.

## Evidence summary

**Primary or official text read:**

- Roblox Creator Docs: Motor6D, AnimationTrack, AnimationPriority, PoseEasingStyle, the Animation Editor, animation events and using animations;
- Unreal root-motion docs;
- the Source Gaming translation of Sakurai's hitstop column;
- SSBWiki Hitlag/Hitstun;
- Ultimateframedata (Mario);
- Wavu wiki (Kazuya);
- Dreamcancel and Critpoints frame-data guides;
- Sonic Hurricane on impact freeze;
- gameanim.com (five fundamentals; Hi-Fi Rush CEDEC);
- Gameranx (Hi-Fi Rush);
- PlayStation Blog (God of War combat commentary);
- Game Watch (Insomniac GDC 2019);
- the Bevy screen-shake example;
- cg-wire on smears;
- the Sakugabooru glossary.

**Third-party talk summaries (not the talks):** Guilty Gear Xrd GDC 2015 and God of War "Evolving Combat" GDC 2019, both via videohighlight.

**Community leads:** four DevForum threads read; others seen as snippets only.

**Not accessed:**

- the Motomura handout (connection refused);
- the SF6 official frame page (403);
- the Sifu Unreal interview (403);
- any video or footage, Reddit, YouTube or genre gameplay. The shared web-search limit was exhausted mid-pass, and the coordinator ruled out search-endpoint workarounds.

Related: [Campaign index](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [R6 animation research 2026-10-17](../../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md) · [Studio Mastery cinematics lane](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/INDEX.md)

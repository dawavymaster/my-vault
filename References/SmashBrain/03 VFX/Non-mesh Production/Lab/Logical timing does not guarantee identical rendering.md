---
title: Logical timing does not guarantee identical rendering
tags: [research, vfx, non-mesh, experiment, lifecycle]
date: 2026-10-16
---

# Logical timing does not guarantee identical rendering

This bounded Python experiment investigates effect timing and stale ownership. It does not run Roblox, render particles, measure device performance or change the game. The independently specified checks passed in the saved run. [Editable experiment](lifecycle_lab.py) · [results](results.json) · [CSV](schedules.csv) · [full logical ledgers](logical-birth-ledgers.json).

## Question and controls

Can an effect preserve its planned birth count across different update schedules without pretending that its appearance is identical? The model receives a one-second timeline at 30, 60 and 144 updates per second, a seeded irregular schedule, and a 60 Hz schedule with a 250 ms gap. A deliberately naive control creates one birth per update. The scheduled candidate records a birth due at each multiple of 1/60 second. It tracks both logical due time and actual receipt time.

| Schedule | Naive births | Scheduled logical births | Largest received batch | Maximum delay |
| --- | ---: | ---: | ---: | ---: |
| 30 Hz | 30 | 60 | 2 | 16.667 ms |
| 60 Hz | 60 | 60 | 1 | 0 ms |
| 144 Hz | 144 | 60 | 1 | 5.556 ms |
| Seeded irregular | 53 | 60 | 2 | 25.560 ms |
| 60 Hz with gap | 46 | 60 | 15 | 233.333 ms |

The schedule preserves the ledger count, but the gap still produces a batch of fifteen overdue births. This is the crucial limitation. A native Emit call after a hitch does not automatically recreate particles at historical ages and positions. A historical timestamp in a table cannot repair a visible clump by itself. The candidate therefore solves a bookkeeping problem, not a complete rendering problem.

## Implications for authoring

Do not manually call Emit once per render update to mean a fixed emission rate. Prefer an appropriate native rate or a deliberately scheduled burst contract, then inspect actual behavior. For handcrafted moving emitters, choose what happens to late work: drop decorative births, cap catch-up, rebuild a supported representation from current age, or preserve a small critical release cue. These choices have different visual consequences and should be named in the effect specification.

A cancellation boundary at 630 ms leaves 37 births whose logical due times precede cancellation. This experiment still records overdue pre-cancel births when received later. A production system may instead reject every callback arriving after cancellation. Neither policy should be hidden behind the word deterministic. Specify the policy, especially for an attack canceled before release. Decorative residue and an authoritative damaging event must not share an ambiguous late-event rule.

## Ownership and trail discontinuities

The second control reuses the same pooled object for cast B while a delayed callback from cast A remains pending. Object existence alone accepts both A and B. Checking owner plus generation accepts only B. A separate event identifier suppresses a duplicate B release. This models stale-callback and duplicate-delivery defenses; it does not prove actual network transport, engine scheduling or plugin cancellation behavior.

The third model uses positions 0, 1, 2, 52 and 53 along one axis. Unbroken history includes a 50-unit jump, yielding 53 units of recorded segment distance. Resetting at that discontinuity leaves 3 units. The five-unit threshold is arbitrary test input. It is not a recommended gameplay constant, and this line-length proxy is not the native Trail tessellator. Its purpose is to make the teleport-bridge failure unmistakable before testing the real renderer.

## Acceptance still required in Roblox

Test a future authorized prototype through low frame rate, interruption, character removal, teleport and pool reuse. Inspect the actual screenshot or playback where the failure would appear, not just an event counter. Ensure cancellation removes screen treatment and lights as well as particles. Keep the normal aftermath if it is intentional and safe, but prevent a pooled emitter from carrying that aftermath into another attack.

For Claude: preserve both the logical and visual evidence in the handoff. Report the event policy, ownership policy and visible result separately. Do not label this experiment a tested implementation, a performance benchmark or a fix for the user's live game.

Related: [Event authority](../Engine%20and%20Lifecycle/05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) · [Trail lifecycle](../Engine%20and%20Lifecycle/03%20Trails%20preserve%20history%20until%20the%20lifecycle%20clears%20it.md) · [Vxse phase study](../Visual%20Studies/03%20Vxse%20phase%20changes%20revealed%20by%20targeted%20samples.md) · [Atlas index](../INDEX.md)

---
title: "18 Network fan-out in an FPS firefight"
date: 2026-10-24
tags: [smash, godot-bridge, original-study, engineering]
note_kind: original-bridge-study
implementation_tested: false
---

# 18 Network fan-out in an FPS firefight

**Original SMASH adaptation; proposed exercises are untested.** This study uses selected source reading and does not claim the imported corpus was manually studied.

## Question and source boundary

An FPS-style firefight produces a burst of network work when every weapon effect is sent to every player. The hypothesis is unnecessary fan-out of replaceable presentation data. Godot's RPC guide distinguishes peers, transfer modes, and channels, but Roblox exposes different networking controls. Do not copy Godot channel annotations or assume identical transport behavior.

## Baseline and capture

Define player count, fire cadence, effect lifetime, map visibility, and spectator behavior. Capture message counts, payload sizes, send frequency, and observed network/server/client work over a repeatable firefight. Separate authoritative shot admission and consequence from cosmetic tracer or muzzle-flash presentation. A lower packet count is not sufficient if it drops state that must persist.

Include both a dense nearby fight and players far from the event. Record which recipients actually require each presentation and what information they already possess. Avoid logging raw personal data or unbounded per-shot metric labels. Use a bounded trace window and stable reason categories for the diagnostic.

## Candidate experiment

Test a visibility or relevance policy for cosmetic updates, or let a compact accepted event drive a deterministic-enough local presentation where the design permits it. The authoritative result must remain server-owned. A missed cosmetic update should have a defined expiration, while creation and termination meaning must remain reconstructable for late joiners or spectators.

Exercise a player entering relevance mid-effect, a spectator changing targets, a delayed terminal message, and a fast camera turn. Test a new valid action after stale packets. Do not conceal uncertain hit confirmation with a client-side damage award. If the candidate changes update cadence, measure visual staleness and its effect on aiming readability.

## Quality-preserving acceptance and rollback

Accept only when network work decreases under the same firefight, mechanical outcomes remain correct, and essential direction, contact, and threat cues remain visible to eligible viewers. Compare local, remote, and spectator recordings. A missing tracer that makes an opponent's attack unreadable can be a quality regression even when damage remains correct.

Retain the prior recipient and event policy in an isolated version. Revert if late-join reconstruction fails, terminal visuals persist, or relevant players lose required cues. Record the conditions under which cosmetic loss is acceptable and keep them separate from authoritative message requirements.

## Claude prompt

“Measure message fan-out for a repeatable firefight and classify each message by authority, replaceability, and audience. Test one relevance or presentation-encoding change with late joins and camera changes. Verify local, remote, and spectator readability, and provide rollback triggers for missing required cues or broken state convergence.”

Source: [Godot 4.7 reference](../Reference/tutorials/networking/high_level_multiplayer.md). Review scope: Opening 6500 characters plus Remote procedure calls through Channels sections read.

Related: [Bridge index](INDEX.md) · [05 Transport names do not define combat authority](05%20Transport%20names%20do%20not%20define%20combat%20authority.md) · [12 Optimization begins with the players bad moment](12%20Optimization%20begins%20with%20the%20players%20bad%20moment.md) · [Library index](../INDEX.md).

---
title: "Playtest protocol"
tags: [research, claude-campaign, track-f, production, playtesting, qa]
date: 2026-10-25
---
# Playtest protocol

Related: [Track F index](INDEX.md) · [Multi-client and network testing](41%20Multi-client%20and%20network%20testing.md) · [Definition of done](20%20Definition%20of%20done.md) · [Testing workflow](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md)

## Purpose

To run playtests that produce evidence about real players (comprehension, fairness, fun), not just the creator's opinion of their own demo.

## Mechanism

Recurring advice from playtesting guides (secondary sources, labelled as leads):
- **Do not explain the game first.** Explaining contaminates the test. Answer questions with "what do you think it does?"
- **Watch behaviour over statements.** Players rationalise and are polite. What they do is the truth.
- **Think-aloud** exposes confusion, but breaks immersion. Do not use it for flow or feel tests.
- **Avoid validation questions** such as "was it fun?". Ask what happened, what they tried and what surprised them.
- **One test is an anecdote.** Look for patterns across several sessions.

Roblox's docs recommend several playtest sessions with the team and sharing prototypes with outside players. Studio offers Server & Clients (up to eight), Team Test, a device simulator and a network simulator ([testing modes](https://create.roblox.com/docs/studio/testing-modes)). Roblox announced a Playtest Agent with NPC players at RDC 2026 (GamesBeat report). That is a lead and has not been evaluated.

## Application to SMASH

- **Claude's own test (functional):** Play, Server & Clients with the network simulator, scripted with `StudioTestService` where possible. Bots can fill matches (Arena AI exists), but bots do not measure comprehension.
- **Owner test (experiential):** prepare a short script: which hero, which move, what to look for. Then ask open questions: "What did the Haymaker look like to you? What would you change?" Record his words verbatim in the hero note.
- **Outside players (if the owner arranges it):** observe silently. Note confusion points (missed ability, unclear hit, unreadable UI) and exits. No explaining.
- **Write-up template:** build/date, who, setup, tasks, observed behaviour (timestamps), quotes, issues ranked with the [bug triage rubric](22%20Bug%20triage%20rubric.md), and decisions.

## Failure checklist

- [ ] I asked "was it good?" and recorded "yes".
- [ ] I explained the move before the tester tried it.
- [ ] I treated a bot match as a fun test.
- [ ] Quotes were paraphrased.

## Sources

- [official] Roblox Creator Docs, "Studio testing modes", https://create.roblox.com/docs/studio/testing-modes. Read via a fetched summary.
- [official] Roblox "Prototyping" (playtest advice), https://create.roblox.com/docs/production/game-design/prototyping. Read via summary.
- [community lead] Playtesting primer, https://mycours.es/egd/?p=911; Wayline, https://www.wayline.io/blog/comparing-player-testing-avoid-false-positives. Read via search summaries.
- [news lead] GamesBeat, Roblox Playtest Agent, https://gamesbeat.com/roblox-shows-off-playtest-agent-for-roblox-devs-to-test-games/. Search snippet only.

## Evidence limits

The playtesting guidance comes from secondary, mostly community sources. No Valve or GDC primary talk was read (searches did not surface one). The Playtest Agent is unverified.

## Next exercise

Write the five-question owner script for the rebuilt Haymaker and use it at the owner's next playtest. File his verbatim answers.

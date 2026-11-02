---
title: Reward and shop sounds without manipulation
tags: [research, audio, ui, shop, rewards, ethics]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Reward and shop sounds without manipulation

**Purpose:** make unlocks, pack reveals and purchases feel good while avoiding casino-style audio that pressures young players to spend.

## Mechanism
Reward sounds work through anticipation and release: a build (shuffle, drum roll, rising shimmer), a pause, and a payoff whose size matches the reward's value. The same toolkit is used by slot machines, where "near-miss" sounds, celebratory jingles for losses disguised as wins, and escalating anticipation are designed to keep people spending. Roblox's audience is young, and loot-style mechanics are under regulatory scrutiny in several countries, so the ethical line matters.

Honest reward audio:
- Payoff size matches actual value (a common item gets a modest sound; rarity is not faked).
- No celebration for an outcome that is worse than the cost.
- No near-miss teases (the "almost got the legendary" spin-past).
- The purchase confirmation is clear and calm; the excitement belongs to the reveal, not the payment.
- A skip or fast option for repeat reveals.

## Application to Smash Universe
SMASH has a pack reveal with its own music (`reveal192.mp3`, PackRevealSound192 attribute noted in open issues 2026-10-10) and hero/skin unlocks.

| Moment | Sound | Notes |
|---|---|---|
| Purchase confirm | calm latch + soft brass ping | same family as UI confirm, slightly richer |
| Pack open build | 1-2 s rising shimmer/drum | same for every pack (no rarity hint before the reveal) |
| Reveal: common | short sting | modest |
| Reveal: rare/epic | sting + hero signature (e.g. the hero's spawn line) | scales honestly |
| Duplicate/refund | neutral, informative tick | never celebratory |
| Unlock hero | the hero's spawn voice line + identity sting | introduces the hero's sound |

Rules:
- Reveal music and stings go through the UI/Music group so the player's volume settings apply.
- Respect the existing open issue: duplicate refunds and unlock persistence were untested; audio must not imply success before the server confirms ownership.

## Failure checklist
- [ ] Celebratory sound on a duplicate.
- [ ] Build-up that hints at rarity before the reveal (near-miss).
- [ ] Purchase sound louder than gameplay hits.
- [ ] Success sound before the server confirms the transaction.
- [ ] No skip on repeated reveals.

## Sources
- Vault: [Open issues](../../../99%20Vault%20Administration/History/Open%20issues.md) (pack reveal music, refunds untested).
- General knowledge of gambling-design criticism; no external source fetched in this session. Track L covers economy ethics in more depth (wave 2).

## Evidence limits
This note relies on general design ethics rather than a fetched study; treat the near-miss framing as a widely discussed concern, not a cited result.

## Next exercise
List every reward sound in the shop flow and mark whether its size matches the actual value; flag any celebratory sound on a non-gain.

Related: [Index](INDEX.md) · [23 UI sound family](23%20UI%20sound%20family%20and%20pitch%20grammar.md) · [24 UI levels and durations](24%20UI%20sound%20levels%20durations%20and%20tactility.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

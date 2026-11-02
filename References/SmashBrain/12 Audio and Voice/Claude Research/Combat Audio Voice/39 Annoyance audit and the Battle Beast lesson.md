---
title: Annoyance audit and the Battle Beast lesson
tags: [research, audio, annoyance, fatigue, owner-feedback]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Annoyance audit and the Battle Beast lesson

**Purpose:** turn the owner's "obnoxious" verdict into a repeatable check so no new sound earns the same reaction.

## What happened
On 2026-10-25 the owner asked to remove the "obnoxious" Battle Beast hit sound. The Timeline records that Battle Beast's M1 hit sounds `sledge` + `grounder` were removed from Cues135F (backup Cues135F_pre326bb). Those names describe a sledgehammer strike and a ground impact: **finisher-class, heavy-class material fired on every light hit**, i.e. a T2/T3 sound at T0 frequency.

## Mechanism of annoyance
Sounds become annoying for predictable reasons:
1. **Wrong tier for frequency:** heavy, long sounds on frequent events stack and dominate ([03](03%20Weight%20tiers%20matched%20to%20hitstop.md)).
2. **Harsh band:** strong energy around 2-5 kHz, where hearing is most sensitive, fatigues fast (practitioner UI guidance warns to tame this band).
3. **Exact repetition:** the same file at the same pitch, many times a minute (machine-gun effect).
4. **Long tails:** sounds that outlast the action they describe.
5. **Loudness jumps:** one asset 6+ LU above its neighbours.
6. **Low information:** loud decoration with no gameplay job ([01](01%20Combat%20audio%20as%20gameplay%20information.md)).
7. **Spectator burden:** sounds that are fun for the player triggering them but heard by everyone (others' M1s, others' voice spam).
Insomniac lightened Spider-Man's punches for exactly reason 1; Kotaku's piece on barks shows the same fatigue for voice when a pool cycles too fast.

## The audit (use for every new or changed sound)
| Check | Pass condition |
|---|---|
| Frequency x tier | events above ~20/min use T0 length and level |
| Duration | M1 tails under ~150 ms (owner: very short tail) |
| Harshness | no obvious spike at 2-5 kHz; listen at low volume on a phone |
| Repetition | at least 4 variants or randomization for anything above ~20/min |
| Loudness | within +/-1.5 LU of its family |
| Job | one written job |
| Spectator test | a bystander 20 studs away isn't bothered after 2 minutes |
| 10-minute test | play a loop of the sound in context for 10 minutes; still OK |

## Application to Smash Universe
Run the audit on every hero's M1 hit set first (most frequent), starting with heavy-class heroes (Hulk, Bane, Kratos, Thragg) where the Battle Beast mistake is most likely to repeat. Replacement for Battle Beast M1: a darker T0 body with a short leather/fur slap, no sledge and no ground layer; keep sledge/grounder for his finisher or X/C/V if tier-appropriate, subject to owner approval.

## Failure checklist
- [ ] A heavy layer added "for character" to every M1.
- [ ] Judged only in isolation, never in a 2-minute fight loop.
- [ ] Judged only on headphones.
- [ ] Owner feedback not recorded with the asset name that caused it.

## Sources
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (2026-10-25), [Timeline](../../../99%20Vault%20Administration/History/Timeline.md) (Cues135F change).
- [A Sound Effect: Marvel's Spider-Man](https://www.asoundeffect.com/marvels-spider-man-sound/): read via fetch summary.
- [Violet Recording: UI sounds](https://violetrecording.com/how-to-design-ui-sounds/): read via fetch (tame 2-5 kHz).
- [Kotaku: why game characters say ridiculous things](https://kotaku.com/why-video-game-characters-say-such-ridiculous-things-5921878): read via fetch summary.

## Evidence limits
The interpretation of `sledge`/`grounder` comes from their names and the Timeline line; the files were not listened to in this session.

## Next exercise
Export the list of all M1 hit cue names per hero from Cues135F (offline save) and flag any heavy-sounding names on M1 slots for listening review.

Related: [Index](INDEX.md) · [C1 Combat mix checklist](C1%20Combat%20mix%20checklist.md) · [08 Speed versus heavy](08%20Speed%20heroes%20versus%20heavy%20heroes.md) · [07 M1 string escalation](07%20M1%20string%20escalation%20without%20fatigue.md)

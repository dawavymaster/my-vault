---
title: K66 Combat code review checklist
tags: [research, combat, review, qa, checklist]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K66 Combat code review checklist

**Purpose:** what a reviewer checks in any combat diff, beyond security (K64). Short enough to run every time.

## Mechanism
Reviews catch defects when they check a fixed list of known failure classes against the actual diff and the live context, and when the reviewer did not write the code. Each item below points to the note that explains it.

## Application: checklist for Smash combat diffs

**Correctness**
- [ ] Reads live source, not the export; numbers match current owner rules.
- [ ] Every timed state is a deadline merged with `max`; end-of-state callbacks re-check the deadline and the generation ([K36](K36%20Deadline-based%20state%20timers.md)).
- [ ] Hit windows close on parry, stun, death, cancel and round end ([K45](K45%20Death%20respawn%20and%20mid-move%20cancellation.md)).
- [ ] Spatial queries handle initial overlap and single-hit limits; params include only hurtboxes and exclude the attacker ([K08](K08%20Spatial%20query%20reference%20for%20melee.md), [K09](K09%20Query%20params%20configuration.md)).
- [ ] Target iteration order is deterministic where it matters ([K56](K56%20Determinism%20limits%20on%20Roblox.md)).
- [ ] One clock per domain: server deadlines in `GetServerTimeNow()`, local intervals in `os.clock()` ([K23](K23%20Time%20sources%20on%20Roblox.md)).
- [ ] Durations independent of frame rate; dt clamped where integrated ([K55](K55%20Frame-rate%20independence%20in%20combat%20code.md)).

**Rules**
- [ ] K58 lint passes; any exception is listed with its owner line.
- [ ] Control effects go through the victim's control budget ([K37](K37%20Stun%20stacking%20and%20alternation%20locks.md)).
- [ ] Cooldown scaling applied once ([K59](K59%20Single%20source%20of%20tuning%20numbers.md)).

**Physics**
- [ ] Ownership plan stated for every mover and CFrame write on a character ([K47](K47%20Ownership%20during%20knockback.md)).
- [ ] Movers removed by deadline; no `math.huge` forces left on.
- [ ] No server `ChangeState`/`SetStateEnabled` on player characters expecting it to apply.

**Networking and presentation**
- [ ] Remotes carry intent; cues carry server time and ids; stale cues dropped ([K32](K32%20VFX%20cue%20replication.md)).
- [ ] Client tolerates cue and attribute arriving in either order ([K33](K33%20Attributes%20versus%20remotes%20for%20combat%20state.md)).
- [ ] Predicted presentation has a reject path ([K20](K20%20Predicted%20presentation%20with%20authoritative%20hits.md)).
- [ ] Animation never decides damage; tracks looked up live ([K52](K52%20Server%20timeline%20drives%20animation.md), [K06](K06%20Animation%20under%20server%20authority.md)).
- [ ] VFX non-mesh (Lantern constructs excepted).

**Evidence**
- [ ] Pure logic has asserts that were actually run, with output pasted.
- [ ] Studio test notes list preset, views (attacker, victim, server) and numbers ([K62](K62%20Network%20condition%20test%20matrix.md)).
- [ ] Motion and VFX claims backed by normal-speed review of captures, not screenshots or code.
- [ ] Vault updated (hero/system note, Timeline, Open issues).

## Failure checklist (for the reviewer)
- Reviewing the diff without the surrounding live code.
- Accepting "tested" without preset, views and numbers.
- Approving feel changes the owner did not request.

## Sources
- Derived from this track's notes and the project's visual acceptance rules in `CLAUDE.md` and [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).
- [Game Programming Patterns: State](https://gameprogrammingpatterns.com/state.html) (state discipline).

## Evidence limits
Not yet used on a real diff.

## Next exercise
Apply it to the next combat change and add any missed defect category.

Related: [K Combat Systems Engineering](INDEX.md) · [K64 Combat exploit checklist](K64%20Combat%20exploit%20checklist.md) · [K65 Claude prompt pack for combat code](K65%20Claude%20prompt%20pack%20for%20combat%20code.md)

---
title: AI voice cloning risk review
tags: [research, audio, voice, ai, legal, elevenlabs]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# AI voice cloning risk review

**Purpose:** report, factually and without changing anything, the policy risks around SMASH's ElevenLabs voice lines, so the owner can make an informed decision.

## Facts from the vault
- Many SMASH voice lines are ElevenLabs takes; export names carry `ivc` (instant voice clone), with voices named after characters (e.g. "Battle Beast", "thragg") (Battle Beast 324 C5).
- The owner decided to keep existing voice lines as they are (323 decision O-1). That decision stands.

## Mechanism (ElevenLabs use policy, read 2026-10-25)
The policy summary:
- Prohibits cloning, synthesising or impersonating a **living person's** voice, identity or likeness without explicit, informed consent or other valid authorisation; for deceased people, prohibits uses likely to cause harm or that infringe post-mortem rights.
- Prohibits infringing intellectual property or publicity rights, including using a person's voice or likeness without authorisation.
- Prohibits apps or experiences **directed at people under 18** unless ElevenLabs approves them in writing.
- Does not mention games or fictional characters specifically.
Roblox's own rules require the uploader to have the legal rights to imported audio.

## Risk reading (not legal advice)
1. **Clones trained on an actor's performance** (e.g. a film or animation voice actor's recordings) are clones of a living person's voice; without that actor's consent they conflict with the use policy and may raise publicity-right issues.
2. **Audience:** Roblox has a large under-18 audience; an experience on Roblox may count as directed at minors under the policy, which requires written approval.
3. **Character IP:** sounding like a franchise character adds the IP layer covered in [61](61%20Signature%20sounds%20legal%20caution.md).
4. **Lower-risk alternatives:** ElevenLabs' stock/library voices or voices designed from text descriptions (not cloned from a person), human voice actors hired with a written release, or the owner's own voice processed per character ([51](51%20Voice%20processing%20for%20character%20types.md)).

## Application to Smash Universe
- No change to existing lines without the owner's say-so (owner rule).
- For **new** batches, Claude should: (a) not create new instant clones of real actors' voices; (b) suggest designed/stock voices or human actors with releases; (c) record voice source and consent status in the ledger ([65](65%20Audio%20asset%20license%20ledger.md)).
- Tell the owner about the under-18 clause so he can decide whether to seek approval or change provider for future work.

## Failure checklist
- [ ] New clone created from a real actor's audio.
- [ ] Voice source not recorded.
- [ ] Existing lines changed or removed without the owner.
- [ ] Assuming "fan game" status removes policy obligations.

## Sources
- [ElevenLabs use policy](https://elevenlabs.io/use-policy): read via fetch summary.
- [ElevenLabs terms of use](https://elevenlabs.io/terms-of-use): linked from the sound-effects FAQ; not read in full.
- [Roblox audio assets guide](https://create.roblox.com/docs/audio/assets): read (legal rights requirement).
- Vault: Battle Beast 324 C5 (ivc tags, owner decision O-1).

## Evidence limits
Policy text was read through a summariser; the full terms were not reviewed. Whether each clone was trained on a real actor was not verified. Not legal advice.

## Next exercise
List each voice in the ElevenLabs project (owner can export the voice list) with its type: stock, designed, or cloned, and the source audio of each clone.

Related: [Index](INDEX.md) · [61 Signature sounds legal caution](61%20Signature%20sounds%20legal%20caution.md) · [64 AI SFX generators](64%20AI%20SFX%20generators%20and%20licenses.md) · [47 Gameplay voice trigger review](47%20Gameplay%20voice%20trigger%20review.md)

---
title: Audio privacy and ownership
tags: [research, audio, roblox, permissions, privacy]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Audio privacy and ownership

**Purpose:** explain which audio SMASH can legally and technically play, and why a sound can be silent in a live server even though it plays in Studio.

## Mechanism
**The 2022 change.** Roblox announced (DevForum, March 2022) that from 22 March 2022 all newly uploaded audio would be private and all existing audio longer than 6 seconds would become private. Private assets keep their metadata visible but their content is protected. Audio in an experience **stops working if it was not uploaded by the same user or group that created the experience**, with exceptions: audio under 6 seconds (treated as public sound effects at the time) and Roblox's own licensed catalog and partner SFX/music, which stayed public. Roblox shipped an Audio Discovery plugin to find affected IDs and warned that scripted events depending on a sound playing won't fire if it fails to load. Community threads later disputed whether some short uploads after the change could be made public (lead only).

**The current asset privacy page.** The newer "Asset Privacy" opt-in setting controls default privacy only for images, decals and meshes; it explicitly does **not** affect audio, which has its own creation defaults. Restricted assets need explicit grants: to a friend (individual creator) or group, and to a specific experience. Grants to an experience cannot be revoked. A collaborator who can use an asset in Studio still needs the *experience* granted for runtime use; otherwise the asset is silent at runtime and Output shows a clickable error.

## Application to Smash Universe
- Upload SMASH audio from the **account or group that owns the SMASH experience**. If SMASH moves to a group, existing user-uploaded audio needs grants to the experience (permanent) or re-upload under the group.
- Creator Store / Roblox-licensed audio is usable in any experience: a safe source for placeholders and many SFX ([63](63%20Free%20and%20licensed%20SFX%20sources.md)).
- Never rely on random public IDs found in other games; if they are private to another owner they will be silent.
- Test every new audio ID in a *published* test place, not only in Studio.
- Keep a ledger of every ID, uploader and grant ([65](65%20Audio%20asset%20license%20ledger.md)); the vault's open issues list many `nil` cutscene IDs (glass, rain, crowd...), which should be filled with owned or licensed assets.

## Failure checklist
- [ ] Audio uploaded by a helper's personal account.
- [ ] ID copied from another game.
- [ ] Gameplay waits on a sound's events (silent failures break logic).
- [ ] Assuming the image Asset Privacy setting covers audio.
- [ ] Group migration without auditing audio ownership.

## Sources
- [Roblox DevForum: [Action Needed] Upcoming changes to asset privacy for audio](https://devforum.roblox.com/t/1701697): read (first post, via the topic JSON).
- [Roblox Asset privacy doc](https://create.roblox.com/docs/projects/assets/privacy): read (audio not affected by the opt-in; grants; permanence).
- [DevForum: 1-second SFX can't be made public](https://devforum.roblox.com/t/1-second-long-sfx-cant-be-made-public/1991394): search-result summary only; lead.
- Vault: [Audio permissions and fallback assets](../../Development%20Studies/Audio/Audio%20permissions%20and%20fallback%20assets.md).

## Evidence limits
The 6-second rule describes the 2022 migration; current behaviour for new short uploads was not verified.

## Next exercise
Check who owns the SMASH experience (user or group) and compare with the uploader of a sample of 20 audio IDs in the Creator Dashboard (owner action; Claude can prepare the list).

Related: [Index](INDEX.md) · [59 Upload limits](59%20Audio%20upload%20formats%20limits%20and%20quotas.md) · [56 Scheduling and readiness](56%20Scheduling%20preload%20and%20readiness.md) · [Asset permissions as release dependencies](../../../14%20Studio%20Production/Development%20Studies/Production%20and%20release/Asset%20permissions%20as%20release%20dependencies.md)

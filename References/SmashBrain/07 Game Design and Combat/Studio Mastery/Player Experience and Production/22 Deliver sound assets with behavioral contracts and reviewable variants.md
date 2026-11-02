---
title: "Deliver sound assets with behavioral contracts and reviewable variants"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Deliver sound assets with behavioral contracts and reviewable variants

## Primary anchor

SOMA's sound-production account describes dialogue passing through distinct fictional devices and spaces, with substantial work required to make those assets behave consistently in game. The relevant article sections were read, including the audio team's production commentary. No audio examples were heard. This note proposes an original small-team handoff workflow rather than recreating that pipeline. [Primary production account](https://frictionalgames.com/2015-09-soma-behind-the-sound/).

## Original production problem

A folder of good recordings is not an integrated sound system. The next person needs to know what triggers each asset, what it means, which variants belong together, how it ends and what should happen if the action is interrupted. Without that contract, an assistant may choose a pleasing file and attach it to the wrong event, then mistake more variation for polish.

Create a sound family around one hypothetical ability. Separate preparation, committed action, contact, miss, interruption and residual ambience. Not every phase needs a unique asset; the purpose is to make the decisions explicit. Record whether the sound belongs to the actor, the contact location, the listener or the environment. That ownership should be verified in the delivered system rather than assumed from a filename.

For each family, keep a compact manifest: stable identifier, intended event, revision, source provenance, variation group, loop status, intended endpoint and review status. Reference material is not automatically a production asset. A downloaded showcase should remain evidence unless its actual use is authorized and appropriate. This study does not create or license audio files.

## A reviewable handoff

Deliver a small comparison set with a clear question. For example, variant A may emphasize mechanical weight while variant B emphasizes speed. State the intended difference and keep unrelated mix changes fixed. Otherwise a reviewer may choose the louder candidate without realizing that loudness, duration and texture all changed together.

Review the asset in three contexts: isolated recognition, its actual event sequence and the relevant concurrency case. Isolation helps identify the sound's character; sequence checks meaning and interruption; concurrency checks whether it survives the surrounding experience. Passing one context does not substitute for the others. Record the actual playback environment and what was heard.

Add a cancellation checklist to the handoff. What stops when the actor is removed, the ability fails, the target changes or the cinematic is skipped? Which tail may continue, and why? A long residual sound can be intentional, but an orphaned loop is a behavior defect. Distinguish those cases in the specification before a reviewer encounters them.

## Variant quality and content scale

Variation should preserve the family's meaning. If one random variant sounds dramatically stronger, players may infer a different outcome. If repeated variants are nearly identical, a large file count may add storage and review cost without a meaningful perceptual benefit. Design a small comparison that asks whether the variation reduces repetition while retaining recognition. Do not claim that question is answered without listening.

For SMASH, retain the owner's sound objections and approved subtitle presentation. The rejected Battle Beast impact should not reappear through an unreviewed alternate filename. Link the rejection to the sound family and the tested context. If a voice line changes, keep its subtitle and trigger relationship reviewable; a correctly written line can still play at the wrong moment.

The same manifest can help a simulation's machine sounds or a horror game's intercom messages, but the semantic jobs differ. A machine-state cue may need stable diagnostic meaning, while a fictional damaged recording may deliberately reduce intelligibility. That artistic choice still needs to preserve any information essential to the player's task.

## Failure signatures and acceptance

- **Asset-only delivery:** files exist but triggers and endpoints are unspecified. Complete the behavioral contract.
- **Random meaning:** variants imply different strength or outcomes unintentionally. Review the family as a set.
- **Orphaned playback:** removal or cancellation leaves a loop behind. Check lifecycle ownership.
- **Rejected asset returns:** an alternate revision bypasses the known feedback. Preserve family-level review history.
- **Unheard approval:** a waveform or export log is treated as sound-quality evidence. Require actual listening.

Accept a handoff when the assets, behavior and review evidence are traceable. Runtime cleanup and listening quality remain separate release gates. No sound asset was authored, listened to or integrated in this research session.

## Claude prompt

“Define this sound family's events, ownership, variants and endpoints. Produce a small comparison with one controlled question, plus isolated, sequenced and concurrent listening cases. Preserve rejection history and subtitle synchronization. Distinguish reference files, authored assets and delivered behavior; do not claim audio quality from file counts or metadata.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Give important sounds a job and a concurrency budget](10%20Give%20important%20sounds%20a%20job%20and%20a%20concurrency%20budget.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md), [Give horror spaces an acoustic identity with reliable boundaries](15%20Give%20horror%20spaces%20an%20acoustic%20identity%20with%20reliable%20boundaries.md), [Synchronize weapon readiness with animation and sensory feedback](16%20Synchronize%20weapon%20readiness%20with%20animation%20and%20sensory%20feedback.md), [Build rhythm action around an explicit timing contract](19%20Build%20rhythm%20action%20around%20an%20explicit%20timing%20contract.md), [Plan a social games growth without spending its reliability](20%20Plan%20a%20social%20games%20growth%20without%20spending%20its%20reliability.md), [Test localized interfaces as behavior as well as text](21%20Test%20localized%20interfaces%20as%20behavior%20as%20well%20as%20text.md)

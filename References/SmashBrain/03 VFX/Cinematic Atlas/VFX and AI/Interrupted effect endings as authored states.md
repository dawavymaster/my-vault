---
title: "Interrupted effect endings as authored states"
tags: [research, vfx, visual-design]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Interrupted effect endings as authored states

**Source basis:** ParticleEmitter provides emission control and clearing. The distinction between natural completion and authored interruption still requires a project lifecycle design. [Roblox ParticleEmitter reference](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)

An effect that looks polished only when allowed to finish has an incomplete design. Cancellation, owner loss, target disappearance and scene transition need their own endings. The visual goal is to make interruption understandable without replaying a success event. A charged projectile cancelled before release should not use the same explosion as a confirmed impact, and a detached beam should not continue implying a connection after one endpoint has vanished.

Create an ending table that separates successful completion, early cancellation, mid-flight cancellation and loss of an anchor. For each state, identify which shapes can dissipate naturally and which must disappear promptly to avoid false information. A gathering effect may collapse into its source; a harmless residue may finish fading; an active threat boundary should end when its approved meaning ends. The presentation sequence must follow gameplay status rather than choose that status based on its own animation completion.

The characteristic failure is a generic cleanup function that fades everything slowly, leaving a visually active ring after damage has stopped. The opposite failure is immediate deletion of every layer, producing an unexplained pop and making the system feel broken. Solve these separately. Essential state cues require timely correctness, while optional residue can provide a brief visual bridge. Each retained layer needs a bounded owner and end condition, especially if the effect is reused from a pool or another action begins immediately.

Proposed validation interrupts the event at entry, peak, travel and recovery. Compare the resulting sequence with the normal finish and ask whether a viewer can tell that it was cancelled rather than successful. Include owner respawn and target removal as distinct cases, with a new actor occupying the same logical slot. The old ending must not touch the new actor or release another effect's resources. Record both the artistic ending and the lifecycle requirements in the handoff. This study extends beyond cleanup correctness by treating failed and interrupted actions as intentional visual storytelling states.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Continuity between cinematic effects and gameplay effects](Continuity%20between%20cinematic%20effects%20and%20gameplay%20effects.md) · [Effect manifests with stable identifiers and explicit units](Effect%20manifests%20with%20stable%20identifiers%20and%20explicit%20units.md) · [Regression galleries and evidence-based promotion](Regression%20galleries%20and%20evidence-based%20promotion.md) · [Existing study: Reusable effect objects need a complete reset contract](../../Development%20Studies/VFX%20production/Reusable%20effect%20objects%20need%20a%20complete%20reset%20contract.md)

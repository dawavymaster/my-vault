---
title: "Phase portraits for charging resonance"
tags: [research, vfx, visual-design]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Phase portraits for charging resonance

**Source basis:** Riot emphasizes readable action communication. The charge-phase portrait below is an authored method for preserving that information during spectacle. [Riot — Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)

A charging effect can become monotonous when the only change is increasing scale. A phase portrait records several visual variables together: compression, pulse frequency, outward reach, brightness and internal alignment. Use it to design a progression that feels purposeful without implying a longer or stronger ability than approved gameplay supports. The visual question is how a stable held pose can communicate gathering energy while retaining a readable release cue.

Begin with a sparse gathering phase, then choose one variable to lead. Internal strands might align toward a source while the outer volume contracts slightly; a later pulse can widen the rim without filling the whole screen. Keep the release gesture distinct from the recurring charge pulse. If every pulse looks like a discharge, spectators cannot tell when the actual attack begins. A loopable held phase needs a seamless return in its major shapes, while its entry and exit remain separately authored.

The distinctive failure is an unbounded escalation while the player holds input. The effect grows brighter and larger until it no longer matches the move, or it hides the user's own aiming information. Another failure is resetting all layers to their first frame on release, creating a visible snap before the impact. Design an explicit transition from any valid held phase to the release state. Decorative charge animation cannot determine server cooldown, damage or control permission; those remain authoritative gameplay decisions.

Proposed validation samples the held loop at several release offsets, including its brightest and quietest moments. Compare the first release frame and the last held frame for continuity of source position, scale and direction. Ask whether an observer can separate charging, sustained readiness, release and cancellation without hearing the audio. Record which variable carries each distinction. A useful phase portrait can be expressed as a small set of curves or annotated thumbnails, making it suitable for AI parameter generation later. It is not a universal timing recipe, and no revised charge behavior is installed by this research.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Elastic recoil in magical constructs](Elastic%20recoil%20in%20magical%20constructs.md) · [Torsion and release in vortex columns](Torsion%20and%20release%20in%20vortex%20columns.md) · [Continuity between cinematic effects and gameplay effects](Continuity%20between%20cinematic%20effects%20and%20gameplay%20effects.md) · [Existing study: Quality tiers that preserve phase and threat meaning](../../Development%20Studies/VFX%20production/Quality%20tiers%20that%20preserve%20phase%20and%20threat%20meaning.md)

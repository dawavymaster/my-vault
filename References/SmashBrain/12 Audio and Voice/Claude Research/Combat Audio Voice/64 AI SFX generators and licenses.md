---
title: AI SFX generators and licenses
tags: [research, audio, ai, licensing, tools]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# AI SFX generators and licenses

**Purpose:** compare text-to-sound tools SMASH could use for sound effects, by licence first and quality second.

## Mechanism and terms
| Tool | Licence for outputs | Key restrictions | Practical notes |
|---|---|---|---|
| **ElevenLabs Sound Effects** | royalty-free, commercial use | free plan: credit elevenlabs.io; paid: no credit; no reselling the tool or building competing products | prompt-based; each generation unique; owner already has an account (VO) |
| **Stable Audio Open 1.0** (Stability AI, open weights) | Stability AI Community License: free for research, non-commercial and **commercial use by individuals/organisations under USD 1M annual revenue**; you own outputs (as between you and Stability) | Enterprise licence above USD 1M; can't use to build a new foundation model; revocable on violation | runs locally on a GPU; model card says training data is CC0, CC-BY or CC Sampling+ |
| **Meta AudioGen (AudioCraft)** | code MIT, **model weights CC-BY-NC 4.0** | non-commercial | outputs from NC weights are risky for a monetised game; avoid |
| Roblox in-Studio generators | n/a | no Roblox text-to-audio generator was found in the docs read this session | check again later |

Quality patterns (general, not tested here): AI SFX is good for textures, whooshes, ambience and magical tails; weaker for tight, punchy transients and consistent families. Best use: generate raw layers, then edit, trim, layer and normalise into SMASH composites.

## Application to Smash Universe
- Prefer ElevenLabs on a paid plan or with credit handled, or Stable Audio Open (if SMASH stays under the revenue threshold and the owner accepts the licence), for texture layers.
- Avoid AudioGen outputs in the shipped game.
- Never generate audio meant to imitate a specific copyrighted recording ([61](61%20Signature%20sounds%20legal%20caution.md)).
- Record the tool, prompt, plan and date for every generated layer in the ledger ([65](65%20Audio%20asset%20license%20ledger.md)).
- Sonniss bundles forbid AI/ML training: don't feed them into any fine-tuning.
- Installing local models or signing up for services is the owner's decision; this track installs nothing.

## Failure checklist
- [ ] NC-licensed model outputs shipped.
- [ ] Free-plan ElevenLabs SFX with no credit.
- [ ] Prompt like "the exact lightsaber sound from Star Wars".
- [ ] Generated files uploaded raw (untrimmed, inconsistent loudness).
- [ ] No provenance recorded.

## Sources
- [ElevenLabs commercial sound effects FAQ](https://elevenlabs.io/sound-effects/commercial): read via fetch summary.
- [Stability AI license page](https://stability.ai/license): read via fetch summary.
- [Hugging Face: stable-audio-open-1.0 model card](https://huggingface.co/stabilityai/stable-audio-open-1.0): search-result summary only (training data licences).
- [AudioCraft README](https://github.com/facebookresearch/audiocraft) and [AUDIOGEN.md](https://github.com/facebookresearch/audiocraft/blob/main/docs/AUDIOGEN.md): read (MIT code, CC-BY-NC weights).

## Evidence limits
No tool was run. Licence terms change; re-read before use. Not legal advice.

## Next exercise
With owner approval, generate five whoosh texture layers in one tool, build two M1 whoosh composites from them, and compare against a Sonniss-based composite in a blind listen.

Related: [Index](INDEX.md) · [63 Free and licensed SFX sources](63%20Free%20and%20licensed%20SFX%20sources.md) · [62 AI voice cloning risk](62%20AI%20voice%20cloning%20risk%20review.md) · [C Tools Plugins Integrations](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/INDEX.md)

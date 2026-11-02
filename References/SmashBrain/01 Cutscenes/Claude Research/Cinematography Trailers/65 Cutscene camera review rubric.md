---
title: "Cutscene camera review rubric"
tags: [research, review, rubric, cinematography, acceptance, claude-campaign, track-j]
date: 2026-10-25
---

# Cutscene camera review rubric

**Purpose:** a scored rubric for the **camera and editing** of a SMASH cutscene (planned or captured), so reviews are consistent and comparable across iterations. It complements Track B's acting rubric and Track F's pre-ship visual checklist. It doesn't replace them.

## Scoring
Score each line 0 (fails), 1 (partly) or 2 (meets). Any **gate** line at 0 means rejection, whatever the total.

### A. Gameplay truth (gates)
| # | Criterion | Evidence to cite |
|---|---|---|
| A1 **gate** | Starts in the real arena with a readable trigger (P01) | first 0.5 s frames |
| A2 **gate** | The connect is shown on the fight line before any remote or abstract space (P06) | timestamp |
| A3 **gate** | Ends on a shoulder-matched wide with the victim on the activation side (P32) | last 2 s frames |
| A4 **gate** | Handback restores camera, FOV, movement, HUD and lighting on completion *and* on interruption | test log (note 56) |
| A5 **gate** | No owner-rule breaks: G-only knockdown truth, non-mesh VFX, no blinding white or heavy bloom, nothing blocking the screen | frames |

### B. Clarity
| # | Criterion | Evidence |
|---|---|---|
| B1 | Every contact visible with both bodies, ≥ 3 f, receiver ≥ 6 f | contact frames |
| B2 | No unmotivated axis flips | L/R log |
| B3 | Eye trace holds at cuts | cut pairs |
| B4 | No 1 s window with more than 2 key actions | timing log |
| B5 | Squint test: key poses read as silhouettes | blurred frames |
| B6 | VFX never covers a face or contact for more than 0.3 s | frames |
| B7 | Safe on 4:3 and ultrawide (note 58) | projection check |

### C. Craft
| # | Criterion | Evidence |
|---|---|---|
| C1 | Lens choices vary with purpose (not all FOV 70) | shot list FOV column |
| C2 | Angle arc expresses status changes | angle column |
| C3 | Escalating closeness toward the finisher | size column |
| C4 | Moves eased and motivated, one primary per shot | move column |
| C5 | Accents within budget (flashes ≤ 3, slow motion ≤ 2, one graphic hold) | counts |
| C6 | Transitions are designed (match, whip, corridor, element gate) | transition column |
| C7 | Pacing varies: ASL changes by section, with real breathing room | per-section ASL |
| C8 | Aftermath shows consequence and a settle pose | last 6 s |

### D. Technical
| # | Criterion | Evidence |
|---|---|---|
| D1 | Single master clock, sampled tracks, no drift | code or log |
| D2 | Focus updated on remote sets, with no lighting pop | frames |
| D3 | No camera writer conflicts (one lease owner) | writer log |
| D4 | FOV kept within 2 to 118, restored on exit | log |
| D5 | Assets preloaded, with no pop-in on the first viewing | first-run capture |

## Thresholds
- **Accept for owner review:** all gates 2, and a total of at least 80% of the maximum.
- **Iterate:** any gate at 1, or a total of 60 to 80%.
- **Reject:** any gate at 0, or a total under 60%.

## Evidence rule
Stills and contact sheets can support A1 to A3, B1 to B3, B5, B6 and C1 to C6. **They cannot prove smoothness or fluidity.** Motion acceptance needs normal-speed playback of the exported candidate, reviewed by a human (vault visual-acceptance rule). Report anything unverified as unverified.

## Failure checklist
- [ ] Scoring without citing evidence.
- [ ] Ignoring gate lines because the total is high.
- [ ] Treating a self-awarded score as owner approval.

## Sources
This track's notes 03, 07, 13 to 22, 30 and 46 to 58; vault [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md); [Track F pre-ship checklist](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/30%20Pre-ship%20visual%20acceptance%20checklist.md); [Track B self-review rubric](../../../02%20R6%20Animation/Claude%20Research/Acting%20Locomotion%20Cinematic%20Motion/39%20Acting%20and%20motion%20self-review%20rubric.md).

## Evidence limits
The weights and thresholds are proposals. Calibrate them against owner verdicts over several cutscenes.

## Next exercise
Score two existing SMASH ultimates, one the owner liked and one he criticised, and check whether the rubric ranks them the same way he did.

Related: [Animatic review questions](46%20Animatic%20review%20questions.md) · [Claude cinematography prompt pack](64%20Claude%20cinematography%20prompt%20pack.md) · [INDEX](INDEX.md)

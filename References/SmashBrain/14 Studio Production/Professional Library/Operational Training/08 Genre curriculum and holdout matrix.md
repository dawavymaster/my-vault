---
title: 08 Genre curriculum and holdout matrix
date: '2026-10-24'
tags:
- studio-training
- optimization
- production
type: original-production-guidance
evidence_status: proposed workflow; not demonstrated game mastery
---

# Genre curriculum and holdout matrix

Related: [Training index](INDEX.md) Â· [Library index](../../../90%20Research%20Archive/Campaigns/Professional%20Knowledge%20Library%202026-10-24/INDEX.md) Â· [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) Â· [01 Competence is an evidence loop](01%20Competence%20is%20an%20evidence%20loop.md)

This matrix broadens the training surface beyond SMASH while preserving project-specific rules. Each row defines a practical exercise and a holdout that can reveal superficial understanding. These are proposed exercises, not completed games or proof of expertise. Start with the relevant genre playbook and a small playable slice, then evaluate the holdout on the target devices and input methods.

| Game family | Core exercise | Holdout and quality constraint |
| --- | --- | --- |
| Arena fighter | One readable attack, defensive response and recovery | Moving opponent and latency; retain counterplay and contact meaning |
| Traditional fighter | Distinct ranges and punish opportunities | Different facing and corner situation; no accidental infinite denial |
| FPS arena | Aim, fire, hit confirmation and cover | High motion and latency; retain target visibility and authority |
| Tactical shooter | Information, commitment and team utility | New sightline and spectator state; no unfair visual advantage |
| Extraction shooter | Risk, loot ownership and escape | Disconnect/rejoin and contested extraction; prevent duplication |
| Survival horror | Threat cue, limited information and escape route | Different player path; tension without unreadable objectives |
| Co-op horror | Shared investigation and threat coordination | Late join and separated group; preserve comprehension and recovery |
| Psychological horror | Environmental uncertainty and narrative clue | Reduced motion/audio options; preserve essential meaning |
| Arcade racer | Corner entry, recovery and race feedback | Dense pack and lower-end device; preserve steering response |
| Driving simulation | Consistent vehicle response and road cues | Different surface and frame rate; avoid frame-dependent handling |
| Open-world exploration | Landmark, route choice and discovery | Fast traversal into streamed space; no missing collision trap |
| Life simulation | Routine, customization and social purpose | Save/rejoin and ownership conflict; preserve player investment |
| Building sandbox | Place, edit, undo and shared ownership | Large creation and concurrent changes; maintain permissions |
| Tycoon | Earn, spend, visible upgrade and new decision | Long session and rejoin; no reward duplication or opaque costs |
| Incremental game | Meaningful progression and automation | Offline interval and clock anomaly; honest progress accounting |
| Trend/social collector | Immediate joke, understandable action and social display | New player without spending; fun and clarity beyond novelty |
| Party game | Fast rules, varied rounds and social recovery | Mixed input and late join; no long forced inactivity |
| Obby/platformer | Jump readability, checkpoints and recovery | Low frame rate and mobile input; preserve fair landing cues |
| Precision platformer | Intentional movement and consistent hazards | Alternate timing approach; distinguish mastery from control defects |
| Puzzle game | Learn a rule, infer a solution and test it | Unseen puzzle using the same rule; avoid memorized walkthrough success |
| Rhythm game | Timing feedback and readable patterns | Audio latency and accessibility options; do not hide calibration errors |
| Roguelike | Risk choice, build synergy and recovery | Unseen seed and weak build; retain viable decisions |
| Survival crafting | Need, acquisition, transformation and shelter | Resource scarcity and group conflict; avoid irreversible softlocks |
| Real-time strategy | Economy, scouting and unit coordination | Large battle and fog-of-war edge; preserve information boundaries |
| Turn-based tactics | Forecast consequence and positional choice | Different unit combination; maintain deterministic rule clarity |
| Tower defense | Placement, upgrade and wave anticipation | Many enemies and mixed towers; show why damage outcomes occur |
| Sports | Ball/object state, timing and team roles | High latency and simultaneous contact; consistent ownership |
| Management simulation | System feedback and tradeoffs over time | Large population and long save; preserve causal explanations |
| Narrative adventure | Choice, consequence and scene pacing | Skipped dialogue and rejoin; retain coherent state |
| Social roleplay | Identity, interaction and shared place | Crowded hub and moderation case; clear boundaries and safe recovery |
| Educational game | Action that demonstrates a learning objective | New problem after hints removed; distinguish learning from guessing |
| VR or embodied play | Comfortable interaction and spatial feedback | Reach variation and locomotion options; test on actual hardware |

Use the matrix to choose tests, not to claim complete genre coverage. A game may combine several rows and introduce requirements absent here. Identify the interaction between them: a survival horror shooter needs both uncertain pacing and fair weapon information; a social tycoon needs both reliable ownership and low-friction group play. Name the conflict and decide which experience promise governs the moment.

For each exercise, create a four-part receipt: design hypothesis, minimal implementation, player observation and technical measurement. The player observation should include behavior without coaching, confusion, successful strategy and recovery from failure. The technical measurement should use the same scenario and environment before and after any optimization. Neither part substitutes for the other.

The assistant should explain why a technique transfers. A racing horizon cue may inform fast flying movement; it does not justify importing a racing camera into a close-range fighter. A puzzle game's delayed reveal may help onboarding; it does not justify concealing prices or reward rules. A horror sound technique can influence atmosphere without making essential combat information audio-only.

Progress through the matrix according to actual projects and weaknesses. Do not build thirty-two throwaway prototypes just to mark boxes. When a task demonstrates a reusable capability, record the evidence and test a relevant variation. When it fails, capture the failure and revise the model. Genre breadth becomes useful through these concrete comparisons, not through a long list of fashionable titles.

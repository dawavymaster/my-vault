---
title: Hit reaction tiers and the first-frame flinch
tags: [research, animation, r6, hit-reactions, combat]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Hit reaction tiers and the first-frame flinch

**Purpose:** make R6 victims read *where* they were hit, *how hard* and *from which side*, using professional patterns, while staying inside SMASH's hitstun and control rules.

## Mechanism (sources)

- **Sakurai (Smash):** the victim's first frame is the flinch. During hitstop the game blends into the hurt animation over **four frames**. Reactions should start on the hit, not before.
- **God of War (Wohlwend):** on impact the target **snaps to the hit pose** and both characters hold. Reactions use exaggerated pose changes, flips and air juggles. Yuya Tokuda notes that varied reactions keep repetition from boring players.
- **God of War combat talk summary:**
  - large reaction translation pushed enemies off-screen, so it was reduced;
  - strike assist rotates hit enemies toward the camera's view so the reaction faces the player;
  - air reactions get larger collision.
- **SMASH already has tiers** (Animations 323):
  - light (<14 damage) → hit-pack Reaction 3 by side;
  - medium (14–25) → Reaction 1;
  - heavy (26+) → Reaction 2 or Middle Hit;
  - moving victims → upper body only.

## R6 translation: tier poses

All values are relative to the victim's pre-hit pose. "Toward the hit" means the direction the blow travelled.

| Tier | First flinch frame (held during hitstop) | Peak (frames after freeze release) | Recovery to guard | Total |
|---|---|---|---|---|
| **Light** (M1) | Head snaps 20–25° toward the hit, torso pitch/yaw 8–12° toward the hit, arms jerk 10–15° | +2 to +4 f: torso 12–15° | 10–12 f, Cubic Out | ≈ 18 f (0.3 s M1 hitstun) |
| **Medium** | Head 30°, torso 15–20°, root pushed 0.1 back, the near arm flung out 30° | +3 to +5 f: torso 20–25°, root −0.2 | 12–16 f | 20–24 f |
| **Heavy / finisher** | Head 40°, torso 25–35° back-bend (pitch −25 to −35), both arms fling out 40–70°, one foot lifts | +4 to +6 f: root −0.3 to −0.5 (stagger step) | 18–24 f, with a planted re-balance step | 28–36 f |
| **Body-blow (low/middle)** | Torso pitches *forward* 20–30° (doubles over), head down 15° | +3 f | 14–18 f | — |
| **From behind** | Torso pitch forward 15–20°, arms back | — | — | (the project reuses Reaction 1 for this) |

**Direction mapping on R6:**

- From the victim's right → torso yaw + roll away to the left, head yaw left.
- From the front → torso pitch back.
- From below (uppercut) → head pitch back 30–40° and root rise 0.1.

Use the hit vector from the server's `Hit(target, attacker, damage)` event and project it onto the victim's local axes.

**Variation:** keep 2 mirrored variants per tier (the project already does: Reaction 1/2 by side). Add ±3–5° randomised offsets on the torso only, not the head, so repeated M1s do not look cloned without becoming noisy.

**Rules SMASH must keep:**

- Hit reactions are visuals. They must not extend hitstun beyond 0.3 s (M1) or add stun/knockdown outside G moves.
- Recovery to guard must finish **by** the end of hitstun, so the victim's pose is ready when control returns. A pose that still looks stunned after control returns feels like lag ([startup/recovery contract](03%20Startup%20active%20recovery%20as%20a%20body%20contract.md)).
- Hit reaction translation in the clip should stay ≤0.5 studs. Real knockback distance belongs to server physics ([knockback note](20%20Knockback%20knockdown%20and%20get-up.md)).

## Failure checklist

- [ ] The reaction starts before the contact frame (premature flinch).
- [ ] The frozen hitstop pose is the pre-hit pose rather than the first flinch.
- [ ] Reaction direction disagrees with the hit vector.
- [ ] The victim still looks stunned after control returns, or ready before it returns.
- [ ] The same clip unmirrored every time.
- [ ] Reaction translation moves the visible body far from the HRP.
- [ ] The reaction includes a fall or knockdown on a non-G hit.

## Sources and what was read

- [Sakurai column via Source Gaming](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/): read the four-frame blend and first-frame flinch.
- [PlayStation Blog roundup](https://blog.playstation.com/?p=370399): read Wohlwend and Tokuda.
- [God of War combat summary](https://videohighlight.com/v/hE5tWF-Ou2k): third-party timestamped summary.
- Vault: [Animations 323](../../SMASH%20Production/Animations%20323.md) tiers and ownership rules; [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (hitstun 0.3 s, G-only control denial).

## Evidence limits and next exercise

Pose angles are proposals and have not been compared with the purchased hit pack's actual angles. **Exercise:** decode the hit pack's Reaction 1/2/3 keyframes from `HitPack323`. Tabulate their peak torso and head angles and frame timings against this table, and note where the pack is weaker or stronger.

Related: [Index](INDEX.md) · [Hitstop](05%20Hitstop%20and%20hit%20vibration%20on%20rigid%20R6.md) · [Hit reaction and knockdown ledger](L8%20Pose%20ledger%20-%20hit%20reaction%20and%20knockdown.md) · [Head and gaze](17%20Head%20and%20gaze%20during%20strikes.md) · [The receiver completes the visual explanation of a strike](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/71%20The%20receiver%20completes%20the%20visual%20explanation%20of%20a%20strike.md)

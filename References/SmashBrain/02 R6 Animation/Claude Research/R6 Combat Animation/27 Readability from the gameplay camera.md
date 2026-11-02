---
title: Readability from the gameplay camera
tags: [research, animation, r6, readability, camera, silhouette]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Readability from the gameplay camera

**Purpose:** judge R6 combat poses from where players actually see them (a free third-person camera at 10–40 studs) rather than from a flattering animator's close-up.

## Mechanism

- Cooper's fundamentals list **Posing for Game Cameras** and **Silhouettes** under Readability, and **Onscreen Placement** under Context (gameanim.com).
- Animost and an Ulster University summary of the same framework stress that 3D game actions must read from multiple angles.
- God of War's team pulled the camera back and cut shake to keep targets legible. It added off-screen threat indicators and strike assist to rotate reactions toward the camera (talk summary).
- Sakurai scales hit vibration with camera distance, so the effect stays visible when zoomed out.

## R6 translation

R6 pieces are big, flat-faced blocks. That helps silhouettes, but large parts **occlude each other**: an arm swinging in front of the torso disappears into it from the front, and a leg kick toward the camera foreshortens to a square.

**Three-view review for every key pose:**

| View | Distance | What must read |
|---|---|---|
| Attacker's own camera (behind and above the shoulder) | 10–14 studs | Which limb strikes, the direction toward the target, and that contact happened |
| Opponent's camera (facing the attacker) | 10–20 studs | The threat during startup: what is coming and from which side |
| Bystander wide view (side or three-quarter) | 25–40 studs | The overall action: lunge, spin, jump, slam |

**Silhouette test:** render the pose flat black on white from each view. The striking limb must break the torso outline in at least 2 of the 3 views. If the strike is only visible from the side, add torso yaw so the limb clears the torso from the front, or raise the arm 10–15°.

**Distance scaling:**

- At 30+ studs, sub-10° motions disappear, so the anticipation and contact poses need at least a 20° torso change to read.
- Small details (head nods, 3° settles) are close-camera polish, not readability tools.
- Keep the hit vibration amplitude proportional to camera distance (Sakurai), e.g. amplitude = base × clamp(distance / 15, 1, 2.5).

**Facing problems:**

- Attacks aimed at the camera (an opponent punching toward your view) foreshorten. Give them torso lean and lateral arm offset (out 10–20) so the arm is not hidden by its own end face.
- Kicks toward the camera need the support-side lean to show.

## Failure checklist

- [ ] Poses approved only from a side orthographic view.
- [ ] The striking limb hidden inside the torso silhouette from the attacker's camera.
- [ ] Anticipation under 20° torso change for moves meant to be read from distance.
- [ ] VFX needed to know which limb struck (body fails the silhouette test).
- [ ] Bystander view never checked.

## Sources and what was read

- [gameanim.com five fundamentals](https://www.gameanim.com/?p=52801): read the sub-concepts.
- Search snippets of secondary summaries (Ulster blog, Animost) on multi-angle readability: leads only.
- [God of War summary](https://videohighlight.com/v/hE5tWF-Ou2k) and [PlayStation Blog](https://blog.playstation.com/?p=370399): read on camera distance and legibility.
- [Sakurai via Source Gaming](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/): read on distance-scaled vibration.

## Evidence limits and next exercise

The distances are estimates of typical Roblox third-person framing, not measured from SMASH's camera settings. **Exercise:** read the actual default camera distance in SMASH's camera module. For one finisher, capture flat-black silhouettes from the three views at its contact frame and score which views show the striking limb clearly.

Related: [Index](INDEX.md) · [Camera shake](06%20Camera%20shake%20with%20a%20trauma%20model.md) · [Whole-arm arcs](16%20Whole-arm%20lever%20arcs%20for%20punches.md) · [Numerical checks](34%20Numerical%20motion%20checks%20for%20keyframe%20data.md) · [Pose-to-pose support and silhouette](../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Pose-to-pose%20support%20and%20silhouette.md)

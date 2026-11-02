---
title: "Faceless acting lessons from LEGO and Minecraft"
tags: [research, animation, acting, rigid-rig, r6, claude-campaign, track-b]
date: 2026-10-25
---

# Faceless acting lessons from LEGO and Minecraft

**Purpose:** two big studio productions animated rigid, blocky characters on purpose. Their rules transfer almost directly to R6, which is closer to a minifigure than to a Pixar rig.

## What the productions did (own words)

**The LEGO Movie (Animal Logic, 2014).** In The Credits interview, animation supervisor Alfie Olivier describes these choices:
- Limbs never bent. Motion was restricted to what a child could physically do with a minifigure.
- A split was done by separating the hips from the torso, with the seam kept *out of camera view*.
- Hands cannot touch, so a clap was staged with the figure **turned away** so the intersection was hidden.
- Animation was **on twos and threes**, with **no motion blur** (a first for the studio). Fast moves used a "brick blur" made of stretched bricks.
- Squash and stretch was avoided entirely. Faces swapped between a library of expressions.

The later LEGO and VFX Voice coverage adds that animators lost their usual CG tricks (bendy limbs, overlap, squash), so every choice was exposed, and that exceptions like a nod were allowed when acting needed them. For *The LEGO Batman Movie*, Batman got more range of motion than Emmet because the character needed it.

**A Minecraft Movie (2025).** VFX supervisor Dan Lemmon noted that in Minecraft nothing has elbows or knees. Digital Domain said the two-rectangle Iron Golem arms forced compromises to bend. Sony Imageworks noted the blocky piglins took up more room than humans, so performances had to be reshaped to fit.

## R6 translation

1. **Hide intersections with staging, not by breaking the rig.** If arms must cross or hands must meet (a clap, a two-handed grip, a fist into a palm), choose the camera angle where the overlap is hidden: front 3/4 for crossed arms, a back 3/4 or profile with the far arm hidden for a clap. Never add elbows; the owner rule keeps rigid R6.
2. **Pose clarity carries everything.** With no face and no bend, the *silhouette and timing* are the acting (see [silhouette](08%20Silhouette%20and%20line%20of%20action%20with%20rigid%20blocks.md)). Hold key poses long enough to read: 8–15 frames for a gesture and 15–30 frames for an attitude, at 30 fps.
3. **Allowed cheats, used rarely.** LEGO allowed a nod. The SMASH equivalent is the owner-approved upper-leg overlap into the torso for a tucked crouch (see the [owner crouch standard](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)). List any other cheat explicitly and keep it out of camera.
4. **Range can scale with character.** As with Batman versus Emmet, a fighter can have larger rotation ranges (wider stances, deeper leans) than a civilian, without changing the rig.
5. **Rigid bodies take space.** The piglin note applies: two R6 bodies in a clinch collide sooner than humans would. Plan contact distances on a grid first (see [two-character staging](30%20Staging%20two%20characters%20axis%20distance%20and%20status.md)).
6. **Stepped timing is a valid style, not an error,** if it is chosen per shot (see [stepped timing](26%20Stepped%20timing%20on%20twos%20and%20threes%20for%20R6.md)). The owner's "very smooth" and "no snappy/laggy" feedback (2026-10-11) concerns gameplay fighters. Do not apply stepping to gameplay locomotion.

## Failure checklist

- [ ] Any visible block interpenetration that the camera could have hidden?
- [ ] Any pose that depends on a bend R6 does not have (a fake elbow made from a near-180° arm flip, for example)?
- [ ] Key poses held at least 8 frames?
- [ ] Faceless emotion carried by head angle, torso and timing, not by a decal swap the owner did not ask for?
- [ ] Stepped timing used in gameplay locomotion? Not allowed.

## Sources and what was read

- The Credits / MPA, Alfie Olivier interview: https://www.motionpictures.org/2014/02/how-the-lego-movie-got-its-stop-motion-look/. Fetched and read.
- LEGO.com article "Was The LEGO Movie stop motion?": https://www.lego.com/categories/adults-welcome/article/was-the-lego-movie-stop-motion. Search summary only.
- VFX Voice, "The building blocks behind The LEGO Movie 2": https://vfxvoice.com/the-building-blocks-behind-the-lego-movie-2/. Fetched; it confirmed no motion blur and minifigure range limits.
- Animation Magazine (Lemmon) and AWN (Digital Domain) on *A Minecraft Movie*: https://animationmagazine.net/2025/03/blocking-the-exciting-visuals-of-a-minecraft-movie and https://awn.com/vfxworld/digital-domain-gets-combat-ready-minecraft-movie. Both fetches returned 403, so only search snippets were read.

## Evidence limits

No film footage was watched in this session. The lessons rest on interviews and are the studios' own accounts. The R6 holds are proposals. Before claiming a LEGO-like look in a shot, inspect actual LEGO Movie clips if any are in the vault.

## Next exercise

Stage an R6 clap and an R6 crossed-arms pose. Render each from four camera angles (front, 3/4, side, back 3/4) and record which angles hide the intersections. Save the table into the vault as an R6 staging fact.

Related: [Track B index](INDEX.md) · [R6 channel budget](07%20The%20R6%20expressive%20channel%20budget.md) · [Twelve principles audited](12%20The%20twelve%20principles%20audited%20for%20rigid%20R6.md) · [Translate flexible poses into rigid R6](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/29%20Translate%20flexible%20reference%20poses%20into%20rigid%20R6.md)

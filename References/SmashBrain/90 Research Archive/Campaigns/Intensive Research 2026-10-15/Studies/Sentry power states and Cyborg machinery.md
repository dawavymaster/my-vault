---
title: Sentry power states and Cyborg machinery
tags: [research, vfx, animation, sentry, cyborg]
date: 2026-10-15
---

# Sentry power states and Cyborg machinery

Related: [Research index](../INDEX.md) · [Sentry](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Sentry.md) · [Cyborg](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Cyborg.md) · [Showcase brief](../Prompts/Showcase%20driven%20VFX%20brief.md)

## Evidence and identity

[Sentry Special Moves, Marvel Contest of Champions](https://www.youtube.com/watch?v=hX24Md4RP5o) · [Local video](../Media/Tutorials/hX24Md4RP5o.mp4). Thirty-two stills were inspected, including sixteen across 14.3–24.7 seconds. The title card visibly names Sentry. Gold clothing and a light blast contrast with a sequence labeled “Channel the Void.” Its sampled images use a dark body, red contour light, bright chest detail and a black sphere. During the targeted interval, the sphere appears above the character, then in front of him, then near the floor. The environment’s color treatment changes between the sequences. This is a special-move presentation, not proof of the SMASH version’s behavior. [Overview](../Evidence/hX24Md4RP5o-s4-overview-sheet.jpg) · [Targeted samples](../Evidence/hX24Md4RP5o-s4-void-sheet.jpg).

[Injustice 2 Cyborg gameplay, Throneful](https://www.youtube.com/watch?v=jGNA9BxvjaY) · [Local video](../Media/Tutorials/jGNA9BxvjaY.mp4). Thirty-two stills were inspected. The HUD identifies Cyborg and Robin. Sampled ordinary combat shows a silver armored body with localized blue-white effects. At 93.333 seconds, a close view emphasizes Cyborg’s raised mechanical arm. Later samples show a bright circular portal and an orange environment before returning toward the original arena. These are player-captured game images, not development documentation. [Overview](../Evidence/jGNA9BxvjaY-s4-overview-sheet.jpg) · [Targeted samples](../Evidence/jGNA9BxvjaY-s4-super-sheet.jpg).

[DC’s Cyborg character page](https://www.dc.com/characters/cyborg) identifies Victor Stone. This resolves the roster target: Cyborg is not Cyborg Superman. [DC’s Cyborg Superman article](https://www.dc.com/blog/2016/11/21/supergirl-meet-cyborg-superman) discusses the separate Hank Henshaw identity. A previous progress reminder incorrectly named “Cyborg Superman” as a pending roster gap; correct that reminder rather than adding a character. [Marvel’s Sentry history](https://www.marvel.com/amp/articles/comics/sentry-robert-bob-reynolds-history-explained) identifies Robert Reynolds and the Sentry/Void relationship. Neither page grants permission to import every power or story event into the current movesets.

## Original design proposal: distinct power states

Sentry’s project notes already distinguish a golden mode and a Void form. The production problem is recognition under combat pressure. A future treatment should allow a player to tell those states apart from posture, effect shape and local contrast before reading a label. Color can reinforce the distinction but should not carry all the information. Keep the current gold identity for the ordinary state. For a proposed Void look, use a different distribution of mass and negative space without altering the approved activation rules.

Start with the body. A controlled, upright chest and deliberate hand orientation can make a gold beam feel directed. A darker state could compress the body around a compact focal point or open the arms around a region of empty space. Those are original pose options, not observed details to copy exactly. Choose whichever is compatible with the existing animation rather than replacing the animation to satisfy a mood board. The most efficient improvement may be a better focal effect attachment and a cleaner transition between two established poses.

Use a value plan before choosing textures. Decide where the darkest region belongs, where a readable outline is required, and where the smallest bright core should sit. If the effect is supposed to contain an absence of light, filling its center with white particles defeats the concept. A dark central shape can remain visible through a lit rim, moving debris nearby, or the background passing behind it. The rim should explain the boundary without becoming a second giant explosion. Test it in dark and bright arenas because the same dark shape can become invisible at night.

State transitions need causal order. One possible future test is a compact chest pulse, a change in body treatment, a brief hold that confirms the new state, then the attack. Another is to let an existing G animation reveal the change through its strongest pose. Do not stack both simply to add complexity. Preserve the current gameplay duration and controls. If the form begins before its authoritative state is confirmed, the player may see a false success; if it lingers after expiration, opponents receive false information. Visual cleanup is part of the state contract.

Avoid borrowing the reference’s entire arena recoloring for ordinary multiplayer attacks. A local presentation can be attractive in a special-move video yet make a shared arena unreadable when several users trigger abilities together. Reserve extensive scene grading for an explicitly scoped cinematic presentation. In live combat, prefer local illumination, a readable silhouette and effects that keep nearby threats visible. The difference must be tested with other players and overlapping powers, not inferred from a solo beauty capture.

## Original design proposal: machinery has an operating sequence

Cyborg should not feel like a generic wizard who happens to wear armor. The proposed visual language is mechanical preparation, aligned discharge and controlled recovery. Before a cannon fires, the body should show how the arm can support it. During firing, the muzzle, forearm and target line should agree. Afterward, the mechanism should return to a valid pose or remain in a deliberate ready state. An emitter floating in front of the wrist can make the whole machine feel disconnected even if its particles are beautiful.

Begin by naming the existing moving pieces. Is the cannon a separate model, a transformed arm, an attachment-driven effect, or a baked mesh animation? Do not assume the video’s machinery reflects the project’s rig. A future implementation task should inspect the actual hierarchy and choose the smallest compatible change. A two-piece barrel with sensible pivots may read better than a dozen decorative plates driven by unrelated tweens. Model only the pieces that contribute to silhouette, movement or the focal close view.

For a proposed charge, keep the body braced and place the strongest light inside the muzzle. Let small mechanical elements confirm readiness through a short, ordered sequence. Avoid every plate opening in the same direction at the same speed. A hinge should rotate around a hinge, a slide should translate along a rail, and a telescoping component should maintain clearance. These are authoring requirements for a future asset, not a claim that the current game has broken parts.

For discharge, align the barrel’s evaluated axis with the visual beam. Decide whether the arm aims at a server-approved target direction, a fixed cinematic mark, or a local presentation target. Do not let a decorative camera move change the gameplay aim. If the attack has multiple damage ticks, a single persistent beam may communicate them better than repeated unrelated explosions. Its appearance must not imply a larger hit region than the actual ability. The evidence here does not establish hitboxes or balance values in either game.

Recovery should express controlled machinery. A barrel can settle, vents can release a small residual effect, and the body can return to guard. The residual effect should expire even when the move is canceled, the character dies, or the actor is removed. Do not let a cleanup delay keep a luminous muzzle attached indefinitely. A brief dry test with plain geometry should validate transform continuity before adding sparks, distortion or glare.

## Making the two characters distinct in one fight

A useful future comparison would place Sentry and Cyborg in the same gray test environment. Sentry’s light could gather through a bodily or supernatural focal point, while Cyborg’s could emerge from an engineered aperture. Give them different leading shapes: broad radiance around a compact core versus a directional mechanical barrel, for example. Preserve each character’s existing palette. The purpose is to improve source recognition, not to invent a new universal effect style.

At small screen size, both characters could collapse into a white flash. To prevent that, retain a stable secondary cue before and after the peak: Sentry’s body silhouette or cape direction, Cyborg’s arm silhouette or a clear muzzle edge. Do not demand that every frame show every detail. Instead, protect the frames immediately surrounding the action so the viewer can understand what the flash belongs to. This is particularly important for the current crosshair and hit feedback, which must remain distinguishable from ornamental light.

For future testing, compare no effects, reduced effects and full effects using the same animation and camera. Review recognition, target visibility and cleanup separately. Check whether an observer can identify the acting character without a nameplate, whether the defender remains visible during the damage window, and whether the move returns to the approved locomotion state. Performance should be measured with multiple simultaneous actors on representative hardware. None of these runtime tests were performed here.

Only G may stun or knock down. Historical Sentry notes mention a Void pull; historical Cyborg notes describe several forceful-looking moves. This research does not authorize additional crowd control. A powerful-looking non-G hit can be communicated through the attacker’s recoil, a short localized flash and existing allowed reaction behavior. Camera spectacle and fictional power scale must not silently change the arena rules.

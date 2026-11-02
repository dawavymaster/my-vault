> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How avatar head validation works on Roblox"
tags: [source/youtube, type/qa, lesson/video, reference, art-assets, topic-avatar-characters, topic-animation]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=OwhkWzSBnf0
video_id: "OwhkWzSBnf0"
original_title: "How avatar head validation works on Roblox"
date: 2026-02-23
duration: "5:41"
duration_seconds: 341
views: 229812
likes: 2853
comments: 226
chapters: 8
quality: keep
quality_score: 9.6
stale_risk: true
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How avatar head validation works on Roblox

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=OwhkWzSBnf0) · 2026-02-23 · 5:41 · 229,812 views · 2,853 likes

> [!warning] Staleness check
> This video is 243 days old (older than 6 months). APIs and menus were re-checked against the Creator Docs on 2026-10-24; see **API check** below for anything that has changed.

![[robloxcreators-OwhkWzSBnf0-03_00105s_how-validation-works.jpg|480]]

## Summary

A deep dive into how Roblox **validates dynamic (animatable) avatar heads** before Marketplace upload. It's aimed at creators who already know cages, rigging and FACS.

Heads must pass the general body-part checks (scale, no inverted geometry, texture specs). On top of that, validation uses the **head cage to project facial landmarks** onto the head mesh (the video says 18), then plays five basic actions: **left eye closed, right eye closed, mouth open, happy, sad**. Those are driven by a set of **17 FACS poses**, and it checks that the landmarks move enough.

Two failure types:
1. **Can't project landmarks**: the cage sits outside, inside or beyond the mesh, the mesh has holes, or landmarks land on separate eyeball or mouth-bag meshes.
2. **Landmarks don't move**: they sit on parts that barely animate, or the poses are incomplete (e.g. eyes don't fully close).

## Key steps

1. Meet the general avatar body-part specs first.
2. Keep the **head cage close over the head mesh surface**: not intersecting, not extending beyond it, no gaps or hollows under landmark vertices.
3. With separate eyeballs or a mouth bag, make sure landmarks project onto the **head mesh**. Slightly widen the cage area around the eyes and mouth.
4. Put landmark vertices over the parts of the face that **move most** in the test poses.
5. Make sure the poses are complete. Blinks must fully close and the mouth must really open. Prioritize the **17 minimum FACS poses** and check them first when animation checks fail.
6. If validation says it "could not detect a substantial change", nudge the cage slightly and re-validate.
7. For anything else, check the docs, then post a bug report on the DevForum.

## Code and settings

| Validation check | Fix if it fails |
|---|---|
| Landmark projection | Cage directly over the face mesh; fill holes; avoid projecting onto eyeballs or mouth bag |
| Eye close (L/R) | Fully close the eyes in the FACS poses; landmarks over the lids |
| Mouth open | Real jaw/lip separation; landmarks on moving lip areas |
| Happy / sad | Expressions must displace the mouth-corner landmarks |

## API check (Creator Docs, 2026-10-24)

- The "Validate dynamic heads" docs (avatar/dynamic-heads/validate) confirm cage-projected landmarks and the eyes-closed, mouth-open and happy/sad checks. They link the minimum FACS pose list in the dynamic head specifications.
- The docs page doesn't repeat the "18 landmarks / 17 poses" counts from the video, so use the specifications page as the source of truth.

## Chapters

- [0:00](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=0s) Introduction
- [0:50](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=50s) What is validation
- [1:37](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=97s) How validation works
- [2:23](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=143s) Common issues
- [2:47](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=167s) Issue 1- Landmark projection
- [3:42](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=222s) Issue 2 - Detecting animations
- [4:50](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=290s) General troubleshooting
- [5:17](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=317s) Outro

## Keyframes

![[robloxcreators-OwhkWzSBnf0-03_00105s_how-validation-works.jpg|360]]
[1:45](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=105s)

![[robloxcreators-OwhkWzSBnf0-04_00150s_common-issues.jpg|360]]
[2:30](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=150s)

![[robloxcreators-OwhkWzSBnf0-05_00175s_issue-1-landmark-projection.jpg|360]]
[2:55](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=175s)

![[robloxcreators-OwhkWzSBnf0-06_00230s_issue-2-detecting-animations.jpg|360]]
[3:50](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=230s)

![[robloxcreators-OwhkWzSBnf0-07_00298s_general-troubleshooting.jpg|360]]
[4:58](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=298s)

## Related

- Channel: [[@RobloxCreators Profile]]
- Skill - Blender and Model Making
- Art - Rigging and Animation for Roblox
- Extras - Avatar Characters
- [[YouTube - RobloxCreators - How to create shoes for Roblox (using auto setup!)]]
- Skill - Animation

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=0s) Introduction**
>
> Hello. This video is a deep dive into head validation. Heads are the most complex avatar body part and understanding exactly how validation works can save you time in your creation workflow. This video will cover what is validation and why it's important. How validates dynamic heads, common issues and best practices when creating and troubleshooting your avatar head. Whether you're a seasoned creator or you just started working with Avatar Roblox items, it's important to understand the validation process for assets destined for the marketplace. This video is intended for viewers who are familiar with 3D avatar asset creation and already understand the fundamentals of various avatar components such as base meshes, cages, rigging, facial animation, and more. If any of this is brand new to you, check out these other videos to get up to speed on creating Roblox UGC.
>
> **[0:50](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=50s) What is validation**
>
> Validation is the automated process Roblox uses to check your assets before it can be published to the marketplace. It ensures that your model meets the technical specifications to behave correctly no matter what experience you're in, especially when it comes to animations and equipping other cosmetics. Why Roblox validates? Like all assets on Roblox's platformwide marketplace, Roblox heads must meet a set of general requirements just like any other avatar body parts. appropriate scale, no inverted geometry, meeting texture specifications, and more. Check out the documentation for a comprehensive spec sheet. Since heads are complex creations, heads require additional validation to ensure that the head is dynamic, meaning that the head can animate and equip accessories and cosmetics correctly. How head validation works. So, how does
>
> **[1:37](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=97s) How validation works**
>
> Roblox confirm that a head is dynamic? The validation utilizes the head cage to project various points called landmarks onto the surface of the head. Using these landmarks, the validation process can track how much of these key parts of your head surface moves during basic animations. Roblox only checks for five basic facial animations. Left eye closed, right eye closed, mouth open, and a happy and sad expression. These five actions are handled by a specific set of 17 facts poses. During these five animation checks, the validation verifies that these landmarks move expectedly when your character blinks, smiles, and frowns. If all of your landmarks move as expected for each animation, then the validation for dynamic heads is successful.
>
> **[2:23](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=143s) Common issues**
>
> Common issues and best practices. If you see an error mentioning that the validation could not detect a substantial change in your dynamic head, you should verify that your landmarks and caging is correct. There are a few common issues with validation where the validation is unable to project landmarks from the cage or not detecting movement from the landmarks when testing animations. Let's dive into the first
>
> **[2:47](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=167s) Issue 1- Landmark projection**
>
> issue, unable to project landmarks. In this case, the validation tool is unable to use your cage to project all 18 expected landmarks. This is commonly caused because the specific vertices of your cage aren't directly over the surface of your mesh. This can occur in the following ways. The head cage extends beyond the mesh of the head. The head has gaps or hollow shape where landmarks can't be projected. The cage is below the surface of your head. And if you're using separate meshes for your eyeballs or using a mouth bag, the landmarks can apply unexpectedly onto those mesh objects. All in all, double check that your cage is kept close over the surface of your head mesh to ensure that all the landmarks can apply successfully. If you continue to have this issue with validation, try minor cage adjustments to change where the landmarks are positioned onto your head surface and try validating again.
>
> The second common
>
> **[3:42](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=222s) Issue 2 - Detecting animations**
>
> issue is that the validation doesn't detect movement from the landmarks when testing animation. In this scenario, the landmarks are successfully applied, but the tool can't detect movement when trying to animate. This can happen if your landmarks are projected onto an area that doesn't actually animate or maybe the animation doesn't move the landmark positions enough. In this situation, you should also double check that your cage vertices, especially the landmark projection points, are directly over the surface of the area of your head meshes that move the most in these animations. It might be the case that these landmarks are in the correct spot anatomically, but that particular surface doesn't move all that much during the actual animations. You should also double check that your animations are complete. Maybe the model's blinking pose doesn't actually close the eyes all the way. Another thing I want to call out is that these actions are driven by a specific set of 17 fax poses.
>
> When you are creating and mapping your fax animations, prioritize these animations for the 17 poses to ensure that the proper movement is being applied to the model's face. These would also be the first 17 fax poses that I check if I'm failing validation due to facial animation issues. During
>
> **[4:50](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=290s) General troubleshooting**
>
> validation, you may run into other validation issues. Some of them might be more straightforward than others. For more information on these, check out the documentation. And for any sticky situations, feel free to post a bug report on the dev forum. Links for both are in the description. The documentation also has a slew of other best practices and tips, such as tips about positioning the mouth vertices or working with non-humanoids. It's hard to keep a video up to date, so check out the docs and the dev forum if you run
>
> **[5:17](https://www.youtube.com/watch?v=OwhkWzSBnf0&t=317s) Outro**
>
> into any problems. That wraps up our video on the head validation process. Hopefully, this demystifies the validation steps for you creators out there and can help you better understand why and how 3D assets are validated before uploading to the marketplace. If you run into any issues with your creations that hasn't been covered here, reach out to the team with the links below. As always, thanks for watching and let me know what you think in the comments. Catch you later.

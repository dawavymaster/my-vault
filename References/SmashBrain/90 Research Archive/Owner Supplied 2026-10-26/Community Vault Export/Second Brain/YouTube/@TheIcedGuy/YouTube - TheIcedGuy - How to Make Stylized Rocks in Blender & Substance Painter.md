> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to Make Stylized Rocks in Blender & Substance Painter"
tags: [source/youtube, type/technique, lesson/video, guide, art-assets, topic-modeling-blender, topic-optimization]
creator: "Ice Guy"
channel: "@TheIcedGuy"
platform: youtube
url: https://www.youtube.com/watch?v=cCMV_f5TJ90
video_id: "cCMV_f5TJ90"
original_title: "How to Make Stylized Rocks in Blender & Substance Painter"
date: 2026-07-03
duration: "16:35"
duration_seconds: 995
views: 5593
likes: 166
comments: 13
chapters: 3
quality: keep
quality_score: 22.6
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to Make Stylized Rocks in Blender & Substance Painter

From [[@TheIcedGuy Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=cCMV_f5TJ90) · 2026-07-03 · 16:35 · 5,593 views · 166 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[theicedguy-cCMV_f5TJ90-01_00008s_modeling.jpg|480]]

## Summary

He makes **stylized rocks**:
1. Block out the shape with repeated **Bisect** cuts.
2. Duplicate it: one copy becomes the **68-tri low poly**, the other is **remeshed and sculpted** to about 2M tris.
3. Bake the high-poly detail onto the low poly in **Substance Painter**.
4. Build a layered stylized material: edge highlights, light and shadow generators, AO, dirt, and moss on top.

A **Blender-only texture-paint** alternative is shown at the end, along with a procedural vs hand-painted comparison.

## Key steps

1. **Viewport:** Shading → **Cavity: Both**, with ridge and valley at max, so the cuts read clearly.
2. **Blockout:**
   - start from a cube, select all, then **Mesh → Bisect**;
   - he binds Bisect to a custom shortcut ("4");
   - cut small slices off from many view angles until it reads as a rock (with Fill and Clear Inner/Outer as needed).
3. **High poly:**
   - duplicate the blockout;
   - add a **Remesh** modifier with a high resolution (watch the triangle count in Statistics; it lags fast);
   - sculpt cracks and chips with stylized brush packs and masks.
4. **Low poly (≈ 68 tris):**
   - keep the original blockout;
   - select all edges → **Mark Seam** → **U → Unwrap Angle Based**, with a slightly bigger **margin**;
   - snap both meshes to the world origin;
   - export **high** and **low** as separate FBX files (Selected Objects).
5. **Painter bake:**
   - New project with the low poly;
   - Baking → **High Definition Meshes** = the high-poly FBX;
   - raise **Max Frontal Distance** until the red artefacts disappear;
   - **Anti-aliasing 16×**;
   - bake.
6. **Base:** a fill layer with roughness ≈ **0.8** (no shine) and a dark grey-blue colour. Add **clouds**-masked colour variations with different seeds.
7. **Edges:**
   - a folder with a **curvature** generator mask, blend mode **Linear Dodge**;
   - a **Blur Slope** filter at ≈ 10 for a painterly edge, plus a Blur filter;
   - separate high, medium and sharp edge passes.
8. **Light and shadow:** a **light generator** (Overlay) for top light and an inverted copy (Screen) for shadow. Then an **ambient occlusion** generator (inverted, dark fill) and a dirt generator.
9. **Moss:** a 3D linear gradient mask, multiplied with the light, clouds and inverted curvature, so moss sits on the top surfaces.
10. **Blender alternative:**
    - Texture Paint mode with a new paint slot and flat shading;
    - a spray brush (Stroke: **View Plane**, random);
    - **Shift + X** samples a colour, **F** sets size, **Shift + F** sets strength;
    - a **cavity mask** paints only into the crevices.

## Settings and values

| Step | Setting (as shown) |
|---|---|
| Blockout | Mesh → **Bisect** (custom shortcut 4) |
| High poly | Remesh (high), then sculpt (~2M tris) |
| Low poly | ~68 tris; all edges Mark Seam; Unwrap Angle Based, margin up |
| Painter bake | High Definition Meshes = high FBX · Max Frontal Distance up · AA 16× |
| Base roughness | ≈ 0.8 |
| Edge blend | Linear Dodge + Blur Slope ≈ 10 |

## API check

There are no Roblox API claims. For import, see Art - Blender to Roblox Export Workflow: use a SurfaceAppearance with the exported maps. The Blender and Painter names are as shown in the video.

> [!info] Third-party brushes
> The sculpt brushes come from a free third-party pack (Blendswap). It wasn't reviewed for this note.

## Chapters

- [0:00](https://www.youtube.com/watch?v=cCMV_f5TJ90&t=0s) Modeling
- [3:56](https://www.youtube.com/watch?v=cCMV_f5TJ90&t=236s) Texturing in Substance Painter
- [13:47](https://www.youtube.com/watch?v=cCMV_f5TJ90&t=827s) Texturing in Blender

## Keyframes

![[theicedguy-cCMV_f5TJ90-01_00008s_modeling.jpg|360]]
[0:08](https://www.youtube.com/watch?v=cCMV_f5TJ90&t=8s)

![[theicedguy-cCMV_f5TJ90-02_00071s.jpg|360]]
[1:11](https://www.youtube.com/watch?v=cCMV_f5TJ90&t=71s)

![[theicedguy-cCMV_f5TJ90-04_00355s.jpg|360]]
[5:55](https://www.youtube.com/watch?v=cCMV_f5TJ90&t=355s)

![[theicedguy-cCMV_f5TJ90-06_00639s.jpg|360]]
[10:39](https://www.youtube.com/watch?v=cCMV_f5TJ90&t=639s)

![[theicedguy-cCMV_f5TJ90-07_00781s.jpg|360]]
[13:01](https://www.youtube.com/watch?v=cCMV_f5TJ90&t=781s)

![[theicedguy-cCMV_f5TJ90-08_00835s_texturing-in-blender.jpg|360]]
[13:55](https://www.youtube.com/watch?v=cCMV_f5TJ90&t=835s)

## Related

- Channel: [[@TheIcedGuy Profile]]
- Art - UV Unwrapping and PBR Texturing
- Art - Asset Optimization
- Skill - Blender and Model Making
- [[YouTube - TheIcedGuy - How to Easily Create Professional Roblox Models]]
- [[YouTube - TheIcedGuy - How to UV Unwrap Anything in Blender]]
- [[YouTube - Kingkade3D - Fisch and Forge Style Low-Poly Map]]

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Black Eyes"/"BlackGuys"/"Blackice" is the presenter's name, "volutric" = volumetric, "gajon" = gaussian, "UIC" = UGC, "Botanic" = Botaniq._
>
> **[0:00](https://www.youtube.com/watch?v=cCMV_f5TJ90&t=0s) Modeling**
>
> So you want to learn how to make stylized rocks. Well, in this video, we'll be going over how to model and texture them in Blender and Substance Painter. So let's begin. Okay, to start, just add in a cube. If you want to get these edge highlights, just go over here, select cavity, go into both, and increase your ridge and valley up to the max. Next, what we're going to do is select all these faces, go up to mesh, select bisect. You should also add a shortcut here. I'll just set that to four, then bisect it. And then just cut a little bit off. And then let's just do this over and over again from multiple different points of views, just cutting off little bits at a time, cutting off little bits of rock until you get something that looks decent. You can also reshape this while you go, re-angle it and such. Also, when you're bisecting, make sure that you have fill and clear outer or clear inner selected.
>
> Okay, once you have your basic shape finished, just duplicate this and move it to the side. Then you can either just keep this or you can go into sculpting. And if you're going to go into sculpting, what I usually do is just add a remesh, then increase this by quite a lot. Now, this will lag out your computer a lot, so don't go too high with this. You can always go into statistics and see what your triangles are at. You can increase this even more. After this, I'm going to go into sculpting. I have a whole series of brushes that I use that I will link in the description. They are free, so you know, hopefully you can afford that. And yeah, I'm just going to sculpt a little bit. Make sure you apply the remesh modifier. Now, there's really no trick to sculpting the edges. I just mainly just do random strokes along the edges cuz I think that looks pretty nice. Okay, once all the edges are done, I typically do is go in and add some of these.
>
> Just add some of these along the creases. Get some good detail in there. Just add some variation to where it is and such. I'd say that looks pretty good. If anything, that's a little too many scratches. Next, I'm going to add some of these little light masks that helps make texture look a little bit better. Now, you don't have to do this if you want to just a flat looking rock. I just like how it looks, so. Now, since this is 2 million triangles, that's a little too much for a game asset. So, we're going to bake all this detail into this lower poly one, so it's only 68 triangles. So, add the world origin there and then snap that there. Select the high poly one, go to export FBX, call this stylized rock high, selected objects, then you can go ahead and hide that. Now, for the lower poly one, you want to select everything, select all edges, mark seam, press U, unwrap angle based, increase this margin a little bit, and then check out your UVs.
>
> That all looks good to me. Then, just export FBX, stylized rock low, and then export. Now, boot up Substance Painter,
>
> **[3:56](https://www.youtube.com/watch?v=cCMV_f5TJ90&t=236s) Texturing in Substance Painter**
>
> click on new, select your low poly rock, and then press okay. Then go into your baking settings, then go into high definition meshes, click this right here, and select your high poly mesh. Then if you see these little red bits, increase the max frontal distance until they go away. Also, increase your anti-aliasing to 16x. Make sure everything looks good, then bake selected textures. Now you have all this information. Looks pretty good. Now just add a fill layer and set the roughness to 0.8 or something so there's no shine and reflections on it. You can also just disable all of those. Now, there are two ways you can go about this. You can either paint on some texture yourself, or you can add in fill layers and put in generators to non-destructively create your texture. And you can also save that texture and use it across multiple assets, which will increase your workflow significantly. And that's the way I'm going to be teaching it.
>
> Now, with any good texture, I'm going to start with a base color. So, I want this rock to be just a dark gray. Can add a little tint of blue in there. Just something like that will do. Make sure to add in a folder and organize this. Going to name this base. Drag that in there. Now, we can start with some color variation. I'm going to duplicate this, make it a little more blue. Going to go into add a black mask, add fill, then search up clouds. And then this is what's going to be creating the mask, so it's not uniform all around it. You can also tweak this by increasing the balance. I would recommend going to mask you for this. See that there. Increase the contrast. All of the black bits are where the blue's going to be. I'd say something like that works. Let's go into the material view. It's very subtle, but you can still see it. Now, I'm going to duplicate this and instead make this one a little bit green.
>
> Then you can just copy mask and then paste into mask. Then you can see that there. Decrease the balance a little bit more. Play with these values a little bit. Also, you want to set this clouds texture to a different seed. Next, we're going to work on the edgewear. So, add in a new folder. Name this edges. Add in another base color. You can do alt click to only work on the color. Make this a little more gray. Then go into black mask. Add generator. Search up curvature, then boom, here it is. You can decrease this balance a bit. You can also increase these things. Say something like that's probably probably good. Just something like that. Then we can go into Make sure this is set to linear dodge. Then add in a filter. Add in a blur slope. This will add a nice little painterly effect. I usually set this to about 10, then play with the intensity a little bit. Then I add in a blur. So, just add a filter, blur.
>
> Play around with the intensity a little bit. So, I want it to be very slightly blurred. Then ultimately decrease this a little bit like there. Always decrease this a little bit. Now, we can duplicate this. Also name this high curve. This will be the medium curve. Set this to 100% so we can see it a little better. Then you can delete that blur node. Increase the balance a bit. We want to decrease this huge and decrease this one quite a bit. Increase the large though. Go like there. Like that. You can decrease the capacity again. Then duplicate this, make this one just the sharp curve. Now for the sharp curve, you can remove that blur slope, increase the global bounce, increase the opacity, then you want to decrease all of these completely. You only want the sharp and fine ones. Create a nice little edge effect. Okay, now we have all of these. You can set the folder to linear dodge, then decrease the opacity, blend it a little nicer.
>
> I would say that looks pretty decent. Also, you can increase color this, bring out those edges a little bit better. Next is the environment baking. Now this will bring your texture to life. So just make a new folder, call it baking environment. We will start with a light, so I've just alt click the color, add in a black mask, add in a generator, set the generator to light, and go to base color. See it a little bit better. We want it to be casting down. We want light to be casting down, so we can create cool effects. So just adjust the horizontal and vertical angle, so it's about even on all sides. Then we can adjust these things, make it a little more subtle and such. Now it's always important to have some type of blending mode instead of normal, so all that textures combine together in a more realistic and a clean way. Then you can just darken that a little bit, decrease the opacity a lot, so like that so now the parts are lighter at the top.
>
> Then you can just name this to light. You can just duplicate this, bring drag it down, name this shadow, set this to a dark color, want a little bit blue. Right there works. Then go into the light generator and just hit invert. Can play around with the settings a little bit. Go like that. Honestly increase that a little bit. Also, set this to overlay and set this one to screen. There you go. So, little bit of shading. If it's always too much, you can just go up here and decrease it like that. Just do it very slightly. That's with it. That's without. You can decide it whether or not you like it or not, and you can always just disable that. Next, we're going to add in some ambient occlusion. Just going to name this folder other cuz it's going to hold our moss, our dirt, and our ambient occlusion, just random things. So, add in a fill layer. Set this to a dark color. Make sure it's only the color.
>
> Add in a black mask with generator and add in a ambient occlusion. Make sure it's set to invert. This will just highlight the shadows. If your model like bends into itself, then it will highlight the shadows there. But, since mine doesn't do that, it doesn't really matter too much. Make sure this is set to soft light this time. Just a random blending mode. You can decrease the opacity as much as you want. That just makes the shadows darker. I'd say that's a little too much. Next is the dirt layer. So, what I'm going to do is add in another fill layer. You can name this to a little dirt. Make sure it's only color. I'll set this to a nice nice darkish green. Something like that will do. Add in a black mask. Add in a generator. Put in a dirt generator. Now, this dirt generator will just add in some nice little nice variation. This is a little bit too much. So, I'm just going to decrease the dirt level quite a bit.
>
> To add some little smudges everywhere. Decrease the contrast. Decrease the opacity of the mask. Next, add in another fill layer. Make sure it's only color again. This one will be the moss. So, set it to a nice earthy light green. And this one will take quite a bit of generators. So, first we're going to start with the 3D linear gradient. Just want it to be top down. Something like that will do. Then add in another generator. This one will be light. Set this to multiply as well, so it multiplies with a 3D gradient. Make sure that hits the top of it. You can always go into mask and see how what it's looking like. Just align this so it's hitting the top bits. Also go like that so it fades a little bit better. Something like that will do. You can press M to go back to material mode. Something like that works well enough. That way it accentuates the top facing bits. Next you're going to be adding in a fill layer.
>
> Set this to multiply. Make sure it's a clouds texture. Then just adjust the balance of the clouds for how much moss you want. Increase the contrast a little bit. Set the seed as well. Something like that works a little bit better. Then you can also increase or decrease the opacity of these depending on how you want it to look. Then add in another generator. This will be the last one. This will be curvature. Make sure it's set to multiply. Now we're doing this to make sure the edges have less moss as if they've been worn off or something like that. I don't know. So just set inverse and adjust the global balance. Make sure to remove all of these ones. Add a little bit of large. Add a little bit of medium. Add a little bit of soft. But mainly you just want it to be the points. You can increase or decrease the balance accordingly. I personally set this mask to very transparent. There you go. And this is with and without the moss.
>
> So you can decide which look you're going for. And that's really it on how to texture it. You can always go in and hand paint some things. You know, add in some custom variation. But I'm not very artistic, so I don't typically do that. But what I will do is just add in another fill layer. Set that to that. Make this more yellowy green. Something like that will work. Add in a black mask. Add in a fill layer. Look for something good. What does that look like? Go like that or something.
>
> **[13:47](https://www.youtube.com/watch?v=cCMV_f5TJ90&t=827s) Texturing in Blender**
>
> Okay, so if you don't have Substance Painter, you can texture it in Blender by doing this. You see you select your object, go to texture painting, go up to texture slots, add a new base color, set this color to what you want the rock to look like. So I want it to be a dark slightly bluish color. Say something like that works. You can uncheck the alpha. Just add it. Then you can You can go up to here. Select flat and then texture. That way there's no shading that's affecting it. And then you can just texture paint directly onto the model. Make sure you have good UVs, too. So what I'm going to do is add in a new brush. I'll just select this one. I found this brush just by searching up spray brush in Google. So make sure this is set to view plane and then select random. You can also press shift X to select the color directly underneath, as you can see there. And you can change it, do whatever you want.
>
> You can press F to adjust the brush size. You can do shift F to adjust the brush stroke. So I'm just going to be painting over it a little bit. Add in some custom color variation. Now, I don't typically texture in Blender, so the end result might not look amazing. I'm still just going to try it, though. Then I'm going to add in another brush. This one will just be a simple little square brush with a little bit of gradient. Okay, so for the edges, what you can do is enable the cavity, then just paint over. Then I'm going to add in a little bit of lighter color, decrease the stroke size. Okay. Then that's the texture done. Since I don't typically use Blender, it doesn't look the greatest or anything, but you know, it is what it is. Let me compare it with the Substance Painter one. So, obviously they are pretty different looking. The good thing about the Blender one is that it's free, but the downsides are that it's not procedural.
>
> So, if you need to make a change, you need to alter all of it. With the Substance Painter one, you can easily just go and change, like remove the moss, add some more edge wear, and all that within like one click. If this video actually helped you, subscribing or liking would help a ton. Also, you should comment any questions or video ideas you have. Goodbye now.

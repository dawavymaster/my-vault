---
title: Roughness data can change the apparent finish
tags: [modeling, materials, roughness, lookdev, blender]
date: 2026-10-25
---
# Roughness data can change the apparent finish

## A measured comparison

Two of the new [Blender renders](MaterialLab006/comparison.jpg) use the same sphere, shader, camera, world and area light. Both read the same16×16 gray PNG with RGB128,128,128 into roughness. One image is interpreted as Non-Color and the other as sRGB. The Non-Color version has a broader luminous region; the sRGB version has a smaller, sharper central highlight. The shape and silhouette are unchanged. Whole-image8-bit RGB mean absolute difference is2.37349 for this controlled pair.

Blender's official Image Settings text distinguishes ordinary color images from images containing data that should not undergo color conversion. The indexed4.4 manual text was read; direct page access returned402. [Primary settings reference](https://docs.blender.org/manual/it/4.4/editors/image/image_settings.html). The extension to this particular roughness fixture is supported by the actual rendered comparison, rather than a claim that a filename or every exporter automatically handles it correctly.

## Why gray is ambiguous

The encoded scalar128/255 is approximately0.50196. Applying the standard sRGB decoding calculation produces approximately0.21586. Those values describe different inputs if the image was intended to contain raw scalar data. The calculation is explanatory, not a direct measurement of every internal shader operation. The saved scenes identify the actual settings used in the render.

An artist reviewing only the final highlight might request a smoother surface, stronger gloss, a smaller light or a darker base color. Any could change the appearance, but none identifies why the same intended roughness map changed meaning. A good diagnostic begins with the interpretation and then considers the lighting. A narrower light can also sharpen a reflection, so a highlight by itself cannot establish the material parameter.

## Reference matching without compensation

For an armor, weapon or vehicle surface, first classify the reference condition. A studio product photograph, a painterly comic panel and a movie frame are different evidence. They may show the same fictional object under different illumination and artistic treatment. Preserve separate entries for visible shape, visible surface response, plausible material category and uncertain post-processing. A bright painted streak is not proof that the in-game object should emit light.

Proposed review sequence: use a neutral material to assess shape, then a constant roughness swatch, then the authored roughness map, then the final color treatment. Keep a broad light and a smaller light as separate diagnostic setups. Do not compare the broad-light candidate directly against a small-light reference and call the material wrong. Label which setup is an interpretation exercise and which approximates the target shot.

Evaluate the same surface at gameplay distance as well as the close-up. A convincing tiny scratch pattern can disappear or shimmer when minified; adding more scratches may worsen the intended view. The useful decision is whether the major material zones remain legible: painted plate, exposed metal, rubber grip, fabric underlayer. This is an original production recommendation, not a universal count of required materials.

## Repair and acceptance prompt

Given the reference and candidate, identify whether the discrepancy is predominantly silhouette, highlight width, reflection placement, color, surface scale or exposure. Select one hypothesis and change one controlled factor. Save the before and after frames with identical camera and lighting. If the change improves one camera but damages another, report the tradeoff instead of averaging both into a flattering score. Recheck image interpretation after import through a different route; this Blender result does not prove that route preserves the setting.

Do not describe this study as a shader benchmark. It has five total renders, two of which address roughness, with32 samples and a fixed seed. It does not measure GPU budgets, real device memory, visual preference or character resemblance. Its value is a concrete failure example that can stop repeated blind material adjustments.

Related: [Normal interpretation](07%20Neutral%20normal%20maps%20can%20become%20false%20surface%20direction.md), [Texture allocation](10%20Texture%20resolution%20needs%20a%20visible%20purpose%20and%20a%20verified%20limit.md), [Reference packet](06%20A%20reference-accuracy%20packet%20Claude%20can%20actually%20use.md).

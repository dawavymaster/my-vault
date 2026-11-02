> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Throw an Egg (TAE): weight, size, gender, tags - research 2026-10-18

Game: "[🦈] Throw An Egg!" - place 90796158856427, universe 10766687809 (vault note `Throw an Egg References.md`).
Scope: research only. No Studio, no code edits. Tags: VERIFIED (with source), ASSUMED (our inference), UNKNOWN.

## Sources used
- Vault: `Throw an Egg 1to1 Reference.md` lines 43, 147, 151-152 (frames UJI_0318, RTP_0459, 8:41 frame).
- Vault: owner images `Owner Images\FB_54_TAE_ingame.png`, `FB_56`, `FB_58` (viewed directly).
- Web: roblox.com game page description (WebFetch, 2026-10-18). Promotional text only.
- Web searches ("Throw an Egg" + wiki / fandom / kg / gender): no TAE-specific wiki or video description found. Results were Steal an Egg, Mewgenics, and unrelated games. Steal an Egg data was NOT used as TAE evidence.

## 1. Weight (kg / t)
- VERIFIED: every pet shows a weight tag. Samples: "51 kg" (8:41 frame), "151 kg" (FB_54), "301 kg", "381 kg", "721 kg" (line 43, meaning unknown), "1.1 t", "71.1 t" (FB_56, elephant/gorilla-type), "209 t" (RTP_0459).
- VERIFIED: the unit switches from kg to t. We never saw "kg" above 999 or "t" below 1. Threshold 1000 kg is the most likely rule.
- ASSUMED: format = integer kg below 1 t; under 100 t one decimal ("1.1 t", "71.1 t"); from 100 t, integer ("209 t"). Three significant figures.
- UNKNOWN: the weight formula. Not tied to species alone (same look, different weights in the samples), not tied to egg size (see section 2).
- UNKNOWN: weight range and distribution. Observed ~51 kg to 209 t, but this is a sample of about 8 pets, not a distribution.

## 2. Size (egg multiplier and model size)
- VERIFIED: the landing egg shows a size multiplier that counts up on camera (1x common, up to 7x; rare up to 35x). Source: line 147 and line 108 of the research note.
- VERIFIED: the pet tag shows the egg's size next to the weight: "39x" with "51 kg" (8:41), "6.30x" and "18x" in the hatch prompt (line 152).
- VERIFIED: "209 t" with an 18x egg (RTP_0459). So weight is not a plain function of size: 18x gave 209 t, 39x gave 51 kg.
- UNKNOWN: whether the model's visual scale follows weight, egg size, or both. Frames show big animals at similar on-screen size, and the scale look (about 1.0 to 1.5 studs of difference) is not measured.
- UNKNOWN: the TAE rule "size is based on the egg" that the owner noted (DECISIONS 2026-10-18). The vault has no TAE source for the exact rule.

## 3. Gender (♀ / ♂)
- VERIFIED: a pink female symbol ♀ sits to the right of the weight on the top line (FB_54, RTP_0459).
- UNKNOWN: a male ♂ symbol was NOT seen in our samples. Its colour and placement are assumed to mirror ♀.
- UNKNOWN: whether gender changes income, hatching, or any breeding. The official description has no breeding mention. Breeding is UNKNOWN in TAE.
- VERIFIED: the official description and the 1to1 notes describe no gender-based mechanic.

## 4. Income ($/s) and weight
- VERIFIED: income is shown as $/s on the bottom of the tag, green, e.g. "$2.7k/s" (FB_54), "$534/s" (FB_58), "$348" pop (FB_56).
- VERIFIED: mutations multiply cash (Diamond x4, Ruby x8, Toxic x15) (line 151). Rarity and species set the base $/s (line 150).
- UNKNOWN: whether weight or egg size multiplies income. Examples are confounded by species and mutation. No TAE pair of same-species pets differing only in weight was found.
- ASSUMED: income is driven by species, mutation and egg rarity, with weight and gender cosmetic. This is the simplest reading that fits all samples.

## 5. Tag layout (from FB_54, FB_56, FB_58)
- VERIFIED, top line: weight in bold white, sans-serif, black outline, then a small pink ♀ to its right (gender icon in the same line).
- VERIFIED, middle line: the pet name in white with a dark outline (e.g. "Bla", "Koala").
- VERIFIED, bottom line: $/s in bright green, bold, with outline ("$2.7k/s").
- VERIFIED: in busy shots the tag is small (about 1/6 of the pet's height) and sits over the head.
- VERIFIED: rarity/mutation shows as a small coloured word above the name on other players' pets (e.g. "Uncommon" in green, "Koala").
- ASSUMED: font is Roblox's default heavy sans-serif (Gotham-like), not a custom font.

## Proposal for UFO for Eggs

Current vault state: TUNING 7.13 uses weight = base-by-rarity x zone x SizeMult^2 +-12 % (ASSUMED). TUNING 7.26 holds egg sizes (Small 0.8 ... Titan 18x, Colossal 58x). Nothing in the vault is VERIFIED for weight.

1. Weight formula (from the egg): `kg = SpeciesBaseKg x SizeX x U(0.88, 1.12)`. Linear in SizeX (not squared). Rationale: TAE shows weight and egg size together but no clean exponent; linear is the least surprising and easiest to tune. Status: ASSUMED.
2. Size scale (from the weight): `ModelScale = clamp((kg / SpeciesRefKg)^(1/3), 0.8, 2.0)`. Cube root so the animal grows like a volume. Clamp to the same range as CARRY_SCALE. Status: ASSUMED. Keep it in the egg's data, not the client.
3. Gender roll: 50/50 ♀ / ♂ per pet, rolled on the server at hatch, stored on the pet record. No effect on income, hatching or anything else (cosmetic only). Status: ASSUMED; TAE gender mechanic is UNKNOWN.
4. Tag layout (copy TAE, which is VERIFIED): line 1 = weight + gender icon (white + pink ♀ / blue ♂), line 2 = name (white, black outline), line 3 = $/s (green). Units: kg below 1000, t from 1000 (1 decimal under 100 t, integer above). Status: layout VERIFIED, unit rule ASSUMED.
5. Income: do NOT scale with weight. Keep `RARITY_BASE x ZONE_MULT x mutation x size` as the current formula (7.8 / 7.26). Weight stays display-only, so economy_sim is unchanged. Status: ASSUMED; this is the only option that keeps the economy testable without TAE evidence.

Open for the owner: whether the 50/50 gender roll should be on show for kids (the ♂ symbol is not verified in TAE), and whether to keep the 1.5x "size" pit (7.26) or replace the size tiers with weight bands.

## Gaps to close (next research step)
- Capture a TAE pet with ♂ (male) and the same species as a ♀ to compare colour and placement.
- Capture two pets of the same species and mutation with different kg, to test whether income changes with weight.
- Capture a 1.0 t boundary (e.g. 999 kg then 1.0 t) to confirm the unit switch.

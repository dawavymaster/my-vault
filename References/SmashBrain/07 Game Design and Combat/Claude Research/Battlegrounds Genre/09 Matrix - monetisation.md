---
title: "Matrix: monetisation across the genre"
tags: [research, battlegrounds, genre, matrix, monetisation, gamepasses, economy]
date: 2026-10-25
---
# Matrix: monetisation across the genre

**Purpose.** Show what battlegrounds games actually sell and at what price, so SMASH's shop sits inside player expectations. Read this before adding a gamepass, product or paid random item.

## Gamepasses (platform data from Roblox's game-pass API, 2026-10-25; prices in Robux, "none" = off sale)
| TSB | JJS | HBG | UBG | Anime Ability Arena |
|---|---|---|---|---|
| Private Servers+ 499 | Early Access 345 | VIP 799 | Extra Slot 1 149 | The Strongest Sorcerer (character) 399 |
| Early Access 299 | Awakening Outfits 115 | Private Server Commands 499 | Extra Slot 2 149 | Ultra Instinct (character) 975 |
| VIP 299 | More Emote Slots 175 | Early Access 245 | Custom Sounds 199 | Dragon King (character) 1199 |
| Kill Sound 199 | Custom Kill Sound 120 | Custom Move Text 199 | Dual Gloves 399 | Kill Sound 159 |
| Awakening Outfit 99 | More Build Saves 125 | Custom Kill Sound 199 | Knockdown Outfits 99 | 2x Yen Boost 399 |
| Extra Emote Slots 99 | Second Emote Page (now off sale, replaced by a repeatable +1 page product) | Toxic Emotes 95 | Multi-Spin 99 | Gear 5 (off sale) |
| Emote Second Page 99 | | Emote Pages 95 | More Emote Slots 24 | |
| Special Cosmetics (off sale) | | Cosmetics (off sale, being reworked) | Skip Spins 25 | |

## Other sales (community wikis)
- **JJS:** emotes and skins 25 Robux each or $250 in-game cash; Victory Flashes 100 Robux or $1000 cash; bulk discounts; gifting tab. Cash comes from kills ($5), three daily quests ($15 each), three weekly quests ($100 each), Roulette (up to $50 a round) and a daily pet streak.
- **HBG:** emotes 25 Robux each, bundles from 115 (5) to 1000 (50); limited-time emotes 99-299 Robux for two weeks; a 35-Robux skip on the daily mastery quest.
- **TSB:** description states it "includes randomized rewards (emotes and spins). All items have an equal chance of being obtained. No duplicates are possible."
- **UBG:** fighting styles come from spins with rarity tiers (the fan wiki's listed odds of 67/27/9/1 % add up to 104 %, so treat them as wrong).

## Patterns
1. **Sell expression, not power.** The two biggest games sell kill sounds, emotes, outfits, early access and private-server tools. Every finished character is free.
2. **Early access is the one power-adjacent pass,** and it expires naturally: the character goes free when finished (HBG and TSB both state this).
3. **Private-server tools are a premium tier** (499 in TSB and HBG): practice commands, spawning dummies, changing gravity, giving yourself the ultimate.
4. **Status items show skill as well as spending.** Kill-gated cosmetics in HBG (50, 90, 150 ... 600 kills) let free players show off.
5. **The power-selling outlier is new.** Anime Ability Arena sells characters for 399-1199 Robux and a 2x currency boost. It is growing, but it is four months old.

## Application to Smash Universe
- SMASH sells Credits for Robux (2,500 for 99 up to 32,000 for 999) and Credits buy Character Packs with random heroes. That makes packs **paid random items** under Roblox policy: odds must be shown numerically before purchase, `PolicyService:GetPolicyInfoForPlayerAsync().ArePaidRandomItemsRestricted` must be checked, and restricted players need an alternative such as a direct purchase. The vault already covers this in [Paid random rewards and eligibility boundaries](../../Development%20Studies/Economy%20and%20progression/Paid%20random%20rewards%20and%20eligibility%20boundaries.md); this track only adds that the genre leaders avoid the issue entirely by not selling characters.
- **Proposals (owner decision required):** (1) add genre-standard expression passes: kill sound, an "ultimate outfit" (skin worn during the cinematic) and extra emote slots; (2) add a private-server tools pass with a training-dummy spawner and "give self ultimate" for cutscene practice.
- Keep heroes earnable without paying in some visible way (Credits from play already do this); make that path obvious in the shop.

## Failure checklist
- [ ] A pack or spin can be bought with Robux-bought currency without numeric odds shown first.
- [ ] Restricted players cannot get heroes any other way.
- [ ] A pass sells raw damage or cooldown advantages.
- [ ] Limited-time pressure targets young players with countdowns on power items.

## Sources
- Roblox game-pass API (platform data): `https://apis.roblox.com/game-passes/v1/universes/{universeId}/game-passes?passView=Full` for 3808081382, 3508322461, 4568630521, 4730278139, 10399136326
- TSB description (randomized rewards statement): https://www.roblox.com/games/10449761463
- JJS Shop and Quests (community wiki): https://jujutsu-shenanigans.fandom.com/wiki/Shop , https://jujutsu-shenanigans.fandom.com/wiki/Achievements
- HBG Gamepasses, Emotes, Mastery, Early Access: https://heroes-battlegrounds.fandom.com/wiki/Gamepasses , https://heroes-battlegrounds.fandom.com/wiki/Emotes , https://heroes-battlegrounds.fandom.com/wiki/Mastery , https://heroes-battlegrounds.fandom.com/wiki/Early_Access
- UBG Styles: https://untitledboxinggame.fandom.com/wiki/Styles
- Roblox paid random items policy (official): https://create.roblox.com/docs/production/monetization/paid-random-items
- SMASH: [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md)

## Evidence limits
Pass lists show what is on sale, not what sells. Developer products (consumables) weren't listed except where the wiki mentioned them.

## Next exercise
Draft a one-page SMASH shop map that sorts every current and proposed item into "expression", "convenience" or "power", and send it to the owner with the policy checklist from the Knowledge note.

Related: [Track G index](INDEX.md) · [10 Progression and unlocks](10%20Matrix%20-%20progression%20and%20character%20unlocks.md) · [44 Emotes](44%20Emotes%20-%20economy%20and%20toxic%20emoting.md) · [59 Paid-character entrants](59%20Clones%20and%20paid-character%20entrants%20-%20cautionary%20data.md)

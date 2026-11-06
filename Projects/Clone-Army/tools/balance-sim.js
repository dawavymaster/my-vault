// Clone Army progression sim. Mirrors CloneConfig / LaneConfig / PetConfig math (Projects/Clone-Army/src/shared).
// Usage: node Projects/Clone-Army/tools/balance-sim.js [hours=40] [tapsPerSec=1] [json overrides]
// Defaults = live tuning after the 2026-11-05 balance pass. Assumes the player buys the best
// affordable egg, deletes weaker pets when storage is full, and rebirths as soon as allowed.
// Keep in sync with CloneConfig / LaneConfig / PetConfig when tuning.
const HOURS = Number(process.argv[2] || 40);
const TAPS = Number(process.argv[3] || 1);
const O = JSON.parse(process.argv[4] || "{}");

const C = Object.assign(
	{
		BASE_SPAWN: 1, TAP_SHARE: 0.25, REBIRTH_BONUS: 0.5,
		WALLS: 10, BASE_HP: 10, WALL_GROWTH: 1.83, ZONE_GROWTH: 6, BOSS_MULT: 2, COIN_SHARE: 0.25, EGG_EVERY: 5,
		ZONES: 8, REBIRTHS_PER_ZONE: 3, ADDITIVE: true,
		EGG_BASE: 100, EGG_GROWTH: 8, BONUS_ZONE_GROWTH: 3,
		BASE_SLOTS: 3, MAX_SLOTS: 8, REBIRTHS_PER_SLOT: 5,
	},
	O
);
const RAR = [ ["Common", 60, 0.05], ["Uncommon", 25, 0.15], ["Rare", 10, 0.4], ["Epic", 4.5, 1.2], ["Legendary", 0.5, 4] ];

let seed = 12345;
const rnd = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
const roll = () => { let x = rnd() * 100, a = 0; for (const r of RAR) { a += r[1]; if (x < a) return r; } return RAR[4]; };

const hp = (z, w) => Math.floor(C.BASE_HP * C.WALL_GROWTH ** (w - 1) * C.ZONE_GROWTH ** (z - 1) * (w === C.WALLS ? C.BOSS_MULT : 1));
const coin = (z, w) => Math.ceil(hp(z, w) * C.COIN_SHARE);
const eggCost = (z) => Math.floor(C.EGG_BASE * C.EGG_GROWTH ** (z - 1));
const slots = (r) => Math.min(C.MAX_SLOTS, C.BASE_SLOTS + Math.floor(r / C.REBIRTHS_PER_SLOT));
const rebirthZone = (r) => Math.min(1 + Math.floor(r / C.REBIRTHS_PER_ZONE), C.ZONES);

let clones = 0, coins = 0, zone = 1, broken = 0, rebirths = 0, maxZone = 1;
const pets = []; // bonus values
let cached = -1, cachedKey = "";
const bonus = () => { const k = pets.length + ":" + rebirths; if (k !== cachedKey) { cachedKey = k; cached = pets.slice().sort((a, b) => b - a).slice(0, slots(rebirths)).reduce((s, b) => s + b, 0); } return cached; };
const hatch = (z) => { const r = roll(); const v = r[2] * C.BONUS_ZONE_GROWTH ** (z - 1); if (pets.length < 100) { pets.push(v); return; } let mi = 0; for (let i = 1; i < pets.length; i++) if (pets[i] < pets[mi]) mi = i; if (v > pets[mi]) { pets[mi] = v; cachedKey = ""; } };

const events = [];
const fmt = (s) => { const h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60); return h ? `${h}h${String(m).padStart(2, "0")}m` : `${m}m${String(Math.floor(s % 60)).padStart(2, "0")}s`; };
const firsts = {};
const mark = (k, t, extra = "") => { if (!(k in firsts)) { firsts[k] = t; events.push(`${fmt(t).padStart(7)}  ${k}${extra}`); } };

for (let t = 1; t <= HOURS * 3600; t++) {
	const rate = C.BASE_SPAWN * (1 + bonus()) * (C.ADDITIVE ? 1 + C.REBIRTH_BONUS * rebirths : (1 + C.REBIRTH_BONUS) ** rebirths);
	clones += rate + TAPS * Math.max(1, Math.floor(rate * C.TAP_SHARE));
	// break walls in order while power allows
	while (zone <= C.ZONES && clones >= hp(zone, broken + 1)) {
		const w = broken + 1;
		coins += coin(zone, w);
		if (w % C.EGG_EVERY === 0) hatch(zone);
		if (w === 1) mark(`first wall z${zone}`, t);
		if (w === C.WALLS) { mark(`beat ${zone} boss`, t, `  (rebirths ${rebirths}, rate ${rate.toFixed(1)}/s, pets ${pets.length})`); zone++; broken = 0; maxZone = Math.max(maxZone, zone); }
		else broken = w;
	}
	// buy the best affordable egg from reached zones (highest zone first)
	for (let z = Math.min(zone, C.ZONES); z >= 1; z--) {
		while (coins >= eggCost(z)) { coins -= eggCost(z); hatch(z); mark("first bought egg", t); }
	}
	// rebirth as soon as allowed
	const capR = C.REBIRTHS_PER_ZONE * (C.ZONES - 1);
	const ascend = rebirths >= capR ? hp(C.ZONES, C.WALLS) * 2 ** (rebirths - capR) : 0;
	if (zone > rebirthZone(rebirths) && clones >= ascend) {
		rebirths++;
		mark(`rebirth ${rebirths}`, t, `  (gate z${rebirthZone(rebirths - 1)}, slots ${slots(rebirths)})`);
		clones = 0; coins = 0; zone = 1; broken = 0;
	}
	if (zone > C.ZONES) mark("LANE COMPLETE", t);
}
console.log(`taps/s=${TAPS}  overrides=${JSON.stringify(O)}`);
console.log(events.join("\n"));
console.log(`end: rebirths ${rebirths}, best zone reached ${maxZone}, pets ${pets.length}, rate ${(C.BASE_SPAWN * (1 + bonus()) * (C.ADDITIVE ? 1 + C.REBIRTH_BONUS * rebirths : (1 + C.REBIRTH_BONUS) ** rebirths)).toFixed(1)}/s`);

// Clone Army HUD layout check: models every fixed HUD element and panel (numbers copied from the
// controllers' _buildUi), applies UiConfig's scale rule, and reports elements that leave the
// screen or overlap, for a set of real device viewports.
// Usage: node Projects/Clone-Army/tools/layout-check.js   (exit 1 on any problem)
// Keep in sync with the controllers when you move UI.

const REF_W = 1000, REF_H = 560, MIN_SCALE = 0.5; // UiConfig
const TOPBAR = 58; // Roblox top bar inset (IgnoreGuiInset = false)

const devices = [
	["Desktop 1920x1080", 1920, 1080],
	["Laptop 1366x768 (viewport ~1366x650)", 1366, 650],
	["iPad 1024x768", 1024, 768],
	["iPhone 14 landscape 844x390", 844, 390],
	["iPhone SE landscape 667x375", 667, 375],
	["Android small landscape 640x360", 640, 360],
	["Phone portrait 390x844", 390, 844],
];

const scaleFor = (w, h) => Math.min(1, Math.max(MIN_SCALE, Math.min(w / REF_W, h / REF_H)));

// Rects in the virtual canvas (W x H = viewport / scale, below the top bar). [x, y, w, h]
// HudLayout.SIDE_RAIL: 4 square toggles (Pets, Raid, Vault, Rebirth), x 12, centred on Y.
const RAIL = { x: 12, px: 72, gap: 10, n: 4 };
const railTop = (mid) => mid - (RAIL.n * RAIL.px + (RAIL.n - 1) * RAIL.gap) / 2;
const railSlot = (i, mid) => [RAIL.x, railTop(mid) + i * (RAIL.px + RAIL.gap), RAIL.px, RAIL.px];
function hud(W, H) {
	const clone = 120; // HudLayout.CLONE_BUTTON (bottom-centre, 16 px up)
	const mid = H / 2;
	return {
		topBar: [W / 2 - 300, 8, 600, 56], // HudLayout.TOP_BAR: Power | Clones+rate | Coins
		tutorial: [W / 2 - Math.min(0.55 * W, 640) / 2, 100, Math.min(0.55 * W, 640), 52],
		pets: railSlot(0, mid),
		raid: railSlot(1, mid),
		vault: railSlot(2, mid),
		rebirth: railSlot(3, mid),
		cloneBtn: [W / 2 - clone / 2, H - 16 - clone, clone, clone],
		shop: [W - 174, H - 242, 150, 52],
		rewards: [W - 174, H - 304, 150, 52],
	};
}
function panels(W, H) {
	const c = (w, h) => [W / 2 - w / 2, H / 2 - h / 2, w, h];
	return {
		raidPanel: c(620, 460),
		shopPanel: c(560, 460),
		rewardPanel: c(560, 360),
		petsPanel: c(Math.min(0.6 * W, 760), Math.min(0.65 * H, 560)),
		rebirthDialog: c(420, 300),
		vaultPopover: [RAIL.x + RAIL.px + RAIL.gap, railSlot(2, H / 2)[1] + RAIL.px / 2 - 22, 380, 44], // HudLayout.railPopover
	};
}

const inside = ([x, y, w, h], W, H) => x >= 0 && y >= 0 && x + w <= W + 0.5 && y + h <= H + 0.5;
const overlap = (a, b) => a[0] < b[0] + b[2] && b[0] < a[0] + a[2] && a[1] < b[1] + b[3] && b[1] < a[1] + a[3];
// Pairs that may legitimately overlap: the coins label is wide but text-left; the vault strip is
// text-left too. Only true collisions of interactive/primary elements count.
const IGNORE = new Set([]);
// HudLayout.SAFE_ZONE: middle 60% x 50% (centre at 45% height) stays clear for the army.
// The tutorial banner is transient and points at the army, so it is exempt.
const safeZone = (W, H) => [0.2 * W, 0.2 * H, 0.6 * W, 0.5 * H];
const SAFE_EXEMPT = new Set(["tutorial"]);

let problems = 0;
for (const [name, vw, vh] of devices) {
	const s = scaleFor(vw, vh);
	const W = vw / s, H = (vh - TOPBAR) / s;
	const issues = [];
	const h = hud(W, H);
	for (const [k, r] of Object.entries(h)) if (!inside(r, W, H)) issues.push(`${k} off-screen`);
	const keys = Object.keys(h);
	for (let i = 0; i < keys.length; i++)
		for (let j = i + 1; j < keys.length; j++) {
			const pair = `${keys[i]}|${keys[j]}`;
			if (!IGNORE.has(pair) && overlap(h[keys[i]], h[keys[j]])) issues.push(`${keys[i]} overlaps ${keys[j]}`);
		}
	const zone = safeZone(W, H);
	for (const [k, r] of Object.entries(h)) if (!SAFE_EXEMPT.has(k) && overlap(r, zone)) issues.push(`${k} in safe zone`);
	for (const [k, r] of Object.entries(panels(W, H))) if (!inside(r, W, H)) issues.push(`${k} off-screen`);
	problems += issues.length;
	const px = Math.round(16 * s * 10) / 10;
	const btn = `${Math.round(RAIL.px * s)}x${Math.round(RAIL.px * s)}`; // side-rail toggle on screen
	console.log(`${issues.length ? "FAIL" : "ok  "}  ${name.padEnd(38)} scale ${s.toFixed(2)}  canvas ${Math.round(W)}x${Math.round(H)}  base text ~${px}px  smallest button ${btn}px${issues.length ? "\n      " + issues.join("\n      ") : ""}`);
}
process.exit(problems ? 1 : 0);

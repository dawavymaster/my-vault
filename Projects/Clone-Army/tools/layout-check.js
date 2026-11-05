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
function hud(W, H) {
	const clone = Math.min(0.16 * W, 0.16 * H); // CLONE! square (UIAspectRatio 1, FitWithinMaxSize)
	const mid = H / 2;
	return {
		count: [W / 2 - 0.25 * W, 8, 0.5 * W, 56],
		rate: [W / 2 - 0.25 * W, 64, 0.5 * W, 26],
		tutorial: [W / 2 - Math.min(0.55 * W, 640) / 2, 100, Math.min(0.55 * W, 640), 52],
		coins: [16, mid - 17, 0.25 * W, 34],
		pets: [16, mid + 24, 130, 48],
		rebirth: [16, mid + 82, 200, 48],
		raid: [16, mid + 140, 130, 48],
		vault: [16, mid + 200, 0.45 * W, 28],
		cloneBtn: [W - 24 - clone, H - 24 - clone, clone, clone],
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
	};
}

const inside = ([x, y, w, h], W, H) => x >= 0 && y >= 0 && x + w <= W + 0.5 && y + h <= H + 0.5;
const overlap = (a, b) => a[0] < b[0] + b[2] && b[0] < a[0] + a[2] && a[1] < b[1] + b[3] && b[1] < a[1] + a[3];
// Pairs that may legitimately overlap: the coins label is wide but text-left; the vault strip is
// text-left too. Only true collisions of interactive/primary elements count.
const IGNORE = new Set(["count|rate", "coins|vault"]);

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
	for (const [k, r] of Object.entries(panels(W, H))) if (!inside(r, W, H)) issues.push(`${k} off-screen`);
	problems += issues.length;
	const px = Math.round(16 * s * 10) / 10;
	const btn = `${Math.round(130 * s)}x${Math.round(48 * s)}`; // PETS/RAID button on screen
	console.log(`${issues.length ? "FAIL" : "ok  "}  ${name.padEnd(38)} scale ${s.toFixed(2)}  canvas ${Math.round(W)}x${Math.round(H)}  base text ~${px}px  smallest button ${btn}px${issues.length ? "\n      " + issues.join("\n      ") : ""}`);
}
process.exit(problems ? 1 : 0);

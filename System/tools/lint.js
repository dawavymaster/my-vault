// Vault lint: frontmatter schema (Workflow-Rules §8) + broken wikilinks.
// Usage:
//   node System/tools/lint.js            full report, exit 1 on errors
//   node System/tools/lint.js --staged   only notes staged in git (pre-commit hook)
//   node System/tools/lint.js --quiet    summary line only
// Errors: missing/invalid frontmatter keys, broken [[links]]. Warnings: missing TL;DR.
const fs = require('fs'), path = require('path'), { execSync } = require('child_process');

const ROOT = path.resolve(__dirname, '..', '..');
const SKIP_DIRS = new Set(['Archive', 'graphify-out', 'node_modules', 'Packages', 'DevPackages']);
// Imported third-party notes: valid link targets, but not schema- or link-linted.
const NO_SCHEMA = [/^References\/LihFolk\//, /^References\/SmashBrain\//,/^References\/Discord\/.*\/attachments\//, /^copilot\//];
// Link prefixes that resolve only after install (wally) or live in excluded folders.
const EXTERNAL_LINK = /^(Archive|DevPackages|Packages)\//;
const TYPES = new Set(['config', 'system', 'state', 'mechanic', 'design', 'lore', 'reference', 'template']); // keep in sync with Workflow-Rules §8
const STATUSES = new Set(['draft', 'active', 'reference', 'deprecated', 'finished']);
const NEEDS_TLDR = new Set(['system', 'mechanic', 'design', 'reference']);

const args = process.argv.slice(2);
const staged = args.includes('--staged'), quiet = args.includes('--quiet');

const files = [];
(function walk(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    if (e.name.startsWith('.') || SKIP_DIRS.has(e.name)) continue;
    const p = path.join(d, e.name);
    if (e.isDirectory()) walk(p); else if (p.endsWith('.md')) files.push(p);
  }
})(ROOT);

const rel = f => path.relative(ROOT, f).split(path.sep).join('/');
const stripCode = t => t.replace(/```[\s\S]*?```/g, '').replace(/`[^`\n]*`/g, '');
const notes = {};
for (const f of files) {
  const txt = fs.readFileSync(f, 'utf8').replace(/\r\n/g, '\n');
  const heads = [...txt.replace(/```[\s\S]*?```/g, '').matchAll(/^#+\s+(.+)$/gm)].map(m => m[1].trim());
  notes[rel(f).replace(/\.md$/, '')] = { txt, heads };
}
// Non-markdown files can be link targets too ([[file.luau]], ![[img.png]]).
const assets = new Set();
(function walkAll(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    if (e.name.startsWith('.') || SKIP_DIRS.has(e.name)) continue;
    const p = path.join(d, e.name);
    if (e.isDirectory()) walkAll(p); else if (!p.endsWith('.md')) assets.add(e.name), assets.add(rel(p));
  }
})(ROOT);

let targets = Object.keys(notes);
if (staged) {
  let out = '';
  try { out = execSync('git diff --cached --name-only --diff-filter=ACMR', { cwd: ROOT }).toString(); } catch { }
  const set = new Set(out.split('\n').filter(l => l.endsWith('.md')).map(l => l.replace(/\.md$/, '')));
  targets = targets.filter(k => set.has(k));
}

function find(n) {
  if (notes[n]) return n;
  const c = Object.keys(notes).filter(k => k.split('/').pop() === n || k.endsWith('/' + n));
  return c.length >= 1 ? c[0] : null;
}

const errors = [], warns = [];
for (const k of targets) {
  const { txt } = notes[k];
  // --- schema ---
  if (!NO_SCHEMA.some(r => r.test(k + '.md')) && !/^Templates\//.test(k)) {
    const fm = txt.match(/^---\n([\s\S]*?)\n---/);
    if (!fm) errors.push(`NO FRONTMATTER  ${k}`);
    else {
      const get = key => (fm[1].match(new RegExp(`^${key}:\\s*(.*)$`, 'm')) || [])[1];
      const type = (get('type') || '').trim().replace(/^["']|["']$/g, '');
      const status = (get('status') || '').trim().replace(/^["']|["']$/g, '');
      if (!type) errors.push(`NO TYPE         ${k}`);
      else if (!TYPES.has(type)) errors.push(`BAD TYPE        ${k}: ${type}`);
      if (!status) errors.push(`NO STATUS       ${k}`);
      else if (!STATUSES.has(status)) errors.push(`BAD STATUS      ${k}: ${status}`);
      if (get('tags') === undefined) errors.push(`NO TAGS         ${k}`);
      if (NEEDS_TLDR.has(type) && !/^##\s+TL;DR/m.test(txt)) warns.push(`NO TL;DR        ${k}`);
    }
  }
  // --- links (imported notes keep their own unresolved concept links) ---
  if (NO_SCHEMA.some(r => r.test(k + '.md'))) continue;
  for (const m of stripCode(txt).matchAll(/\[\[([^\]]+)\]\]/g)) {
    const t = m[1].replace(/\\\|/g, '|').split('|')[0];
    const [n, h] = t.split('#');
    const name = (n || '').trim();
    if (EXTERNAL_LINK.test(name)) continue;
    if (/\.(luau|lua|png|jpe?g|gif|webp|svg|pdf|mp4|mov|webm|canvas|base|json|js|ya?ml|toml|txt|csv|fbx|obj|blend|rbxm|rbxmx|rbxl|rbxlx|mp3|ogg|wav)$/i.test(name)) {
      if (!assets.has(name) && !assets.has(name.split('/').pop())) errors.push(`MISSING FILE    ${k}: [[${m[1]}]]`);
      continue;
    }
    const tgt = name ? find(name.replace(/\.md$/, '')) : k;
    if (!tgt) {
      errors.push(`MISSING NOTE    ${k}: [[${m[1]}]]`);
      continue;
    }
    if (h && !h.startsWith('^') && !notes[tgt].heads.includes(h.trim())) errors.push(`MISSING HEAD    ${k}: [[${m[1]}]]`);
  }
}

if (!quiet) for (const l of [...errors, ...warns]) console.log(l);
console.log(`lint: ${targets.length} notes, ${errors.length} errors, ${warns.length} warnings`);
process.exit(errors.length ? 1 : 0);

// Post-export pass for `graphify export obsidian`. Run after every export:
//   node System/tools/link-graphify.js
// 1. Prune: delete community hub notes and noise nodes (CI YAML internals,
//    copilot shell/PowerShell helpers, jest config); drop guessed links
//    (INFERRED/AMBIGUOUS) and links to deleted notes.
// 2. Backlink: add "Source: [[real note]]" to notes extracted from vault .md notes.
// 3. Canvas: drop deleted nodes and make file paths resolve from the main vault.
// Idempotent.
const fs = require('fs'), path = require('path');
const vault = path.resolve(__dirname, '..', '..');
const rel = 'graphify-out/obsidian';
const dir = path.join(vault, ...rel.split('/'));
const MARK = '<!-- graphify-source -->';
const NOISE = /^(Deployment\/.*\.ya?ml|copilot\/.*\.(sh|ps1)|tests\/jest\.config\.luau)$/;
const WEAK = /\[(INFERRED|AMBIGUOUS)\]/;

const srcOf = (t) => {
  const m = t.match(/^source_file:\s*"?([^"\n]+)"?/m);
  return m ? m[1].split(path.win32.sep).join('/') : null;
};

// 1a. delete community hubs + noise notes
let deleted = 0;
const notes = fs.readdirSync(dir).filter((f) => f.endsWith('.md'));
for (const f of notes) {
  const t = fs.readFileSync(path.join(dir, f), 'utf8');
  const src = srcOf(t);
  if (/^type:\s*"?community"?\s*$/m.test(t) || (src && NOISE.test(src))) {
    fs.unlinkSync(path.join(dir, f));
    deleted++;
  }
}
const alive = new Set(fs.readdirSync(dir).filter((f) => f.endsWith('.md')).map((f) => f.slice(0, -3).toLowerCase()));

// 1b + 2. prune links, add backlinks
let dropped = 0, linked = 0;
for (const name of fs.readdirSync(dir).filter((f) => f.endsWith('.md'))) {
  const p = path.join(dir, name);
  const orig = fs.readFileSync(p, 'utf8');
  let lines = orig.split('\n').filter((l) => {
    const m = l.match(/^- \[\[([^\]|#]+)/);
    if (!m) return true;
    const keep = !WEAK.test(l) && alive.has(m[1].trim().toLowerCase());
    if (!keep) dropped++;
    return keep;
  });
  let t = lines.join('\n');
  const src = srcOf(t);
  if (!t.includes(MARK) && src && src.endsWith('.md') && !src.startsWith('Archive/') && fs.existsSync(path.join(vault, src))) {
    t = t.replace(/\s*$/, '') + `\n\n${MARK}\nSource: [[${src.slice(0, -3)}]]\n`;
    linked++;
  }
  if (t !== orig) fs.writeFileSync(p, t);
}

// 3. canvas
const cp = path.join(dir, 'graph.canvas');
if (fs.existsSync(cp)) {
  const c = JSON.parse(fs.readFileSync(cp, 'utf8'));
  const gone = new Set();
  c.nodes = c.nodes.filter((n) => {
    if (n.type !== 'file') return true;
    const base = n.file.startsWith(rel + '/') ? n.file.slice(rel.length + 1) : n.file;
    if (!alive.has(base.replace(/\.md$/, '').toLowerCase())) { gone.add(n.id); return false; }
    n.file = `${rel}/${base}`;
    return true;
  });
  c.edges = (c.edges || []).filter((e) => !gone.has(e.fromNode) && !gone.has(e.toNode));
  fs.writeFileSync(cp, JSON.stringify(c, null, '\t'));
}
console.log(`deleted ${deleted} notes, dropped ${dropped} links, added ${linked} backlinks`);

const fs = require('fs'), path = require('path');
const root = process.argv[2];
const files = [];
(function walk(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    if (e.name.startsWith('.')) continue;
    const p = path.join(d, e.name);
    if (e.isDirectory()) walk(p); else if (p.endsWith('.md')) files.push(p);
  }
})(root);

const stripCode = t => t.replace(/```[\s\S]*?```/g, '').replace(/``[^`]*``/g, '').replace(/`[^`\n]*`/g, '');
const notes = {};
for (const f of files) {
  const rel = path.relative(root, f).split(path.sep).join('/').replace(/\.md$/, '');
  const txt = fs.readFileSync(f, 'utf8');
  const heads = [...txt.replace(/```[\s\S]*?```/g, '').matchAll(/^#+\s+(.+)$/gm)].map(m => m[1].trim());
  notes[rel] = { txt, heads };
}
function find(n) {
  if (notes[n]) return n;
  const c = Object.keys(notes).filter(k => k.split('/').pop() === n);
  return c.length === 1 ? c[0] : null;
}
let bad = 0, total = 0;
for (const [rel, { txt }] of Object.entries(notes)) {
  for (const m of stripCode(txt).matchAll(/\[\[([^\]]+)\]\]/g)) {
    total++;
    const t = m[1].replace(/\\\|/g, '|').split('|')[0];
    const [n, h] = t.split('#');
    const tgt = n ? find(n.trim()) : rel;
    if (!tgt) { console.log(`MISSING NOTE  ${rel}: [[${m[1]}]]`); bad++; continue; }
    if (h && !notes[tgt].heads.includes(h.trim())) { console.log(`MISSING HEAD  ${rel}: [[${m[1]}]]`); bad++; }
  }
}
console.log(`${total} links checked, ${bad} broken`);

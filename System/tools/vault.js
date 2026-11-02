// One-call vault search: ranks notes (BM25 over title/tags/headings/TL;DR/body)
// and prints the top N as short summaries. Replaces index-grep + 2 Reads.
// Usage:
//   node System/tools/vault.js "query" ["query2" ... up to 6] [--n 3] [--dir References/LihFolk]
//   node System/tools/vault.js --section "Path/Note#Heading"   (one section only)
const fs = require('fs'), path = require('path');

const ROOT = path.resolve(__dirname, '..', '..');
const SKIP_DIRS = new Set(['Archive', 'graphify-out', 'node_modules']);
const SKIP_SECTIONS = /^(related|lihfolk references|see also)$/i;
const STOP = new Set('a an and are as at be by can do does for from how i in is it its of on or the this to use using what when where which why with you your vs'.split(' '));
const FIELD_WEIGHT = { title: 5, tags: 3, heads: 2, tldr: 2, body: 1 };
const K1 = 1.2, B = 0.75, MAX_QUERIES = 6;
const PROJECT_BOOST = 1.6; // this game's own notes outrank generic References

// ---------- args ----------
const args = process.argv.slice(2);
let n = 3, dir = '', section = null;
const queries = [];
for (let i = 0; i < args.length; i++) {
  if (args[i] === '--n') n = Math.max(1, parseInt(args[++i], 10) || 3);
  else if (args[i] === '--dir') dir = args[++i].replace(/\\/g, '/').replace(/\/$/, '');
  else if (args[i] === '--section') section = args[++i];
  else queries.push(args[i]);
}
if (!section && !queries.length) {
  console.log('usage: vault.js "query" [...up to 6] [--n 3] [--dir sub/folder] | --section "Note#Heading"');
  process.exit(1);
}
if (queries.length > MAX_QUERIES) {
  console.log(`note: only the first ${MAX_QUERIES} queries are run`);
  queries.length = MAX_QUERIES;
}

// ---------- load ----------
const files = [];
(function walk(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    if (e.name.startsWith('.') || SKIP_DIRS.has(e.name)) continue;
    const p = path.join(d, e.name);
    if (e.isDirectory()) walk(p); else if (p.endsWith('.md')) files.push(p);
  }
})(path.join(ROOT, dir));

function stem(w) {
  if (w.length > 5 && w.endsWith('ing')) return w.slice(0, -3);
  if (w.length > 4 && w.endsWith('ies')) return w.slice(0, -3) + 'y';
  if (w.length > 4 && w.endsWith('ed')) return w.slice(0, -2);
  if (w.length > 3 && w.endsWith('s') && !w.endsWith('ss')) return w.slice(0, -1);
  return w;
}
function tokens(text) {
  const out = [];
  // keep API names whole and also split camelCase: MemoryStoreService -> memorystoreservice memory store service
  for (const raw of text.match(/[A-Za-z][A-Za-z0-9]*|\d+/g) || []) {
    const low = raw.toLowerCase();
    if (!STOP.has(low)) out.push(stem(low));
    const parts = raw.split(/(?<=[a-z0-9])(?=[A-Z])/);
    if (parts.length > 1) for (const p of parts) { const l = p.toLowerCase(); if (!STOP.has(l)) out.push(stem(l)); }
  }
  return out;
}

function parse(file) {
  const txt = fs.readFileSync(file, 'utf8').replace(/\r\n/g, '\n');
  const rel = path.relative(ROOT, file).split(path.sep).join('/');
  let body = txt, fm = '';
  const fmMatch = txt.match(/^---\n([\s\S]*?)\n---\n?/);
  if (fmMatch) { fm = fmMatch[1]; body = txt.slice(fmMatch[0].length); }
  const type = (fm.match(/^type:\s*(.+)$/m) || [])[1] || '';
  const status = (fm.match(/^status:\s*(.+)$/m) || [])[1] || '';
  let tags = [];
  const inline = fm.match(/^tags:\s*\[(.*)\]/m);
  if (inline) tags = inline[1].split(',').map(s => s.trim());
  else { const blk = fm.match(/^tags:\s*\n((?:\s+-\s*.+\n?)+)/m); if (blk) tags = [...blk[1].matchAll(/-\s*(.+)/g)].map(m => m[1].trim()); }

  let tldr = [];
  const t = body.match(/<!-- tldr:start -->([\s\S]*?)<!-- tldr:end -->/);
  if (t) {
    tldr = t[1].split('\n').map(l => l.replace(/^>\s?/, '').trim())
      .filter(l => l.startsWith('- ')).map(l => l.slice(2));
    body = body.replace(t[0], '');
  }
  // drop link-only boilerplate sections and code fences from the indexed body
  const sections = splitSections(body);
  const kept = sections.filter(s => !SKIP_SECTIONS.test(s.head));
  const heads = sections.filter(s => s.level >= 2 && !SKIP_SECTIONS.test(s.head)).map(s => s.head);
  const h1 = (sections.find(s => s.level === 1) || {}).head;
  const title = h1 || path.basename(file, '.md');
  const plain = kept.map(s => s.text).join('\n').replace(/```[\s\S]*?```/g, ' ');
  if (!tldr.length) {
    // "## TL;DR" section (Templates/Spec-Note-Template.md)
    const s = sections.find(x => /^tl;?dr$/i.test(x.head));
    if (s) tldr = s.text.split('\n').map(l => l.trim()).filter(l => l.startsWith('- ')).map(l => l.slice(2));
  }
  if (!tldr.length) tldr = fallbackSummary(plain);
  return { rel, title, type, status, tags, heads, tldr,
    fields: { title: tokens(title + ' ' + path.basename(file, '.md')), tags: tokens(tags.join(' ')),
      heads: tokens(heads.join(' ')), tldr: tokens(tldr.join(' ')), body: tokens(plain) } };
}

function splitSections(body) {
  const out = [{ head: '', level: 0, text: '' }];
  let inFence = false;
  for (const line of body.split('\n')) {
    if (line.startsWith('```')) inFence = !inFence;
    const m = !inFence && line.match(/^(#{1,6})\s+(.+?)\s*$/);
    if (m) out.push({ head: m[2], level: m[1].length, text: '' });
    else out[out.length - 1].text += line + '\n';
  }
  return out;
}

function fallbackSummary(plain) {
  // skip tables, callouts, comments and link-list paragraphs (hub notes)
  const para = plain.split(/\n\s*\n/).map(p => p.replace(/\s+/g, ' ').trim())
    .find(p => !/^(\||>|<!--)/.test(p) && p.replace(/\[\[[^\]]*\]\]|[-*\s]/g, '').length > 40);
  if (!para) return [];
  return [para.length > 260 ? para.slice(0, 257) + '...' : para];
}

// ---------- --section mode ----------
if (section) {
  const [notePart, headPart] = section.split('#');
  const want = notePart.replace(/\\/g, '/').replace(/\.md$/, '').toLowerCase();
  const hits = files.filter(f => {
    const r = path.relative(ROOT, f).split(path.sep).join('/').replace(/\.md$/, '').toLowerCase();
    return r === want || r.endsWith('/' + want);
  });
  if (hits.length !== 1) { console.log(hits.length ? `ambiguous: ${hits.length} notes match "${notePart}"` : `no note "${notePart}"`); process.exit(1); }
  const body = fs.readFileSync(hits[0], 'utf8').replace(/\r\n/g, '\n');
  const secs = splitSections(body);
  const i = secs.findIndex(s => s.head.toLowerCase() === (headPart || '').trim().toLowerCase());
  if (i < 0) { console.log(`no heading "${headPart}". Headings: ${secs.filter(s => s.level >= 2).map(s => s.head).join(' · ')}`); process.exit(1); }
  let out = `${'#'.repeat(secs[i].level)} ${secs[i].head}\n${secs[i].text}`;
  for (let j = i + 1; j < secs.length && secs[j].level > secs[i].level; j++) out += `${'#'.repeat(secs[j].level)} ${secs[j].head}\n${secs[j].text}`;
  console.log(out.trim());
  process.exit(0);
}

// ---------- rank ----------
const docs = files.map(parse);
const N = docs.length;
const avgLen = {}, df = {};
for (const f of Object.keys(FIELD_WEIGHT)) avgLen[f] = docs.reduce((a, d) => a + d.fields[f].length, 0) / N || 1;
for (const d of docs) {
  d.tf = {};
  for (const f of Object.keys(FIELD_WEIGHT)) {
    const m = d.tf[f] = new Map();
    for (const w of d.fields[f]) m.set(w, (m.get(w) || 0) + 1);
  }
  const seen = new Set(Object.values(d.fields).flat());
  for (const w of seen) df[w] = (df[w] || 0) + 1;
}
const idf = w => Math.log(1 + (N - (df[w] || 0) + 0.5) / ((df[w] || 0) + 0.5));

function score(d, qTokens) {
  let s = 0, matched = 0;
  for (const w of qTokens) {
    let wtf = 0;
    for (const [f, wt] of Object.entries(FIELD_WEIGHT)) {
      const tf = d.tf[f].get(w) || 0;
      if (tf) wtf += wt * tf / (tf + K1 * (1 - B + B * d.fields[f].length / avgLen[f]));
    }
    if (wtf) { matched++; s += idf(w) * wtf; }
  }
  // reward notes that cover more of the query, not one term many times
  return s * (matched / qTokens.length) * (d.rel.startsWith('References/') ? 1 : PROJECT_BOOST);
}

// ---------- print ----------
const shown = new Set(), shownPoints = new Set();
for (const q of queries) {
  const qt = [...new Set(tokens(q))];
  console.log(`\n## ${q}`);
  if (!qt.length) { console.log('(no searchable terms)'); continue; }
  const ranked = docs.map(d => ({ d, s: score(d, qt) })).filter(r => r.s > 0)
    .sort((a, b) => b.s - a.s).slice(0, n);
  if (!ranked.length) { console.log('(no match)'); continue; }
  ranked.forEach(({ d }, i) => {
    const meta = [d.type, d.status].filter(Boolean).join('/');
    console.log(`${i + 1}. ${d.rel}${meta ? ` [${meta}]` : ''}`);
    if (shown.has(d.rel)) { console.log('   (summary printed above)'); return; }
    shown.add(d.rel);
    for (const p of d.tldr.slice(0, 6)) {
      const key = p.toLowerCase().replace(/\W+/g, '');
      if (shownPoints.has(key)) continue;
      shownPoints.add(key);
      console.log(`   - ${p}`);
    }
    if (i === 0 && d.heads.length) console.log(`   sections: ${d.heads.slice(0, 12).join(' · ')}`);
  });
}
console.log(`\n(${N} notes searched; open one section with --section "Note#Heading")`);

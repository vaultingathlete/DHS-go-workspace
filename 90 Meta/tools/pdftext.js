#!/usr/bin/env node
/**
 * pdftext.js — vytáhne text z PDF bez pdftotext a bez Pythonu.
 *
 * Prostředí (mobilní harness) nemá poppler ani Python, takže tenhle skript
 * čte PDF sám: rozbalí FlateDecode streamy, objstmy (/Type /ObjStm),
 * použije /ToUnicode CMap, a když ho font nemá, přečte /FontFile2
 * (TrueType) a obrátí jeho cmap (glyph id -> unicode).
 *
 * Použití:
 *   node "90 Meta/tools/pdftext.js" "70 Attachments/EBC-MA/MA - P04 - Peníze a inflace.pdf"
 *   node ...pdftext.js file.pdf > out.txt
 *
 * Výsledek není dokonalý přepis: pořadí textových bloků je pořadí operátorů
 * v content streamu, ne vizuální layout, občas vypadne první písmeno řádku
 * a tabulky se rozsypou. Na čtení obsahu slidů to stačí; na citace ne.
 *
 * Záležitosti, které to neumí: skenované PDF (žádný textový layer), PDF
 * s kódováním bez ToUnicode i bez TrueType cmap (vzácné), ligatury.
 */
'use strict';
const fs = require('fs');
const zlib = require('zlib');

const file = process.argv[2];
if (!file) {
  console.error('usage: node pdftext.js <file.pdf>');
  process.exit(1);
}
const buf = fs.readFileSync(file);
const s = buf.toString('latin1');

// --- 1. index všech nepřímých objektů a jejich streamů ---------------------
const objs = new Map();     // num -> body (string)
const objsAbs = new Map();  // num -> {st, en}
{
  const re = /(\d+)\s+0\s+obj\b/g;
  let m;
  while ((m = re.exec(s)) !== null) {
    const st = m.index + m[0].length;
    const en = s.indexOf('endobj', st);
    if (en < 0) continue;
    const num = +m[1];
    objsAbs.set(num, { st, en });
    objs.set(num, s.slice(st, en));
  }
}

function inflate(raw) {
  try { return zlib.inflateSync(raw); }
  catch (e) { try { return zlib.inflateRawSync(raw); } catch (e2) { return null; } }
}

function getStream(num) {
  const o = objsAbs.get(num);
  if (!o) return null;
  const body = s.slice(o.st, o.en);
  const i = body.indexOf('stream');
  if (i < 0) return null;
  let p = o.st + i + 6;
  if (s[p] === '\r') p++;
  if (s[p] === '\n') p++;
  return inflate(buf.subarray(p, s.indexOf('endstream', p)));
}

// --- 2. objstmy: většina moderních PDF má objekty zabalené tady -----------
for (const [num, body] of [...objs]) {
  if (!/\/Type\s*\/ObjStm/.test(body)) continue;
  const data = getStream(num);
  if (!data) continue;
  const n = +(body.match(/\/N\s+(\d+)/) || [])[1];
  const first = +(body.match(/\/First\s+(\d+)/) || [])[1];
  const head = data.toString('latin1', 0, first).trim().split(/\s+/).map(Number);
  for (let i = 0; i < n; i++) {
    const onum = head[i * 2];
    const off = head[i * 2 + 1];
    const start = first + off;
    const end = i + 1 < n ? first + head[(i + 1) * 2 + 1] : data.length;
    if (!objs.has(onum)) objs.set(onum, data.toString('latin1', start, end));
  }
}

// --- 3. mapování kódů na znaky -------------------------------------------
function parseCMap(t) {
  const map = new Map();
  let m;
  const bf = /beginbfchar([\s\S]*?)endbfchar/g;
  while ((m = bf.exec(t)) !== null) {
    for (const p of m[1].matchAll(/<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>/g)) {
      map.set(parseInt(p[1], 16), String.fromCharCode(parseInt(p[2], 16)));
    }
  }
  const br = /beginbfrange([\s\S]*?)endbfrange/g;
  while ((m = br.exec(t)) !== null) {
    for (const r of m[1].matchAll(/<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>/g)) {
      const a = parseInt(r[1], 16), b = parseInt(r[2], 16), c = parseInt(r[3], 16);
      for (let i = a; i <= b; i++) map.set(i, String.fromCharCode(c + (i - a)));
    }
  }
  return map;
}

const u16 = (b, o) => (b[o] << 8) | b[o + 1];
const u32 = (b, o) => ((b[o] << 24) | (b[o + 1] << 16) | (b[o + 2] << 8) | b[o + 3]) >>> 0;

// TrueType cmap, formát 4 (BMP). Vrací glyph id -> unicode, protože u subsetů
// bez /ToUnicode jsou bajty v PDF rovnou glyph id.
function cmapFromTTF(data) {
  const map = new Map();
  try {
    const ntab = u16(data, 4);
    let cmapOff = -1;
    for (let i = 0; i < ntab; i++) {
      const o = 12 + i * 16;
      if (data.toString('latin1', o, o + 4) === 'cmap') cmapOff = u32(data, o + 8);
    }
    if (cmapOff < 0) return map;
    const nt = u16(data, cmapOff + 2);
    for (let i = 0; i < nt; i++) {
      const o = cmapOff + 4 + i * 8;
      const t = data.subarray(cmapOff + u32(data, o + 4));
      if (u16(t, 0) !== 4) continue;
      const segX2 = u16(t, 6), seg = segX2 / 2;
      const endO = 14, startO = endO + segX2 + 2, deltaO = startO + segX2, rangeO = deltaO + segX2;
      for (let k = 0; k < seg; k++) {
        const end = u16(t, endO + k * 2), start = u16(t, startO + k * 2);
        const delta = u16(t, deltaO + k * 2), ro = u16(t, rangeO + k * 2);
        for (let c = start; c <= end && c !== 0xffff; c++) {
          let g;
          if (ro === 0) g = (c + delta) & 0xffff;
          else {
            g = u16(t, rangeO + k * 2 + ro + (c - start) * 2);
            if (g !== 0) g = (g + delta) & 0xffff;
          }
          if (g) map.set(g, c);
        }
      }
      if (map.size) break;
    }
  } catch (e) { /* nechme prázdné, text pak vypadne */ }
  return map;
}

const fontMaps = new Map(); // font obj num -> Map(code -> char)
for (const [num, body] of objs) {
  const tu = body.match(/\/ToUnicode\s+(\d+)\s+0\s+R/);
  if (tu) {
    const d = getStream(+tu[1]);
    if (d) fontMaps.set(num, parseCMap(d.toString('latin1')));
    continue;
  }
  const ff = body.match(/\/FontFile2\s+(\d+)\s+0\s+R/);
  if (ff) {
    const d = getStream(+ff[1]);
    if (d) {
      const m = cmapFromTTF(d);
      if (m.size) fontMaps.set(num, m);
    }
  }
}

// --- 4. stránky a jejich fonty -------------------------------------------
const pages = [];
for (const [num, body] of objs) {
  if (!/\/Type\s*\/Page\b/.test(body) || /\/Type\s*\/Pages\b/.test(body)) continue;
  let res = body;
  const rr = body.match(/\/Resources\s+(\d+)\s+0\s+R/);
  if (rr && objs.has(+rr[1])) res = objs.get(+rr[1]);
  const fb = res.match(/\/Font\s*<<([\s\S]*?)>>/);
  const fontMap = new Map(); // /F1 -> obj num
  if (fb) {
    for (const f of fb[1].matchAll(/\/([A-Za-z0-9]+)\s+(\d+)\s+0\s+R/g)) fontMap.set('/' + f[1], +f[2]);
  }
  let content = '';
  const cr = body.match(/\/Contents\s+(\d+)\s+0\s+R/);
  if (cr) {
    const d = getStream(+cr[1]);
    content = d ? d.toString('latin1') : '';
  } else {
    const ar = body.match(/\/Contents\s*\[([^\]]*)\]/);
    if (ar) {
      for (const c of ar[1].matchAll(/(\d+)\s+0\s+R/g)) {
        const d = getStream(+c[1]);
        if (d) content += d.toString('latin1');
      }
    }
  }
  pages.push({ num, content, fontMap });
}
pages.sort((a, b) => a.num - b.num);

// --- 5. dekódování textových operátorů -----------------------------------
function decode(bytes, cmap, wide) {
  let out = '';
  if (wide) {
    for (let i = 0; i + 1 < bytes.length; i += 2) {
      const code = (bytes.charCodeAt(i) << 8) | bytes.charCodeAt(i + 1);
      if (cmap && cmap.has(code)) out += cmap.get(code);
      else if (code >= 32 && code < 127) out += String.fromCharCode(code);
      else if (code === 3) out += ' ';
    }
  } else {
    for (let i = 0; i < bytes.length; i++) {
      const code = bytes.charCodeAt(i);
      if (cmap && cmap.has(code)) out += cmap.get(code);
      else if (code >= 32 && code < 127) out += String.fromCharCode(code);
    }
  }
  return out;
}

function decodeLiteral(str) {
  let r = '';
  for (let i = 0; i < str.length; i++) {
    const c = str[i];
    if (c !== '\\') { r += c; continue; }
    const n = str[++i];
    if (n === 'n') r += '\n';
    else if (n === 'r') r += '\r';
    else if (n === 't') r += '\t';
    else if (n >= '0' && n <= '7') {
      let o = n;
      while (o.length < 3 && str[i + 1] >= '0' && str[i + 1] <= '7') o += str[++i];
      r += String.fromCharCode(parseInt(o, 8));
    } else r += n;
  }
  return r;
}

const outAll = [];
for (const p of pages) {
  let out = '', pending = [], cur = null;
  const tok = /\/([A-Za-z0-9]+)\s+[\d.]+\s+Tf|\((?:\\.|[^\\()])*\)|<[0-9A-Fa-f\s]+>|\bTd\b|\bTD\b|\bT\*\b|\bET\b/g;
  let m;
  while ((m = tok.exec(p.content)) !== null) {
    const v = m[0];
    if (v[0] === '/' && m[1]) cur = fontMaps.get(p.fontMap.get('/' + m[1])) || null;
    else if (v[0] === '(') pending.push(decode(decodeLiteral(v.slice(1, -1)), cur, false));
    else if (v[0] === '<') {
      const hex = v.slice(1, -1).replace(/\s/g, '');
      let bs = '';
      for (let i = 0; i + 1 < hex.length; i += 2) bs += String.fromCharCode(parseInt(hex.substr(i, 2), 16));
      pending.push(decode(bs, cur, true));
    } else if (v === 'Td' || v === 'TD' || v === 'T*' || v === 'ET') {
      if (pending.length) { out += pending.join('') + '\n'; pending = []; }
    }
  }
  if (pending.length) out += pending.join('');
  if (out.trim()) outAll.push(out);
}
process.stdout.write(outAll.join('\n--- slide ---\n') + '\n');

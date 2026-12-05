// Checks the pure functions of site/assets/js/ma-sequence-limit.js (sequence-limit page) and every number the page
// states, by brute force with exact fractions and by hand-computed tables.
// Run: node math_analysis/checks/sequence_limit_check.mjs   (about 2 s)
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";

const here = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.join(here, "../..");
globalThis.window = {};
new Function(readFileSync(path.join(ROOT, "site/assets/js/ma-sequence-limit.js"), "utf8"))();
const M = window.MASEQ;

let fails = 0, checks = 0;
const ok = (cond, msg) => { checks++; if (!cond) { fails++; console.error("FAIL:", msg); } };

// ---------- exact reference: is term n of seq inside the band a +- p/d? ----------
// Fractions as [num, den] BigInt pairs; |x_n - a| < p/d  <=>  |num|*d < p*den.
const ref = {
  inv: n => [1n, BigInt(n)],                                    // 1/n - 0
  alt: n => [n % 2 ? 0n : 2n, BigInt(n)],                       // (1 + (-1)^n)/n - 0
  ratio: n => [-1n, BigInt(n + 1)],                             // n/(n+1) - 1
  geom: n => [(-4n) ** BigInt(n), 5n ** BigInt(n)],             // (-4/5)^n - 0
};
const refInside = (s, p, d, n) => { const [a, b] = ref[s](n); const abs = a < 0n ? -a : a; return abs * d < p * b; };
const refSmallest = (s, p, d, lim) => { let last = 0; for (let n = 1; n <= lim; n++) if (!refInside(s, p, d, n)) last = n; return Math.max(1, last); };

// 1. smallestN and works against brute force on a grid of eps
const grid = ["0,3", "0,25", "0,4", "0,1", "0,05", "0,04", "0,01", "0,005", "0,001", "0,512", "0,512001", "0,7", "0,999999"];
for (const s of ["inv", "alt", "ratio", "geom"]) {
  for (const e of grid) {
    const { p, d } = M.parseEps(e);
    const lim = 20000;
    const want = refSmallest(s, p, d, lim);
    ok(M.smallestN(s, p, d) === want, `smallestN(${s}, ${e}) = ${M.smallestN(s, p, d)}, brute force ${want}`);
    ok(M.works(s, p, d, want) && (want === 1 || !M.works(s, p, d, want - 1)), `works() at the boundary for ${s}, ${e}`);
    ok(M.works(s, p, d, want + 37), `a larger N also works for ${s}, ${e}`);
    for (let n = 1; n <= 300; n++) if (M.inside(s, p, d, n) !== refInside(s, p, d, n)) { ok(false, `inside(${s}, ${e}, ${n})`); break; }
  }
}
// exact boundaries, small eps without brute force over 10^6 terms
const E = s => M.parseEps(s);
ok(M.inside("ratio", 1n, 10n, 9) === false, "n/(n+1) at n = 9 is exactly on the edge for eps = 0,1 (not inside)");
ok(M.inside("inv", E("0,1").p, E("0,1").d, 10) === false, "1/10 is not < 0,1");
ok(M.smallestN("inv", E("0,000001").p, E("0,000001").d) === 1000000, "1/n, eps = 10^-6: N = 10^6");
ok(M.smallestN("alt", E("0,000001").p, E("0,000001").d) === 2000000, "alt, eps = 10^-6: N = 2 * 10^6");
ok(M.smallestN("ratio", E("0,000001").p, E("0,000001").d) === 999999, "ratio, eps = 10^-6: N = 999999");
ok(M.smallestN("geom", E("0,000001").p, E("0,000001").d) === 61, "geom, eps = 10^-6: N = 61 (0,8^62 < 10^-6 <= 0,8^61)");
ok(0.8 ** 62 < 1e-6 && 0.8 ** 61 >= 1e-6, "sanity of the geom 10^-6 value");

// 2. every number the page states (spec sections 6 and 9.3)
const pageNs = [
  ["S1: terms of 1/n outside the band 0,1", (() => { let c = 0; for (let n = 1; n <= 1000; n++) if (!M.inside("inv", 1n, 10n, n)) c++; return c; })(), 10],
  ["S2: 1/n, eps = 0,01", M.smallestN("inv", 1n, 100n), 100],
  ["S5a: video's N = [1/eps] + 1 = 11 works for 0,1", M.works("inv", 1n, 10n, 11) ? 1 : 0, 1],
  ["S5a: smallest N for 1/n, 0,1", M.smallestN("inv", 1n, 10n), 10],
  ["S5a: N = 150 works for 0,01", M.works("inv", 1n, 100n, 150) ? 1 : 0, 1],
  ["S5a: N = 50 fails for 0,01", M.works("inv", 1n, 100n, 50) ? 1 : 0, 0],
  ["S5b: alt, eps = 0,4", M.smallestN("alt", 2n, 5n), 4],
  ["S5b: the video's N > 2/eps gives [2/0,4] = 5 (also works)", M.works("alt", 2n, 5n, 5) ? 5 : 0, 5],
  ["S5c: ratio, eps = 0,001", M.smallestN("ratio", 1n, 1000n), 999],
  ["S5c: the video's N = [1/eps] = 10 works for 0,1, smallest 9", M.smallestN("ratio", 1n, 10n), 9],
  ["S5d: geom, eps = 0,01", M.smallestN("geom", 1n, 100n), 20],
  ["S5d: geom, eps = 0,1", M.smallestN("geom", 1n, 10n), 10],
  ["definition beat: 1/n, eps = 0,3 -> N = 3", M.smallestN("inv", 3n, 10n), 3],
  ["definition beat: 1/n, eps = 0,05 -> N = 20", M.smallestN("inv", 1n, 20n), 20],
];
for (const [what, got, want] of pageNs) ok(got === want, `${what}: ${got}, want ${want}`);
// P1: 2/n^2 < 0,01 <=> n >= 15 -> N = 14; P2: 5/(n+3) < 0,1 <=> n > 47 -> N = 47 (brute force, exact)
const smallestBy = f => { let last = 0; for (let n = 1; n <= 10000; n++) if (!f(n)) last = n; return Math.max(1, last); };
ok(smallestBy(n => 2 * 100 < n * n) === 14, "P1: N = 14");
ok(smallestBy(n => 5 * 10 < n + 3) === 47, "P2: N = 47");
// P4: 1 - n^2 < -99 <=> n^2 > 100 -> N = 10. The page's answer: N(E) = [sqrt(1 - E)] for E <= 0 (printed formula,
// no max added here: it must already be >= 1 and the smallest), N = 1 for E > 0 (every term is <= 0 < E).
ok(smallestBy(n => 1 - n * n < -99) === 10, "P4: N = 10 for E = -99");
for (const E of [-99, -100, -3, -0.5, 0, -1e4, -1e4 + 1]) {
  const want = smallestBy(n => 1 - n * n < E), printed = Math.floor(Math.sqrt(1 - E));
  ok(printed >= 1 && want === printed, `P4: E = ${E}: brute force ${want}, printed [sqrt(1-E)] = ${printed}`);
}
for (const E of [0.001, 0.5, 1, 7]) ok(Array.from({ length: 1000 }, (_, i) => i + 2).every(n => 1 - n * n < E), `P4: E = ${E} > 0: every term after N = 1 is < E`);
// S7: -sqrt(n) < E for n > [E^2] when E <= -1, and [E^2] >= 1
for (const E of [-1, -1.5, -5, -12.3]) {
  const N = Math.floor(E * E);
  ok(N >= 1 && Array.from({ length: 2000 }, (_, i) => N + 1 + i).every(n => -Math.sqrt(n) < E), `S7: E = ${E}: N(E) = [E^2] = ${N} works`);
}
// Task 7: x_n = (-1)^n + 1/n, n = 2N + 1: |x_n - 1| = 2 - 1/n >= 1
ok([1, 2, 10, 999].every(N => { const n = 2 * N + 1; return Math.abs(-1 + 1 / n - 1) >= 1; }), "task 7: eps = 1 with n = 2N + 1");
// Task 6 (b): 1 + 1/n has decreasing moduli and limit 1, not 0
ok(Array.from({ length: 100 }, (_, i) => i + 1).every(n => 1 + 1 / (n + 1) < 1 + 1 / n) && Math.abs(1 + 1 / 1e9 - 1) < 1e-8, "task 6 (b): 1 + 1/n");
// P5: eps = 1/2 works for every a (sampled), with odd n for a >= 0 and even n for a < 0
for (const a of [0, 0.3, 1, 7, -0.01, -1, -9]) {
  const term = n => (n % 2 ? -1 : 1) * n / (n + 1);
  const n0 = a >= 0 ? 1001 : 1000;
  ok(Math.abs(term(n0) - a) >= 0.5, `P5: a = ${a}: |x_${n0} - a| >= 1/2`);
}
// P9: |x_n - 2| = |cos n|/n <= 1/n
ok(Array.from({ length: 5000 }, (_, i) => i + 1).every(n => Math.abs((2 * n + Math.cos(n)) / n - 2) <= 1 / n + 1e-15), "P9: |x_n - 2| <= 1/n");
// S5d text: 0,8^20 ~ 0,0115 and 0,8^21 ~ 0,0092; ln 0,01 / ln 0,8 ~ 20,6
ok(Math.abs(0.8 ** 20 - 0.0115) < 0.00006 && Math.abs(0.8 ** 21 - 0.0092) < 0.00006 && Math.abs(Math.log(0.01) / Math.log(0.8) - 20.6) < 0.05, "S5d numbers");
// S5a text: 1/60 ~ 0,017
ok(Math.abs(1 / 60 - 0.017) < 0.0005, "S5a: 1/60 ~ 0,017");
ok(M.ANSWERS && M.ANSWERS.p1 && M.ANSWERS.p1.smallest === 14 && M.ANSWERS.p2.smallest === 47, "answer table P1/P2 in the script");
// the answer fields accept every N >= smallest, reject smaller ones
for (const [k, v] of Object.entries(M.ANSWERS)) {
  ok(M.checkAnswer(k, String(v.smallest)) === true && M.checkAnswer(k, String(v.smallest + 500)) === true, `${k} accepts ${v.smallest} and larger`);
  ok(M.checkAnswer(k, String(v.smallest - 1)) === false, `${k} rejects ${v.smallest - 1}`);
}

// 3. parseEps / parseN (review focus 1-2)
const epsOk = { "0,1": [1n, 10n], "0.1": [1n, 10n], " 0,05 ": [1n, 20n], "0,000001": [1n, 1000000n], ",5": [1n, 2n], "0,999999": [999999n, 1000000n] };
for (const [s, [p, d]] of Object.entries(epsOk)) { const r = M.parseEps(s); ok(!r.error && r.p * d === p * r.d, `parseEps(${JSON.stringify(s)})`); }
for (const s of ["", "0", "1", "1,5", "-0,1", "1e-3", "0,0000001", "abc", "0,1,2", "0..1", "Infinity"]) ok(!!M.parseEps(s).error, `parseEps rejects ${JSON.stringify(s)}`);
for (const [s, n] of [["1", 1], [" 25 ", 25], ["1000000", 1000000], ["2000000", 2000000]]) ok(M.parseN(s).n === n, `parseN(${JSON.stringify(s)})`);
for (const s of ["", "0", "-3", "2,5", "2.5", "1e3", "2000001", "x"]) ok(!!M.parseN(s).error, `parseN rejects ${JSON.stringify(s)}`);
// every eps the widget accepts has a smallest N the N field accepts (alt at 10^-6 needs 2 000 000)
for (const s of ["inv", "alt", "ratio", "geom"]) { const { p, d } = M.parseEps("0,000001"); ok(!M.parseN(String(M.smallestN(s, p, d))).error, `${s}: the smallest N at eps = 10^-6 is a valid input`); }
// a huge N on (-0,8)^n is fast (no million-digit powers)
{ const t0 = Date.now(); const { p, d } = M.parseEps("0,1"); for (let n = 1999960; n <= 2000040; n++) M.inside("geom", p, d, n); ok(Date.now() - t0 < 500, `geom: 81 terms near N = 2 000 000 took ${Date.now() - t0} ms`); }
// parseNum: finite only
ok(M.parseNum("1" + "0".repeat(320)) === null && M.parseNum("-0,5").v === -0.5 && M.parseNum("abc") === null, "parseNum rejects non-finite and junk");

// 4. the formula parser and evaluator (spec 8, W2)
const val = (src, n) => { const r = M.parseFormula(src); if (r.error) return "ERR:" + r.error; return M.evalFormula(r.ast, n); };
const close = (a, b) => typeof a === "number" && Number.isFinite(a) && (a === b || Math.abs(a - b) <= 1e-12 * Math.abs(b));
const table = [
  ["-2^2", 1, -4], ["2^3^2", 1, 512], ["2^-3", 1, 0.125], ["5n", 3, 15], ["2(n+1)", 4, 10], ["3sqrt(n)", 16, 12],
  ["(5n+1)/n", 4, 5.25], ["5 + 1/n", 2, 5.5], ["5 - (-1)^n/n", 3, 5 + 1 / 3], ["-sqrt(n)", 9, -3], ["abs(n-3)", 1, 2],
  ["(n+1)/(2n)", 5, 0.6], ["n/2^n", 50, 50 / 2 ** 50], ["2,5n", 2, 5], ["2.5*n", 2, 5], ["pi", 1, Math.PI], ["e^1", 1, Math.E],
  ["sin(pi/2)", 1, 1], ["cos(0)", 1, 1], ["ln(e)", 1, 1], ["exp(0)", 1, 1], ["(2n + cos(n))/n", 7, (14 + Math.cos(7)) / 7],
  ["1/n^2", 10, 0.01], ["n - 2n", 5, -5], ["--n", 3, 3], ["(-0,8)^n", 2, 0.64], ["(1 + (-1)^n)/n", 4, 0.5],
];
for (const [src, n, want] of table) { const got = val(src, n); ok(close(got, want), `${src} at n = ${n}: ${got}, want ${want}`); }
ok(Number.isFinite(val("n/2^n", 1000)) && val("n/2^n", 1000) > 0, "n/2^n at n = 1000 is finite and positive");
for (const src of ["1/2n", "", "2+", "(n", "n)", "sqrt n", "foo(n)", "n n", "3..1", "x", "2^^3", "1/2(n+1)", "1/-2n", "1/-2(n+1)"]) ok(String(val(src, 1)).startsWith("ERR:"), `parse error for ${JSON.stringify(src)}`);
ok(close(val("1/(-2n)", 2), -0.25) && close(val("1/(2n)", 2), 0.25), "1/(-2n) and 1/(2n) are fine");
for (const [src, n] of [["sqrt(-1)", 1], ["ln(0)", 1], ["ln(n-3)", 2], ["2^n", 1100], ["1/(n-2)", 2], ["sqrt(5-n)", 6]]) ok(Number.isNaN(val(src, n)), `${src} at n = ${n} is NaN (not computable)`);

// 5. scanFormula: exact band test, last displayed term outside, where evaluation stops
const scan = (src, L, tgt, e) => {
  const lim = M.parseTarget(tgt), ast = M.parseFormula(src).ast;
  let eps = null;
  if (lim.kind === "num") eps = M.parseNum(e); else { const E = M.parseNum(e); lim.E = E.v; lim.Eq = E.q; }
  return M.scanFormula(ast, L, lim, eps);
};
let r = scan("1/n", 200, "0", "0,1");
ok(r.lastOut === 10 && r.stopAt === null && r.unsure === 0, `1/n, eps 0,1: last outside 10 (1/10 is on the edge), got ${JSON.stringify({ ...r, vals: 0, good: 0 })}`);
r = scan("n/(n+1)", 200, "1", "0,1");
ok(r.lastOut === 9 && r.unsure === 0, `n/(n+1) around 1, eps 0,1: n = 9 is exactly on the edge, last outside 9, got ${r.lastOut}`);
r = scan("5 + n/10^6", 1000, "5", "0,01");
ok(r.lastOut === 0, `5 + n/10^6 looks inside for 1000 terms (P7 f), got ${r.lastOut}`);
r = scan("(-1)^n", 200, "1", "0,5");
ok(r.lastOut === 199, `(-1)^n around 1: the last odd term 199 is outside, got ${r.lastOut}`);
r = scan("-sqrt(n)", 200, "-inf", "-5");
// sqrt goes through floating point: n = 25 (exactly -5) is reported as too close to decide and shown as outside
ok(r.lastOut === 25 && r.unsure === 1, `-sqrt(n) < -5 from n = 26 on (n = 25 gives exactly -5, undecided), got ${r.lastOut}, unsure ${r.unsure}`);
r = scan("sqrt(n)", 200, "+inf", "3");
ok(r.lastOut === 9, `sqrt(n) > 3 from n = 10 on, got ${r.lastOut}`);
r = scan("sqrt(5-n)", 20, "0", "0,1");
ok(r.stopAt === 6, `sqrt(5-n) stops at n = 6, got ${r.stopAt}`);
r = scan("2/n^2", 100, "0", "0,02");
ok(r.lastOut === 10, `2/n^2 < 0,02 <=> n > 10, exact at n = 10, got ${r.lastOut}`);
r = scan("10^308*(-1)^n", 5, "0", "0,1");
ok(r.vals.length === 5 && r.lastOut === 5, "huge finite terms are scanned (the widget refuses to draw them)");

// 6. clip times on the page match the chapter starts of the YouTube description
const page = readFileSync(path.join(ROOT, "site/math-analysis/sequence-limit.html"), "utf8");
const desc = readFileSync(path.join(ROOT, "animations/youtube/sequence_limit.txt"), "utf8");
const chapters = new Set([...desc.matchAll(/^\s*(\d\d):(\d\d) /gm)].map(m => +m[1] * 60 + +m[2]));
chapters.add(578); // the video's end (9:38)
const clips = [...page.matchAll(/class="ytclip"[^>]*data-start="(\d+)"[^>]*data-end="(\d+)"/g)].map(m => [+m[1], +m[2]]);
ok(clips.length === 12, `12 clips on the page, found ${clips.length}`);
for (const [s, e] of clips) ok(chapters.has(s) && chapters.has(e) && s < e, `clip ${s}-${e} starts and ends on chapter times`);
const wantClips = [[0, 42], [42, 123], [123, 170], [170, 215], [215, 268], [268, 311], [311, 367], [367, 412], [412, 445], [445, 489], [489, 553], [553, 578]];
ok(JSON.stringify(clips) === JSON.stringify(wantClips), `clips in page order are exactly the planned ones: ${JSON.stringify(clips)}`);
ok([...page.matchAll(/data-id="([^"]+)"/g)].every(m => m[1] === "tubzaepMGuE"), "every clip uses tubzaepMGuE");

console.log(fails ? `${fails} of ${checks} checks FAILED` : `all ${checks} checks passed`);
process.exit(fails ? 1 : 0);

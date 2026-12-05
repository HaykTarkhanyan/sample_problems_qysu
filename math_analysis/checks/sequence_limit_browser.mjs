// Browser test of site/math-analysis/sequence-limit.html, beyond tools/browser_check.mjs: no request to any other host
// before interaction (successful ones count too), posters, try-mode and both reveal buttons, the eps-N widget's
// verdicts and input errors, the formula widget's errors and messages, the "find an N" fields, every clip's iframe
// (start, end, playsinline, one at a time, keyboard), player height and page width at 360 px.
// Run: node math_analysis/checks/sequence_limit_browser.mjs   (about 20 s; needs `npm ci --prefix tools` once)
// YouTube is never contacted: requests to it are answered locally with an empty page.
import http from "node:http";
import path from "node:path";
import { createReadStream, existsSync, statSync } from "node:fs";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const SITE = path.join(ROOT, "site");
const { chromium } = createRequire(path.join(ROOT, "tools/package.json"))("playwright-core");
const MIME = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8",
  ".jpg": "image/jpeg", ".png": "image/png", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf" };

const server = http.createServer((req, res) => {
  let rel = decodeURIComponent(new URL(req.url, "http://x").pathname);
  if (rel.endsWith("/")) rel += "index.html";
  const file = path.join(SITE, rel);
  if (!file.startsWith(SITE + path.sep) || !existsSync(file) || !statSync(file).isFile()) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { "content-type": MIME[path.extname(file)] || "application/octet-stream", "cache-control": "no-store" });
  createReadStream(file).pipe(res);
});
await new Promise(r => server.listen(0, "127.0.0.1", r));
const base = `http://127.0.0.1:${server.address().port}`;

let fails = 0, checks = 0;
const ok = (cond, msg) => { checks++; if (!cond) { fails++; console.error("FAIL:", msg); } };

const browser = await chromium.launch({ channel: "chrome", headless: true });
try {
  const context = await browser.newContext({ viewport: { width: 360, height: 800 } });
  const external = [], errors = [];
  let interacted = false;
  await context.route(/youtube|ytimg|googlevideo/, route => route.fulfill({ status: 200, contentType: "text/html", body: "<!doctype html><title>stub</title>" }));
  const page = await context.newPage();
  page.on("request", r => { const u = new URL(r.url()); if (u.hostname !== "127.0.0.1" && !u.protocol.startsWith("data")) external.push({ url: r.url(), interacted }); });
  page.on("pageerror", e => errors.push(e.message));
  page.on("console", m => { if (m.type() === "error") errors.push(m.text()); });
  await page.goto(`${base}/math-analysis/sequence-limit.html`, { waitUntil: "load" });
  await page.waitForFunction(() => document.querySelectorAll(".ytclip-play").length === 12 && document.querySelectorAll("#w1-s2 svg").length === 1);
  // scroll through the page so lazy posters load, then settle
  await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 30)); } window.scrollTo(0, 0); });
  await page.waitForTimeout(500);

  // 1. nothing but the local server before any click
  ok(external.length === 0, `requests to other hosts before interaction: ${external.map(e => e.url).join(", ")}`);
  // 2. posters
  const posters = await page.evaluate(async () => Promise.all(Array.from(document.querySelectorAll(".ytclip")).map(async b => ({ src: b.dataset.poster, status: (await fetch(b.querySelector("img").src)).status }))));
  ok(posters.length === 12 && posters.every(p => p.status === 200), `posters: ${JSON.stringify(posters.filter(p => p.status !== 200))}`);
  // 3. layout at 360 px
  const lay = await page.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
    frames: Array.from(document.querySelectorAll(".ytclip-frame")).map(f => f.getBoundingClientRect().height) }));
  ok(lay.sw <= lay.cw, `page wider than the screen at 360 px: ${lay.sw} > ${lay.cw}`);
  ok(lay.frames.every(h => h >= 199.5), `a clip frame is lower than 200 px: ${lay.frames.map(h => h.toFixed(0)).join(",")}`);

  // 4. try-mode hides every solution; both reveal buttons on task 1
  const hidden = await page.evaluate(() => ({ on: document.body.classList.contains("try-mode"), n: document.querySelectorAll(".solution").length,
    shown: Array.from(document.querySelectorAll(".solution")).filter(s => getComputedStyle(s).display !== "none").length }));
  ok(hidden.on && hidden.n === 18 && hidden.shown === 0, `try-mode: ${JSON.stringify(hidden)} (18 solutions expected, all hidden)`);
  const t1sol = page.locator("#s2 .solution");
  await page.locator("#s2 .reveal-btn", { hasText: "Միայն պատասխանը" }).click();
  ok(await t1sol.locator(":scope > .box.answer").isVisible() && !(await t1sol.locator(":scope > p").first().isVisible()), "answer-only shows the answer box only");
  await page.locator("#s2 .reveal-btn", { hasText: "Ցույց տալ լուծումը" }).click();
  ok(await t1sol.locator(":scope > p").first().isVisible(), "the full solution opens");
  const answerOnly = await page.evaluate(() => Array.from(document.querySelectorAll(".solution")).filter(s => !s.querySelector(":scope > .box.answer")).map(s => s.previousElementSibling?.className));
  ok(answerOnly.length === 0, `solutions without a direct .box.answer: ${answerOnly.length}`);
  interacted = true;
  // every display formula fits its column at 360 px, with every solution and proof open (they do not widen the page)
  const wideMath = await page.evaluate(() => {
    document.querySelectorAll(".reveal-btn.primary").forEach(b => b.click());
    document.querySelectorAll("details").forEach(d => { d.open = true; });
    return Array.from(document.querySelectorAll(".katex-display")).filter(k => k.scrollWidth > k.clientWidth + 1)
      .map(k => `${k.closest("[id]")?.id}: ${k.scrollWidth} > ${k.clientWidth}`);
  });
  ok(wideMath.length === 0, `display formulas wider than their column at 360 px: ${wideMath.join("; ")}`);

  // 5. W1 verdicts and input errors (task 1 numbers)
  const w = page.locator("#w1-s2");
  const epsIn = w.locator('input[aria-label="էպսիլոն"]'), nIn = w.locator('input[aria-label="N"]');
  const out = w.locator('[data-out="text"]');
  await epsIn.fill("0,01"); await epsIn.press("Enter");
  const verdict = async n => { await nIn.fill(String(n)); await w.locator("button", { hasText: "Ստուգել" }).click(); return out.textContent(); };
  ok(/բավարար է/.test(await verdict(100)) && !/չէ/.test(await out.textContent()), "W1: N = 100 works for 0,01");
  ok(/բավարար չէ/.test(await verdict(99)) && /n=100|n = 100|100/.test(await out.textContent()), "W1: N = 99 fails, witness n = 100");
  ok(/բավարար է/.test(await verdict(500)), "W1: N = 500 works");
  ok(/բնական թիվ/.test(await verdict(0)), "W1: N = 0 rejected");
  ok(/բնական թիվ/.test(await verdict("2,5")), "W1: N = 2,5 rejected");
  await epsIn.fill("1,5"); await epsIn.press("Enter");
  ok(/0-ի և 1-ի միջև/.test(await out.textContent()), "W1: eps = 1,5 rejected");
  await epsIn.fill("0,1"); await epsIn.press("Enter");
  await nIn.fill("1000"); await w.locator("button", { hasText: "Ստուգել" }).click();
  ok(await w.locator("svg circle").count() === 61, `W1: windowed view shows N-20..N+40 = 61 terms, got ${await w.locator("svg circle").count()}`);
  // typing clears an old verdict
  await nIn.fill("10"); await w.locator("button", { hasText: "Ստուգել" }).click();
  await epsIn.pressSequentially("1");
  ok((await out.textContent()) === "", "W1: typing in eps clears the old verdict");
  await epsIn.fill("0,1"); await epsIn.press("Enter");
  // the hardest allowed setting: (1+(-1)^n)/n, eps = 0,000001 needs N = 2 000 000, and it must be accepted (and fast)
  await w.locator('.chip[data-seq="alt"]').click();
  ok(await w.locator('.chip[data-seq="alt"]').getAttribute("aria-pressed") === "true" && await w.locator('.chip[data-seq="inv"]').getAttribute("aria-pressed") === "false", "W1: chips carry aria-pressed");
  await epsIn.fill("0,000001"); await epsIn.press("Enter");
  ok(/բավարար է/.test(await verdict(2000000)) && /բավարար չէ/.test(await verdict(1999999)), "W1: alt at 10^-6: N = 2 000 000 works, 1 999 999 does not");
  await w.locator('.chip[data-seq="geom"]').click();
  const t0 = Date.now();
  await verdict(2000000);
  ok(Date.now() - t0 < 3000, `W1: geom at N = 2 000 000 draws quickly (${Date.now() - t0} ms)`);
  ok(/aria-label/.test(await w.locator("svg").evaluate(s => s.hasAttribute("aria-label") ? "aria-label" : "")), "W1: the plot has an accessible name");

  // 6. W2 errors and messages
  const f = page.locator("#w2-s7");
  const fset = async (src, tgt, e) => {
    await f.locator('input[aria-label="բանաձև n-ով"]').fill(src);
    await f.locator('input[aria-label="սահման"]').fill(tgt);
    await f.locator('input[aria-label="էպսիլոն կամ E"]').fill(e);
    await f.locator("button", { hasText: "Գծել" }).click();
    return f.locator('[data-out="text"]').textContent();
  };
  ok(/երկիմաստ/.test(await fset("1/2n", "0", "0,1")) && await f.locator("svg").count() === 0, "W2: 1/2n refused, old plot cleared");
  ok(/Առաջին անդամն/.test(await fset("sqrt(-1)", "0", "0,1")), "W2: sqrt(-1) not computable");
  ok(/n = 26/.test(await fset("-sqrt(n)", "-inf", "-5")), "W2: -sqrt(n) < -5 from n = 26");
  ok(/ապացույց չէ/.test(await f.locator(".ma-note").textContent()), "W2: the not-a-proof note");
  ok(/n = 6 համարով/.test(await fset("sqrt(5-n)", "0", "0,1")), "W2: sqrt(5-n) stops at n = 6");
  ok(/n = 10-ից/.test(await fset("n/(n+1)", "1", "0,1")), "W2: n/(n+1), eps 0,1: n = 9 is on the edge, inside from n = 10 (exact)");
  ok(/տիրույթը չափազանց մեծ/.test(await fset("10^308*(-1)^n", "0", "0,1")) && await f.locator("svg").count() === 0, "W2: an undrawable range is refused");
  ok(/դրական թիվ/.test(await fset("1/n", "0", "1" + "0".repeat(320))), "W2: a non-finite eps is refused");

  // 7. answer fields
  const a = page.locator('[data-answer-n="s2"]');
  await a.locator("input").fill("100"); await a.locator("button").click();
  ok(await a.locator(".ans-out.ma-good").count() === 1, "answer s2: 100 accepted");
  await a.locator("input").fill("99"); await a.locator("button").click();
  ok(await a.locator(".ans-out.ma-bad").count() === 1, "answer s2: 99 rejected");

  // 8. every clip: iframe parameters, one at a time
  const boxes = await page.evaluate(() => Array.from(document.querySelectorAll(".ytclip")).map(b => ({ s: b.dataset.start, e: b.dataset.end })));
  for (let i = 0; i < boxes.length; i++) {
    await page.locator(".ytclip").nth(i).locator(".ytclip-play").click();
    const st = await page.evaluate(() => ({ n: document.querySelectorAll(".ytclip iframe").length, src: document.querySelector(".ytclip iframe")?.src }));
    const u = st.src ? new URL(st.src) : null;
    ok(st.n === 1 && u && u.hostname === "www.youtube-nocookie.com" && u.pathname === "/embed/tubzaepMGuE"
      && u.searchParams.get("start") === boxes[i].s && u.searchParams.get("end") === boxes[i].e && u.searchParams.get("playsinline") === "1",
      `clip ${i + 1}: ${JSON.stringify(st)} expected start ${boxes[i].s}, end ${boxes[i].e}, one iframe`);
  }
  // 9. keyboard: focus a play button, press Enter
  await page.locator(".ytclip").nth(0).locator(".ytclip-play").focus();
  await page.keyboard.press("Enter");
  ok(await page.locator(".ytclip").nth(0).locator("iframe").count() === 1, "keyboard: Enter on a play button opens the clip");
  ok(errors.length === 0, `console / script errors: ${errors.slice(0, 3).join(" | ")}`);
} finally {
  await browser.close();
  server.close();
}
console.log(fails ? `${fails} of ${checks} browser checks FAILED` : `all ${checks} browser checks passed`);
process.exit(fails ? 1 : 0);

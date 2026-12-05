/* Mathematical analysis 1, the limit of a sequence (math-analysis/sequence-limit.html).
   Widgets: W1 «Էպսիլոն և N» (.widget[data-w="eps-n"]: the video's four sequences, pick eps and N, the page says
   whether N works for ALL n > N), W2 «Ձեր հաջորդականությունը» (.widget[data-w="formula"]: type a formula in n and
   a target, see the first L terms and the band; evidence, not proof), and number fields for "find an N" tasks
   ([data-answer-n]). Every band comparison in W1 and the answer fields is exact: eps is the typed decimal p/d with
   BigInt integers. Pure helpers are on window.MASEQ for math_analysis/checks/sequence_limit_check.mjs. */
(function () {
  "use strict";

  // ---------- exact eps and N ----------
  const EPS_MSG = "Գրեք 0-ի և 1-ի միջև թիվ՝ առավելագույնը 6 տասնորդական նիշով (օրինակ՝ 0,05)։";
  const N_MSG = "N-ը պետք է լինի բնական թիվ՝ 1-ից մինչև 2 000 000։";
  const N_MAX = 2e6; // (1+(-1)^n)/n with eps = 10^-6 needs N = 2 000 000
  /** "0,05" / "0.05" / ",05" -> {p: 5n, d: 100n, text: "0,05"}; anything outside (0; 1) or with more than 6
      decimals -> {error}. */
  function parseEps(str) {
    const m = /^0?[.,](\d{1,6})$/.exec(String(str).trim());
    if (!m) return { error: EPS_MSG };
    const p = BigInt(m[1]);
    if (p === 0n) return { error: EPS_MSG };
    return { p, d: 10n ** BigInt(m[1].length), text: "0," + m[1] };
  }
  /** "25" -> {n: 25}; 0, negatives, fractions, more than N_MAX -> {error}. */
  function parseN(str) {
    const s = String(str).trim();
    if (!/^\d{1,7}$/.test(s)) return { error: N_MSG };
    const n = Number(s);
    if (n < 1 || n > N_MAX) return { error: N_MSG };
    return { n };
  }

  // ---------- the video's four sequences ----------
  const SEQS = {
    inv: { tex: "\\frac1n", label: "1/n", a: 0, term: n => 1 / n, lo: 0, hi: 1.05 },
    alt: { tex: "\\frac{1+(-1)^n}{n}", label: "(1+(−1)ⁿ)/n", a: 0, term: n => (1 + (n % 2 ? -1 : 1)) / n, lo: -0.05, hi: 1.05 },
    ratio: { tex: "\\frac{n}{n+1}", label: "n/(n+1)", a: 1, term: n => n / (n + 1), lo: 0.45, hi: 1.05 },
    geom: { tex: "(-0{,}8)^n", label: "(−0,8)ⁿ", a: 0, term: n => (-0.8) ** n, lo: -0.85, hi: 0.7 },
  };
  /** Is |x_n - a| < p/d, exactly? */
  function inside(seq, p, d, n) {
    const N = BigInt(n);
    switch (seq) {
      case "inv": return d < p * N;                                  // 1/n < p/d
      case "alt": return N % 2n === 1n || 2n * d < p * N;            // odd terms are 0; even 2/n < p/d
      case "ratio": return d < p * (N + 1n);                         // |n/(n+1) - 1| = 1/(n+1)
      case "geom":                                                   // (4/5)^n < p/d; (4/5)^n decreases, so every
        if (N > geomLastOut(p, d)) return true;                      // n past the last failing index is inside: no
        return d * 4n ** N < p * 5n ** N;                            // million-digit powers for a huge N
      default: throw new Error(`inside: unknown sequence ${seq}`);
    }
  }
  const geomCache = new Map();
  /** The last n >= 0 with (4/5)^n >= p/d (0 if none): at most ~62 small steps for eps >= 10^-6. */
  function geomLastOut(p, d) {
    const key = `${p}/${d}`;
    if (!geomCache.has(key)) { let n = 0n; while (d * 4n ** (n + 1n) >= p * 5n ** (n + 1n)) n++; geomCache.set(key, n); }
    return geomCache.get(key);
  }
  /** The smallest natural N (>= 1) with every term n > N inside the band. Closed forms; the even terms of "alt" are
      1/k at n = 2k and fail exactly for k <= d/p, so the last failing index is 2[d/p]. */
  function smallestN(seq, p, d) {
    const q = d / p; // integer part of 1/eps (BigInt division floors)
    let last;
    switch (seq) {
      case "inv": last = q; break;
      case "alt": last = 2n * q; break;
      case "ratio": last = q - 1n; break;
      case "geom": last = geomLastOut(p, d); break;
      default: throw new Error(`smallestN: unknown sequence ${seq}`);
    }
    return Math.max(1, Number(last));
  }
  /** Does N work for every n > N? The failing indices of all four sequences end at smallestN. */
  function works(seq, p, d, N) { return N >= smallestN(seq, p, d); }

  // ---------- answer fields ("find an N" tasks) ----------
  const ANSWERS = {
    s2: { smallest: smallestN("inv", 1n, 100n) },        // 1/n, eps = 0,01 -> 100
    s5c: { smallest: smallestN("ratio", 1n, 1000n) },    // n/(n+1), eps = 0,001 -> 999
    s5d: { smallest: smallestN("geom", 1n, 100n) },      // (-0,8)^n, eps = 0,01 -> 20
    p1: { smallest: 14 },                                // 2/n^2 < 0,01 <=> n^2 > 200 <=> n >= 15 (node check)
    p2: { smallest: 47 },                                // 5/(n+3) < 0,1 <=> n > 47 (node check)
  };
  /** true / false for a valid N, null for invalid input. */
  function checkAnswer(key, str) {
    const r = parseN(str);
    if (r.error) return null;
    return r.n >= ANSWERS[key].smallest;
  }

  // ---------- the formula parser (W2) ----------
  // Grammar: expr = term {(+|-) term}; term = unary {(*|/) unary}; unary = (-|+) unary | implicit;
  // implicit = NUMBER followed by n, a function or "(" -> NUMBER * power, else power;
  // power = atom [^ signed]; signed = (-|+) signed | power (so ^ is right-associative and takes a sign);
  // atom = NUMBER | n | pi | e | f(expr) | (expr). "1/2n" is refused: write 1/(2n) or n/2.
  const FUNCS = { sqrt: Math.sqrt, abs: Math.abs, sin: Math.sin, cos: Math.cos, ln: Math.log, exp: Math.exp };
  const CONSTS = { pi: Math.PI, e: Math.E };
  function tokenize(src) {
    const out = [];
    let i = 0;
    while (i < src.length) {
      const c = src[i];
      if (/\s/.test(c)) { i++; continue; }
      const num = /^(\d+([.,]\d+)?|[.,]\d+)/.exec(src.slice(i));
      if (num) {
        if (/^[.,\d]/.test(src.slice(i + num[0].length))) return { error: "Թիվը սխալ է գրված", pos: i };
        out.push({ t: "num", v: Number(num[0].replace(",", ".")), raw: num[0], pos: i }); i += num[0].length; continue;
      }
      const id = /^[a-z]+/i.exec(src.slice(i));
      if (id) { out.push({ t: "id", v: id[0].toLowerCase(), pos: i }); i += id[0].length; continue; }
      if ("+-*/^()".includes(c)) { out.push({ t: c, pos: i }); i++; continue; }
      if (c === "−") { out.push({ t: "-", pos: i }); i++; continue; }
      return { error: `Անծանոթ նշան՝ «${c}»`, pos: i };
    }
    return { tokens: out };
  }
  function parseFormula(src) {
    const tk = tokenize(String(src));
    if (tk.error) return tk;
    const T = tk.tokens;
    if (!T.length) return { error: "Գրեք բանաձև, օրինակ՝ (n+1)/(2n)", pos: 0 };
    let k = 0;
    const peek = () => T[k], next = () => T[k++];
    const fail = (msg, t) => { throw { msg, pos: t ? t.pos : String(src).length }; };
    const startsAtom = t => t && (t.t === "id" || t.t === "(");
    function expr() {
      let a = term();
      while (peek() && (peek().t === "+" || peek().t === "-")) { const op = next().t; a = { t: "bin", op, a, b: term() }; }
      return a;
    }
    function term() {
      let a = unary();
      while (peek() && (peek().t === "*" || peek().t === "/")) {
        const op = next().t, b = unary();
        if (op === "/" && b.implicit) fail("«1/2n»-ը երկիմաստ է. գրեք 1/(2n) կամ n/2", T[k - 1]);
        a = { t: "bin", op, a, b };
      }
      return a;
    }
    function unary() {
      const t = peek();
      if (t && (t.t === "-" || t.t === "+")) { next(); const a = unary(); return t.t === "-" ? { t: "neg", a, implicit: !!a.implicit } : a; }
      return implicit();
    }
    function implicit() {
      const t = peek();
      if (t && t.t === "num" && startsAtom(T[k + 1])) { next(); return { t: "bin", op: "*", a: { t: "num", v: t.v, raw: t.raw }, b: power(), implicit: true }; }
      return power();
    }
    function power() {
      const base = atom();
      if (peek() && peek().t === "^") { next(); return { t: "bin", op: "^", a: base, b: signed() }; }
      return base;
    }
    function signed() {
      const t = peek();
      if (t && (t.t === "-" || t.t === "+")) { next(); const a = signed(); return t.t === "-" ? { t: "neg", a } : a; }
      return power();
    }
    function atom() {
      const t = next();
      if (!t) fail("Բանաձևը կիսատ է");
      if (t.t === "num") return { t: "num", v: t.v, raw: t.raw };
      if (t.t === "(") {
        const a = expr();
        if (!peek() || peek().t !== ")") fail("Փակագիծը փակված չէ", peek());
        next();
        const g = Object.assign({}, a); // brackets make "2n" unambiguous: 1/(2n) is fine
        delete g.implicit;
        return g;
      }
      if (t.t === "id") {
        if (t.v === "n") return { t: "var" };
        if (t.v in CONSTS) return { t: "num", v: CONSTS[t.v] };
        if (t.v in FUNCS) {
          if (!peek() || peek().t !== "(") fail(`${t.v}-ից հետո փակագիծ է պետք՝ ${t.v}(n)`, peek());
          next();
          const a = expr();
          if (!peek() || peek().t !== ")") fail("Փակագիծը փակված չէ", peek());
          next();
          return { t: "fn", f: t.v, a };
        }
        fail(`Անծանոթ անուն՝ «${t.v}». թույլատրված են n, pi, e, sqrt, abs, sin, cos, ln, exp`, t);
      }
      fail(`Այստեղ «${t.t}» լինել չի կարող`, t);
    }
    try {
      const ast = expr();
      if (k < T.length) fail(T[k].t === "(" ? "Բազմապատկումը գրեք *-ով, օրինակ՝ n*(n+1)" : "Բանաձևի վերջում ավելորդ բան կա", T[k]);
      return { ast };
    } catch (e) {
      if (e && e.msg) return { error: e.msg, pos: e.pos };
      throw e;
    }
  }
  const NONFINITE = {};
  function ev(node, n) {
    let r;
    switch (node.t) {
      case "num": r = node.v; break;
      case "var": r = n; break;
      case "neg": r = -ev(node.a, n); break;
      case "fn": r = FUNCS[node.f](ev(node.a, n)); break;
      case "bin": {
        const a = ev(node.a, n), b = ev(node.b, n);
        r = node.op === "+" ? a + b : node.op === "-" ? a - b : node.op === "*" ? a * b : node.op === "/" ? a / b : a ** b;
        break;
      }
      default: throw new Error(`evalFormula: unknown node ${node.t}`);
    }
    if (!Number.isFinite(r)) throw NONFINITE;
    return r;
  }
  /** The value at n, or NaN when any step is not a finite number (sqrt(-1), ln(0), 1/0, overflow). */
  function evalFormula(ast, n) {
    try { return ev(ast, n); } catch (e) { if (e === NONFINITE) return NaN; throw e; }
  }
  // ---------- exact band test for W2 ----------
  // A formula built from decimals, n, + - * / and integer powers is a rational number at every n: it is compared
  // with the target and eps as BigInt fractions, so |9/10 - 1| = 1/10 is NOT < 0,1. Anything else (sqrt, sin, pi,
  // a non-integer power) falls back to floating point, and a term within 1e-9 of the edge counts as "not decided"
  // (shown as outside, and said so) instead of being called inside.
  const gcdB = (a, b) => { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) [a, b] = [b, a % b]; return a; };
  function frac(num, den) {
    if (den === 0n) return null;
    if (den < 0n) { num = -num; den = -den; }
    const g = gcdB(num, den) || 1n;
    return { num: num / g, den: den / g };
  }
  /** "2,5" / ".5" / "-3" -> {num, den}. */
  function decFrac(raw) {
    const m = /^([+-]?)(\d*)(?:[.,](\d+))?$/.exec(raw);
    const digits = (m[2] || "0") + (m[3] || ""), den = 10n ** BigInt((m[3] || "").length);
    return frac((m[1] === "-" ? -1n : 1n) * BigInt(digits), den);
  }
  const BIG = 1n << 20000n; // give up (fall back to floats) past ~6000 digits
  function exact(node, n) {
    switch (node.t) {
      case "num": return node.raw == null ? null : decFrac(node.raw);
      case "var": return { num: BigInt(n), den: 1n };
      case "neg": { const a = exact(node.a, n); return a && { num: -a.num, den: a.den }; }
      case "fn": return null;
      case "bin": {
        const a = exact(node.a, n), b = exact(node.b, n);
        if (!a || !b) return null;
        let r;
        if (node.op === "+") r = frac(a.num * b.den + b.num * a.den, a.den * b.den);
        else if (node.op === "-") r = frac(a.num * b.den - b.num * a.den, a.den * b.den);
        else if (node.op === "*") r = frac(a.num * b.num, a.den * b.den);
        else if (node.op === "/") r = b.num === 0n ? null : frac(a.num * b.den, a.den * b.num);
        else {
          if (b.den !== 1n || b.num > 4000n || b.num < -4000n) return null;
          const k = b.num < 0n ? -b.num : b.num;
          if (a.num === 0n && b.num < 0n) return null;
          r = b.num < 0n ? frac(a.den ** k, a.num ** k) : frac(a.num ** k, a.den ** k);
        }
        if (!r || r.num > BIG || r.num < -BIG || r.den > BIG) return null;
        return r;
      }
      default: throw new Error(`exact: unknown node ${node.t}`);
    }
  }
  /** "5" / "-0,5" -> {v, q} with v finite; else null. */
  function parseNum(str) {
    const s = String(str).trim().replace("−", "-").replace(/\s+/g, "");
    if (!/^[+-]?(\d+([.,]\d+)?|[.,]\d+)$/.test(s)) return null;
    const v = Number(s.replace(",", "."));
    return Number.isFinite(v) ? { v, q: decFrac(s) } : null;
  }
  /** "5" / "-0,5" / "+inf" / "-∞" -> {kind: "num", a, aq} | {kind: "pinf" | "minf"}; else {error}. */
  function parseTarget(str) {
    const s = String(str).trim().replace("−", "-").replace(/\s+/g, "");
    if (/^\+?(inf|∞)$/i.test(s)) return { kind: "pinf" };
    if (/^-(inf|∞)$/i.test(s)) return { kind: "minf" };
    const x = parseNum(s);
    if (x) return { kind: "num", a: x.v, aq: x.q };
    return { error: "Սահմանը գրեք թվով (օրինակ՝ 5 կամ -0,5) կամ +inf / -inf" };
  }
  /** Does term n (float value v) satisfy the condition? lim = {kind, a, aq} or {kind, E, Eq}; eps = {v, q} for a
      finite target. Returns {good, sure}. */
  function classify(ast, n, v, lim, eps) {
    const x = exact(ast, n);
    if (x) {
      if (lim.kind === "num") {
        const a = lim.aq, e = eps.q;                                 // |x - a| < e, all denominators positive
        let diff = x.num * a.den - a.num * x.den;
        if (diff < 0n) diff = -diff;
        return { good: diff * e.den < e.num * x.den * a.den, sure: true };
      }
      const lhs = x.num * lim.Eq.den, rhs = lim.Eq.num * x.den;     // x > E or x < E
      return { good: lim.kind === "pinf" ? lhs > rhs : lhs < rhs, sure: true };
    }
    const margin = lim.kind === "num" ? eps.v - Math.abs(v - lim.a) : lim.kind === "pinf" ? v - lim.E : lim.E - v;
    const ref = Math.max(1, Math.abs(v), lim.kind === "num" ? Math.abs(lim.a) + eps.v : Math.abs(lim.E));
    if (Math.abs(margin) <= 1e-9 * ref) return { good: false, sure: false };
    return { good: margin > 0, sure: true };
  }
  /** The first L terms: vals (floats, for drawing), stopAt = the first n that is not computable (null if none),
      lastOut = the last n before it that fails the condition (0 if none), unsure = how many were too close to the
      edge to decide in floating point, good[i] for colouring. */
  function scanFormula(ast, L, lim, eps) {
    const vals = [], good = [];
    let stopAt = null, lastOut = 0, unsure = 0;
    for (let n = 1; n <= L; n++) {
      const v = evalFormula(ast, n);
      if (Number.isNaN(v)) { stopAt = n; break; }
      const c = classify(ast, n, v, lim, eps);
      vals.push(v); good.push(c.good);
      if (!c.sure) unsure++;
      if (!c.good) lastOut = n;
    }
    return { vals, good, stopAt, lastOut, unsure };
  }

  window.MASEQ = { SEQS, parseEps, parseN, inside, works, smallestN, ANSWERS, checkAnswer, parseFormula, evalFormula,
    parseNum, parseTarget, classify, scanFormula };
  if (typeof document === "undefined" || !window.QYSU) return; // node check: helpers only
  const Q = window.QYSU;
  const P = window.PROB;
  const fmt = (v, dig = 4) => P.num(v, dig);
  const setOut = (el, html) => { el.innerHTML = html; Q.math(el); };
  /** About 8 ticks on [lo, hi] (integers). */
  function nTicks(lo, hi) {
    const span = hi - lo, raw = span / 7, mag = 10 ** Math.floor(Math.log10(Math.max(1, raw)));
    const f = raw / mag, st = Math.max(1, (f < 1.5 ? 1 : f < 3.5 ? 2 : f < 7.5 ? 5 : 10) * mag);
    const out = [];
    for (let t = Math.ceil(lo / st) * st; t <= hi; t += st) if (t >= 1) out.push({ v: t, label: String(t) });
    return out;
  }
  const textInput = (attrs) => Q.el("input", Object.assign({ type: "text", class: "ma-in", autocomplete: "off", spellcheck: "false" }, attrs));
  /** A span with one TeX formula (labels like ε =, N =, xₙ =). */
  const texSpan = src => { const s = Q.el("span"); Q.tex(s, src); return s; };
  /** Put TeX into a button; the plain label stays as its accessible name (KaTeX's MathML reads oddly as a name). */
  const texButton = (btn, src, label) => { Q.tex(btn, src); btn.setAttribute("aria-label", label); return btn; };

  // ---------- W1: eps and N ----------
  function epsN(root) {
    let seq = root.dataset.seq || "inv";
    let eps = parseEps(root.dataset.eps || "0,1");
    let N = 1, zoom = false;
    const seqChips = Q.el("div", { class: "chips" });
    const epsChips = Q.el("div", { class: "chips" });
    const epsIn = textInput({ value: eps.text, "aria-label": "էպսիլոն", inputmode: "decimal", size: 8 });
    const nIn = textInput({ value: "1", "aria-label": "N", inputmode: "numeric", size: 7 });
    const minus = Q.el("button", { class: "btn", type: "button", "aria-label": "N-ը փոքրացնել 1-ով", text: "−" });
    const plus = Q.el("button", { class: "btn", type: "button", "aria-label": "N-ը մեծացնել 1-ով", text: "+" });
    const check = Q.el("button", { class: "btn primary", type: "button", text: "Ստուգել" });
    const zoomBtn = Q.el("button", { class: "btn", type: "button", "aria-pressed": "false", text: "Խոշորացնել շերտը" });
    const plotHost = Q.el("div", { "data-out": "plot" });
    const out = Q.el("p", { class: "widget-out", "data-out": "text", "aria-live": "polite" });
    const press = (chip, on) => { chip.classList.toggle("on", on); chip.setAttribute("aria-pressed", String(on)); };
    Object.entries(SEQS).forEach(([key, s]) => {
      // \dfrac: an inline \frac shrinks its numerator and denominator to script size, unreadable in a chip
      const ch = texButton(Q.el("button", { type: "button", class: "chip ma-chip", "data-seq": key }), s.tex.replace(/\\frac/g, "\\dfrac"), s.label);
      press(ch, key === seq);
      ch.addEventListener("click", () => { seq = key; seqChips.querySelectorAll(".chip").forEach(c => press(c, c === ch)); verdict(null); draw(); });
      seqChips.appendChild(ch);
    });
    ["0,3", "0,1", "0,05", "0,01"].forEach(t => {
      const ch = texButton(Q.el("button", { type: "button", class: "chip", "data-eps": t }), `\\varepsilon=${t.replace(",", "{,}")}`, "ε = " + t);
      ch.addEventListener("click", () => { epsIn.value = t; readEps(); });
      epsChips.appendChild(ch);
    });
    const markEps = () => epsChips.querySelectorAll(".chip").forEach(c => press(c, !eps.error && c.dataset.eps === eps.text));
    function readEps() { eps = parseEps(epsIn.value); markEps(); verdict(null); draw(); }
    function readN() { const r = parseN(nIn.value); if (r.error) { verdict(r.error, true); return false; } N = r.n; verdict(null); draw(); return true; }
    epsIn.addEventListener("change", readEps);
    epsIn.addEventListener("keydown", e => { if (e.key === "Enter") readEps(); });
    nIn.addEventListener("change", readN);
    nIn.addEventListener("keydown", e => { if (e.key === "Enter" && readN()) doCheck(); });
    // an old verdict must not stay next to a value being typed
    epsIn.addEventListener("input", () => verdict(null));
    nIn.addEventListener("input", () => verdict(null));
    minus.addEventListener("click", () => { if (N > 1) { N--; nIn.value = String(N); verdict(null); draw(); } });
    plus.addEventListener("click", () => { if (N < N_MAX) { N++; nIn.value = String(N); verdict(null); draw(); } });
    zoomBtn.addEventListener("click", () => { zoom = !zoom; zoomBtn.setAttribute("aria-pressed", String(zoom)); draw(); });
    check.addEventListener("click", () => { if (readN()) doCheck(); });
    function verdict(html, isError) {
      if (html == null) { out.textContent = ""; out.className = "widget-out"; return; }
      out.className = "widget-out" + (isError ? " ma-bad" : "");
      setOut(out, html);
    }
    function doCheck() {
      if (eps.error) { verdict(eps.error, true); return; }
      const s = SEQS[seq], best = smallestN(seq, eps.p, eps.d), e = eps.text;
      if (works(seq, eps.p, eps.d, N)) {
        verdict(`<strong>N = ${Q.fmt(N)}-ը բավարար է։</strong> $${s.tex}$ հաջորդականության բոլոր $n\\gt ${N}$ համարներով անդամները
          $${s.a}$-ից տարբերվում են $${e.replace(",", "{,}")}$-ից փոքր չափով։ Ամենափոքր հարմար $N$-ը ${Q.fmt(best)}-ն է, բայց ցանկացած ավելի մեծ $N$ նույնպես հարմար է։`);
      } else {
        verdict(`<strong>N = ${Q.fmt(N)}-ը բավարար չէ։</strong> Օրինակ՝ $n=${best}$ համարով անդամը ($n\\gt N$) շերտից դուրս է։ Փորձեք ավելի մեծ $N$։`, true);
      }
    }
    function draw() {
      const s = SEQS[seq];
      if (eps.error) { verdict(eps.error, true); return; }
      const e = Number(eps.p) / Number(eps.d);
      let from = 1, to = Math.max(40, N + 40), windowed = false;
      if (to > 300) { from = Math.max(1, N - 20); to = N + 40; windowed = true; }
      let lo = Math.min(s.lo, s.a - e * 1.15), hi = Math.max(s.hi, s.a + e * 1.15);
      if (zoom) { lo = s.a - 2.5 * e; hi = s.a + 2.5 * e; }
      // band edges by letter: a rounded 1e-6 would print as 0 three times
      const yt = [{ v: s.a - e, label: s.a ? `${s.a}−ε` : "−ε" }, { v: s.a, label: String(s.a) }, { v: s.a + e, label: s.a ? `${s.a}+ε` : "ε" }];
      // a window around a large N: three ticks only, so 7-digit labels do not overlap
      const xt = windowed ? [from, N, to].map(v => ({ v, label: String(v) })) : nTicks(from, to);
      const pl = P.plot(plotHost, { w: 560, h: 270, x0: from - 0.8, x1: to + 0.8, y0: lo, y1: hi, xticks: xt, yticks: yt, xlabel: "n", grid: false });
      pl.svg.setAttribute("aria-label", `${s.label} հաջորդականության անդամները n = ${from}-ից ${to}, շերտը՝ ${s.a} ± ${eps.text}, N = ${N}`);
      pl.rect(from - 0.8, s.a - e, to + 0.8, s.a + e, "f-orange-soft");
      pl.line(from - 0.8, s.a + e, to + 0.8, s.a + e, "s-orange", pl.main, { "stroke-width": 1.2, "stroke-dasharray": "4 3" });
      pl.line(from - 0.8, s.a - e, to + 0.8, s.a - e, "s-orange", pl.main, { "stroke-width": 1.2, "stroke-dasharray": "4 3" });
      pl.line(from - 0.8, s.a, to + 0.8, s.a, "s-muted", pl.main, { "stroke-width": 1 });
      if (N + 0.5 >= from - 0.8 && N + 0.5 <= to + 0.8) {
        pl.line(N + 0.5, lo, N + 0.5, hi, "s-blue", pl.over, { "stroke-width": 1.6 });
        pl.text(N + 0.5, hi, "N", { "text-anchor": "start", dx: 4, dy: 12, class: "m" });
      }
      const r = to - from > 100 ? 2.4 : 3.6;
      for (let n = from; n <= to; n++) {
        const v = s.term(n), clipped = v < lo || v > hi, y = Math.min(hi, Math.max(lo, v));
        const cls = n <= N ? "muted" : inside(seq, eps.p, eps.d, n) ? "green" : "red";
        pl.dot(n, y, !clipped && n > N, cls, pl.main, clipped ? r * 0.7 : r);
      }
      if (windowed) pl.text(from - 0.6, lo, `… n = ${from}-ից`, { "text-anchor": "start", dy: -6, "font-size": 11 });
    }
    const head = root.querySelector(".widget-head");
    if (head) { head.id = head.id || `${root.id}-head`; }
    const group = Q.el("div", { role: "group", "aria-labelledby": head ? head.id : null },
      seqChips, Q.el("div", { class: "widget-controls" }, Q.el("label", {}, texSpan("\\varepsilon="), " ", epsIn), epsChips),
      Q.el("div", { class: "widget-controls" }, Q.el("label", {}, texSpan("N="), " ", nIn), minus, plus, check, zoomBtn));
    root.append(group, plotHost, out);
    markEps();
    draw();
  }

  // ---------- W2: your own sequence ----------
  function formula(root) {
    const fIn = textInput({ value: root.dataset.formula || "1/n", "aria-label": "բանաձև n-ով", size: 18 });
    const tIn = textInput({ value: root.dataset.target || "0", "aria-label": "սահման", size: 6 });
    const eIn = textInput({ value: root.dataset.eps || "0,1", "aria-label": "էպսիլոն կամ E", size: 6 });
    const lIn = textInput({ value: "200", "aria-label": "քանի անդամ", inputmode: "numeric", size: 5 });
    const eLab = texSpan("\\varepsilon=");
    let eLabKind = "eps";
    const go = Q.el("button", { class: "btn primary", type: "button", text: "Գծել" });
    const plotHost = Q.el("div", { "data-out": "plot" });
    const out = Q.el("p", { class: "widget-out", "data-out": "text", "aria-live": "polite" });
    const note = Q.el("p", { class: "widget-hint ma-note" });
    function fail(msg) { plotHost.innerHTML = ""; out.className = "widget-out ma-bad"; out.textContent = msg; note.textContent = ""; }
    function syncLabel() {
      const t = parseTarget(tIn.value), kind = t.kind === "num" || t.error ? "eps" : "E";
      if (kind !== eLabKind) { Q.tex(eLab, kind === "eps" ? "\\varepsilon=" : "E="); eLabKind = kind; }
    }
    function run() {
      syncLabel();
      const f = parseFormula(fIn.value);
      if (f.error) return fail(`Բանաձևում սխալ կա (${f.pos + 1}-րդ նիշի մոտ)։ ${f.error}`);
      const t = parseTarget(tIn.value);
      if (t.error) return fail(t.error);
      let eps = null;
      if (t.kind === "num") {
        eps = parseNum(eIn.value);
        if (!eps || !(eps.v > 0)) return fail("ε-ը պետք է լինի դրական թիվ (օրինակ՝ 0,01)։");
      } else {
        const E = parseNum(eIn.value);
        if (!E) return fail("E-ն պետք է լինի թիվ (օրինակ՝ 100 կամ -5)։");
        t.E = E.v; t.Eq = E.q;
      }
      const L = parseN(lIn.value).n;
      if (!L || L > 1000) return fail("Անդամների քանակը՝ 1-ից մինչև 1000։");
      const sc = scanFormula(f.ast, L, t, eps);
      const shown = sc.vals.length;
      if (shown < 1) return fail("Առաջին անդամն արդեն հնարավոր չէ հաշվել։ Ստուգեք բանաձևը։");
      if (!draw(sc, t, eps)) return fail("Արժեքների տիրույթը չափազանց մեծ է նկարի համար։");
      const cond = t.kind === "num" ? "շերտում են" : t.kind === "pinf" ? `$E$-ից մեծ են` : `$E$-ից փոքր են`;
      let msg;
      if (sc.lastOut === 0) msg = `Ցուցադրված բոլոր անդամները (n = 1-ից մինչև n = ${shown}) ${cond}։`;
      else if (sc.lastOut < shown) msg = `Ցուցադրված անդամներից n = ${sc.lastOut + 1}-ից մինչև n = ${shown} բոլորը ${cond}. ցուցադրվածների մեջ վերջին «վատ» անդամը n = ${sc.lastOut}-ն է։`;
      else msg = t.kind === "num" ? "Վերջին ցուցադրված անդամը դեռ շերտից դուրս է։" : "Վերջին ցուցադրված անդամը դեռ պայմանին չի բավարարում։";
      if (sc.unsure) msg += ` ${sc.unsure} անդամ շերտի եզրին այնքան մոտ է, որ մոտավոր հաշվարկով հնարավոր չէ որոշել, և դրանք նշված են որպես դուրս։`;
      if (sc.stopAt) msg += ` n = ${sc.stopAt} համարով անդամը հնարավոր չէ հաշվել (արմատ բացասական թվից, լոգարիթմ ոչ դրական թվից, զրոյի բաժանում կամ չափազանց մեծ թիվ), ուստի նկարը կանգնում է դրանից առաջ։`;
      out.className = "widget-out";
      setOut(out, msg);
      note.textContent = `Սա ապացույց չէ. տեսնում ենք միայն առաջին ${shown} անդամը, իսկ սահմանը վերաբերում է բոլոր անդամներին։`;
    }
    /** Draws the scanned terms; false (nothing drawn) when the value range does not fit in floating point. */
    function draw(sc, t, eps) {
      const vals = sc.vals, L = vals.length;
      let lo = Math.min(...vals), hi = Math.max(...vals);
      if (t.kind === "num") { lo = Math.min(lo, t.a - eps.v); hi = Math.max(hi, t.a + eps.v); }
      else { lo = Math.min(lo, t.E); hi = Math.max(hi, t.E); }
      if (hi - lo < 1e-9) { lo -= 1; hi += 1; }
      const padY = (hi - lo) * 0.08;
      lo -= padY; hi += padY;
      if (![lo, hi, hi - lo].every(Number.isFinite)) { plotHost.innerHTML = ""; return false; }
      const yt = t.kind === "num" ? [{ v: t.a, label: fmt(t.a) }] : [{ v: t.E, label: "E = " + fmt(t.E) }];
      const pl = P.plot(plotHost, { w: 560, h: 270, x0: 0.2, x1: L + 0.8, y0: lo, y1: hi, xticks: nTicks(1, L), yticks: yt, xlabel: "n", grid: false });
      pl.svg.setAttribute("aria-label", `${fIn.value} հաջորդականության առաջին ${L} անդամը, ` +
        (t.kind === "num" ? `շերտը՝ ${tIn.value} ± ${eIn.value}` : `գիծը՝ E = ${eIn.value}`));
      if (t.kind === "num") {
        pl.rect(0.2, t.a - eps.v, L + 0.8, t.a + eps.v, "f-orange-soft");
        pl.line(0.2, t.a, L + 0.8, t.a, "s-orange", pl.main, { "stroke-width": 1.2 });
      } else {
        if (t.kind === "pinf") pl.rect(0.2, t.E, L + 0.8, hi, "f-orange-soft"); else pl.rect(0.2, lo, L + 0.8, t.E, "f-orange-soft");
        pl.line(0.2, t.E, L + 0.8, t.E, "s-orange", pl.main, { "stroke-width": 1.4 });
      }
      const r = L > 120 ? 2 : L > 50 ? 2.8 : 3.6;
      vals.forEach((v, i) => {
        const n = i + 1;
        pl.dot(n, v, true, sc.good[i] ? (n > sc.lastOut ? "green" : "blue") : "red", pl.main, r);
      });
      return true;
    }
    [fIn, tIn, eIn, lIn].forEach(inp => {
      inp.addEventListener("keydown", e => { if (e.key === "Enter") run(); });
      inp.addEventListener("input", () => { out.textContent = ""; note.textContent = ""; });
    });
    tIn.addEventListener("input", syncLabel);
    go.addEventListener("click", run);
    const head = root.querySelector(".widget-head");
    if (head) { head.id = head.id || `${root.id}-head`; }
    root.append(
      Q.el("div", { role: "group", "aria-labelledby": head ? head.id : null },
        Q.el("div", { class: "widget-controls" }, Q.el("label", {}, texSpan("x_n="), " ", fIn)),
        Q.el("div", { class: "widget-controls" }, Q.el("label", {}, "սահմանը՝ ", tIn), Q.el("label", {}, eLab, eIn),
          Q.el("label", {}, "անդամներ՝ ", lIn), go)),
      plotHost, out, note);
    run();
  }

  // ---------- "find an N" number fields ----------
  function answerField(host) {
    const key = host.dataset.answerN;
    if (!ANSWERS[key]) throw new Error(`answer field: unknown key ${key}`);
    const inp = textInput({ "aria-label": "Ձեր N-ը", inputmode: "numeric", size: 8 });
    const btn = Q.el("button", { class: "btn", type: "button", text: "Ստուգել" });
    const out = Q.el("span", { class: "ans-out", "aria-live": "polite" });
    const run = () => {
      const r = checkAnswer(key, inp.value);
      out.className = "ans-out" + (r ? " ma-good" : " ma-bad");
      if (r === null) out.textContent = N_MSG;
      else if (r) setOut(out, `Ճիշտ է։ Հարմար է ցանկացած $N\\ge${ANSWERS[key].smallest}$։`);
      else setOut(out, "Ոչ. այս $N$-ից հետո դեռ կան շերտից դուրս անդամներ։ Փորձեք ավելի մեծ $N$։");
    };
    btn.addEventListener("click", run);
    inp.addEventListener("keydown", e => { if (e.key === "Enter") run(); });
    inp.addEventListener("input", () => { out.textContent = ""; });
    host.append(Q.el("label", {}, "Ձեր պատասխանը՝ ", texSpan("N="), " ", inp), btn, out);
  }

  Q.ready(() => {
    document.querySelectorAll('.widget[data-w="eps-n"]').forEach(epsN);
    document.querySelectorAll('.widget[data-w="formula"]').forEach(formula);
    document.querySelectorAll("[data-answer-n]").forEach(answerField);
  });
})();

/* Clips of a YouTube video, loaded only on click (no request to YouTube before that).
   Markup: <div class="ytclip" data-id="VIDEO" data-start="42" data-end="123" data-poster="../assets/video/posters/x.jpg">
   <a href="https://youtu.be/VIDEO?t=42">...</a></div> (the link is the no-JS fallback; this script replaces it).
   The poster is a local frame; a click puts a youtube-nocookie iframe that plays start..end. One clip plays at a
   time. A plain "open on YouTube" link stays under every clip (phones, blocked embeds, file:// copies). */
(function () {
  "use strict";
  const embedUrl = (id, start, end) =>
    `https://www.youtube-nocookie.com/embed/${encodeURIComponent(id)}?start=${start}&end=${end}&autoplay=1&rel=0&playsinline=1`;
  const mmss = s => `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
  window.YTCLIP = { embedUrl, mmss };
  if (typeof document === "undefined" || !window.QYSU) return;
  const Q = window.QYSU;
  const all = [];

  function setup(box) {
    const id = box.dataset.id, start = Number(box.dataset.start), end = Number(box.dataset.end);
    if (!id || !Number.isInteger(start) || !Number.isInteger(end) || end <= start) throw new Error(`ytclip: bad attributes on ${box.outerHTML.slice(0, 120)}`);
    const span = `${mmss(start)}-${mmss(end)}`;
    const frame = Q.el("div", { class: "ytclip-frame" });
    function poster() {
      frame.textContent = "";
      const btn = Q.el("button", { class: "ytclip-play", type: "button", "aria-label": `Դիտել տեսանյութի հատվածը՝ ${span}` },
        Q.el("img", { src: box.dataset.poster, alt: "", loading: "lazy", width: 720, height: 405 }),
        Q.el("span", { class: "ytclip-icon", "aria-hidden": "true" }));
      btn.addEventListener("click", play);
      frame.appendChild(btn);
      box.classList.remove("playing");
    }
    function play() {
      all.forEach(c => { if (c.box !== box && c.box.classList.contains("playing")) c.poster(); });
      frame.textContent = "";
      frame.appendChild(Q.el("iframe", { src: embedUrl(id, start, end), title: `${box.dataset.title || "Տեսանյութ"}՝ ${span}`,
        allow: "autoplay; encrypted-media; picture-in-picture", allowfullscreen: true, referrerpolicy: "strict-origin-when-cross-origin" }));
      box.classList.add("playing");
    }
    box.textContent = "";
    box.append(frame, Q.el("div", { class: "ytclip-cap" },
      Q.el("span", { text: `Տեսանյութ՝ ${span}` }),
      Q.el("a", { href: `https://youtu.be/${encodeURIComponent(id)}?t=${start}`, target: "_blank", rel: "noopener", text: "Բացել YouTube-ում" })));
    all.push({ box, poster });
    poster();
  }
  Q.ready(() => document.querySelectorAll(".ytclip").forEach(setup));
})();

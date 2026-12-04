(async function () {
  const site = window.SITE || {};
  const $ = (s) => document.querySelector(s);
  if (site.title) { $("#site-title").textContent = site.title; document.title = site.title; }
  $("#site-subtitle").textContent = site.subtitle || "";
  $("#site-footer").textContent = site.footer || "";

  let all = [];
  try {
    all = await (await fetch("photos.json", { cache: "no-cache" })).json();
  } catch (e) { all = []; }

  // Random order on every visit (Fisher-Yates shuffle)
  for (let i = all.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [all[i], all[j]] = [all[j], all[i]];
  }

  const gallery = $("#gallery");
  let shown = [];
  const rowHeight = () => (window.innerWidth < 600 ? 160 : 280);

  function render(album) {
    shown = album ? all.filter((p) => p.album === album) : all;
    gallery.innerHTML = "";
    $("#empty").hidden = shown.length > 0;
    shown.forEach((p, i) => {
      const ratio = p.w / p.h;
      const tile = document.createElement("button");
      tile.className = "tile";
      tile.style.width = rowHeight() * ratio + "px";
      tile.style.flexGrow = ratio;
      tile.style.aspectRatio = `${p.w} / ${p.h}`;
      tile.setAttribute("aria-label", p.title || "Photo");
      const img = new Image();
      img.loading = "lazy";
      img.decoding = "async";
      img.alt = p.title;
      img.onload = () => img.classList.add("loaded");
      img.src = p.thumb;
      tile.appendChild(img);
      tile.onclick = () => open(i);
      gallery.appendChild(tile);
    });
  }

  // Album filter (sub-folders of photos/)
  const albums = [...new Set(all.map((p) => p.album).filter(Boolean))];
  if (albums.length) {
    const nav = $("#albums");
    ["", ...albums].forEach((a) => {
      const b = document.createElement("button");
      b.textContent = a || "All";
      if (!a) b.classList.add("active");
      b.onclick = () => {
        nav.querySelectorAll("button").forEach((x) => x.classList.remove("active"));
        b.classList.add("active");
        render(a);
      };
      nav.appendChild(b);
    });
  }

  // Lightbox
  const lb = $("#lightbox"), lbImg = $("#lb-img"), lbCap = $("#lb-caption");
  let cur = 0;
  function show(i) {
    cur = (i + shown.length) % shown.length;
    const p = shown[cur];
    lbImg.src = p.thumb; // show preview instantly, then swap to full size
    const full = new Image();
    full.onload = () => { if (shown[cur] === p) lbImg.src = p.src; };
    full.src = p.src;
    lbImg.alt = p.title;
    lbCap.textContent = (p.title ? `${p.title}  ·  ` : "") + `${cur + 1} / ${shown.length}`;
  }
  function open(i) { lb.hidden = false; document.body.style.overflow = "hidden"; show(i); }
  function close() { lb.hidden = true; document.body.style.overflow = ""; lbImg.src = ""; }
  $(".lb-close").onclick = close;
  $(".lb-prev").onclick = () => show(cur - 1);
  $(".lb-next").onclick = () => show(cur + 1);
  lb.onclick = (e) => { if (e.target === lb) close(); };
  document.addEventListener("keydown", (e) => {
    if (lb.hidden) return;
    if (e.key === "Escape") close();
    if (e.key === "ArrowLeft") show(cur - 1);
    if (e.key === "ArrowRight") show(cur + 1);
  });
  let sx = null;
  lb.addEventListener("touchstart", (e) => { sx = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener("touchend", (e) => {
    if (sx === null) return;
    const dx = e.changedTouches[0].clientX - sx;
    if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1));
    sx = null;
  });

  render("");
})();

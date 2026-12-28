(() => {
  const WHATSAPP = "243988589349";
  const wa = t => "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(t);
  const $ = (s, c = document) => c.querySelector(s), $$ = (s, c = document) => [...c.querySelectorAll(s)];

  // Photo indisponible : on garde un fond dégradé propre
  $$("img.photo").forEach(i => { const bad = () => { i.classList.add("broken"); i.removeAttribute("src"); i.removeAttribute("srcset"); }; i.addEventListener("error", bad); if (i.complete && !i.naturalWidth && i.loading !== "lazy") bad(); });

  $$("[data-wa]").forEach(a => { a.href = wa(a.dataset.wa); a.target = "_blank"; a.rel = "noopener"; });

  const burger = $(".burger"), menu = $("#menu");
  const set = o => { menu.classList.toggle("open", o); burger.setAttribute("aria-expanded", o); };
  burger.addEventListener("click", () => set(!menu.classList.contains("open")));
  addEventListener("keydown", e => { if (e.key === "Escape") set(false); });

  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }));
    $$(".card, .dest, .split, .why > div, .steps li").filter(el => el.getBoundingClientRect().top > innerHeight).forEach(el => { el.classList.add("reveal"); io.observe(el); });
    document.documentElement.classList.add("js");
  }

  const quick = $("#quick");
  if (quick) quick.addEventListener("submit", e => {
    e.preventDefault();
    location.href = "contact.html?" + new URLSearchParams(new FormData(quick)) + "#formulaire";
  });

  const form = $("#contact-form");
  if (!form) return;
  const q = new URLSearchParams(location.search);
  ["service", "destination"].forEach(n => {
    const el = form.elements[n], v = q.get(n);
    if (!v) return;
    if (el.tagName !== "SELECT" || [...el.options].some(o => o.value === v)) el.value = v.slice(0, 80);
  });
  const rules = {
    nom: v => v.length >= 3 || "Indiquez votre nom complet.",
    email: v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) || "Adresse e-mail invalide. Exemple : nom@domaine.com.",
    telephone: v => { const d = v.replace(/\D/g, "").length; return (/^\+?[\d\s().-]+$/.test(v) && d >= 9 && d <= 15) || "Numéro invalide. Exemple : +243 81 000 0000."; },
    service: v => !!v || "Choisissez un service.",
    message: v => v.length >= 15 || "Décrivez votre projet en 15 caractères minimum."
  };
  const fields = $$("input,select,textarea", form), out = $(".result", form);
  const check = el => {
    if (!rules[el.name]) return true;
    const r = rules[el.name](el.value.trim()), ok = r === true;
    el.setAttribute("aria-invalid", !ok); $("#" + el.id + "-err").textContent = ok ? "" : r; return ok;
  };
  fields.forEach(el => el.addEventListener("input", () => { out.hidden = true; if (el.getAttribute("aria-invalid") === "true") check(el); }));
  form.addEventListener("submit", e => {
    e.preventDefault();
    const bad = fields.filter(el => !check(el));
    if (bad.length) return bad[0].focus();
    const text = "Demande via le site GAYP Travel\n" + fields.filter(el => el.value.trim()).map(el => el.labels[0].textContent.replace(" (facultatif)", "") + " : " + el.value.trim()).join("\n");
    $("pre", out).textContent = text; $("a", out).href = wa(text); out.hidden = false; out.scrollIntoView({ block: "nearest" });
  });
})();

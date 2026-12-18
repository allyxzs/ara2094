"""Trilingual dark woven-circuit page (EN default, PT/ES, localStorage)."""
PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Smart Clothing Futures Planner · ARA 2094</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,Segoe UI,Roboto,sans-serif;background:#0d0f1e;color:#f4f4f5}
.wrap{max-width:1180px;margin:0 auto;padding:28px 20px 48px}
.top{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-block;padding:6px 14px;border:1px solid #818cf866;border-radius:999px;color:#818cf8;font-size:13px;letter-spacing:.12em}
.langs{display:flex;gap:6px;flex-wrap:wrap}.langs button{background:#ffffff14;color:#e4e4e7;border:1px solid #ffffff2a;border-radius:999px;padding:7px 16px;cursor:pointer;font-weight:700}
.langs button.on{background:#818cf8;color:#18181b;border-color:#818cf8}
h1{font-size:clamp(30px,5vw,54px);margin:14px 0 6px;line-height:1.05}h1 em{color:#818cf8;font-style:normal}
.sub{color:#c9c9d1;max-width:720px;font-size:17px;line-height:1.5}
.hero{margin:24px 0;border:1px solid #ffffff1f;border-radius:30px;background:linear-gradient(135deg,#ffffff14,#ffffff05);backdrop-filter:blur(10px);padding:22px;overflow:hidden}
.hero svg{width:100%;height:auto;display:block}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:18px}
.card{background:#ffffff0d;border:1px solid #ffffff1c;border-radius:30px;padding:20px;backdrop-filter:blur(8px)}
label{font-weight:700;display:block;margin-bottom:10px}
textarea{width:100%;min-height:210px;background:#00000055;color:#fafafa;border:1px solid #ffffff2a;border-radius:14px;padding:14px;font-family:ui-monospace,monospace;font-size:13px}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.btns button{border:0;border-radius:999px;padding:12px 22px;font-weight:800;cursor:pointer;background:#818cf8;color:#18181b}
.btns button.ghost{background:#ffffff14;color:#fafafa;border:1px solid #ffffff2a}
.big{font-size:76px;font-weight:900;color:#818cf8;line-height:1}
.row{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;padding:11px 0;border-bottom:1px solid #ffffff14}
.row b{color:#818cf8}.muted{color:#a1a1aa;font-size:14px}
.flag{background:#818cf822;border:1px solid #818cf855;border-radius:12px;padding:10px 14px;margin-top:10px}
footer{color:#8b8b95;margin-top:30px;font-size:14px;line-height:1.6}
@keyframes pulse{0%,100%{opacity:.45}50%{opacity:1}}.pulse{animation:pulse 2.4s ease-in-out infinite}
</style></head><body><div class="wrap">
<div class="top"><span class="pill">ARA 2094 · 127.0.0.1:20940</span>
<div class="langs" role="group" aria-label="Language">
<button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></div></div>
<h1>Smart Clothing <em>Futures</em> Planner</h1><p class="sub" data-i18n="subtitle"></p>
<section class="hero"><div class="muted" data-i18n="heroLabel"></div><svg viewBox="0 0 900 230" role="img" aria-label="woven circuit shirt"><path d="M360 30 L420 18 Q450 44 480 18 L540 30 L640 105 L555 140 L555 212 L345 212 L345 140 L260 105 Z" fill="#818cf822" stroke="#818cf8" stroke-width="4" stroke-linejoin="round"/><polyline class="pulse" points="370,64 392,76 414,64 436,76 458,64 480,76 502,64 524,76" fill="none" stroke="#818cf8" stroke-width="3"/><circle cx="524" cy="70" r="6" fill="#818cf8"/><polyline class="pulse" points="370,94 392,106 414,94 436,106 458,94 480,106 502,94 524,106" fill="none" stroke="#818cf8" stroke-width="3"/><circle cx="524" cy="100" r="6" fill="#818cf8"/><polyline class="pulse" points="370,124 392,136 414,124 436,136 458,124 480,136 502,124 524,136" fill="none" stroke="#818cf8" stroke-width="3"/><circle cx="524" cy="130" r="6" fill="#818cf8"/><polyline class="pulse" points="370,154 392,166 414,154 436,166 458,154 480,166 502,154 524,166" fill="none" stroke="#818cf8" stroke-width="3"/><circle cx="524" cy="160" r="6" fill="#818cf8"/><circle cx="450" cy="128" r="17" fill="none" stroke="#f4f4f5" stroke-width="3"/><circle cx="450" cy="128" r="6" fill="#818cf8"/></svg></section>
<div class="grid">
<section class="card"><label for="inp" data-i18n="inputLabel"></label>
<textarea id="inp" spellcheck="false">{
  "garments": [
    {
      "name": "Aurora Heat Jacket",
      "heatingW": 12,
      "batteryWh": 96,
      "sensors": 4,
      "washCycles": 18,
      "washLimit": 60,
      "waterResist": true
    },
    {
      "name": "Pulse Training Shirt",
      "heatingW": 0,
      "batteryWh": 20,
      "sensors": 6,
      "washCycles": 42,
      "washLimit": 50,
      "waterResist": false
    }
  ]
}</textarea>
<div class="btns"><button id="run" data-i18n="run"></button>
<button id="demo" class="ghost" data-i18n="demo"></button></div>
<p class="muted" data-i18n="hint"></p></section>
<section class="card"><label data-i18n="results"></label>
<div class="big" id="score">–</div><div class="muted" data-i18n="scoreLabel"></div>
<div id="rows"></div><div id="flags"></div><p class="muted" id="msg"></p></section>
</div><footer data-i18n="footer"></footer></div>
<script>
const I18N = /*I18N*/{
 "en": {
  "subtitle": "A local planner for e-textiles: heating runtime, sensing coverage and how many washes the woven circuits still survive.",
  "heroLabel": "Woven circuit shirt · heat hours, sensors and wash life",
  "inputLabel": "Wardrobe JSON (garments)",
  "run": "Plan wardrobe",
  "demo": "Load demo",
  "hint": "heatingW · batteryWh · sensors · washCycles/washLimit · waterResist.",
  "results": "Wardrobe verdict",
  "scoreLabel": "wardrobe score / 100",
  "noFlags": "No wash, battery or water flags.",
  "done": "Plan computed locally.",
  "error": "Could not plan",
  "footer": "Local-first: nothing leaves 127.0.0.1. Care flags are planning hints, not manufacturer instructions."
 },
 "pt": {
  "subtitle": "Um planejador local para e-têxteis: autonomia do aquecimento, cobertura de sensores e quantas lavagens os circuitos tecidos ainda sobrevivem.",
  "heroLabel": "Camisa de circuito tecido · horas de calor, sensores e vida de lavagem",
  "inputLabel": "JSON do guarda-roupa (peças)",
  "run": "Planejar guarda-roupa",
  "demo": "Carregar demo",
  "hint": "heatingW · batteryWh · sensors · washCycles/washLimit · waterResist.",
  "results": "Veredito do guarda-roupa",
  "scoreLabel": "nota do guarda-roupa / 100",
  "noFlags": "Sem alertas de lavagem, bateria ou água.",
  "done": "Plano calculado localmente.",
  "error": "Não foi possível planejar",
  "footer": "Local primeiro: nada sai de 127.0.0.1. Alertas de cuidado são dicas de planejamento, não instruções do fabricante."
 },
 "es": {
  "subtitle": "Un planificador local para e-textiles: autonomía de calefacción, cobertura de sensores y cuántos lavados sobreviven aún los circuitos tejidos.",
  "heroLabel": "Camisa de circuito tejido · horas de calor, sensores y vida de lavado",
  "inputLabel": "JSON del guardarropa (prendas)",
  "run": "Planificar guardarropa",
  "demo": "Cargar demo",
  "hint": "heatingW · batteryWh · sensors · washCycles/washLimit · waterResist.",
  "results": "Veredicto del guardarropa",
  "scoreLabel": "nota del guardarropa / 100",
  "noFlags": "Sin alertas de lavado, batería ni agua.",
  "done": "Plan calculado localmente.",
  "error": "No se pudo planificar",
  "footer": "Local primero: nada sale de 127.0.0.1. Las alertas de cuidado son consejos de planificación, no instrucciones del fabricante."
 }
}/*/I18N*/;
let lang = localStorage.getItem("ara2094-lang") || "en";
if (!I18N[lang]) lang = "en";
function t(k) { return I18N[lang][k] || k; }
function apply() {
  document.documentElement.lang = lang === "pt" ? "pt-BR" : lang;
  document.querySelectorAll("[data-i18n]").forEach(function(el) { el.textContent = t(el.dataset.i18n); });
  document.querySelectorAll("[data-lang]").forEach(function(b) { b.classList.toggle("on", b.dataset.lang === lang); });
}
document.querySelectorAll("[data-lang]").forEach(function(b) {
  b.addEventListener("click", function() { lang = b.dataset.lang; localStorage.setItem("ara2094-lang", lang); apply(); });
});
function render(data) {
  document.getElementById("score").textContent = Number(data.score).toFixed(1);
  document.getElementById("rows").innerHTML = (data.items || []).map(function(it) {
    return '<div class="row"><span>' + it.name + '<br><span class="muted">' + it.detail + '</span></span><b>' + Number(it.score).toFixed(1) + '</b></div>';
  }).join("");
  document.getElementById("flags").innerHTML = (data.flags || []).map(function(f) {
    return '<div class="flag">⚠ ' + f + '</div>';
  }).join("") || '<div class="flag">✓ ' + t("noFlags") + '</div>';
  document.getElementById("msg").textContent = t("done");
}
async function call(url, opts) {
  try { const r = await fetch(url, opts); const data = await r.json();
    if (!r.ok) throw new Error(data.error || r.status); render(data);
  } catch (e) { document.getElementById("msg").textContent = t("error") + ": " + e.message; }
}
document.getElementById("run").addEventListener("click", function() {
  let body; try { body = JSON.parse(document.getElementById("inp").value); }
  catch (e) { document.getElementById("msg").textContent = t("error") + ": JSON"; return; }
  call("/api/plan", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body) });
});
document.getElementById("demo").addEventListener("click", function() { call("/api/demo"); });
apply(); call("/api/demo");
</script></body></html>"""

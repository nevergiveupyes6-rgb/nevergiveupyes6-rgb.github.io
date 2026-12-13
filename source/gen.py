import json, random, html, sys
from questions import Q, SECTIONS

OUT_HTML, OUT_MD = sys.argv[1], sys.argv[2]
LETTERS = "ABCD"

# Shuffle options of text questions (numeric ones keep ascending order)
rng = random.Random(288)
items = []
for sec, q, o, a, e, ref, qz, oz, ez in Q:
    numeric = all(x.strip()[0] in "$0123456789" for x in o)
    idx = list(range(4))
    if not numeric:
        rng.shuffle(idx)
    elif rng.random() < 0.5:
        idx.reverse()
    items.append(dict(sec=sec, q=q, o=[o[i] for i in idx], a=idx.index(a), e=e, ref=ref,
                      qz=qz, oz=[oz[i] for i in idx], ez=ez))

esc = html.escape
TITLE = "Examen CSLB en español: 50 preguntas de práctica de Ley y Negocios (gratis)"
DESC = ("Practica gratis para el examen de Ley y Negocios de la CSLB en español: 50 preguntas "
        "con respuestas, explicación y la ley citada. Prepárate para tu licencia de contratista en California.")
UPDATED = "2026-12-13"

# ---------- JSON-LD ----------
quiz = {
    "@context": "https://schema.org",
    "@type": "Quiz",
    "name": "Preguntas de práctica: examen de Ley y Negocios de la CSLB en español",
    "description": DESC,
    "url": "https://nevergiveupyes6-rgb.github.io/",
    "inLanguage": "es",
    "educationalLevel": "Licencia de contratista de California",
    "about": {"@type": "Thing", "name": "Examen de Ley y Negocios (Law and Business) de la CSLB"},
    "dateModified": UPDATED,
    "isAccessibleForFree": True,
    "hasPart": [
        {
            "@type": "Question",
            "eduQuestionType": "Multiple choice",
            "text": it["q"],
            "suggestedAnswer": [{"@type": "Answer", "text": t} for j, t in enumerate(it["o"]) if j != it["a"]],
            "acceptedAnswer": {"@type": "Answer", "text": it["o"][it["a"]],
                               "answerExplanation": {"@type": "Comment", "text": it["e"] + " Base legal: " + it["ref"]}},
        } for it in items
    ],
}
webpage = {
    "@context": "https://schema.org",
    "@type": "WebPage",
    "name": TITLE,
    "description": DESC,
    "inLanguage": "es",
    "dateModified": UPDATED,
    "url": "https://nevergiveupyes6-rgb.github.io/",
    "keywords": "examen CSLB en español, examen de ley y negocios CSLB, licencia de contratista California examen, examen contratista general clase B práctica",
}

# ---------- Questions HTML ----------
cards = []
for n, it in enumerate(items, 1):
    sec_es = SECTIONS[it["sec"]][0]
    opts = "\n".join(
        f'<li><button type="button" class="opt" data-i="{j}"><b>{LETTERS[j]}</b><span>{esc(t)}</span></button></li>'
        for j, t in enumerate(it["o"]))
    cards.append(f'''<article class="card" id="p{n}" data-sec="{it["sec"]}" data-a="{it["a"]}">
<p class="meta">Pregunta {n} · <span class="tag">{esc(sec_es)}</span></p>
<h3 class="q">{esc(it["q"])}</h3>
<ol class="opts">
{opts}
</ol>
<details class="exp"><summary>Ver respuesta y explicación</summary>
<p><strong>Respuesta correcta: {LETTERS[it["a"]]}.</strong> {esc(it["e"])}</p>
<p class="ref">Base legal: {esc(it["ref"])}</p>
</details>
</article>''')

chips = '<button type="button" class="chip on" data-f="all">Todas</button>' + "".join(
    f'<button type="button" class="chip" data-f="{k}">{esc(v[0])}</button>' for k, v in SECTIONS.items()) + \
    '<button type="button" class="chip" data-f="wrong">Mis errores</button>'

page = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(TITLE)}</title>
<meta name="description" content="{esc(DESC)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="https://nevergiveupyes6-rgb.github.io/">
<meta property="og:url" content="https://nevergiveupyes6-rgb.github.io/">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_US">
<meta property="og:title" content="{esc(TITLE)}">
<meta property="og:description" content="{esc(DESC)}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0f4c81">
<script type="application/ld+json">{json.dumps(webpage, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(quiz, ensure_ascii=False)}</script>
<style>
:root{{--b:#0f4c81;--ok:#1b7f3b;--okb:#e6f4ea;--no:#b3261e;--nob:#fce8e6;--bg:#f6f7f9;--t:#1d1d1f;--m:#5f6368}}
*{{box-sizing:border-box}}
body{{margin:0;font:17px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--t);background:var(--bg)}}
header{{background:var(--b);color:#fff;padding:20px 16px}}
header h1{{font-size:1.35rem;margin:0 0 6px;line-height:1.3}}
header p{{margin:0;opacity:.92;font-size:.95rem}}
main{{max-width:760px;margin:0 auto;padding:12px}}
.intro,.card,.info{{background:#fff;border-radius:12px;padding:16px;margin:12px 0;box-shadow:0 1px 3px rgba(0,0,0,.08)}}
.bar{{position:sticky;top:0;z-index:5;background:var(--bg);padding:8px 0}}
.score{{display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:.95rem}}
.prog{{height:8px;background:#dde3ea;border-radius:4px;overflow:hidden;margin:6px 0}}
.prog i{{display:block;height:100%;width:0;background:var(--b);transition:width .3s}}
.chips{{display:flex;gap:6px;overflow-x:auto;padding:4px 0;-webkit-overflow-scrolling:touch}}
.chip{{flex:none;border:1px solid #c8d0da;background:#fff;border-radius:999px;padding:6px 12px;font-size:.85rem;color:var(--t)}}
.chip.on{{background:var(--b);color:#fff;border-color:var(--b)}}
.meta{{margin:0 0 6px;color:var(--m);font-size:.85rem}}
.tag{{background:#eef3f8;color:var(--b);padding:1px 8px;border-radius:999px}}
.q{{font-size:1.05rem;margin:0 0 10px;font-weight:600}}
.opts{{list-style:none;margin:0;padding:0}}
.opt{{display:flex;gap:10px;width:100%;text-align:left;font:inherit;color:inherit;background:#fff;border:1.5px solid #d5dbe3;border-radius:10px;padding:11px 12px;margin:6px 0;cursor:pointer}}
.opt b{{flex:none;width:1.4em;color:var(--b)}}
.opt.ok{{border-color:var(--ok);background:var(--okb)}}
.opt.no{{border-color:var(--no);background:var(--nob)}}
.card.done .opt{{cursor:default}}
.exp{{margin-top:10px;border-top:1px solid #eee;padding-top:8px}}
.exp summary{{color:var(--b);cursor:pointer;font-weight:600}}
.ref{{color:var(--m);font-size:.9rem}}
.btn{{font:inherit;font-size:.85rem;border:0;background:none;color:var(--b);text-decoration:underline;cursor:pointer}}
.hide{{display:none}}
footer{{max-width:760px;margin:0 auto;padding:16px;color:var(--m);font-size:.85rem}}
a{{color:var(--b)}}
table{{border-collapse:collapse;width:100%;font-size:.92rem}} td,th{{border-bottom:1px solid #eee;padding:6px 4px;text-align:left}}
</style>
</head>
<body>
<header>
<h1>Examen CSLB en español: preguntas de práctica de Ley y Negocios</h1>
<p>50 preguntas gratis con respuesta, explicación y ley citada · Sin registro · Actualizado: {UPDATED}</p>
</header>
<main>
<section class="intro">
<p>¿Vas a presentar el <strong>examen de Ley y Negocios de la CSLB</strong> (Law and Business) para tu <strong>licencia de contratista en California</strong>? La CSLB ofrece este examen en español. Aquí puedes practicar con preguntas de opción múltiple que siguen las 7 áreas del examen: licencias, finanzas, empleo, seguros y gravámenes, contratos, obras públicas y seguridad.</p>
<p>Toca una respuesta para ver al instante si es correcta. Cada pregunta trae una explicación y el artículo de la ley (por ejemplo, el Código de Negocios y Profesiones, B&amp;P Code). Útil también si te preparas para el <strong>examen de contratista general Clase B</strong>, porque casi todos los solicitantes deben aprobar Ley y Negocios además del examen de su oficio.</p>
</section>

<div class="bar">
<div class="score"><span id="sc">Respondidas: 0/50 · Correctas: 0</span><button type="button" class="btn" id="reset">Reiniciar</button></div>
<div class="prog"><i id="pg"></i></div>
<div class="chips" id="chips">{chips}</div>
</div>

<section id="quiz">
<h2 class="hide">Preguntas de práctica</h2>
{chr(10).join(cards)}
</section>

<section class="info">
<h2>¿Cómo es el examen de Ley y Negocios de la CSLB?</h2>
<p>Es un examen de opción múltiple, a libro cerrado, con cuatro opciones por pregunta y una sola respuesta correcta. Se permite calculadora (la proporciona el centro de examen). No se restan puntos por adivinar, así que conviene contestar todas las preguntas. Según la guía de estudio de la CSLB, el contenido se reparte aproximadamente así:</p>
<table>
<tr><th>Área</th><th>%</th></tr>
<tr><td>Organización del negocio y licencias</td><td>13%</td></tr>
<tr><td>Finanzas empresariales</td><td>15%</td></tr>
<tr><td>Requisitos de empleo</td><td>20%</td></tr>
<tr><td>Seguros y gravámenes</td><td>12%</td></tr>
<tr><td>Requisitos y ejecución del contrato</td><td>21%</td></tr>
<tr><td>Obras públicas</td><td>5%</td></tr>
<tr><td>Seguridad</td><td>14%</td></tr>
</table>
<h3>¿Puedo tomar el examen en español?</h3>
<p>Sí. La CSLB ofrece en español el examen de Ley y Negocios y varios exámenes de oficio (por ejemplo B, C-8, C-27, C-33, C-36, C-39). Consulta la información oficial antes de programar tu examen.</p>
<h3>¿Qué estudiar?</h3>
<p>La guía de estudio oficial y la Ley de Licencias de Contratistas (Contractors State License Law) publicada por la CSLB. Las leyes cambian cada año; verifica siempre la versión vigente.</p>
</section>
</main>
<footer>
<p><strong>Aviso:</strong> Este es un sitio independiente de práctica. No está afiliado ni respaldado por la Junta Estatal de Licencias de Contratistas de California (CSLB). Las preguntas son originales y no son preguntas reales del examen. La información es educativa y no es asesoría legal; puede haber cambios en la ley.</p>
<p>Fuentes oficiales: <a href="https://cslb.ca.gov/contractors/applicants/Examination_Study_Guides/" rel="nofollow">Guías de estudio de la CSLB</a> · <a href="https://www.cslb.ca.gov/Resources/GuidesAndPublications/2025/2025_CSLB_Law_Book.pdf" rel="nofollow">Ley de Licencias de Contratistas 2025</a></p>
</footer>
<script>
(function(){{
var KEY='cslb-ley-v1',st={{}};
try{{st=JSON.parse(localStorage.getItem(KEY))||{{}}}}catch(e){{}}
var cards=[].slice.call(document.querySelectorAll('.card')),total=cards.length;
function save(){{try{{localStorage.setItem(KEY,JSON.stringify(st))}}catch(e){{}}}}
function paint(c,pick){{
 var a=+c.dataset.a,b=c.querySelectorAll('.opt');
 c.classList.add('done');b[a].classList.add('ok');
 if(pick!==a)b[pick].classList.add('no');
 c.querySelector('details').open=true;
}}
function upd(){{
 var k=Object.keys(st),ok=0;
 k.forEach(function(id){{var c=document.getElementById(id);if(c&&+c.dataset.a===st[id])ok++}});
 document.getElementById('sc').textContent='Respondidas: '+k.length+'/'+total+' · Correctas: '+ok;
 document.getElementById('pg').style.width=(k.length/total*100)+'%';
}}
cards.forEach(function(c){{
 if(st[c.id]!==undefined)paint(c,st[c.id]);
 c.querySelectorAll('.opt').forEach(function(btn){{
  btn.addEventListener('click',function(){{
   if(c.classList.contains('done'))return;
   st[c.id]=+btn.dataset.i;save();paint(c,st[c.id]);upd();
  }});
 }});
}});
upd();
document.getElementById('chips').addEventListener('click',function(e){{
 var b=e.target.closest('.chip');if(!b)return;
 [].forEach.call(this.children,function(x){{x.classList.toggle('on',x===b)}});
 var f=b.dataset.f;
 cards.forEach(function(c){{
  var show=f==='all'||c.dataset.sec===f||(f==='wrong'&&st[c.id]!==undefined&&st[c.id]!==+c.dataset.a);
  c.classList.toggle('hide',!show);
 }});
}});
document.getElementById('reset').addEventListener('click',function(){{
 st={{}};save();
 cards.forEach(function(c){{c.classList.remove('done');c.querySelector('details').open=false;
  c.querySelectorAll('.opt').forEach(function(x){{x.classList.remove('ok','no')}})}});
 upd();window.scrollTo(0,0);
}});
}})();
</script>
</body>
</html>
'''
open(OUT_HTML, "w").write(page)

# ---------- Bilingual review MD ----------
md = [f"# CSLB 法规与商业 50 题 · 西中对照校对稿（{UPDATED}）", "",
      "> 用法：每题上面是西语原文（网页上用的就是这段），下面是中文对照，方便你核对意思。✅ 标的是正确答案。",
      "> 请校对的人只改西语部分；法条依据如有疑问也请标出来。", "",
      "## 给 Fiverr 校对者的说明（可直接复制）", "",
      "```",
      "Please proofread 50 multiple-choice practice questions in Spanish for the California CSLB",
      "'Ley y Negocios' (Law and Business) contractor exam. Audience: Spanish-speaking contractors in",
      "California (Mexican/Central American Spanish preferred, neutral US Spanish OK).",
      "Please: 1) fix grammar, spelling and accents; 2) make wording natural and clear for construction",
      "workers; 3) keep legal terms consistent with CSLB's official Spanish study guide (e.g. 'gravamen de constructor',",
      "'notificación preliminar', 'pago inicial', 'fianza', 'salarios prevalecientes'); 4) do NOT change numbers,",
      "dollar amounts, days or the correct answer; flag anything that looks legally wrong in a comment.",
      "Deliver as tracked changes or a corrected copy of this file.",
      "```", ""]
cur = None
for n, it in enumerate(items, 1):
    if it["sec"] != cur:
        cur = it["sec"]; es, zh = SECTIONS[cur]
        md += [f"## {es}（{zh}）", ""]
    md += [f"### {n}. {it['q']}", ""]
    for j, t in enumerate(it["o"]):
        md.append(f"- {LETTERS[j]}. {t}{' ✅' if j == it['a'] else ''}")
    md += ["", f"**Explicación:** {it['e']}", "", f"**Base legal:** {it['ref']}", "",
           f"> **中文：** {it['qz']}", ">"]
    for j, t in enumerate(it["oz"]):
        md.append(f"> {LETTERS[j]}. {t}{' ✅' if j == it['a'] else ''}")
    md += [">", f"> **解析：** {it['ez']}", "", "---", ""]
open(OUT_MD, "w").write("\n".join(md))

from collections import Counter
print(Counter(it["a"] for it in items))

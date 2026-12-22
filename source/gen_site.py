"""Generate the multi-page site.  Usage: python3 gen_site.py OUT_DIR REVIEW_MD"""
import json, os, random, html, sys
from questions import Q, SECTIONS
from content import SECTION_PAGES, GUIDE

OUT, REVIEW = sys.argv[1], sys.argv[2]
BASE = "https://nevergiveupyes6-rgb.github.io/"
UPDATED = "2026-12-20"
SITE = "Práctica CSLB en Español"
LET = "ABCD"
esc = html.escape
HERE = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(HERE, "tpl_css.txt")).read()
JS = open(os.path.join(HERE, "tpl_js.txt")).read()

# ---- shuffle options (same seed/logic as v1 so answers stay identical) ----
rng = random.Random(288)
items = []
for n, (sec, q, o, a, e, ref, qz, oz, ez) in enumerate(Q, 1):
    numeric = all(x.strip()[0] in "$0123456789" for x in o)
    idx = list(range(4))
    if not numeric:
        rng.shuffle(idx)
    elif rng.random() < 0.5:
        idx.reverse()
    items.append(dict(n=n, sec=sec, q=q, o=[o[i] for i in idx], a=idx.index(a), e=e, ref=ref,
                      qz=qz, oz=[oz[i] for i in idx], ez=ez))

ORDER = list(SECTIONS.keys())

def page(path, title, desc, h1, sub, body, jsonld, crumbs, quiz=False, extra_js=""):
    url = BASE + path
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in jsonld)
    crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": nm, "item": BASE + p} for i, (nm, p) in enumerate(crumbs)]}
    ld += f'<script type="application/ld+json">{json.dumps(crumb_ld, ensure_ascii=False)}</script>\n'
    nav = ""
    if len(crumbs) > 1:
        nav = '<nav class="crumb"><a href="/">Inicio</a> › ' + esc(crumbs[-1][0]) + '</nav>'
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_US">
<meta property="og:site_name" content="{SITE}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0f4c81">
{ld}<style>{CSS}</style>
</head>
<body>
<header>
<p style="margin:0 0 6px;font-size:.85rem;opacity:.85"><a href="/">{SITE}</a></p>
<h1>{esc(h1)}</h1>
<p>{sub}</p>
</header>
<main>
{nav}
{body}
</main>
<footer>
<p><strong>Aviso:</strong> Este es un sitio independiente de práctica. No está afiliado ni respaldado por la Junta Estatal de Licencias de Contratistas de California (CSLB). Las preguntas son originales y no son preguntas reales del examen. La información es educativa y no es asesoría legal; la ley y las cuotas pueden cambiar.</p>
<p><a href="/">Ley y Negocios</a> · <a href="/examen-cslb-clase-b-en-espanol/">Clase B</a> · <a href="/{GUIDE["slug"]}/">Cómo tomar el examen en español</a></p>
<p>Contamos las visitas con GoatCounter, sin cookies.</p>
<p>Fuentes oficiales: <a href="https://cslb.ca.gov/contractors/applicants/Examination_Study_Guides/" rel="nofollow">Guías de estudio de la CSLB</a> · <a href="https://www.cslb.ca.gov/Resources/GuidesAndPublications/2025/2025_CSLB_Law_Book.pdf" rel="nofollow">Ley de Licencias de Contratistas 2025</a></p>
</footer>
<script data-goatcounter="https://cslbpractica.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
{"<script>" + JS + "</script>" if quiz else ""}{"<script>" + extra_js + "</script>" if extra_js else ""}
</body>
</html>
'''

def card(it):
    opts = "\n".join(f'<li><button type="button" class="opt" data-i="{j}"><b>{LET[j]}</b><span>{esc(t)}</span></button></li>'
                     for j, t in enumerate(it["o"]))
    return f'''<article class="card" id="p{it["n"]}" data-sec="{it["sec"]}" data-a="{it["a"]}">
<p class="meta">Pregunta {it["n"]}</p>
<h3 class="q">{esc(it["q"])}</h3>
<ol class="opts">
{opts}
</ol>
<details class="exp"><summary>Ver respuesta y explicación</summary>
<p><strong>Respuesta correcta: {LET[it["a"]]}.</strong> {esc(it["e"])}</p>
<p class="ref">Base legal: {esc(it["ref"])}</p>
</details>
</article>'''

def quiz_ld(name, desc, its, path):
    return {"@context": "https://schema.org", "@type": "Quiz", "name": name, "description": desc,
            "url": BASE + path, "inLanguage": "es", "dateModified": UPDATED, "isAccessibleForFree": True,
            "about": {"@type": "Thing", "name": "Examen de Ley y Negocios (Law and Business) de la CSLB"},
            "hasPart": [{"@type": "Question", "eduQuestionType": "Multiple choice", "text": it["q"],
                         "suggestedAnswer": [{"@type": "Answer", "text": t} for j, t in enumerate(it["o"]) if j != it["a"]],
                         "acceptedAnswer": {"@type": "Answer", "text": it["o"][it["a"]],
                                            "answerExplanation": {"@type": "Comment", "text": it["e"] + " Base legal: " + it["ref"]}}}
                        for it in its]}

files = {}
pct = {"org": 13, "fin": 15, "emp": 20, "seg": 12, "con": 21, "pub": 5, "saf": 14}

# ---- section pages ----
for i, k in enumerate(ORDER):
    sp = SECTION_PAGES[k]; its = [it for it in items if it["sec"] == k]
    path = sp["slug"] + "/"
    prev_k = ORDER[i - 1] if i > 0 else None
    next_k = ORDER[i + 1] if i + 1 < len(ORDER) else None
    pn = '<div class="pn">' + (f'<a href="/{SECTION_PAGES[prev_k]["slug"]}/">‹ {esc(SECTIONS[prev_k][0])}</a>' if prev_k else '<span></span>') + \
         (f'<a href="/{SECTION_PAGES[next_k]["slug"]}/">{esc(SECTIONS[next_k][0])} ›</a>' if next_k else f'<a href="/{GUIDE["slug"]}/">Cómo tomar el examen ›</a>') + '</div>'
    body = f'''<section class="intro">
<p>{sp["intro"]}</p>
<h2>Lo que más se pregunta</h2>
<ul class="keys">{"".join(f"<li>{p}</li>" for p in sp["points"])}</ul>
<p>Abajo tienes {len(its)} preguntas de práctica de esta área. Toca una respuesta para ver si es correcta y leer la explicación.</p>
</section>
<div class="bar">
<div class="score"><span id="sc">Respondidas: 0/{len(its)} · Correctas: 0</span><button type="button" class="btn" id="reset">Reiniciar</button></div>
<div class="prog"><i id="pg"></i></div>
<div class="chips" id="chips"><button type="button" class="chip on" data-f="all">Todas</button><button type="button" class="chip" data-f="wrong">Mis errores</button></div>
</div>
<section id="quiz">
<h2>Preguntas de práctica: {esc(sp["h1"])}</h2>
{chr(10).join(card(it) for it in its)}
</section>
{pn}'''
    files[path] = page(path, sp["title"], sp["desc"], sp["h1"],
                       f"Examen de Ley y Negocios de la CSLB · {len(its)} preguntas en español · aprox. {pct[k]}% del examen",
                       body, [quiz_ld("Preguntas de práctica CSLB: " + sp["h1"], sp["desc"], its, path)],
                       [("Inicio", ""), (sp["h1"], path)], quiz=True)

# ---- guide ----
gp = GUIDE["slug"] + "/"
art = {"@context": "https://schema.org", "@type": "Article", "headline": GUIDE["h1"], "description": GUIDE["desc"],
       "inLanguage": "es", "dateModified": UPDATED, "url": BASE + gp}
files[gp] = page(gp, GUIDE["title"], GUIDE["desc"], GUIDE["h1"], "Requisitos, solicitud, PSI y qué hacer después de aprobar",
                 f'<section class="info">{GUIDE["body"]}<p><a class="cta" href="/">Practicar las preguntas por área</a></p></section>',
                 [art], [("Inicio", ""), (GUIDE["h1"], gp)])

# ---- mock exam ----
SIM = "simulacro-examen-cslb-ley-y-negocios"
SIM_N = 40
sim_data = [{"s": it["sec"], "q": it["q"], "o": it["o"], "a": it["a"], "e": it["e"], "r": it["ref"]} for it in items]
sec_names = {k: SECTIONS[k][0] for k in ORDER}
SIM_JS = "var QS=" + json.dumps(sim_data, ensure_ascii=False).replace("</", "<\\/") + ",SN=" + json.dumps(sec_names, ensure_ascii=False) + ",N=" + str(SIM_N) + ";" + open(os.path.join(HERE, "tpl_sim.txt")).read()
sim_body = f'''<section class="intro">
<p>Este <strong>simulacro del examen de Ley y Negocios de la CSLB en español</strong> toma {SIM_N} preguntas al azar de nuestro banco de {len(items)} preguntas, de las 7 áreas del examen. A diferencia de las páginas de práctica, aquí no ves la respuesta hasta el final: contestas todo, tocas «Terminar y calificar» y ves tu puntaje, tu resultado por área y la explicación de cada pregunta.</p>
<ul class="keys"><li>{SIM_N} preguntas de opción múltiple, una sola respuesta correcta.</li><li>El reloj solo mide cuánto tardas; no se cierra el examen.</li><li>Cada vez que empiezas, salen otras preguntas en otro orden.</li><li>El puntaje es solo de práctica. No equivale al puntaje oficial de la CSLB.</li></ul>
<p><button type="button" class="cta" id="simgo" style="border:0;cursor:pointer;font-size:1rem">Empezar simulacro</button></p>
</section>
<div class="bar" id="simbar" hidden><div class="score"><span id="simsc">Respondidas: 0/{SIM_N}</span><span id="simt">00:00</span></div><div class="prog"><i id="simpg"></i></div></div>
<section id="sim"></section>
<div id="simres"></div>
<section class="info"><h2>Después del simulacro</h2><p>Repasa el área donde sacaste menos: </p><ul>{"".join(f'<li><a href="/{SECTION_PAGES[k]["slug"]}/">{esc(SECTIONS[k][0])}</a> ({pct[k]}% del examen)</li>' for k in ORDER)}</ul><p>¿Aún no te inscribes? Lee <a href="/{GUIDE["slug"]}/">cómo tomar el examen de la CSLB en español</a>.</p></section>'''
sim_desc = f"Simulacro gratis del examen de Ley y Negocios de la CSLB en español: {SIM_N} preguntas al azar con reloj, calificación por área y explicación de cada respuesta."
files[SIM + "/"] = page(SIM + "/", f"Simulacro examen CSLB en español: {SIM_N} preguntas de Ley y Negocios con tiempo",
                        sim_desc, "Simulacro del examen de Ley y Negocios CSLB",
                        f"{SIM_N} preguntas al azar · con reloj · calificación al final · gratis",
                        sim_body, [{"@context": "https://schema.org", "@type": "WebPage", "name": "Simulacro del examen de Ley y Negocios CSLB en español",
                                    "description": sim_desc, "url": BASE + SIM + "/", "inLanguage": "es", "dateModified": UPDATED}],
                        [("Inicio", ""), ("Simulacro de examen", SIM + "/")], extra_js=SIM_JS)

# ---- guide articles ----
from content_guides import GUIDES
guide_links = [(GUIDE["slug"], GUIDE["h1"])] + [(x["slug"], x["h1"]) for x in GUIDES]
def guide_nav(cur):
    return '<section class="info"><h2>Más guías</h2><ul>' + "".join(
        f'<li><a href="/{sl}/">{esc(h)}</a></li>' for sl, h in guide_links if sl != cur) + '</ul></section>'
for x in GUIDES:
    p = x["slug"] + "/"
    art_ld = {"@context": "https://schema.org", "@type": "Article", "headline": x["h1"], "description": x["desc"],
              "inLanguage": "es", "dateModified": UPDATED, "url": BASE + p}
    fq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in x["faq"]]}
    body = (f'<section class="info">{x["body"]}</section>'
            '<section class="info"><h2>Preguntas frecuentes</h2>' +
            "".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in x["faq"]) +
            '</section><section class="info"><h2>Fuentes</h2><ul>' +
            "".join(f'<li><a href="{u}" rel="nofollow">{esc(n)}</a></li>' for n, u in x["sources"]) +
            '</ul></section>' + guide_nav(x["slug"]) +
            f'<p style="text-align:center;margin:20px 0"><a class="cta big" href="/{SIM}/">Practicar con el simulacro gratis</a></p>')
    files[p] = page(p, x["title"], x["desc"], x["h1"], x["sub"], body, [art_ld, fq_ld], [("Inicio", ""), (x["h1"], p)])
# add guide links to the original guide page
files[gp] = files[gp].replace('<p><a class="cta" href="/">Practicar las preguntas por área</a></p></section>',
                              '<p><a class="cta" href="/">Practicar las preguntas por área</a></p></section>' + guide_nav(GUIDE["slug"]), 1)

# ---- Clase B ----
from gen_b import build_b, SIM_B
b_items, B_HUB = build_b(globals())

# ---- hub ----
hub_links = "".join(
    f'<a href="/{SECTION_PAGES[k]["slug"]}/"><b>{esc(SECTIONS[k][0])}</b><span>{sum(1 for it in items if it["sec"]==k)} preguntas · aprox. {pct[k]}% del examen</span></a>'
    for k in ORDER)
# daily sample: first question of each area
daily = [next(it for it in items if it["sec"] == k) for k in ORDER]
daily_js = "var DQ=" + json.dumps([{"q": it["q"], "o": it["o"], "a": it["a"], "e": it["e"], "r": it["ref"], "s": SECTIONS[it["sec"]][0], "u": SECTION_PAGES[it["sec"]]["slug"]} for it in daily], ensure_ascii=False).replace("</", "<\\/") + ";" + open(os.path.join(HERE, "tpl_daily.txt")).read()
faq = [
 ("¿Puedo tomar el examen de la CSLB en español?", "Sí. La CSLB ofrece en español el examen de Ley y Negocios y varios exámenes de oficio. Lo pides en tu solicitud y lo programas con PSI."),
 ("¿Cuántas preguntas tiene el examen de Ley y Negocios?", "Es de opción múltiple, con cuatro opciones y una sola respuesta correcta. El número exacto de preguntas y el tiempo vienen en el aviso de examen que te manda la CSLB; revísalo antes de tu cita."),
 ("¿Estas preguntas son las del examen real?", "No. Son preguntas originales escritas a partir de la guía de estudio y la Ley de Licencias de Contratistas. Sirven para practicar los mismos temas."),
 ("¿Tengo que registrarme o pagar?", "No. Todo es gratis y no pide cuenta. Tu progreso se guarda en tu teléfono."),
 ("¿Qué pasa si repruebo?", "Debes esperar 21 días para volver a intentarlo, y tienes 18 meses desde la aprobación de tu solicitud para aprobar los exámenes. Mira los detalles en la guía de cómo tomar el examen."),
]
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
SIM_PATH = SIM
hub_body = f'''<section class="hero">
<a class="cta big" href="/{SIM}/">Empezar simulacro de {SIM_N} preguntas</a>
<a class="cta big alt" href="#areas">Practicar por área</a>
<a class="cta big alt" href="/{GUIDE["slug"]}/">Cómo inscribirme al examen</a>
</section>
<nav class="hub"><a href="/{B_HUB}" style="border:1.5px solid #0f4c81"><b>Nuevo: examen Clase B (Contratista General) en español</b><span>{len(b_items)} preguntas por área · simulacro con reloj</span></a></nav>
<div class="stats"><div><b>{len(items)}</b><span>preguntas</span></div><div><b>7</b><span>áreas del examen</span></div><div><b>100%</b><span>en español</span></div><div><b>Gratis</b><span>sin registro</span></div></div>
<section class="card" id="daily"><p class="meta">Pregunta del día · <span id="dsec"></span></p><h3 class="q" id="dq"></h3><ol class="opts" id="dopts"></ol><div id="dexp"></div></section>
<section class="intro">
<p>¿Vas a presentar el <strong>examen de Ley y Negocios de la CSLB</strong> (Law and Business) para tu <strong>licencia de contratista en California</strong>? La CSLB ofrece este examen en español. Aquí tienes {len(items)} preguntas de práctica gratis, organizadas por las 7 áreas del examen, cada una con su explicación y el artículo de la ley.</p>
<p>Casi todos los solicitantes deben aprobar Ley y Negocios además del examen de su oficio, por eso también te sirve si te preparas para el <strong>examen de contratista general Clase B</strong>.</p>
</section>
<h2 id="areas">Practica por área del examen</h2>
<nav class="hub">{hub_links}
</nav>
<h2 id="guias">Guías para sacar tu licencia</h2>
<nav class="hub">{"".join(f'<a href="/{sl}/"><b>{esc(h)}</b></a>' for sl, h in guide_links)}</nav>
<section class="info">
<h2>Cómo funciona</h2>
<ol class="steps"><li><b>Elige un área.</b> Empieza por la que más pesa: contratos (21%) y empleo (20%).</li><li><b>Contesta y lee la explicación.</b> Cada respuesta trae el artículo de la ley. Tus errores se guardan en «Mis errores».</li><li><b>Haz el simulacro.</b> {SIM_N} preguntas al azar con reloj, para ver cómo vas antes del examen real.</li></ol>
</section>
<section class="info">
<h2>¿Cómo es el examen de Ley y Negocios de la CSLB?</h2>
<p>Es un examen de opción múltiple, a libro cerrado, con cuatro opciones por pregunta y una sola respuesta correcta. Se permite calculadora (la proporciona el centro de examen). No se restan puntos por adivinar, así que conviene contestar todas las preguntas. Según la guía de estudio de la CSLB, el contenido se reparte aproximadamente así:</p>
<table><tr><th>Área</th><th>%</th></tr>
{"".join(f'<tr><td><a href="/{SECTION_PAGES[k]["slug"]}/">{esc(SECTIONS[k][0])}</a></td><td>{pct[k]}%</td></tr>' for k in ORDER)}
</table>
<h3>¿Qué estudiar?</h3>
<p>La guía de estudio oficial en español y la Ley de Licencias de Contratistas publicada por la CSLB. Las leyes cambian cada año; verifica siempre la versión vigente.</p>
</section>
<section class="info">
<h2>Preguntas frecuentes</h2>
{"".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)}
</section>
<p style="text-align:center;margin:20px 0"><a class="cta big" href="/{SIM}/">Hacer el simulacro ahora</a></p>'''
site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": BASE, "inLanguage": "es"}
wp_ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Examen CSLB en español: preguntas de práctica de Ley y Negocios",
         "url": BASE, "inLanguage": "es", "dateModified": UPDATED,
         "keywords": "examen CSLB en español, examen de ley y negocios CSLB, licencia de contratista California examen, examen contratista general clase B práctica"}
files[""] = page("", f"Examen CSLB en español: {len(items)} preguntas de práctica de Ley y Negocios (gratis)",
                 f"Practica gratis para el examen de Ley y Negocios de la CSLB en español: {len(items)} preguntas por área y un simulacro con tiempo, con respuesta, explicación y ley citada. Prepárate para tu licencia de contratista en California.",
                 "Examen CSLB en español: preguntas de práctica de Ley y Negocios",
                 f"{len(items)} preguntas gratis por área, con explicación y ley citada · Sin registro · Actualizado: {UPDATED}",
                 hub_body, [site_ld, wp_ld, faq_ld], [("Inicio", "")], extra_js=daily_js)

for path, txt in files.items():
    d = os.path.join(OUT, path); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(txt)

sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
sm += [f'  <url><loc>{BASE}{p}</loc><lastmod>{UPDATED}</lastmod></url>' for p in files]
sm.append('</urlset>')
open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")

# Chinese review summary of new page content
md = [f"# 网站页面中文说明（{UPDATED}）", "", "每个页面是什么、讲了什么。西语原文在网站上，这里是中文概要，方便核对。", ""]
md += ["## 首页 /", "", "导航页：考试简介、7 个考区链接（附题数和占比）、报名指南链接、考试形式说明。", ""]
for k in ORDER:
    sp = SECTION_PAGES[k]
    md += [f"## {SECTIONS[k][1]} /{sp['slug']}/", "", sp["zh"], ""]
md += [f"## 模拟考试 /{SIM}/", "", f"从 {len(items)} 题里随机抽 {SIM_N} 题，计时，做完统一评分，显示总分、各考区得分和每题解析。注明分数仅供练习，不等于官方分数。", ""]
md += [f"## 指南 /{x['slug']}/" + "\n\n" + x["zh"] + "\n" for x in GUIDES]
md += [f"## 报名指南 /{GUIDE['slug']}/", "", GUIDE["zh"], ""]
from content_b import SECTION_PAGES_B, HUB_B
from questions_b import SECTIONS_B
md += [f"## B 类专区首页 /{B_HUB}", "", HUB_B["zh"], "", f"## B 类模拟考 /{SIM_B}", "", "从 B 类题库随机抽 25 题，计时，最后评分。", ""]
for k, sp in SECTION_PAGES_B.items():
    md += [f"## B 类 · {SECTIONS_B[k][1]} /clase-b/{sp['slug']}/", "", sp["zh"], ""]
open(REVIEW, "w").write("\n".join(md))
# bilingual question file for Clase B
L = "ABCD"
bm = ["# B 类题库西中对照", "", "正确答案以网站上的字母为准。", ""]
for it in b_items:
    bm += [f"## 第 {it['n']} 题 · {SECTIONS_B[it['sec']][1]}", "", f"**西语**：{it['q']}", ""]
    bm += [f"- {L[j]}. {o}" for j, o in enumerate(it['o'])]
    bm += ["", f"**中文**：{it['qz']}", ""]
    bm += [f"- {L[j]}. {o}" for j, o in enumerate(it['oz'])]
    bm += ["", f"**答案**：{L[it['a']]}　**出处**：{it['ref']}", "", f"**解析**：{it['ez']}", ""]
open(os.path.join(os.path.dirname(os.path.abspath(REVIEW)), "B类题库西中对照.md"), "w").write("\n".join(bm))
print(len(files), "pages")

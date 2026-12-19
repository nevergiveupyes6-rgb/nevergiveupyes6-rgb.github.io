"""Clase B pages. Called from gen_site.py with its globals (page, quiz_ld, esc, files, ...)."""
import json, os, random
from questions_b import QB, SECTIONS_B
from content_b import HUB_B, SECTION_PAGES_B, PCT_B

PRE = "clase-b/"
SIM_B = PRE + "simulacro/"
SIM_B_N = 25


def is_num(o):
    return all(x.strip()[0] in "$0123456789½" for x in o)


def build_b(g):
    page, quiz_ld, esc, files, HERE, BASE, UPDATED, LET = (g[k] for k in
        ("page", "quiz_ld", "esc", "files", "HERE", "BASE", "UPDATED", "LET"))
    rng = random.Random(3098)
    items = []
    for n, (sec, q, o, a, e, ref, qz, oz, ez) in enumerate(QB, 1):
        idx = list(range(4))
        if not is_num(o):
            rng.shuffle(idx)
        elif rng.random() < 0.5:
            idx.reverse()
        items.append(dict(n=n, sec=sec, q=q, o=[o[i] for i in idx], a=idx.index(a), e=e, ref=ref,
                          qz=qz, oz=[oz[i] for i in idx], ez=ez))
    order = list(SECTIONS_B.keys())
    hub = HUB_B["slug"] + "/"

    def card(it):
        opts = "\n".join(f'<li><button type="button" class="opt" data-i="{j}"><b>{LET[j]}</b><span>{esc(t)}</span></button></li>'
                         for j, t in enumerate(it["o"]))
        return f'''<article class="card" id="b{it["n"]}" data-sec="{it["sec"]}" data-a="{it["a"]}">
<p class="meta">Pregunta {it["n"]} · Clase B</p>
<h3 class="q">{esc(it["q"])}</h3>
<ol class="opts">
{opts}
</ol>
<details class="exp"><summary>Ver respuesta y explicación</summary>
<p><strong>Respuesta correcta: {LET[it["a"]]}.</strong> {esc(it["e"])}</p>
<p class="ref">Base: {esc(it["ref"])}</p>
</details>
</article>'''

    back = f'<p><a href="/{hub}">‹ Examen Clase B: todas las áreas</a></p>'
    for i, k in enumerate(order):
        sp = SECTION_PAGES_B[k]; its = [it for it in items if it["sec"] == k]
        path = PRE + sp["slug"] + "/"
        nk = order[i + 1] if i + 1 < len(order) else None
        nxt = (f'<a href="/{PRE}{SECTION_PAGES_B[nk]["slug"]}/">{esc(SECTIONS_B[nk][0])} ›</a>' if nk
               else f'<a href="/{SIM_B}">Simulacro Clase B ›</a>')
        body = f'''{back}<section class="intro">
<p>{sp["intro"]}</p>
<h2>Lo que más se pregunta</h2>
<ul class="keys">{"".join(f"<li>{esc(p)}</li>" for p in sp["points"])}</ul>
<p>Abajo tienes {len(its)} preguntas de práctica. Toca una respuesta para ver si es correcta y leer la explicación.</p>
</section>
<div class="bar">
<div class="score"><span id="sc">Respondidas: 0/{len(its)} · Correctas: 0</span><button type="button" class="btn" id="reset">Reiniciar</button></div>
<div class="prog"><i id="pg"></i></div>
<div class="chips" id="chips"><button type="button" class="chip on" data-f="all">Todas</button><button type="button" class="chip" data-f="wrong">Mis errores</button></div>
</div>
<section id="quiz">
<h2>Preguntas de práctica Clase B: {esc(sp["h1"])}</h2>
{chr(10).join(card(it) for it in its)}
</section>
<div class="pn"><a href="/{hub}">‹ Clase B</a>{nxt}</div>'''
        files[path] = page(path, sp["title"], sp["desc"], sp["h1"] + " (Clase B)",
                           f"Examen de Contratista General (B) de la CSLB · {len(its)} preguntas en español · aprox. {PCT_B[k]}% del examen",
                           body, [quiz_ld("Preguntas de práctica CSLB Clase B: " + sp["h1"], sp["desc"], its, path)],
                           [("Inicio", ""), ("Clase B: " + sp["h1"], path)], quiz=True)

    # mock exam
    data = [{"s": it["sec"], "q": it["q"], "o": it["o"], "a": it["a"], "e": it["e"], "r": it["ref"]} for it in items]
    js = ("var QS=" + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ",SN=" +
          json.dumps({k: SECTIONS_B[k][0] for k in order}, ensure_ascii=False) + ",N=" + str(SIM_B_N) + ";" +
          open(os.path.join(HERE, "tpl_sim.txt")).read())
    sim_desc = f"Simulacro gratis del examen de Contratista General Clase B de la CSLB en español: {SIM_B_N} preguntas al azar con reloj y calificación por área."
    sim_body = f'''{back}<section class="intro">
<p>Este <strong>simulacro del examen Clase B de la CSLB en español</strong> toma {SIM_B_N} preguntas al azar de nuestro banco de {len(items)} preguntas de las 5 áreas del examen de Contratista General. Contestas todo, tocas «Terminar y calificar» y ves tu puntaje, tu resultado por área y la explicación de cada pregunta.</p>
<ul class="keys"><li>{SIM_B_N} preguntas de opción múltiple, una sola respuesta correcta.</li><li>El reloj solo mide cuánto tardas.</li><li>Cada vez salen otras preguntas en otro orden.</li><li>El puntaje es solo de práctica. No equivale al puntaje oficial de la CSLB.</li></ul>
<p><button type="button" class="cta" id="simgo" style="border:0;cursor:pointer;font-size:1rem">Empezar simulacro</button></p>
</section>
<div class="bar" id="simbar" hidden><div class="score"><span id="simsc">Respondidas: 0/{SIM_B_N}</span><span id="simt">00:00</span></div><div class="prog"><i id="simpg"></i></div></div>
<section id="sim"></section>
<div id="simres"></div>
<section class="info"><h2>Repasa por área</h2><ul>{"".join(f'<li><a href="/{PRE}{SECTION_PAGES_B[k]["slug"]}/">{esc(SECTIONS_B[k][0])}</a> ({PCT_B[k]}% del examen)</li>' for k in order)}</ul><p>¿También te toca Ley y Negocios? <a href="/">Practica aquí</a>.</p></section>'''
    files[SIM_B] = page(SIM_B, f"Simulacro examen CSLB Clase B en español: {SIM_B_N} preguntas con tiempo",
                        sim_desc, "Simulacro del examen Clase B (Contratista General)",
                        f"{SIM_B_N} preguntas al azar · con reloj · calificación al final · gratis", sim_body,
                        [{"@context": "https://schema.org", "@type": "WebPage", "name": "Simulacro del examen Clase B de la CSLB en español",
                          "description": sim_desc, "url": BASE + SIM_B, "inLanguage": "es", "dateModified": UPDATED}],
                        [("Inicio", ""), ("Simulacro Clase B", SIM_B)], extra_js=js)

    # B hub
    links = "".join(
        f'<a href="/{PRE}{SECTION_PAGES_B[k]["slug"]}/"><b>{esc(SECTIONS_B[k][0])}</b><span>{sum(1 for it in items if it["sec"]==k)} preguntas · aprox. {PCT_B[k]}% del examen</span></a>'
        for k in order)
    hub_body = f'''<section class="hero">
<a class="cta big" href="/{SIM_B}">Empezar simulacro Clase B ({SIM_B_N} preguntas)</a>
<a class="cta big alt" href="#areas">Practicar por área</a>
</section>
<section class="intro">
<p>La licencia <strong>Clase B, Contratista General de Construcción</strong>, es una de las más comunes en California. Para obtenerla se aprueban dos exámenes: el de <a href="/">Ley y Negocios</a> y el examen de oficio Clase B. La CSLB ofrece los dos en español.</p>
<p>Aquí tienes {len(items)} preguntas de práctica gratis del examen de oficio Clase B, organizadas por las 5 áreas de la guía de estudio oficial. Cada una trae explicación y la sección del código en que se basa.</p>
</section>
<h2 id="areas">Practica por área del examen Clase B</h2>
<nav class="hub">{links}</nav>
<section class="info">
<h2>¿Cómo es el examen Clase B?</h2>
<p>Es de opción múltiple, a libro cerrado, con cuatro opciones y una sola respuesta correcta. Para algunas preguntas se da calculadora. Según la guía de estudio de la CSLB, el contenido se reparte así:</p>
<table><tr><th>Área</th><th>%</th></tr>
{"".join(f'<tr><td><a href="/{PRE}{SECTION_PAGES_B[k]["slug"]}/">{esc(SECTIONS_B[k][0])}</a></td><td>{PCT_B[k]}%</td></tr>' for k in order)}
</table>
<h3>¿Qué estudiar?</h3>
<p>La guía de estudio en español de la CSLB recomienda, entre otros: el Código Residencial de California (CRC), el Código de Construcción (CBC), los códigos de Plomería (CPC), Mecánico (CMC), Eléctrico (CEC) y de Energía, y las Órdenes de Seguridad de Construcción de Cal/OSHA. Las preguntas de este sitio son originales y no son preguntas reales del examen.</p>
<p><a href="/{g["GUIDE"]["slug"]}/">Cómo tomar el examen de la CSLB en español</a></p>
</section>'''
    files[hub] = page(hub, HUB_B["title"], HUB_B["desc"], HUB_B["h1"],
                      f"{len(items)} preguntas gratis por área, con explicación y código citado · Sin registro · Actualizado: {UPDATED}",
                      hub_body, [{"@context": "https://schema.org", "@type": "WebPage", "name": HUB_B["h1"], "description": HUB_B["desc"],
                                  "url": BASE + hub, "inLanguage": "es", "dateModified": UPDATED}],
                      [("Inicio", ""), ("Examen Clase B", hub)])
    return items, hub

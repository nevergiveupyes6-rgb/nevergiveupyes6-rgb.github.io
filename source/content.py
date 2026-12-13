# Page content for section pages and the guide (Spanish), plus a Chinese summary for review.
# Each section: slug, title (H1), meta description, intro paragraphs (HTML), key points (list of HTML strings), zh summary
SECTION_PAGES = {
"org": dict(
 slug="organizacion-del-negocio-y-licencias",
 title="Organización del negocio y licencias: preguntas de práctica CSLB en español",
 h1="Organización del negocio y licencias",
 desc="Preguntas de práctica en español sobre licencias de contratista en California: experiencia requerida, fianzas, trabajo menor, clasificación B y sanciones por contratar sin licencia.",
 intro="Esta área vale aproximadamente el <strong>13%</strong> del examen de Ley y Negocios de la CSLB. Pregunta por quién necesita licencia, cómo se obtiene y se mantiene, qué datos deben aparecer en la publicidad y qué pasa si alguien trabaja sin licencia.",
 points=[
  "<strong>Experiencia:</strong> 4 años a nivel de oficial, capataz, supervisor o contratista dentro de los últimos 10 años (B&amp;P §7068; 16 CCR §825).",
  "<strong>Fianza de contratista:</strong> $25,000 (B&amp;P §7071.6). Las LLC necesitan además una fianza de $100,000 para empleados y un seguro de responsabilidad de al menos $1,000,000.",
  "<strong>Trabajo menor:</strong> desde 2025 no se requiere licencia si el precio total es menor de $1,000 y el trabajo no necesita permiso de construcción (B&amp;P §7048).",
  "<strong>Cambios:</strong> avisar al registrador dentro de 90 días de cualquier cambio de dirección, nombre o personal (B&amp;P §7083).",
  "<strong>Publicidad:</strong> el número de licencia debe aparecer en anuncios, ofertas y contratos (B&amp;P §7030.5).",
  "<strong>Clase B:</strong> puede tomar contratos de estructura o carpintería; para otro oficio único necesita esa clasificación o subcontratarlo (B&amp;P §7057).",
  "<strong>Sin licencia:</strong> es un delito menor; en la primera condena, multa de hasta $5,000 y/o hasta 6 meses de cárcel (B&amp;P §7028).",
 ],
 zh="企业组织与执照（约占 13%）：经验要求、$25,000 保证金、$1,000 以下小额工程豁免、90 天内报备变更、广告须印执照号、B 类总包的接单范围、无照承包的处罚。"),
"fin": dict(
 slug="finanzas-empresariales",
 title="Finanzas empresariales: preguntas de práctica del examen CSLB en español",
 h1="Finanzas empresariales",
 desc="Practica las preguntas de finanzas del examen de Ley y Negocios de la CSLB en español: razón corriente, capital de trabajo, margen vs. recargo, punto de equilibrio e impuestos.",
 intro="Las finanzas son cerca del <strong>15%</strong> del examen y muchas preguntas requieren cálculos sencillos (el centro de examen proporciona calculadora). Lo más importante es no confundir <em>margen</em> con <em>recargo</em> y saber leer un balance general.",
 points=[
  "<strong>Razón corriente</strong> = activos corrientes ÷ pasivos corrientes.",
  "<strong>Capital de trabajo</strong> = activos corrientes − pasivos corrientes.",
  "<strong>Recargo (markup)</strong> se calcula sobre el costo; <strong>margen</strong> se calcula sobre el precio de venta. Precio con margen deseado = costo ÷ (1 − margen).",
  "<strong>Punto de equilibrio</strong> = gastos generales fijos ÷ porcentaje de margen bruto.",
  "<strong>Gastos generales (overhead)</strong>: renta de oficina, seguros generales, sueldos administrativos. <strong>Costos directos</strong>: materiales, mano de obra y equipo de una obra concreta.",
  "<strong>Método de acumulación</strong>: los ingresos se registran cuando se ganan, no cuando se cobran.",
  "<strong>Impuesto sobre la venta</strong>: el contratista suele ser el consumidor de los materiales que instala en un inmueble (CDTFA Reg. 1521).",
 ],
 zh="企业财务（约占 15%）：流动比率、营运资金、成本加成 vs 毛利率、盈亏平衡点、管理费用 vs 直接成本、权责发生制、材料销售税。"),
"emp": dict(
 slug="requisitos-de-empleo",
 title="Requisitos de empleo: preguntas de práctica CSLB en español (nómina y empleados)",
 h1="Requisitos de empleo",
 desc="Preguntas de práctica en español sobre empleados y nómina para el examen CSLB: pago final, horas extra, formulario I-9, DE 34, SDI y la prueba ABC.",
 intro="Es el área con más peso después de contratos: alrededor del <strong>20%</strong> del examen. Cubre contratación, nómina, retenciones, registros y la diferencia entre empleado y contratista independiente.",
 points=[
  "<strong>Despido:</strong> los salarios se pagan de inmediato (Labor Code §201). <strong>Renuncia sin aviso:</strong> dentro de 72 horas (§202).",
  "<strong>Horas extra:</strong> tiempo y medio después de 8 horas al día; doble después de 12 (Labor Code §510).",
  "<strong>Nuevo empleado:</strong> reportarlo al EDD (DE 34) dentro de 20 días; completar la Sección 2 del I-9 en 3 días hábiles.",
  "<strong>Retenciones:</strong> el SDI se descuenta al empleado; el UI y el ETT los paga el empleador.",
  "<strong>Registros de nómina:</strong> conservarlos al menos 3 años (Labor Code §1174).",
  "<strong>Talón de pago:</strong> con cada pago, una declaración detallada de horas, tarifas y deducciones (Labor Code §226).",
  "<strong>Prueba ABC:</strong> se presume que el trabajador es empleado salvo que se cumplan las tres condiciones (Labor Code §2775).",
 ],
 zh="雇佣要求（约占 20%）：解雇/辞职的最后工资期限、加班费、新员工报告和 I-9、SDI/UI/ETT 谁出、工资记录保存 3 年、工资单、ABC 测试。"),
"seg": dict(
 slug="seguros-y-gravamenes",
 title="Seguros y gravámenes de constructor: preguntas de práctica CSLB en español",
 h1="Seguros y gravámenes",
 desc="Practica en español las preguntas de compensación de trabajadores, seguro CGL y gravámenes de constructor (mechanics lien) del examen de Ley y Negocios de la CSLB.",
 intro="Esta área representa cerca del <strong>12%</strong> del examen. Incluye el seguro de compensación de trabajadores, el seguro de responsabilidad general y los plazos del gravamen de constructor (mechanics lien), que son preguntas muy frecuentes.",
 points=[
  "<strong>Compensación de trabajadores:</strong> obligatoria si hay empleados; C-8, C-20, C-22, C-39 y D-49 la necesitan siempre (B&amp;P §7125).",
  "<strong>Póliza vencida:</strong> la licencia se suspende automáticamente (B&amp;P §7125.2).",
  "<strong>CGL:</strong> cubre daños a terceros, no lesiones de empleados ni el propio trabajo defectuoso.",
  "<strong>Notificación preliminar:</strong> dentro de 20 días desde que se empieza a proporcionar trabajo o materiales (Civil Code §8204).",
  "<strong>Registrar el gravamen:</strong> 90 días después de terminar la obra si no hay notificación de finalización; si la hay, 60 días para el contratista principal y 30 para los demás (Civil Code §§8412, 8414).",
  "<strong>Ejecutar el gravamen:</strong> demanda dentro de 90 días después de registrarlo (Civil Code §8460).",
 ],
 zh="保险与留置权（约占 12%）：工伤保险（5 个类别无论有无员工都要买）、保单失效自动暂停执照、CGL 保什么、初步通知 20 天、登记留置权 90/60/30 天、起诉执行 90 天。"),
"con": dict(
 slug="contratos-y-ejecucion",
 title="Contratos de mejoras para el hogar: preguntas de práctica CSLB en español",
 h1="Requisitos y ejecución del contrato",
 desc="Preguntas de práctica en español sobre contratos del examen CSLB: pago inicial máximo, derecho a cancelar, contratos de servicio y reparación, órdenes de cambio y pagos a subcontratistas.",
 intro="Es el área más grande del examen: cerca del <strong>21%</strong>. La mayoría de las preguntas tratan de los contratos de mejoras para el hogar: cuánto se puede cobrar por adelantado, cuándo puede cancelar el cliente y cómo se manejan los cambios y los pagos.",
 points=[
  "<strong>Pago inicial:</strong> no más de $1,000 o el 10% del precio, lo que sea menor (B&amp;P §7159).",
  "<strong>Pagos parciales:</strong> nunca por encima del valor del trabajo hecho o los materiales entregados.",
  "<strong>Derecho a cancelar:</strong> 3 días hábiles; 5 días hábiles si el comprador tiene 65 años o más.",
  "<strong>Servicio y reparación:</strong> contratos de $750 o menos que el cliente solicitó (B&amp;P §7159.10).",
  "<strong>Órdenes de cambio:</strong> por escrito y firmadas antes de hacer el trabajo extra.",
  "<strong>Pago a subcontratistas:</strong> dentro de 7 días después de recibir cada pago parcial (B&amp;P §7108.5).",
  "<strong>Sin licencia no se puede cobrar en corte</strong> (B&amp;P §7031). Plazo de la CSLB para acusar: 4 años, o 10 para defectos estructurales latentes (B&amp;P §7091).",
 ],
 zh="合同要求与履行（约占 21%）：订金上限、进度款、取消权 3/5 天、$750 维修合同、变更单、7 天内付分包、无照不能起诉、CSLB 追诉期 4/10 年、出借执照。"),
"pub": dict(
 slug="obras-publicas",
 title="Obras públicas y salarios prevalecientes: preguntas de práctica CSLB en español",
 h1="Obras públicas",
 desc="Preguntas de práctica en español sobre obras públicas para el examen CSLB: registro con el DIR, nóminas certificadas, salarios prevalecientes y fianzas de pago.",
 intro="Las obras públicas son solo alrededor del <strong>5%</strong> del examen, pero las reglas son muy concretas y fáciles de memorizar: registro, salarios prevalecientes, nóminas certificadas y fianzas.",
 points=[
  "<strong>Registro con el DIR:</strong> obligatorio para ofertar o trabajar en obras públicas (Labor Code §1725.5).",
  "<strong>Salarios prevalecientes:</strong> se pagan a los trabajadores en obras públicas.",
  "<strong>Nóminas certificadas:</strong> registro semanal de cada trabajador, con clasificación, horas y salario (Labor Code §1776).",
  "<strong>Fianza de pago:</strong> en contratos de más de $25,000, por el 100% del precio (Civil Code §9550). No se pueden poner gravámenes sobre propiedad pública.",
 ],
 zh="公共工程（约占 5%）：DIR 注册、现行工资、经认证工资单、超过 $25,000 的合同要 100% 付款保证金。"),
"saf": dict(
 slug="seguridad-cal-osha",
 title="Seguridad y Cal/OSHA: preguntas de práctica del examen CSLB en español",
 h1="Seguridad",
 desc="Practica en español las preguntas de seguridad del examen CSLB: IIPP, reuniones de seguridad, reportes a Cal/OSHA, zanjas, 811/DigAlert y prevención del calor.",
 intro="Seguridad vale cerca del <strong>14%</strong> del examen. Las preguntas se basan en las reglas de Cal/OSHA para la construcción: programas escritos, capacitación, reportes de accidentes y trabajos de alto riesgo como excavaciones.",
 points=[
  "<strong>IIPP:</strong> todo empleador necesita un Programa de Prevención de Lesiones y Enfermedades por escrito (8 CCR §3203).",
  "<strong>Reuniones de seguridad:</strong> al menos cada 10 días hábiles en la construcción (8 CCR §1509).",
  "<strong>Lesión grave o muerte:</strong> reportar a Cal/OSHA a más tardar 8 horas después de saberlo (8 CCR §342).",
  "<strong>Zanjas de 5 pies o más</strong> donde entren personas: permiso de Cal/OSHA (Labor Code §6500).",
  "<strong>811/DigAlert:</strong> llamar al menos 2 días hábiles antes de excavar (Government Code §4216.2).",
  "<strong>Calor:</strong> sombra cuando la temperatura pasa de 80 °F y agua suficiente para cada trabajador (8 CCR §3395).",
 ],
 zh="安全（约占 14%）：书面 IIPP、每 10 个工作日开安全会、重伤 8 小时内报告、5 英尺沟槽许可、开挖前 2 个工作日打 811、80 °F 以上提供遮阴。"),
}

GUIDE = dict(
 slug="como-tomar-el-examen-cslb-en-espanol",
 title="Cómo tomar el examen CSLB en español: requisitos, solicitud y PSI",
 h1="Cómo tomar el examen de la CSLB en español",
 desc="Guía en español para sacar la licencia de contratista en California: requisitos, solicitud de $450, exámenes en español con PSI, huellas Live Scan, fianza y qué hacer después de aprobar.",
 zh="西语报名指南：资格、申请费 $450、在申请表上选西语、PSI 预约考试、18 个月内考过、没过要等 21 天、Live Scan 指纹、考过后交执照费和保证金、工伤保险。",
 body="""
<p>La Junta Estatal de Licencias de Contratistas de California (CSLB) ofrece en español el examen de <strong>Ley y Negocios</strong> y varios exámenes de oficio. Estos son los pasos generales, resumidos de las instrucciones oficiales de la CSLB. Las cuotas y los procesos pueden cambiar: confirma siempre en el sitio oficial antes de enviar tu solicitud.</p>

<h2>1. Revisa si cumples los requisitos</h2>
<ul>
<li>Tener al menos 18 años.</li>
<li>Tener <strong>4 años de experiencia</strong> en los últimos 10 años en la clasificación que pides, como oficial (journeyman), capataz, supervisor, contratista o, solo para la clase B, propietario-constructor.</li>
<li>Algunos estudios o aprendizajes pueden contar como parte de la experiencia.</li>
</ul>

<h2>2. Envía la solicitud</h2>
<ul>
<li>La cuota de solicitud es de <strong>$450</strong> (no reembolsable) para una clasificación.</li>
<li>En la solicitud indica que quieres tomar el examen <strong>en español</strong>. Si existe la versión en español, ya no se permite usar traductor para ese examen.</li>
<li>Si la CSLB te devuelve la solicitud por estar incompleta, tienes 90 días para corregirla; si no, se considera abandonada y tendrás que pagar de nuevo.</li>
</ul>

<h2>3. Huellas digitales (Live Scan)</h2>
<p>Cuando la CSLB acepta tu solicitud, te envía las instrucciones. En California las huellas se toman con <strong>Live Scan</strong>. La licencia no se emite hasta recibir los resultados del DOJ y del FBI.</p>

<h2>4. Programa tus exámenes con PSI</h2>
<ul>
<li>Cuando tu solicitud es aprobada, recibes un aviso para programar (Notice to Schedule) y eliges en el sitio de PSI la opción <strong>“Law and Business – Spanish”</strong>.</li>
<li>Casi todos los solicitantes deben aprobar <strong>Ley y Negocios</strong> y, además, el examen de su oficio (por ejemplo B, C-8, C-27, C-33, C-36 o C-39 en español).</li>
<li>Tienes <strong>18 meses</strong> desde la aprobación de la solicitud para aprobar los exámenes. Si repruebas, debes esperar <strong>21 días</strong> para volver a intentarlo.</li>
</ul>

<h2>5. Después de aprobar</h2>
<ul>
<li>Pagar la cuota inicial de la licencia (según la CSLB: $200 para dueño único y $350 para otras entidades).</li>
<li>Presentar la <strong>fianza de contratista de $25,000</strong> y, si aplica, la fianza del individuo calificado.</li>
<li>Presentar el certificado de <strong>compensación de trabajadores</strong> si tienes empleados (o siempre, en C-8, C-20, C-22, C-39 y D-49), o una exención si no los tienes.</li>
<li>Las LLC necesitan además una fianza de $100,000 y un seguro de responsabilidad.</li>
</ul>

<h2>Cómo prepararte</h2>
<p>Descarga la guía de estudio gratuita en español de la CSLB y practica con nuestras preguntas por área. El examen de Ley y Negocios es de opción múltiple, a libro cerrado, y no se restan puntos por adivinar.</p>
""")

# Spanish guide articles. Each: slug, title, desc, h1, sub, body (HTML), faq [(q, a)], zh, sources [(name, url)]
CSLB = "https://www.cslb.ca.gov"

GUIDES = [
dict(
 slug="cuanto-cuesta-licencia-de-contratista-california",
 title="¿Cuánto cuesta la licencia de contratista en California? Cuotas CSLB 2026",
 desc="Cuánto cuesta sacar la licencia de contratista en California: solicitud de $450, licencia inicial de $200 o $350, fianza de $25,000, renovación y otros gastos, según la CSLB.",
 h1="¿Cuánto cuesta la licencia de contratista en California?",
 sub="Cuotas oficiales de la CSLB y los otros gastos que casi nadie te dice",
 body="""
<p>Sacar la licencia de contratista en California no cuesta lo mismo para todos. Hay cuotas fijas que cobra la Junta Estatal de Licencias de Contratistas (CSLB) y otros gastos que dependen de tu caso, como la fianza o el seguro. Aquí tienes las cuotas oficiales vigentes y una lista de lo demás.</p>
<h2>1. Cuotas que cobra la CSLB</h2>
<table>
<tr><th>Concepto</th><th>Cuota</th></tr>
<tr><td>Solicitud original (examen o exención, una clasificación)</td><td>$450</td></tr>
<tr><td>Licencia inicial, dueño único (sole owner)</td><td>$200</td></tr>
<tr><td>Licencia inicial, otras entidades (sociedad, corporación, LLC)</td><td>$350</td></tr>
<tr><td>Agregar una clasificación a una licencia existente</td><td>$230</td></tr>
<tr><td>Renovación a tiempo, licencia activa, dueño único</td><td>$450</td></tr>
<tr><td>Renovación a tiempo, licencia activa, otras entidades</td><td>$700</td></tr>
</table>
<p>La cuota de solicitud de $450 se paga al mandar la solicitud y no se devuelve. La cuota de licencia inicial se paga <strong>después</strong> de aprobar los exámenes.</p>
<h2>2. Gastos que no cobra la CSLB pero que vas a tener</h2>
<ul>
<li><strong>Huellas digitales (Live Scan):</strong> la CSLB las pide a todos los solicitantes. Pagas al centro de Live Scan; el precio varía según el lugar.</li>
<li><strong>Fianza de contratista de $25,000:</strong> no pagas los $25,000. Pagas una prima anual a una compañía de fianzas, que depende sobre todo de tu crédito. Mira la <a href="/fianza-de-contratista-california/">guía de la fianza</a>.</li>
<li><strong>Fianza del individuo calificado ($25,000):</strong> solo si tu licencia la califica un empleado (RME) o un oficial con menos del 10% de las acciones.</li>
<li><strong>Seguro de compensación al trabajador:</strong> obligatorio si tienes empleados. Si no tienes, presentas un certificado de exención.</li>
<li><strong>Si eres LLC:</strong> además de la fianza de $25,000 necesitas una fianza de trabajadores de $100,000 y un seguro de responsabilidad de por lo menos $1 millón.</li>
<li><strong>Reprogramar el examen:</strong> si repruebas, pagas la cuota de reexamen directamente a PSI y esperas 21 días para volver a presentar.</li>
<li><strong>Libros y cursos:</strong> opcionales. Puedes practicar gratis con nuestras <a href="/">preguntas de Ley y Negocios</a> y del <a href="/examen-cslb-clase-b-en-espanol/">examen Clase B</a>.</li>
</ul>
<h2>3. Ejemplo para un dueño único</h2>
<p>Un contratista que trabaja solo, sin empleados y sin LLC, paga a la CSLB $450 de solicitud más $200 de licencia inicial: <strong>$650 en cuotas de la CSLB</strong>. A eso se suman las huellas, la prima de la fianza y lo que gaste en estudiar. Cada dos años renueva por $450.</p>
<h2>4. Cómo ahorrar</h2>
<ul>
<li>Llena bien la solicitud la primera vez. Si te la regresan por errores pierdes tiempo, y si se anula tienes que pagar otra vez.</li>
<li>Estudia antes de presentar. Cada reexamen cuesta y tienes solo 18 meses desde que aceptan tu solicitud para aprobar.</li>
<li>Pide cotización de la fianza a varias compañías.</li>
</ul>
<p class="ref">Las cuotas cambian. Verifica siempre la lista oficial de la CSLB antes de pagar.</p>
""",
 faq=[("¿Cuánto cuesta la solicitud de la licencia de contratista en California?", "La solicitud original cuesta $450 e incluye una clasificación. Después de aprobar los exámenes pagas la licencia inicial: $200 si eres dueño único o $350 si eres otra entidad."),
      ("¿Tengo que pagar $25,000 por la fianza?", "No. La fianza es de $25,000, pero tú pagas una prima anual a una compañía de fianzas. El monto de la prima depende sobre todo de tu crédito."),
      ("¿Cada cuánto se renueva la licencia y cuánto cuesta?", "Cada dos años. Una licencia activa de dueño único cuesta $450 si renuevas a tiempo y $700 si es otra entidad.")],
 zh="考执照总花费：CSLB 官方费用表（申请费 450、个人执照 200 / 公司 350、加类别 230、续期 450/700），以及其他必需开支（指纹、2.5 万保证金的年保费、工伤保险或豁免、LLC 额外 10 万保证金和 100 万责任险、重考费付给 PSI），个人承包商算例（CSLB 费用共 650 美元），省钱建议。",
 sources=[("CSLB: lista de cuotas", CSLB + "/About_us/Library/Fees.aspx"), ("CSLB: requisitos de fianzas", CSLB + "/Contractors/Maintain_License/Bond_Information/Bond_Requirements.aspx"), ("CSLB: licencias para LLC", CSLB + "/About_Us/LLC.aspx")],
),
dict(
 slug="requisitos-licencia-de-contratista-california",
 title="Requisitos para la licencia de contratista en California: 4 años de experiencia",
 desc="Requisitos para sacar la licencia de contratista en California: 4 años de experiencia a nivel oficial, quién puede certificarla, cuánto cuenta la escuela y qué documentos pide la CSLB.",
 h1="Requisitos para la licencia de contratista en California",
 sub="La experiencia de 4 años, quién la firma y cómo comprobarla",
 body="""
<p>El requisito que más dudas causa es la experiencia. La CSLB pide <strong>por lo menos cuatro años de experiencia</strong> en la clasificación que solicitas. No basta con haber trabajado en construcción: tiene que ser experiencia de cierto nivel.</p>
<h2>1. Qué experiencia cuenta</h2>
<p>Solo cuenta la experiencia como:</p>
<ul>
<li><strong>Oficial (journeyman):</strong> sabes hacer el oficio completo sin supervisión, o terminaste un programa de aprendiz.</li>
<li><strong>Capataz o supervisor (foreman):</strong> tienes nivel de oficial y supervisas directamente el trabajo en la obra.</li>
<li><strong>Contratista:</strong> con licencia de California (actual o anterior), personal registrado en una licencia, o contratista con licencia de otro estado.</li>
<li><strong>Dueño-constructor (owner-builder):</strong> con nivel de oficial, en tu propia propiedad. Llenas un formulario por cada proyecto.</li>
</ul>
<p>Los años como ayudante o aprendiz sin terminar el programa no cuentan como experiencia de oficial.</p>
<h2>2. Quién puede firmar tu experiencia</h2>
<p>Una persona que te vio trabajar directamente: tu patrón, un contratista, tu capataz o supervisor, un compañero de trabajo, otro oficial, un representante del sindicato, un inspector de construcción, un arquitecto, un ingeniero o un dueño de casa para quien trabajaste. Esa persona llena la parte de certificación de la solicitud.</p>
<h2>3. La escuela también cuenta, pero con límite</h2>
<p>La educación o capacitación puede reemplazar hasta <strong>tres de los cuatro años</strong>. Por lo menos un año tiene que ser experiencia práctica.</p>
<ul>
<li>Hasta 1½ años: título de dos años (A.A.) en construcción o administración de la construcción.</li>
<li>Hasta 2 años: licenciatura en campos como contabilidad, negocios o uno relacionado con el oficio.</li>
<li>Hasta 3 años: certificado de un programa de aprendiz acreditado, o licenciatura en tecnología o administración de la construcción o en una ingeniería relacionada.</li>
</ul>
<p>Hay que mandar las calificaciones oficiales selladas. Los títulos del extranjero se traducen y los evalúa un servicio acreditado de Estados Unidos.</p>
<h2>4. Ten pruebas listas</h2>
<p>La CSLB puede pedirte pruebas de tu experiencia en cualquier momento, por ejemplo talones de pago, formularios W-2, contratos o permisos. Si no las presentas, te pueden regresar o anular la solicitud. Guarda tus papeles desde ahora.</p>
<h2>5. Otros requisitos</h2>
<ul>
<li>Tener 18 años o más.</li>
<li>Huellas digitales (Live Scan) para revisión de antecedentes.</li>
<li>Aprobar los exámenes: casi siempre <a href="/">Ley y Negocios</a> más el examen del oficio, por ejemplo el <a href="/examen-cslb-clase-b-en-espanol/">Clase B</a>. Los dos se pueden tomar en español.</li>
<li>Después de aprobar: pagar la licencia, presentar la <a href="/fianza-de-contratista-california/">fianza</a> y el seguro de compensación o la exención.</li>
</ul>
<p>Si todavía no sabes qué clasificación pedir, lee <a href="/que-licencia-de-contratista-necesito/">qué licencia de contratista necesito</a>.</p>
""",
 faq=[("¿Cuántos años de experiencia necesito para la licencia de contratista en California?", "Por lo menos cuatro años en la clasificación que solicitas, como oficial, capataz, supervisor, contratista o dueño-constructor."),
      ("¿Quién puede firmar mi experiencia?", "Alguien que te vio trabajar directamente: tu patrón, un contratista, tu capataz, un compañero, otro oficial, un representante sindical, un inspector, un arquitecto, un ingeniero o un dueño de casa."),
      ("¿La escuela cuenta como experiencia?", "Sí, hasta tres de los cuatro años, según el título o programa. Por lo menos un año tiene que ser experiencia práctica.")],
 zh="申请条件：4 年本工种经验（只算熟练工、工头/主管、承包商、自建房主这几种级别），谁可以签字证明（雇主、承包商、工头、同事、工会代表、检查员、建筑师、工程师、房主），学历最多抵 3 年（各学历抵扣年限），CSLB 可随时要求出示证明（工资单、W-2、合同、许可），其他条件（18 岁、指纹、考试、保证金和工伤保险）。",
 sources=[("CSLB: experiencia para el examen", CSLB + "/Contractors/Applicants/Contractors_License/Exam_Application/Experience_For_Exam.aspx"), ("CSLB: formulario de certificación de experiencia", CSLB + "/Resources/FormsAndApplications/CertificationOfWorkExperience.pdf")],
),
dict(
 slug="fianza-de-contratista-california",
 title="Fianza de contratista en California ($25,000): qué es y cómo conseguirla",
 desc="Qué es la fianza de contratista de $25,000 que pide la CSLB, cuándo necesitas la fianza del individuo calificado, la fianza de $100,000 para LLC y cómo conseguirla.",
 h1="Fianza de contratista en California: qué es y cómo conseguirla",
 sub="La fianza de $25,000, la del individuo calificado y la de las LLC",
 body="""
<p>Antes de que la CSLB te entregue la licencia, tienes que tener una <strong>fianza de contratista (contractor's bond) de $25,000</strong>. También la necesitas para renovar o reactivar una licencia activa.</p>
<h2>1. Qué es la fianza</h2>
<p>Es una garantía que da una compañía de fianzas (surety). Si un cliente o un trabajador sale perjudicado porque el contratista no cumplió la ley, puede cobrar de esa fianza. Después, la compañía de fianzas le cobra al contratista lo que pagó. No es un seguro para ti: protege al público.</p>
<h2>2. Cuánto pagas tú</h2>
<p>No pagas $25,000. Pagas una <strong>prima</strong> a la compañía de fianzas, normalmente cada año. El precio depende sobre todo de tu historial de crédito. Pide cotización a varias compañías antes de decidir.</p>
<h2>3. Tipos de fianza</h2>
<table>
<tr><th>Fianza</th><th>Monto</th><th>¿Quién la necesita?</th></tr>
<tr><td>Fianza de contratista</td><td>$25,000</td><td>Toda licencia activa</td></tr>
<tr><td>Fianza del individuo calificado</td><td>$25,000</td><td>Si la licencia la califica un empleado (RME), o un oficial (RMO) con menos del 10% de las acciones con voto</td></tr>
<tr><td>Fianza de trabajadores de LLC</td><td>$100,000</td><td>Licencias de LLC, además de la de $25,000</td></tr>
<tr><td>Fianza disciplinaria</td><td>La fija la CSLB (mínimo $25,000)</td><td>Después de una revocación de licencia</td></tr>
</table>
<h2>4. Cómo conseguirla, paso a paso</h2>
<ol class="steps">
<li>Aprueba tus exámenes. La CSLB te manda un aviso para que completes los requisitos de la licencia.</li>
<li>Busca una compañía de fianzas autorizada en California y pide cotización.</li>
<li>La compañía manda la fianza a la CSLB. Debe llegar a la CSLB <strong>dentro de los 90 días</strong> de su fecha de vigencia.</li>
<li>Paga la cuota de licencia inicial y presenta el seguro de compensación al trabajador o la exención.</li>
</ol>
<h2>5. Mantén la fianza al día</h2>
<p>Si la fianza se cancela y no la reemplazas, tu licencia se suspende. Revisa la fecha de vencimiento y renueva con tiempo.</p>
<p>¿Todavía preparas el examen? Practica <a href="/">Ley y Negocios</a>: varias preguntas son sobre fianzas.</p>
""",
 faq=[("¿De cuánto es la fianza de contratista en California?", "La fianza de contratista es de $25,000. Si la licencia la califica un empleado (RME), también se necesita una fianza del individuo calificado de $25,000. Las LLC necesitan además una fianza de trabajadores de $100,000."),
      ("¿Cuánto cuesta la fianza de $25,000?", "Pagas una prima a la compañía de fianzas, no los $25,000. El precio depende sobre todo de tu crédito, así que conviene pedir varias cotizaciones."),
      ("¿En cuánto tiempo debe llegar la fianza a la CSLB?", "La CSLB debe recibir la fianza dentro de los 90 días de su fecha de vigencia.")],
 zh="承包商保证金：2.5 万美元保证金是什么（保护公众，不是保护你），自己实际只付年保费（主要看信用），四种保证金对照表（承包商 2.5 万、资格人 2.5 万、LLC 员工 10 万、处罚性保证金），办理步骤（保证金须在生效日 90 天内送达 CSLB），保证金取消不补会被暂停执照。",
 sources=[("CSLB: requisitos de fianzas", CSLB + "/Contractors/Maintain_License/Bond_Information/Bond_Requirements.aspx"), ("CSLB: licencias para LLC", CSLB + "/About_Us/LLC.aspx")],
),
dict(
 slug="trabajar-sin-licencia-de-contratista-california",
 title="Trabajar sin licencia de contratista en California: la regla de $1,000 y las multas",
 desc="¿Puedo trabajar sin licencia de contratista en California? La excepción de menos de $1,000, cuándo no aplica y las multas y cárcel por trabajar sin licencia según la ley.",
 h1="Trabajar sin licencia de contratista en California",
 sub="La regla de menos de $1,000 y lo que pasa si te agarran",
 body="""
<p>En California, cualquier persona que hace o se ofrece a hacer trabajos de construcción necesita licencia de contratista. Hay una sola excepción para trabajos pequeños, y tiene condiciones estrictas.</p>
<h2>1. La excepción de trabajos menores</h2>
<p>No necesitas licencia si se cumplen <strong>todas</strong> estas condiciones:</p>
<ul>
<li>El precio total del trabajo, contando mano de obra, materiales y todo lo demás, es de <strong>menos de $1,000</strong>.</li>
<li>El trabajo no requiere permiso de construcción.</li>
<li>No es parte de un proyecto más grande, y no lo divides en contratos pequeños para no pasar del límite.</li>
<li>No te anuncias ni pones letreros o tarjetas que den a entender que eres contratista.</li>
<li>No contratas a otra persona para que haga el trabajo o te ayude.</li>
</ul>
<p>Si falla una sola condición, necesitas licencia.</p>
<h2>2. Multas y cárcel</h2>
<table>
<tr><th>Vez</th><th>Castigo máximo</th></tr>
<tr><td>Primera</td><td>Delito menor: multa de hasta $5,000, hasta 6 meses de cárcel, o las dos</td></tr>
<tr><td>Segunda</td><td>Multa del 20% del contrato o $5,000 (lo que sea mayor) y por lo menos 90 días de cárcel, salvo casos especiales</td></tr>
<tr><td>Tercera o más</td><td>Multa de $5,000 hasta $10,000 o el 20% del contrato, y de 90 días a 1 año de cárcel</td></tr>
</table>
<p>Además, quien trabaja sin licencia en general no puede demandar al cliente para cobrar, y el cliente puede pedir que le devuelvan lo que pagó.</p>
<h2>3. Por qué conviene sacar la licencia</h2>
<ul>
<li>Puedes tomar trabajos de más de $1,000 y trabajos con permiso.</li>
<li>Puedes anunciarte y contratar trabajadores.</li>
<li>Puedes cobrar legalmente lo que te deben.</li>
</ul>
<p>El primer paso es ver <a href="/requisitos-licencia-de-contratista-california/">si cumples los requisitos</a> y <a href="/cuanto-cuesta-licencia-de-contratista-california/">cuánto cuesta</a>. Los exámenes se pueden tomar en español; practica gratis <a href="/">aquí</a>.</p>
""",
 faq=[("¿Cuánto puedo cobrar sin licencia de contratista en California?", "Menos de $1,000 en total, contando mano de obra y materiales, siempre que el trabajo no requiera permiso, no sea parte de un proyecto mayor, no te anuncies como contratista y no contrates ayudantes."),
      ("¿Qué pasa si trabajo sin licencia?", "La primera vez es un delito menor con multa de hasta $5,000, hasta 6 meses de cárcel, o las dos. Las siguientes veces las multas y la cárcel son mayores.")],
 zh="无执照能干多大的活：唯一例外是总价不到 1,000 美元（工料合计），且不需许可、不是大工程的一部分、不拆单、不打广告、不雇人，缺一条都要执照；罚则表（第一次最高 5,000 美元罚款或 6 个月监禁，第二、三次更重）；无照一般不能起诉追款；考执照的好处。",
 sources=[("Código de Negocios y Profesiones §7048", "https://california.public.law/codes/business_and_professions_code_section_7048"), ("Código de Negocios y Profesiones §7028", "https://california.public.law/codes/business_and_professions_code_section_7028"), ("Código de Negocios y Profesiones §7031", "https://california.public.law/codes/business_and_professions_code_section_7031")],
),
dict(
 slug="que-licencia-de-contratista-necesito",
 title="¿Qué licencia de contratista necesito en California? Clase B o Clase C",
 desc="Diferencia entre la licencia Clase B (contratista general) y las Clase C (especialidades) en California, cuándo puede un contratista B tomar un trabajo y cuáles exámenes hay en español.",
 h1="¿Qué licencia de contratista necesito en California?",
 sub="Clase A, Clase B o una especialidad Clase C",
 body="""
<p>La CSLB divide las licencias en tres grupos. Escoger la correcta es importante: solo puedes trabajar en lo que tu clasificación permite.</p>
<h2>1. Los tres grupos</h2>
<ul>
<li><strong>Clase A, ingeniería general:</strong> obras que requieren conocimiento especializado de ingeniería, como carreteras, puentes, drenajes o movimiento de tierra grande.</li>
<li><strong>Clase B, construcción general:</strong> construcción y remodelación de estructuras que usan varios oficios.</li>
<li><strong>Clase C, especialidades:</strong> un solo oficio, por ejemplo electricidad (C-10), concreto (C-8), paisajismo (C-27), pintura (C-33), plomería (C-36) o techos (C-39).</li>
</ul>
<h2>2. La regla de los dos oficios de la Clase B</h2>
<p>Un contratista general (B) puede tomar un contrato de <strong>estructura o carpintería</strong> sin más condiciones. Para tomar como contratista principal un trabajo de otros oficios, el proyecto tiene que incluir <strong>por lo menos dos oficios no relacionados</strong> aparte de estructura o carpintería, salvo que tenga la licencia de esa especialidad o subcontrate a un contratista con la licencia correcta.</p>
<p>Ejemplo: remodelar un baño con plomería, electricidad y azulejo sí lo puede tomar un contratista B. Un trabajo que es solo de plomería, no: ese es para un C-36.</p>
<h2>3. ¿Cuál me conviene?</h2>
<ul>
<li>Si haces remodelaciones completas o construyes casas, la <strong>Clase B</strong>.</li>
<li>Si te dedicas a un solo oficio, la <strong>Clase C</strong> de ese oficio.</li>
<li>Puedes empezar con una y agregar otras clasificaciones después ($230 cada una).</li>
</ul>
<h2>4. Exámenes en español</h2>
<p>La CSLB ofrece en español el examen de Ley y Negocios y varios exámenes de oficio, entre ellos B, C-8, C-27, C-33, C-36 y C-39. Casi todos los solicitantes tienen que aprobar Ley y Negocios además del examen de su oficio.</p>
<p>Practica gratis: <a href="/">Ley y Negocios</a> · <a href="/examen-cslb-clase-b-en-espanol/">Clase B</a>.</p>
""",
 faq=[("¿Cuál es la diferencia entre la licencia B y la C?", "La Clase B es para construcción general que usa varios oficios. Las Clase C son especialidades de un solo oficio, como electricidad, plomería o pintura."),
      ("¿Un contratista general B puede hacer un trabajo solo de plomería?", "Como contratista principal, no, salvo que tenga la licencia C-36 o subcontrate a un plomero con licencia. Para tomar trabajos de otros oficios, el proyecto debe incluir por lo menos dos oficios no relacionados, sin contar estructura o carpintería.")],
 zh="该考哪类执照：A 类（工程）、B 类（一般建筑）、C 类（单一专业，如 C-10 电工、C-8 混凝土、C-36 管道）；B 类的「两个不相关工种」规则（框架和木工可直接接，其他工种要至少两个不相关工种，或有专业执照，或分包给有照承包商）；举例（浴室翻新可接，纯管道活不行）；怎么选；西语可考的类别。",
 sources=[("Código de Negocios y Profesiones §7057", "https://california.public.law/codes/business_and_professions_code_section_7057"), ("CSLB: lista de cuotas", CSLB + "/About_us/Library/Fees.aspx")],
),
dict(
 slug="renovar-licencia-de-contratista-california",
 title="Cómo renovar la licencia de contratista en California: costo y plazos",
 desc="Cada cuánto se renueva la licencia de contratista en California, cuánto cuesta la renovación a tiempo y tarde, licencias inactivas y qué pasa si la licencia vence.",
 h1="Cómo renovar la licencia de contratista en California",
 sub="Cada dos años: costos, multas por renovar tarde y licencias vencidas",
 body="""
<p>La licencia de contratista en California vence <strong>cada dos años</strong>. La CSLB manda un aviso de renovación antes de la fecha, pero la responsabilidad de renovar a tiempo es tuya.</p>
<h2>1. Cuánto cuesta renovar</h2>
<table>
<tr><th>Tipo</th><th>A tiempo</th><th>Tarde</th></tr>
<tr><td>Activa, dueño único</td><td>$450</td><td>$675</td></tr>
<tr><td>Activa, otras entidades</td><td>$700</td><td>$1,050</td></tr>
<tr><td>Inactiva, dueño único</td><td>$300</td><td>$450</td></tr>
<tr><td>Inactiva, otras entidades</td><td>$500</td><td>$750</td></tr>
</table>
<p>Los contratistas C-10 (electricistas) pagan $20 más en la renovación activa.</p>
<h2>2. Requisitos para renovar una licencia activa</h2>
<ul>
<li>Tener la <a href="/fianza-de-contratista-california/">fianza de $25,000</a> vigente.</li>
<li>Tener el seguro de compensación al trabajador o la exención al día.</li>
<li>Pagar la cuota de renovación.</li>
</ul>
<h2>3. Licencia inactiva</h2>
<p>Si vas a dejar de trabajar un tiempo, puedes poner la licencia como inactiva. Cuesta menos y no necesitas fianza, pero no puedes trabajar como contratista mientras esté inactiva.</p>
<h2>4. Si la licencia ya venció</h2>
<p>Con la licencia vencida no puedes trabajar como contratista. Puedes renovarla <strong>dentro de los cinco años</strong> siguientes al vencimiento pagando la cuota de renovación tardía. Después de cinco años tienes que solicitar una licencia nueva.</p>
<h2>5. Consejos</h2>
<ul>
<li>Apunta la fecha de vencimiento en tu teléfono con un mes de anticipación.</li>
<li>Revisa que tu dirección en la CSLB esté al día para recibir los avisos.</li>
<li>Renueva a tiempo: renovar tarde cuesta 50% más.</li>
</ul>
""",
 faq=[("¿Cada cuánto se renueva la licencia de contratista en California?", "Cada dos años."),
      ("¿Cuánto cuesta renovar la licencia?", "Una licencia activa de dueño único cuesta $450 a tiempo y $675 tarde. Para otras entidades, $700 a tiempo y $1,050 tarde."),
      ("¿Puedo renovar una licencia vencida?", "Sí, dentro de los cinco años después de que venció. Después de cinco años tienes que solicitar una licencia nueva.")],
 zh="执照续期：每两年一次；续期费用表（个人有效 450 准时 / 675 逾期，公司 700/1,050，休眠执照更便宜，C-10 加 20）；续期要有保证金和工伤保险；休眠执照不能干活；过期 5 年内可补续，超过 5 年要重新申请；提醒和省钱建议。",
 sources=[("CSLB: lista de cuotas", CSLB + "/About_us/Library/Fees.aspx"), ("Código de Negocios y Profesiones §7141", "https://california.public.law/codes/business_and_professions_code_section_7141")],
),
]

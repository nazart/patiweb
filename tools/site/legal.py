"""Contenido legal de pati.pe: Política de privacidad, Términos y condiciones y
Eliminación de cuenta. Basado en cómo funciona la app (confirmado por el equipo de
la app el 2026-10-20). Si la app cambia (datos, proveedores, créditos), actualizar aquí."""

EFFECTIVE = "31 de octubre de 2026"
EFFECTIVE_ISO = "2026-10-31"
UPDATED = "22 de octubre de 2026"


def sec(id_, title, simple, body):
    return {"id": id_, "title": title, "simple": simple, "body": body}


def render(sections, intro, updated=UPDATED):
    toc = "".join('<li><a href="#%s">%s</a></li>' % (s["id"], s["title"]) for s in sections)
    parts = []
    for i, s in enumerate(sections, 1):
        simple = '<p class="simple"><b>En simple:</b> %s</p>' % s["simple"] if s["simple"] else ""
        parts.append('<section class="legal-sec" id="%s"><h2><span class="n">%d</span>%s</h2>%s%s</section>' % (s["id"], i, s["title"], simple, s["body"]))
    return '''<section class="trust legal">
  <div class="wrap legal-wrap">
    <div class="legal-meta"><span><b>Vigente desde:</b> <time datetime="%s">%s</time></span><span><b>Última actualización:</b> %s</span></div>
    %s
    <nav class="card legal-toc" aria-label="Índice"><b>Índice</b><ol>%s</ol></nav>
    <div class="prose">%s</div>
  </div>
</section>''' % (EFFECTIVE_ISO, EFFECTIVE, updated, intro, toc, "\n".join(parts))


def table(head, rows, label="Tabla"):
    th = "".join("<th>%s</th>" % h for h in head)
    tr = "".join("<tr>%s</tr>" % "".join('<td data-label="%s">%s</td>' % (h, c) for h, c in zip(head, r)) for r in rows)
    return '<div class="table-wrap" role="region" aria-label="%s" tabindex="0"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (label, th, tr)


# ----------------------------------------------------------------- privacidad
def privacy(L, email, wa_link, wa_human):
    contact = '<a href="mailto:%s">%s</a> o por WhatsApp al <a href="%s">%s</a>' % (email, email, wa_link, wa_human)
    S = [
        sec("resumen", "Lo más importante", "",
            '''<ul class="checks">
<li>No vendemos tus datos personales ni mostramos publicidad de terceros.</li>
<li>Usamos tu ubicación solo mientras usas la app, para encontrar vendedores cerca de ti. Nunca en segundo plano.</li>
<li>Los vendedores seleccionados pueden ver tu pedido y tu primer nombre. Pati no les muestra tu celular ni tu ubicación exacta.</li>
<li>Nuestros proveedores están en EE. UU.; por eso tus datos se transfieren a ese país con medidas de protección.</li>
<li>Puedes acceder a tus datos, corregirlos o eliminar tu cuenta cuando quieras.</li>
</ul>'''),
        sec("responsable", "Quién es responsable de tus datos",
            "Pati.pe, la empresa peruana detrás de la app Pati.",
            '''<p>El responsable del tratamiento de tus datos personales es <strong>%s</strong>, con RUC <strong>%s</strong> y domicilio en <strong>%s</strong>, Perú (en adelante, “Pati”).</p>
<p>Esta política aplica a la app <strong>Pati</strong> para Android y iPhone, a nuestro asistente de WhatsApp y al sitio web pati.pe. Puedes escribirnos a %s.</p>
<p>El banco de datos de usuarios de Pati se encuentra en trámite de inscripción en el Registro Nacional de Protección de Datos Personales de la Autoridad Nacional de Protección de Datos Personales (ANPD), conforme a la Ley N.º 29733 y su reglamento.</p>''' % (L["name"], L["ruc"], L["address"], contact)),
        sec("datos", "Qué datos recogemos",
            "Lo necesario para crear tu cuenta, conectar tu pedido con vendedores cercanos y mantener la app segura.",
            table(["Tipo de dato", "Quién", "Para qué"], label="Datos que recogemos", rows=[
                ["Número de celular", "Todos", "Crear tu cuenta y verificarla con un código por SMS."],
                ["Nombre, apellido, distrito, fecha de nacimiento y género", "Todos", "Crear tu perfil, confirmar que eres mayor de edad y entender a quién sirve Pati. Al pedir un producto, tu primer nombre permite que los vendedores seleccionados te identifiquen."],
                ["Lo que sueles buscar", "Compradores", "Mejorar las sugerencias y el emparejamiento."],
                ["Solicitudes: descripción y, si las hay, categoría y fotos de referencia", "Compradores", "Enviar tu pedido a los vendedores del rubro."],
                ["Ubicación precisa al crear una solicitud", "Compradores", "Encontrar vendedores a unos 3 km y mostrarte la ruta."],
                ["Calificaciones y comentarios", "Compradores", "Medir la calidad del servicio."],
                ["Denuncias, incluido el texto del comentario denunciado cuando corresponda", "Compradores y vendedores", "Revisar el contenido, moderar abusos y prevenir fraudes."],
                ["Nombre del negocio, dirección, RUC y descripción", "Vendedores", "Tu perfil de negocio y ubicar tu tienda en el mapa."],
                ["Catálogo: productos, precios y fotos", "Vendedores", "Mostrar lo que vendes y emparejarte con pedidos."],
                ["Ofertas: precio, mensaje y fotos", "Vendedores", "Responder solicitudes de compradores."],
                ["Créditos y código de referido", "Vendedores", "Llevar tu saldo de créditos y premiar invitaciones."],
                ["Token de notificaciones del dispositivo e historial de notificaciones", "Todos", "Avisarte de nuevas solicitudes y ofertas, y mostrarte los avisos que recibiste."],
                ["Datos de uso de la app (con un ID interno, sin tu celular)", "Todos", "Saber qué funciona y mejorar la app."],
                ["Reportes técnicos de errores: modelo y sistema del dispositivo, versión de la app (sin tu nombre ni celular)", "Todos", "Encontrar y corregir fallas."],
                ["Comentarios que nos envías desde la app (ideas, fallas o pedidos de ayuda)", "Todos", "Mejorar Pati y darte soporte."],
                ["Mensajes con nuestro asistente de WhatsApp y la ubicación, si la compartes", "Compradores", "Registrarte y crear solicitudes sin la app."],
                ["Número de Yape y datos de la compra (paquete, monto, estado)", "Vendedores que compren créditos, cuando se habilite", "Procesar el pago con Culqi. No guardamos el código de aprobación de Yape ni datos de tarjetas."],
                ["Correo electrónico de contacto para solicitudes de privacidad", "Quien solicita la eliminación de su cuenta o datos en la app o la web", "Verificar el correo mediante un código, gestionar la solicitud y comunicar el resultado. No lo añadimos a tu perfil ni lo usamos para publicidad."],
                ["Nombre, correo, celular si lo indicas, motivo, mensaje, página de origen, dirección IP y datos del navegador del formulario web", "Quien nos escribe", "Responder tu consulta y prevenir envíos abusivos."],
                ["Nombre, documento, domicilio, teléfono, correo y detalle del reclamo", "Quien presenta un reclamo o queja", "Atender tu reclamo o queja en el Libro de Reclamaciones, como exige la ley."],
            ]) + '''<p><strong>En la app no usamos</strong> tu cámara ni tu micrófono, y <strong>no recogemos</strong> tus contactos, tu DNI, tu ubicación en segundo plano ni identificadores de publicidad. No necesitas correo para registrarte, comprar o vender. En la app y en el formulario de eliminación solo lo pedimos para tramitar solicitudes de privacidad. No te rastreamos entre otras apps o sitios.</p>'''),
        sec("permisos", "Permisos del celular",
            "Solo pedimos ubicación, fotos y notificaciones, y puedes desactivarlos.",
            '''<ul>
<li><strong>Ubicación (solo mientras usas la app):</strong> para buscar vendedores cercanos y mostrar la ruta.</li>
<li><strong>Fotos:</strong> para adjuntar imágenes a solicitudes, ofertas y productos. Solo subimos las fotos que eliges.</li>
<li><strong>Notificaciones:</strong> para avisarte de solicitudes y ofertas.</li>
</ul>
<p>Puedes retirar estos permisos desde la configuración de tu celular. Sin ubicación, la app no podrá encontrar vendedores cercanos.</p>'''),
        sec("finalidades", "Para qué usamos tus datos",
            "Para que Pati funcione. Las promociones son opcionales y puedes dejarlas cuando quieras.",
            '''<p><strong>Finalidades necesarias</strong> para brindarte el servicio:</p>
<ul>
<li>Crear y administrar tu cuenta, y verificar tu celular.</li>
<li>Enviar tu solicitud a vendedores del rubro cercanos y mostrarte sus ofertas, la dirección de la tienda y la ruta.</li>
<li>Emparejar automáticamente solicitudes con productos y vendedores.</li>
<li>Gestionar créditos y el programa de referidos.</li>
<li>Enviarte notificaciones del servicio.</li>
<li>Gestionar calificaciones, denuncias y bloqueos, moderar contenido, prevenir fraudes y suspender cuentas que incumplan los <a href="/terminos/">Términos</a>.</li>
<li>Atender tus consultas, reclamos y solicitudes de derechos. Si usas el formulario de privacidad de la app o de la web, necesitas un correo al que tengas acceso. El código de verificación vence a los 15 minutos.</li>
<li>Medir el uso de la app y corregir errores.</li>
<li>Cumplir obligaciones legales y requerimientos de autoridades.</li>
</ul>
<p><strong>Finalidad opcional</strong>, solo con tu consentimiento: enviarte novedades y promociones de Pati por notificación, SMS o WhatsApp. Puedes aceptar o no, y retirar tu consentimiento en cualquier momento escribiéndonos; esto no afecta el uso de la app.</p>'''),
        sec("automatizado", "Emparejamiento automático",
            "Un sistema automático decide a qué vendedores llega tu pedido.",
            '''<p>Para decidir qué vendedores reciben una solicitud, analizamos de forma automática su texto, la categoría si está disponible, la distancia y el catálogo de cada vendedor. Para entender el texto usamos servicios de inteligencia artificial de Google (Gemini) y de TypeSafe AI, que reciben solo el texto de la solicitud y el nombre y la descripción de los productos, sin tu nombre ni tu número de celular. Este proceso no produce decisiones con efectos legales sobre ti; si crees que no funciona bien en tu caso, escríbenos y lo revisará una persona.</p>'''),
        sec("visibilidad", "Qué ve la otra parte",
            "Los vendedores seleccionados pueden ver tu pedido y tu primer nombre. Tú ves la oferta y dónde está la tienda.",
            '''<ul>
<li><strong>Si compras,</strong> los vendedores que Pati selecciona para tu solicitud pueden ver la descripción, las fotos que adjuntes y la categoría si está disponible. Al abrir tu perfil, pueden ver tu primer nombre.</li>
<li>Durante los 10 minutos que dura tu solicitud, esos vendedores pueden abrirla y enviarte una oferta. Al vencer el plazo, solo quienes respondieron conservan acceso al detalle. Si cualquiera de las dos partes bloquea a la otra, el vendedor pierde ese acceso mientras siga vigente el bloqueo.</li>
<li><strong>Pati no muestra a los vendedores</strong> tus apellidos, tu número de celular, tu dirección ni tus coordenadas exactas. Usamos tu ubicación para encontrar tiendas cercanas. Evita incluir datos personales en la descripción o las fotos, porque quienes reciban el pedido podrán ver lo que compartas.</li>
<li><strong>El comprador ve</strong> de cada oferta: nombre del negocio, dirección de la tienda, precio, mensaje, fotos, catálogo y la ruta en el mapa.</li>
<li>Si un comprador califica a un vendedor, la calificación queda asociada al perfil del vendedor.</li>
</ul>'''),
        sec("proveedores", "Con quién compartimos datos",
            "Solo con los proveedores que hacen funcionar Pati, y con autoridades cuando la ley lo exige. Nunca los vendemos.",
            '''<p>Trabajamos con estos proveedores, que tratan datos por encargo nuestro y solo para estas finalidades:</p>''' + table(["Proveedor", "País", "Para qué"], label="Proveedores", rows=[
                ["Amazon Web Services", "EE. UU.", "Alojamiento de la app, base de datos, fotos y envío de correos de servicio mediante Amazon SES."],
                ["Twilio", "EE. UU.", "SMS de verificación y asistente de WhatsApp."],
                ["Google (Hojas de cálculo)", "EE. UU.", "Seguimiento de consultas de la web y del Libro de Reclamaciones cuando está habilitado."],
                ["Google (Maps)", "EE. UU.", "Mapas, rutas y ubicación de tiendas a partir de su dirección."],
                ["Google (Gemini)", "EE. UU.", "Emparejamiento automático de solicitudes y productos."],
                ["TypeSafe AI", "EE. UU.", "Decidir qué productos son relevantes para cada solicitud (solo el texto de la solicitud y de los productos)."],
                ["Google (Firebase Cloud Messaging) y Expo", "EE. UU.", "Envío de notificaciones."],
                ["PostHog", "EE. UU.", "Analítica de uso con un ID interno, sin tu celular y sin ubicarte por tu IP."],
                ["Sentry", "EE. UU.", "Reportes técnicos de errores, sin tu nombre ni celular."],
                ["Culqi", "Perú", "Procesar pagos con Yape (número de Yape y monto), solo cuando se habilite la compra de créditos."],
            ]) + '''<p>También podemos entregar datos a autoridades judiciales o administrativas cuando una norma o una orden nos obligue a hacerlo.</p>'''),
        sec("transferencias", "Transferencia internacional",
            "Tus datos se guardan en servidores de EE. UU.",
            '''<p>Nuestros servidores (Amazon Web Services, región de Virginia) y la mayoría de nuestros proveedores están en Estados Unidos. Al usar Pati, tus datos se transfieren a ese país. Elegimos proveedores que ofrecen garantías de seguridad y confidencialidad adecuadas, conforme a la Ley N.º 29733 y su reglamento.</p>'''),
        sec("conservacion", "Cuánto tiempo guardamos tus datos",
            "Los plazos dependen del dato. Por ejemplo, conservamos los pedidos durante 12 meses.",
            table(["Dato", "Plazo"], label="Plazos de conservación", rows=[
                ["Datos de tu cuenta y perfil", "Mientras tu cuenta esté activa. Al confirmar el cierre se bloquea el acceso y comienza la eliminación sin esperar a que venzan los plazos ordinarios."],
                ["Correo de contacto para solicitudes de privacidad en la app o la web", "Mientras gestionamos el trámite. Lo retiramos del registro operativo al confirmar el envío de la respuesta final. Si el envío falla o queda por confirmar, lo conservamos para resolverlo."],
                ["Solicitudes de compra, ubicación, ofertas y favoritos asociados", "12 meses desde la creación de la solicitud, también si se hizo por WhatsApp. Las calificaciones, denuncias y decisiones de bloqueo se gestionan por separado."],
                ["Fotos de solicitudes y ofertas", "365 días desde la carga. Este plazo no se aplica a las fotos del catálogo."],
                ["Identificador interno de la cuenta cerrada", "Hasta 2 años tras el cierre, solo para impedir que operaciones atrasadas vuelvan a crear datos. No impide registrarte de nuevo."],
                ["Bloqueos entre cuentas", "Mientras mantengas el bloqueo. Conservamos los identificadores necesarios para aplicarlo y reconocerlo en tu lista."],
                ["Historial de notificaciones en Pati", "30 días desde cada notificación."],
                ["Estado de la conversación del asistente de WhatsApp en Pati", "24 horas desde la última actualización. Esto no borra el chat de tu teléfono."],
                ["Mensajes del formulario de contacto web", "12 meses desde su envío. Los reclamos tienen un plazo propio."],
                ["Registros técnicos ordinarios del servidor", "30 días."],
                ["Auditoría de accesos y tratamiento de datos personales", "Al menos 2 años, con acceso restringido. Incluye la referencia, las fechas y las actuaciones del trámite."],
                ["Copias de recuperación del formulario web", "Hasta 35 días adicionales en copias destinadas a recuperar el servicio. Al restaurarlas se vuelven a aplicar los plazos de conservación."],
                ["Hojas del Libro de Reclamaciones", "Al menos 2 años desde su presentación, como exige el reglamento del Libro de Reclamaciones."],
                ["Registros de compras de créditos (cuando se habiliten)", "5 años, por obligaciones tributarias."],
                ["Denuncias y sanciones por fraude o abuso", "Mientras dure el caso, hasta 2 años, para prevenir nuevos fraudes y atender reclamos o procesos."],
                ["Calificaciones y comentarios sobre vendedores", "Al eliminar tu cuenta retiramos tus comentarios y conservamos solo la suma y cantidad de puntuaciones que diste a otros vendedores. Si eres vendedor, se eliminan las calificaciones recibidas."],
            ]) + "<p>Al vencer cada plazo iniciamos la eliminación o anonimización. La limpieza de los sistemas de almacenamiento puede tardar unos días en completarse.</p>"),
        sec("seguridad", "Cómo protegemos tus datos",
            "Cifrado, acceso restringido y fotos con enlaces temporales.",
            '''<ul>
<li>Toda comunicación con la app y la web viaja cifrada (HTTPS).</li>
<li>La base de datos, los discos y las fotos se almacenan cifrados.</li>
<li>Las fotos solo se muestran con enlaces temporales que vencen en minutos.</li>
<li>Tu sesión se guarda cifrada en tu celular y en nuestros servidores solo guardamos una huella (hash) de ella.</li>
<li>Solo el personal autorizado de Pati accede a los datos, y únicamente cuando lo necesita.</li>
</ul>
<p>Ningún sistema es infalible. Si ocurre un incidente que afecte tus datos, te informaremos y comunicaremos a la ANPD conforme a la ley.</p>'''),
        sec("derechos", "Tus derechos",
            "Puedes ver, corregir o borrar tus datos, y oponerte a su uso. Escríbenos.",
            '''<p>Conforme a la Ley N.º 29733 y su reglamento, puedes ejercer en cualquier momento tus derechos de <strong>información, acceso, rectificación, cancelación y oposición</strong>, así como retirar tu consentimiento para finalidades opcionales.</p>
<p>Escríbenos a %s desde el número registrado en tu cuenta, indicando qué derecho quieres ejercer. Para proteger tu cuenta podemos pedirte verificar tu identidad. Responderemos dentro de los plazos que establece la ley.</p>
<p>Si no estás conforme con nuestra respuesta, puedes presentar una reclamación ante la Autoridad Nacional de Protección de Datos Personales del Ministerio de Justicia y Derechos Humanos.</p>''' % contact),
        sec("eliminar", "Eliminar tu cuenta",
            "Puedes solicitar el cierre en la app o en esta web.",
            '''<p>Puedes solicitar el cierre desde la app o la web, incluso con una cuenta suspendida. Al confirmar, cerramos las sesiones y comenzamos el borrado. Respondemos en un máximo ordinario de 10 días hábiles desde el día siguiente a la solicitud. Si hace falta una ampliación justificada, te lo comunicaremos dentro de ese plazo. Si vuelves a registrarte, tu nueva cuenta empieza desde cero. Solo conservamos, por el plazo indicado y únicamente para ese fin:</p>''' + table(["Dato", "Por qué", "Plazo"], label="Datos que conservamos tras eliminar la cuenta", rows=RETAINED_ROWS) + '''<p>El proceso paso a paso está en <a href="/eliminar-cuenta/">pati.pe/eliminar-cuenta</a>.</p>'''),
        sec("menores", "Menores de edad",
            "Pati es solo para mayores de 18 años.",
            '''<p>Pati está dirigida a personas mayores de 18 años. No recogemos a sabiendas datos de menores; si detectamos una cuenta de un menor, la eliminaremos.</p>'''),
        sec("web", "Nuestro sitio web",
            "La web no usa cookies de seguimiento.",
            '''<p>En pati.pe no usamos cookies de publicidad ni de seguimiento. Si nos escribes por el formulario de contacto, usamos tus datos solo para responderte y los conservamos según la sección <a href="#conservacion">Cuánto tiempo guardamos tus datos</a>.</p>'''),
        sec("cambios", "Cambios a esta política",
            "Si cambiamos algo importante, te avisamos antes.",
            '''<p>Podemos actualizar esta política cuando cambie la app o la ley. Si el cambio es importante, te avisaremos en la app y en nuestras redes antes de que entre en vigencia. Siempre encontrarás aquí la versión vigente y su fecha.</p>'''),
    ]
    intro = '<p class="legal-intro">En Pati cuidamos tus datos como nos gustaría que cuiden los nuestros. Aquí te contamos, en palabras simples, qué datos usamos, para qué y cuáles son tus derechos.</p>'
    return render(S, intro, updated="30 de diciembre de 2026")


# ----------------------------------------------------------------- términos
def terms(L, email, wa_link, wa_human):
    contact = '<a href="mailto:%s">%s</a> o por WhatsApp al <a href="%s">%s</a>' % (email, email, wa_link, wa_human)
    S = [
        sec("resumen", "Lo más importante", "",
            '''<ul class="checks">
<li>Pati conecta a quien quiere comprar con vendedores cercanos. No vende productos ni cobra las compras.</li>
<li>El precio, el pago, la entrega y la garantía se acuerdan entre comprador y vendedor.</li>
<li>Para el comprador, Pati es gratis. El vendedor usa 1 crédito por oferta y recibe créditos gratis.</li>
<li>Durante el lanzamiento no vendemos créditos: todo es gratis. Si eso cambia, avisamos antes.</li>
<li>Pati es para mayores de 18 años y exige un trato honesto y respetuoso.</li>
<li>Puedes denunciar y bloquear a otros usuarios. Revisamos las denuncias en un máximo de 24 horas.</li>
</ul>'''),
        sec("aceptacion", "Quiénes somos y aceptación",
            "Al usar Pati aceptas estas reglas.",
            '''<p>Pati es una app y un servicio de <strong>%s</strong> (RUC %s, domicilio en %s, Perú). Estos Términos y condiciones regulan el uso de la app Pati, del asistente de WhatsApp y del sitio pati.pe.</p>
<p>Al crear una cuenta o usar el servicio aceptas estos Términos y nuestra <a href="/privacidad/">Política de privacidad</a>. Si no estás de acuerdo, no uses Pati.</p>''' % (L["name"], L["ruc"], L["address"])),
        sec("requisitos", "Quién puede usar Pati",
            "Mayores de 18 años con datos verdaderos. Los vendedores, con un negocio real.",
            '''<ul>
<li>Debes tener 18 años o más.</li>
<li>Los datos que registras deben ser verdaderos y estar actualizados. Cada persona puede tener una sola cuenta.</li>
<li>Si te registras como vendedor, declaras que tienes un negocio real y que el RUC que registras te pertenece.</li>
<li>Eres responsable de lo que se haga desde tu cuenta y de mantener el acceso a tu celular.</li>
</ul>'''),
        sec("servicio", "Cómo funciona el servicio",
            "Publicas un pedido, te llegan ofertas de vendedores cercanos y tú eliges.",
            '''<ol>
<li>El comprador publica una solicitud desde la app o desde nuestro asistente de WhatsApp.</li>
<li>Pati la envía, de forma automática, a vendedores del rubro cercanos a su ubicación, que tienen un tiempo limitado para responder.</li>
<li>Los vendedores interesados envían su oferta y el comprador ve el precio, la tienda y la ruta.</li>
<li>El comprador decide si acepta alguna oferta y la compra se concreta directamente con el vendedor.</li>
</ol>
<p>Pati no garantiza que toda solicitud reciba ofertas, ni el resultado de una compra.</p>'''),
        sec("intermediario", "Pati es un intermediario",
            "La compra es entre comprador y vendedor. Pati no cobra ni recibe esos pagos.",
            '''<p>Pati es una plataforma que pone en contacto a compradores y vendedores. <strong>No vende los productos, no es parte de la compraventa y no cobra ni recibe pagos por las compras.</strong> Si alguien te pide pagar “a Pati” por una compra, es un fraude: denúncialo.</p>
<p>El vendedor es el único responsable de sus ofertas: precio, disponibilidad, calidad, entrega, comprobantes de pago y garantías, y de cumplir el Código de Protección y Defensa del Consumidor y demás normas aplicables a su negocio.</p>'''),
        sec("creditos", "Créditos para vendedores",
            "1 crédito = 1 oferta. Empiezas con 20 y recibes 15 cada mes, gratis.",
            '''<ul>
<li>Enviar una oferta a una solicitud usa <strong>1 crédito</strong>.</li>
<li>Al registrarte como vendedor recibes <strong>20 créditos de bienvenida</strong>, una vez por cuenta.</li>
<li>Cada mes calendario recibes <strong>15 créditos gratis</strong>. Los créditos que no uses se acumulan. Si pasas varios meses sin usar Pati, al volver se suman las cuotas pendientes.</li>
<li><strong>Referidos:</strong> si un vendedor nuevo aplica tu código en Mis créditos antes de añadir su primer producto, recibe 10 créditos al añadirlo. Tú recibes 10 créditos cuando envía su primera oferta.</li>
<li>Los créditos no son dinero: no se pueden canjear por dinero, transferir ni vender.</li>
<li>Podemos anular créditos obtenidos con trampa, por ejemplo con cuentas falsas para aprovechar referidos.</li>
</ul>
<p><strong>Compra de créditos.</strong> Durante el lanzamiento Pati no vende créditos: el servicio es gratuito. Si más adelante habilitamos la compra de paquetes, te informaremos los precios, el medio de pago y sus condiciones antes de que esté disponible y actualizaremos estos Términos. Por ahora no hay recargas de pago ni cobros por Yape.</p>'''),
        sec("reglas", "Lo que no está permitido",
            "Nada ilegal, falso ni abusivo.",
            '''<p>En Pati no está permitido:</p>
<ul>
<li>Pedir u ofrecer productos ilegales o cuya venta esté restringida: drogas, armas, municiones, medicamentos que requieren receta, productos falsificados o robados, fauna silvestre, documentos o datos personales de terceros, entre otros.</li>
<li>Publicar ofertas falsas, cambiar el precio ofrecido de forma abusiva o no responder después de comprometerse.</li>
<li>Acosar, amenazar, discriminar o insultar a otras personas.</li>
<li>Publicar contenido sexual, violento o que infrinja derechos de terceros.</li>
<li>Suplantar a otra persona o negocio, o crear cuentas falsas o múltiples.</li>
<li>Usar Pati para enviar spam o publicidad no relacionada con una solicitud.</li>
<li>Copiar datos de la app con programas automáticos o intentar vulnerar su seguridad.</li>
</ul>'''),
        sec("calificaciones", "Calificaciones, denuncias y bloqueo",
            "Puedes calificar, denunciar y bloquear. Revisamos cada denuncia en un máximo de 24 horas.",
            '''<p><strong>Calificar.</strong> Al cerrar una solicitud, el comprador puede calificar al vendedor de 1 a 5 y dejar un comentario honesto.</p>
<p><strong>Denunciar.</strong> Si compras, puedes denunciar una oferta o al vendedor desde el detalle de tu solicitud. Si vendes, puedes denunciar una solicitud desde el perfil del comprador y un comentario desde «Calificaciones recibidas». Si también quieres bloquear a la otra persona, envía primero la denuncia. Denunciar no bloquea a nadie ni modifica la calificación. También puedes escribirnos a hola@pati.pe o por WhatsApp.</p>
<p><strong>Bloquear.</strong> Tanto compradores como vendedores pueden bloquear a la otra persona desde su perfil en la app. Mientras haya un bloqueo en cualquier sentido, el vendedor no podrá ver las solicitudes del comprador ni responderlas, y el comprador dejará de ver sus ofertas. Puedes retirar tu bloqueo desde «Usuarios bloqueados» en tu perfil.</p>
<p><strong>Cómo moderamos.</strong> Una persona del equipo de Pati revisa cada denuncia en un máximo de 24 horas. Según la gravedad, podemos:</p>
<ul>
<li>retirar el contenido o la oferta denunciada;</li>
<li>advertir al usuario;</li>
<li>suspender la cuenta de forma temporal;</li>
<li>cerrar la cuenta de forma definitiva y, si corresponde, informar a las autoridades.</li>
</ul>
<p>Las calificaciones o denuncias falsas también incumplen estos Términos.</p>'''),
        sec("suspension", "Suspensión y cierre de cuenta",
            "Podemos suspender cuentas que incumplan. Puedes solicitar el cierre incluso si tu cuenta está suspendida.",
            '''<p>Podemos suspender o cerrar una cuenta que incumpla estos Términos, ponga en riesgo a otros usuarios o lo exija una autoridad. Cuando sea posible te explicaremos el motivo, y puedes escribirnos si crees que es un error.</p>
<p>Puedes dejar de usar Pati y <a href="/eliminar-cuenta/">eliminar tu cuenta</a> cuando quieras. Al confirmar <strong>pierdes tus créditos gratuitos</strong>. Actualmente no vendemos créditos.</p>
<p><strong>Cuentas suspendidas.</strong> Puedes pedir el cierre desde la web aunque no puedas acceder a la app. Solo conservaremos evidencia necesaria y justificada para atender denuncias o prevenir fraude.</p>
<p><strong>Volver a Pati.</strong> Después de eliminar tu cuenta puedes crear una nueva, incluso con el mismo celular. Empezará desde cero: no recuperarás tus datos, créditos, solicitudes, ofertas ni calificaciones anteriores. Podrás recibir los beneficios de bienvenida vigentes.</p>'''),
        sec("contenido", "Tu contenido y nuestra marca",
            "Tus fotos y textos siguen siendo tuyos; nos permites mostrarlos en Pati.",
            '''<p>Conservas los derechos sobre las fotos y textos que publicas. Nos das permiso, gratuito y mientras tengas el contenido publicado, para alojarlo y mostrarlo dentro de Pati con el fin de prestar el servicio. Declaras que tienes derecho a publicar ese contenido.</p>
<p>La marca Pati, su logo, diseño y software pertenecen a %s. No puedes usarlos sin nuestra autorización.</p>''' % L["name"]),
        sec("disponibilidad", "Disponibilidad y cambios del servicio",
            "Pati está en sus primeras versiones: puede tener fallas y va a cambiar.",
            '''<p>Pati es un servicio nuevo que mejoramos constantemente con la comunidad. Puede tener interrupciones o errores, y podemos agregar, cambiar o retirar funciones. Si un cambio afecta de forma importante cómo usas Pati, te avisaremos antes.</p>'''),
        sec("responsabilidad", "Responsabilidad",
            "Respondemos por nuestro servicio, no por las compras entre usuarios.",
            '''<p>Pati responde por la prestación de su propio servicio conforme a la ley. Como no es parte de la compraventa, no responde por los productos, precios, entregas, pagos o garantías acordados entre comprador y vendedor, ni por la conducta de los usuarios, sin perjuicio de que atendamos tus denuncias y colaboremos con las autoridades.</p>
<p>Nada en estos Términos limita los derechos que te reconoce el Código de Protección y Defensa del Consumidor ni otras normas que no pueden ser renunciadas.</p>'''),
        sec("cambios", "Cambios a estos Términos",
            "Si cambiamos algo importante, te avisamos antes.",
            '''<p>Podemos actualizar estos Términos. Si el cambio es importante, te avisaremos en la app y en nuestras redes antes de que entre en vigencia. Si sigues usando Pati después de esa fecha, aceptas la nueva versión.</p>'''),
        sec("ley", "Ley aplicable y reclamos",
            "Aplica la ley peruana. Puedes reclamar en nuestro Libro de Reclamaciones.",
            '''<p>Estos Términos se rigen por las leyes de la República del Perú. Puedes presentar reclamos o quejas en nuestro <a href="/libro-de-reclamaciones/">Libro de Reclamaciones</a> y acudir a Indecopi. Cualquier controversia se someterá a los jueces y tribunales de Lima, sin perjuicio de los derechos que la ley reconoce a los consumidores.</p>'''),
        sec("contacto", "Contacto",
            "",
            '''<p>Escríbenos a %s. Atendemos de lunes a viernes, de 8 a. m. a 8 p. m.</p>''' % contact),
    ]
    intro = '<p class="legal-intro">Estas son las reglas para usar Pati. Las escribimos para que se entiendan: cada sección empieza con un resumen “en simple”.</p>'
    return render(S, intro, updated="30 de diciembre de 2026")


# ----------------------------------------------------------------- eliminar cuenta
# Lo que se conserva tras eliminar la cuenta (Google Play pide decirlo en la URL de eliminación).
RETAINED_ROWS = [
    ["Identificador técnico anterior, sin celular ni perfil", "Evitar que operaciones atrasadas restauren datos eliminados", "Hasta 2 años después del cierre"],
    ["Referencia del trámite y registros de auditoría de datos personales", "Acreditar la atención y la seguridad del tratamiento", "Al menos 2 años"],
    ["Correo de contacto del trámite", "Comunicar el resultado", "Hasta confirmar el envío del resultado final. Si hay una incidencia, hasta aclararla."],
    ["Hojas del Libro de Reclamaciones que presentaste", "Lo exige el reglamento del Libro de Reclamaciones", "Al menos 2 años desde su presentación"],
    ["Denuncias y sanciones por fraude o abuso", "Evitar que se vuelva a defraudar y atender reclamos o procesos", "Mientras dure el caso, hasta 2 años"],
    ["Puntuaciones que diste a otros vendedores", "Mantener su reputación sin identificarte ni guardar tus comentarios", "Solo en totales anónimos mientras exista el vendedor"],
    ["Registros técnicos ordinarios", "Seguridad del servicio", "30 días"],
]


def delete_account(email, wa_link, wa_human):
    RETAINED = table(["Dato", "Por qué", "Plazo"], label="Datos que conservamos", rows=RETAINED_ROWS)
    return '''<section class="trust legal">
  <div class="wrap legal-wrap prose">
    <p class="legal-intro">También puedes solicitar el cierre si usaste Pati por WhatsApp o si tu cuenta está suspendida.</p>
    <form id="closure" class="card claim-form" hidden method="post" autocomplete="off">
      <progress max="4" value="1" aria-label="Avance de la solicitud"></progress>
      <fieldset>
        <legend>1. Verifica tu celular</legend>
        <label>Celular registrado en Pati<input id="close-phone" type="tel" autocomplete="tel" inputmode="tel" placeholder="987 654 321" required maxlength="18"></label>
        <p>Enviaremos un código por SMS para verificar que la cuenta es tuya.</p>
      </fieldset>
      <fieldset disabled hidden>
        <legend>2. Ingresa el código del SMS</legend>
        <label>Código de 6 dígitos<input id="close-sms" required pattern="[0-9]{6}" inputmode="numeric" maxlength="6" autocomplete="one-time-code"></label>
      </fieldset>
      <fieldset disabled hidden>
        <legend>3. Revisa qué perderás</legend>
        <p>Cerraremos tus sesiones y eliminaremos tus perfiles, pedidos, ofertas, ubicaciones, fotos, tiendas, favoritos y productos. No podrás recuperarlos.</p>
        <strong id="close-balance"></strong>
        <label>Correo de contacto<input id="close-email" type="email" required maxlength="254" autocomplete="email"></label>
        <p class="hint">Solo para verificar el correo y comunicar el resultado. Al confirmar el envío de la respuesta final, retiraremos la dirección del trámite.</p>
        <label class="check"><input required type="checkbox"> Entiendo que la eliminación es irreversible y que perderé mi saldo gratuito.</label>
      </fieldset>
      <fieldset disabled hidden>
        <legend>4. Confirma la eliminación</legend>
        <label>Código de 8 dígitos enviado a tu correo<input id="close-code" required pattern="[0-9]{8}" maxlength="8" inputmode="numeric" autocomplete="one-time-code"></label>
        <p>El código vence en 15 minutos. Al confirmar, tu cuenta se bloqueará de inmediato y comenzará el borrado.</p>
      </fieldset>
      <p role="alert" hidden></p>
      <button class="btn" type="submit">Enviar código por SMS</button>
      <button class="secondary" type="button" id="close-resend" hidden>Reenviar código</button>
      <button class="secondary" type="button" id="close-reset" hidden>Cancelar y volver al inicio</button>
      <div id="close-done" hidden role="status" tabindex="-1">
        <h2>Solicitud recibida</h2><p>Cerramos tus sesiones. Te enviaremos el resultado por correo. Guarda tu referencia.</p><output></output>
      </div>
    </form>
    <div class="steps-legal">
      <article class="card"><h2>Desde la app</h2><ol><li>Abre Pati e inicia sesión.</li><li>Entra a tu <strong>Perfil</strong>.</li><li>Elige <strong>Eliminar mi cuenta o datos</strong>, luego <strong>Eliminar mi cuenta</strong> y verifica tu celular y correo antes de confirmar.</li></ol></article>
      <article class="card"><h2>¿Necesitas ayuda?</h2><p>Si no tienes acceso al celular o al formulario, contáctanos para verificar tu identidad y atender tu solicitud.</p>
        <a class="btn wa" href="%s">[[wa]]Pedir por WhatsApp</a>
        <p>o al correo <a href="mailto:%s?subject=Eliminar%%20mi%%20cuenta%%20de%%20Pati">%s</a> indicando tu número de celular. Para proteger tu cuenta, podemos pedirte confirmar que eres el titular.</p></article>
    </div>
    <h2>Qué se elimina</h2>
    <ul><li>Tu cuenta y perfil: nombre, celular, distrito, fecha de nacimiento y género.</li><li>Si eres vendedor: tu perfil de negocio, catálogo, fotos, ofertas, créditos y código de referido.</li><li>Tus solicitudes, sus fotos y la ubicación con que se crearon, y tus favoritos.</li><li>Los comentarios que nos enviaste desde la app y tu historial de notificaciones.</li><li>El token de notificaciones de tu dispositivo y tu perfil en la analítica de uso.</li></ul>
    <h2>Antes de eliminarla, ten en cuenta</h2>
    <ul><li><strong>Pierdes todos tus créditos gratuitos.</strong> Te mostraremos tu saldo antes de confirmar si eres vendedor.</li><li><strong>Puedes volver cuando termine el proceso</strong> creando una cuenta nueva, incluso con el mismo celular. Empezará desde cero, como cualquier cuenta nueva: no recuperarás nada de lo eliminado.</li></ul>
    <h2>Plazo</h2>
    <p>Al confirmar, tu sesión se cierra y tu cuenta deja de estar disponible de inmediato. Nuestro objetivo es eliminar los datos operativos en 24 horas. Respondemos en un máximo ordinario de <strong>10 días hábiles</strong> desde el día siguiente de la solicitud. Si se requiere una ampliación justificada te avisaremos dentro de ese plazo. Las copias de recuperación protegidas expiran según su ciclo. Al restaurarlas volvemos a aplicar las eliminaciones antes de dar acceso.</p>
    <h2>Qué conservamos y por cuánto tiempo</h2>
    <p>Solo conservamos lo siguiente, por los motivos indicados y únicamente para ese fin. Vencido el plazo, lo eliminamos.</p>
''' % (wa_link, email, email) + RETAINED + '''    <p>Más detalles en nuestra <a href="/privacidad/">Política de privacidad</a>.</p>
  </div>
</section>'''


# ----------------------------------------------------------------- libro de reclamaciones
def claims_book(L, email, mode, endpoint, esc):
    """Hoja de Reclamación virtual según el Anexo I del Reglamento del Libro de Reclamaciones
    (DS 011-2011-PCM y modificatorias). mode="live" envía al backend (correlativo + copia por
    correo); mode="email" genera la hoja en pantalla para enviarla por correo o WhatsApp."""
    return '''<section class="trust legal">
  <div class="wrap legal-wrap">
    <div class="card claim-head">
      <div><span class="kicker-dark">Hoja de Reclamación virtual</span><h2>Libro de Reclamaciones</h2></div>
      <div class="legal-data">
        <span><strong>Proveedor:</strong> {name}</span><span><strong>RUC:</strong> {ruc}</span><span><strong>Domicilio:</strong> {addr}</span>
        <span><strong>Fecha:</strong> <span data-today>hoy</span></span>
      </div>
    </div>

    <div class="claim-defs">
      <p><strong>Reclamo:</strong> disconformidad relacionada con los productos o servicios.</p>
      <p><strong>Queja:</strong> disconformidad no relacionada con los productos o servicios, o malestar o descontento respecto a la atención al público.</p>
    </div>

    <form class="card claim-form" data-claim data-mode="{mode}" data-endpoint="{endpoint}" data-mailto="{email}" novalidate>
      <fieldset>
        <legend><span class="n">1</span>Identificación del consumidor reclamante</legend>
        <label>Nombres y apellidos<input name="name" autocomplete="name" required maxlength="120"></label>
        <div class="row2">
          <label>Tipo de documento<select name="docType" required><option>DNI</option><option value="CE">Carné de extranjería</option><option>Pasaporte</option></select></label>
          <label>Número de documento<input name="docNumber" required maxlength="12" autocapitalize="characters" inputmode="text"></label>
        </div>
        <label>Domicilio<input name="address" autocomplete="street-address" required maxlength="200"></label>
        <div class="row2">
          <label>Teléfono<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required maxlength="20"></label>
          <label>Correo electrónico<input name="email" type="email" autocomplete="email" autocapitalize="none" required maxlength="160"></label>
        </div>
        <label class="check"><input name="isMinor" type="checkbox" id="minor"><span>Soy menor de edad</span></label>
        <div class="guardian">
          <p class="hint">Si eres menor de edad, completa los datos de tu padre, madre o apoderado.</p>
          <div class="row2">
            <label>Nombre del padre, madre o apoderado<input name="guardianName" maxlength="120"></label>
            <label>Su documento de identidad<input name="guardianDoc" maxlength="12" autocapitalize="characters"></label>
          </div>
        </div>
      </fieldset>

      <fieldset>
        <legend><span class="n">2</span>Identificación del bien contratado</legend>
        <div class="radios" role="radiogroup" aria-label="Tipo de bien contratado">
          <label class="radio"><input type="radio" name="itemType" value="producto" required><span>Producto</span></label>
          <label class="radio"><input type="radio" name="itemType" value="servicio" checked><span>Servicio</span></label>
        </div>
        <label>Monto reclamado (S/) <small>(opcional)</small><input name="amount" inputmode="decimal" maxlength="12" placeholder="0.00"></label>
        <label>Descripción<textarea name="itemDescription" rows="2" required maxlength="1000" placeholder="Por ejemplo: uso de la app Pati, oferta de un vendedor, atención por WhatsApp"></textarea></label>
      </fieldset>

      <fieldset>
        <legend><span class="n">3</span>Detalle de la reclamación y pedido del consumidor</legend>
        <div class="radios" role="radiogroup" aria-label="Tipo de reclamación">
          <label class="radio"><input type="radio" name="claimType" value="reclamo" required checked><span>Reclamo</span></label>
          <label class="radio"><input type="radio" name="claimType" value="queja"><span>Queja</span></label>
        </div>
        <label>Detalle<textarea name="detail" rows="5" required maxlength="3000"></textarea></label>
        <label>Pedido<textarea name="request" rows="3" required maxlength="1500" placeholder="¿Qué solicitas a Pati?"></textarea></label>
      </fieldset>

      <label class="hp" aria-hidden="true">No llenar<input name="website" tabindex="-1" autocomplete="off"></label>
      <label class="check"><input name="accept" type="checkbox" required><span>Declaro que la información es verdadera y acepto el contenido de esta hoja. Pati tratará mis datos para atender mi reclamo, según su <a href="/privacidad/">política de privacidad</a>.</span></label>
      <button class="btn" type="submit">Enviar hoja de reclamación</button>
      <p class="form-status" role="status" aria-live="polite"></p>
    </form>

    <div class="claim-result card" hidden tabindex="-1">
      <span class="kicker-dark">Hoja de Reclamación</span>
      <h2>N.º <span data-number></span></h2>
      <p class="claim-next"></p>
      <div class="claim-actions"></div>
      <pre class="claim-copy"></pre>
    </div>

    <div class="claim-notes">
      <p>La formulación del reclamo no impide acudir a otras vías de solución de controversias ni es requisito previo para interponer una denuncia ante el Indecopi.</p>
      <p>Pati deberá dar respuesta al reclamo o queja en un plazo no mayor a <strong>quince (15) días hábiles</strong> improrrogables.</p>
    </div>
  </div>
</section>'''.format(name=L["name"], ruc=L["ruc"], addr=L["address"], mode=mode, endpoint=esc(endpoint), email=email)

# Guía para publicar Pati en las tiendas: privacidad y requisitos

Basada en cómo funciona la app según el equipo de la app (2026-10-20) y en la
política publicada en https://pati.pe/privacidad/. Si la app cambia, actualizar
esta guía, `tools/site/legal.py` y los formularios de las tiendas a la vez.

## URLs para las fichas

| Campo | URL |
|---|---|
| Política de privacidad (Google Play y App Store) | https://pati.pe/privacidad/ |
| Términos (pantalla de login de la app) | https://pati.pe/terminos/ |
| Eliminación de cuenta (Google Play → Data safety) | https://pati.pe/eliminar-cuenta/ |
| Soporte / contacto | https://pati.pe/contacto/ · hola@pati.pe |

## Pendientes en la app antes de enviar (bloqueantes)

1. **Verificar la eliminación de cuenta** desde Perfil → Eliminar mi cuenta o datos y desde la web sin instalar la app. Probar con una cuenta suspendida y una creada por WhatsApp. Comprobar el saldo, los dos códigos, el bloqueo de sesiones, la referencia, la respuesta final y el alta posterior. Verificar también el despliegue de la API en `https://api.pati.pe/auth/privacy-requests/web`. El formulario nunca debe apuntar a producción en una prueba con datos ficticios. Interceptar las llamadas o probar la compilación en un entorno aislado.
2. **Ocultar la compra de créditos** (Culqi/Yape) y cualquier precio de paquetes en las versiones de tienda.
   Vender créditos dentro de la app con un pago externo infringe Apple 3.1.1 y la política de pagos de Google Play.
   Los términos dicen que en el lanzamiento no se venden créditos.
3. **Enlaces del login** “Términos” y “Política de Privacidad” → las URLs de arriba.
4. **Consentimiento de promociones**: casilla opcional, desmarcada por defecto, separada de aceptar los términos;
   guardar fecha y poder retirarlo.
5. **Retención**. Comprobar en producción la limpieza de pedidos y ofertas a los 12 meses, fotos a los 365 días,
   notificaciones y logs a los 30 días, estado del bot a las 24 h, y las copias del formulario de contacto.
   Seguir la [guía de conservación del formulario](retencion-contacto.md). Revisar también PostHog, Sentry y backups. El cierre de cuenta sigue pendiente de validación.
6. Verificar que **Gemini** y **TypeSafe AI** (LLM de relevancia, EE. UU.) se usen con planes que no entrenen modelos con nuestros datos, declararlos en Data safety y App Privacy, y que
   **Sentry** quede sin datos personales al mergearlo.

## Google Play → Data safety

- ¿Recopila o comparte datos? **Sí recopila.** Compartir: **No** (los proveedores que tratan datos por encargo no cuentan como “compartir”).
- ¿Datos cifrados en tránsito? **Sí.** ¿Los usuarios pueden pedir la eliminación? **Sí** → https://pati.pe/eliminar-cuenta/

| Categoría Google | Tipo | Finalidad | Obligatorio |
|---|---|---|---|
| Ubicación | Precisa y aproximada | Funcionalidad de la app | Sí |
| Información personal | Nombre | Funcionalidad, gestión de la cuenta (+ marketing si acepta promociones) | Sí |
| Información personal | Dirección de correo electrónico (si se habilita el trámite de privacidad en la app) | Funcionalidad y gestión de la cuenta, sin publicidad | Opcional para usar Pati, necesario para ese trámite |
| Información personal | Número de teléfono | Gestión de la cuenta, funcionalidad | Sí |
| Información personal | Dirección (negocio del vendedor) | Funcionalidad | Sí (vendedores) |
| Información personal | Otra información (distrito, fecha de nacimiento, género, RUC) | Funcionalidad, gestión de la cuenta | Sí |
| Fotos y videos | Fotos | Funcionalidad | No |
| Mensajes | Otros mensajes (asistente de WhatsApp) | Funcionalidad | No |
| Actividad en la app | Interacciones con la app | Analítica | Sí |
| Actividad en la app | Otro contenido generado (solicitudes, ofertas, calificaciones, denuncias) | Funcionalidad, prevención de fraude | Sí |
| Información y rendimiento | Registros de fallos y diagnósticos (Sentry) | Analítica | Sí |
| Dispositivo u otros ID | Token de notificaciones | Funcionalidad | Sí |

Antes de habilitar la recepción en la app, revisar todas las versiones distribuidas y actualizar la [declaración de Google Play](https://support.google.com/googleplay/android-developer/answer/10787469?hl=es-419). El correo se verifica con un código de 15 minutos y se conserva durante la gestión del trámite. No es procesamiento efímero. Distinguir este flujo de los formularios independientes de la web.

No declarar: información financiera (no hay compras en el lanzamiento), contactos, audio, archivos, ID de publicidad.

## App Store → App Privacy

- **Tracking: No.** No hay SDK de publicidad ni se usa el IDFA.

| Tipo Apple | Vinculado al usuario | Finalidad |
|---|---|---|
| Contact Info → Name | Sí | App Functionality (+ Developer’s Marketing si acepta promociones) |
| Contact Info → Email Address (si se habilita el trámite en la app) | Sí, durante el trámite | App Functionality |
| Contact Info → Phone Number | Sí | App Functionality |
| Contact Info → Physical Address (vendedores) | Sí | App Functionality |
| Location → Precise Location y Coarse Location | Sí | App Functionality |
| User Content → Photos or Videos | Sí | App Functionality |
| User Content → Other User Content (solicitudes, ofertas, calificaciones, denuncias) | Sí | App Functionality |
| Identifiers → User ID (ID interno en PostHog) | Sí | Analytics, App Functionality |
| Usage Data → Product Interaction | Sí | Analytics |
| Diagnostics → Crash Data y Performance Data | No | App Functionality |
| Other Data → Other Data Types (fecha de nacimiento, género, distrito, RUC) | Sí | App Functionality |

## Riesgos que conviene revisar con un abogado cuando sea posible

1. Inscripción del banco de datos en el RNPDP (la política lo declara “en trámite”) y si aplica designar oficial de datos personales según el reglamento vigente de la Ley 29733.
2. Consentimiento para la transferencia internacional a EE. UU. y para promociones (cómo se recoge y registra en la app).
3. Cláusula de responsabilidad de los Términos frente al Código de Protección y Defensa del Consumidor.
4. Comprobantes de pago (SUNAT) cuando se habilite la venta de créditos.

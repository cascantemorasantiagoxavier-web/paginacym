/* ==========================================================
   negocio.js  ·  Datos y textos de su negocio
   Aquí cambia usted los datos sin tocar el resto de la página.
   Lo que dice "" (vacío) no se muestra hasta que lo escriba.
   En los textos, {envio}, {iva}, {horario}, {telefono}, {nombre},
   {direccion}, {correo} y {responsable} se llenan solos.
   ========================================================== */
window.NEGOCIO = {
  nombre: "Distribuidora C y M",
  lema: "Todo en ferretería",
  whatsapp: "50688957918",            // solo números, con el 506 al inicio
  telefono: "8895-7918",
  correo: "",                          // ← escriba aquí su correo
  ciudad: "Acosta",
  direccion: "Acosta, Costa Rica",     // ← agregue las señas exactas
  horario: "Lunes a viernes, de 7:00 am a 5:00 pm",
  horarioGoogle: { dias: ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], abre: "07:00", cierra: "17:00" },
  mapaEmbed: "",                       // ← enlace de Google Maps > Compartir > Insertar un mapa (solo lo que va dentro de src="...")
  redes: { facebook: "", instagram: "", tiktok: "" },   // ← enlaces completos
  nombreLegal: "",                     // ← nombre o razón social
  cedulaJuridica: "",                  // ← cédula
  envioGratisDesde: 110000,
  ivaIncluido: true,                   // ← ponga false si sus precios NO llevan IVA

  anuncios: [
    "🚚 Envío gratis en pedidos desde ₡{envio}",
    "💬 Haga su pedido por WhatsApp: {telefono}",
    "🕐 {horario}"
  ],

  beneficios: [
    { icono: "🚚", titulo: "Envío gratis", texto: "En pedidos desde ₡{envio}" },
    { icono: "💬", titulo: "Atención por WhatsApp", texto: "Le respondemos y confirmamos su pedido" },
    { icono: "🧾", titulo: "Precios claros", texto: "Precios en colones, {iva}" },
    { icono: "🛠️", titulo: "Las mejores marcas", texto: "Herramientas y ferretería para su obra" }
  ],

  pasos: [
    { titulo: "Busque y agregue", texto: "Escriba lo que necesita en el buscador y toque «Agregar» en cada producto." },
    { titulo: "Envíe su pedido", texto: "Abra «Pedido», escriba su nombre y toque «Pedir por WhatsApp». Se abre el chat con su lista lista." },
    { titulo: "Retire o reciba", texto: "Le confirmamos existencia y total por WhatsApp, y usted escoge retirar en la tienda o recibirlo." }
  ],

  faq: [
    ["¿Cómo hago un pedido?", "Agregue los productos, abra «Pedido», escriba su nombre y toque «Pedir por WhatsApp». Se abre un chat con nosotros con su lista completa y le confirmamos."],
    ["¿Puedo pagar en la página?", "Por ahora la página no cobra. El pago se coordina con nosotros cuando confirmamos su pedido por WhatsApp."],
    ["¿Los precios incluyen IVA?", "Los precios de la página son en colones, {iva}."],
    ["¿Cómo sé si hay existencia?", "La disponibilidad se confirma con cada pedido. Si un producto aparece como «Agotado», escríbanos y le avisamos cuándo vuelve."],
    ["¿Hacen envíos?", "Sí. El envío es gratis en pedidos desde ₡{envio}. Si su pedido es menor, le confirmamos por WhatsApp si hay costo de envío y cuánto."],
    ["¿Cuál es el horario?", "{horario}."],
    ["¿Puedo cambiar o devolver un producto?", "Sí, revise la política de <button type=\"button\" class=\"enlace-btn\" data-legal=\"cambios\">cambios y garantía</button> o escríbanos por WhatsApp."],
    ["No encuentro lo que busco", "Escríbanos por WhatsApp. Tenemos más productos de los que se ven aquí y con gusto le ayudamos."]
  ],

  quienes: [
    "{nombre} es una ferretería en {ciudad}, Costa Rica. Vendemos herramientas y materiales de las mejores marcas para el hogar, el taller y la obra.",
    "Queremos que comprar sea simple: usted busca, arma su pedido en esta página y nosotros lo atendemos por WhatsApp, con atención directa de la tienda."
  ],

  /* ----------------------------------------------------------
     TEXTOS LEGALES: son un BORRADOR para que usted los revise
     (idealmente con un abogado) antes de publicar la página.
     ---------------------------------------------------------- */
  legales: {
    privacidad: `
      <h2>Política de privacidad</h2>
      <p><small>Esta página cumple con la Ley N.° 8968, Protección de la Persona frente al Tratamiento de sus Datos Personales.</small></p>
      <h3>Quién es el responsable</h3>
      <p>{responsable}. Dirección: {direccion}. Teléfono y WhatsApp: {telefono}. Correo: {correo}.</p>
      <h3>Qué datos usamos</h3>
      <p>Solo los que usted escribe en esta página para hacer su pedido o consulta: su nombre, la dirección o señas de entrega (si pide envío), sus notas y los productos que eligió.</p>
      <h3>Para qué los usamos</h3>
      <p>Para atender su pedido o consulta. Los datos se envían a nuestro WhatsApp cuando usted toca «Pedir por WhatsApp» o «Enviar por WhatsApp». Desde ese momento el chat se rige también por las condiciones de WhatsApp.</p>
      <h3>Lo que se guarda en su dispositivo</h3>
      <p>Para su comodidad, la página guarda en su navegador (no en nuestros servidores) su pedido actual, sus favoritos, los productos que vio hace poco, sus búsquedas recientes y los datos de contacto que escribió, para no pedírselos otra vez. Puede borrarlos limpiando los datos del sitio en su navegador. No usamos cookies de publicidad ni de seguimiento.</p>
      <h3>Sus derechos</h3>
      <p>Usted puede pedirnos acceder a sus datos, corregirlos o eliminarlos. Escríbanos por WhatsApp o al correo indicado arriba.</p>
    `,
    terminos: `
      <h2>Términos y condiciones</h2>
      <h3>Quién vende</h3>
      <p>{responsable}. Dirección: {direccion}. Teléfono y WhatsApp: {telefono}. Correo: {correo}.</p>
      <h3>Precios</h3>
      <p>Los precios están en colones costarricenses (₡), {iva}. Si un precio tuviera un error evidente, se lo informaremos antes de confirmar su pedido.</p>
      <h3>Cómo funciona un pedido</h3>
      <p>El pedido que usted envía por WhatsApp es una solicitud. La compra se confirma cuando nosotros le respondemos con la existencia, el total y la forma de entrega. La disponibilidad se confirma con cada pedido.</p>
      <h3>Pago y entrega</h3>
      <p>Esta página no cobra. El pago y la entrega (retiro en la tienda o envío) se acuerdan con nosotros por WhatsApp. El envío es gratis en pedidos desde ₡{envio}.</p>
      <h3>Fotos y marcas</h3>
      <p>Las fotos son ilustrativas. Las marcas y nombres de productos pertenecen a sus dueños.</p>
      <h3>Ley aplicable</h3>
      <p>Estos términos se rigen por las leyes de Costa Rica.</p>
    `,
    cambios: `
      <h2>Cambios y garantía</h2>
      <h3>Cambios</h3>
      <p>Si necesita cambiar un producto, escríbanos por WhatsApp o visítenos con su factura o comprobante. Revisamos cada caso con usted.</p>
      <h3>Garantía</h3>
      <p>Los productos tienen la garantía del fabricante cuando aplica. Si un producto llega con defecto, avísenos lo antes posible por WhatsApp, con una foto si puede, y le ayudamos a resolverlo.</p>
      <h3>Contacto</h3>
      <p>WhatsApp y teléfono: {telefono}. {horario}.</p>
    `
  }
};

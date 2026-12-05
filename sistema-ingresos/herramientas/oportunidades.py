# 50 oportunidades. Los puntajes (1-5) son CRITERIO DEL ANALISTA, no mediciones.
# orden de scores: costo(bajo=5), automatizable, 24h, sin_empleados, recurrente, realismo_sin_audiencia, cobro_desde_CR
PAGOS = {
 "srv": "PayPal, Wise o transferencia/SINPE. Debe emitir factura electrónica a Hacienda.",
 "dig": "Gumroad o Polar (Costa Rica figura en sus listas de pago según fuentes de terceros); PayPal. Confirmar en cada sitio.",
 "ads": "Depende del programa (AdSense/YouTube/otros). Confirmar método de pago para Costa Rica en la página oficial.",
 "afi": "Según la red de afiliados: PayPal o transferencia. Confirmar si aceptan Costa Rica.",
 "saas": "Polar o PayPal. Stripe no está disponible en Costa Rica según una guía; confirmar en Stripe.",
 "loc": "SINPE Móvil y transferencia local; factura electrónica a Hacienda.",
 "pod": "Pago de la plataforma (Etsy/Printify, etc.). Confirmar país de pago en cada una.",
}
IA = "Claude u otro asistente para textos, código y estrategia."
# (nombre, cat, como_funciona, plataformas, costo_inicio, gratis, tiempo, dificultad, potencial, riesgos, automatizacion, scores)
O = [
("Landing pages para profesionales y pymes","srv","Se diseña y entrega un sitio de una página; cobro por proyecto y mantenimiento mensual.","GitHub Pages, Cloudflare Pages, WhatsApp","$0 (dominio opcional)",True,"5-10 h por sitio",2,"Medio","Hay que conseguir clientes; compite con constructores como Wix.","Plantillas + IA para textos; la venta es manual.",[5,2,2,2,3,4,4]),
("Montaje de tiendas Shopify para terceros","srv","Se configura la tienda de un cliente (diseño, productos, políticas) por una tarifa.","Shopify","$0 para empezar (plan de Shopify lo paga el cliente)",True,"8-15 h por tienda",3,"Medio","El cliente debe tener productos y proveedor; soporte posterior.","Catálogos y textos con IA.",[4,2,2,2,2,3,4]),
("Marketing de afiliados","afi","Se recomienda un producto y se cobra comisión por cada venta lograda.","Programas de afiliados, blog, redes","$0",True,"Constante; resultados en meses",3,"Bajo-Medio","Sin audiencia casi no hay ventas; las comisiones pueden cambiar.","Contenido y enlaces automatizables.",[5,4,5,5,4,2,3]),
("Blog monetizado con SEO","ads","Artículos que atraen visitas desde Google y ganan por anuncios o afiliados.","Blog estático, Search Console","$0 (dominio opcional)",True,"Meses antes de tener tráfico",3,"Bajo-Medio","El SEO tarda; Google puede cambiar su algoritmo.","Borradores con IA; revisión humana necesaria.",[4,4,5,5,3,2,3]),
("Canal automatizado de YouTube","ads","Videos con voz sintética y dibujos propios; ingresos por anuncios al entrar al programa de socios.","YouTube","$0",True,"Diario",3,"Bajo","YouTube no monetiza contenido masivo y repetitivo (política de julio de 2026).","Guion, voz y edición automatizables; la calidad debe cuidarse.",[5,3,5,5,3,1,3]),
("Contenido para TikTok","ads","Videos cortos que buscan alcance; ingresos por programas de creadores o enlaces.","TikTok","$0",True,"Diario",3,"Bajo","Depende del algoritmo; programas de pago no siempre llegan a Costa Rica.","Guiones y edición con IA.",[5,3,5,5,2,2,2]),
("Contenido para Instagram / UGC","ads","Publicaciones y reels; ingresos por marcas o enlaces.","Instagram","$0",True,"Diario",3,"Bajo","Crecer sin audiencia es lento.","Planificación de publicaciones con IA.",[5,3,4,5,2,2,3]),
("Productos digitales (guías, kits)","dig","Se crea una vez un archivo útil y se vende muchas veces.","Gumroad, Polar","$0",True,"10-30 h por producto",2,"Bajo-Medio","Hay que atraer compradores; mucha oferta similar.","Venta y entrega automáticas.",[5,4,5,5,3,3,4]),
("Libros electrónicos","dig","Se escribe un libro y se vende en plataformas digitales.","Amazon KDP, Gumroad","$0",True,"20-60 h por libro",3,"Bajo","Sin promoción casi no se vende; contenido de IA sin valor propio se rechaza.","Venta automática.",[5,4,5,5,3,3,4]),
("Plantillas digitales (Notion, Sheets, Excel)","dig","Plantillas listas para usar que resuelven una tarea concreta.","Gumroad, Polar, Etsy","$0",True,"5-15 h por plantilla",2,"Medio","Muchos competidores; se necesita un nicho claro.","Entrega automática.",[5,4,5,5,3,3,4]),
("Aplicaciones móviles","saas","Una app que cobra suscripción o muestra anuncios.","Tiendas de apps","Cuenta de desarrollador (pago)",False,"Meses",4,"Bajo","Costo de tiendas; mucha competencia; mantenimiento.","Cobro automático.",[3,3,5,4,4,2,3]),
("Herramientas de inteligencia artificial","saas","Un servicio que usa IA para resolver una tarea específica.","APIs de IA, Polar","Costo de uso de la IA",False,"Semanas",4,"Bajo-Medio","Costos de API; los grandes copian funciones.","Alta si el servicio funciona solo.",[4,4,5,5,4,2,3]),
("Chatbots para empresas","srv","Se instala un asistente de atención en WhatsApp o web para una empresa.","WhatsApp Business, plataformas de chatbots","$0-bajo",True,"10-20 h por cliente",3,"Medio","Reglas de WhatsApp; el cliente debe mantener la información al día.","Respuestas con IA.",[4,3,4,3,4,3,4]),
("Automatización de procesos empresariales","srv","Se conectan herramientas para eliminar tareas manuales de una pyme.","Make, n8n, Google Sheets","$0-bajo",True,"Por proyecto",3,"Medio","Cada cliente es distinto; soporte continuo.","Flujos reutilizables.",[5,3,3,2,4,3,4]),
("Diseño gráfico para negocios","srv","Logos, publicaciones y material impreso por encargo.","Canva, Figma, Upwork","$0",True,"Por encargo",2,"Bajo-Medio","Precios bajos en plataformas globales.","Borradores con IA.",[5,2,2,2,2,4,4]),
("Anuncios en Meta/Google para empresas","srv","Se gestionan campañas pagadas de un cliente por honorarios.","Meta Ads, Google Ads","$0 (el cliente paga la publicidad)",True,"Continuo",3,"Medio","Resultados no garantizados; el cliente puede culpar al anuncio.","Reportes automáticos.",[4,2,2,2,4,3,4]),
("Edición de video por encargo","srv","Se editan videos cortos o largos para creadores y empresas.","CapCut, DaVinci Resolve","$0",True,"Por encargo",2,"Medio","Precios bajos; plazos ajustados.","Subtítulos y cortes automáticos.",[5,2,3,2,2,4,4]),
("Sitios web para negocios locales con catálogo","loc","Páginas con catálogo y pedido por WhatsApp para ferreterías, restaurantes y comercios locales.","HTML estático, WhatsApp","$0",True,"8-15 h por sitio",2,"Medio","Convencer a negocios pequeños; mantenimiento.","Plantilla reutilizable.",[5,2,2,2,3,4,5]),
("Cursos digitales","dig","Lecciones en video o texto que se venden como curso.","Gumroad, Polar, YouTube","$0",True,"30-80 h",3,"Bajo","Crear confianza cuesta; muchos cursos gratis.","Venta automática.",[4,4,5,5,3,2,4]),
("Newsletters monetizadas","ads","Boletín por correo con patrocinios, afiliados o suscripción.","Plataformas de boletín","$0 (plan gratis)",True,"Semanal",2,"Bajo-Medio","Crecer la lista es lento.","Borradores con IA.",[5,4,5,5,4,2,3]),
("Directorios de empresas","ads","Un sitio que lista negocios de un nicho y cobra por destacar.","Sitio estático, Search Console","$0",True,"Semanas",2,"Bajo-Medio","Necesita tráfico antes de vender destacados.","Listados automatizables.",[5,4,5,5,4,3,3]),
("Bases de datos comerciales","dig","Listados de datos organizados para vender.","Gumroad","$0",True,"Semanas",3,"Bajo","Debe respetar la ley de protección de datos (Ley 8968) y los términos de las fuentes.","Recolección legal y limpieza.",[5,3,5,5,3,2,3]),
("Herramientas SaaS por suscripción","saas","Software en línea con cobro mensual.","Hosting, Polar","Bajo-medio",False,"Meses",4,"Bajo-Medio","Adquirir clientes; mantenimiento.","Cobro y soporte automatizables.",[3,4,5,4,5,2,3]),
("Extensiones de navegador","saas","Pequeñas utilidades en Chrome/Edge, gratis con versión de pago.","Chrome Web Store","Cuota única de desarrollador",False,"Semanas",3,"Bajo","Poca descubribilidad; cambios de la tienda.","Cobro automatizado.",[5,4,5,5,3,2,3]),
("Fotografías digitales","dig","Fotos propias en bancos de imágenes.","Bancos de imágenes","$0",True,"Continuo",2,"Bajo","Pagos muy bajos por foto.","Subida por lotes.",[5,4,5,5,2,2,3]),
("Servicios de traducción","srv","Traducir textos inglés-español.","Upwork, directo","$0",True,"Por encargo",2,"Bajo-Medio","La IA bajó los precios; calidad humana de revisión es el valor.","Primer borrador con IA.",[5,2,3,2,2,4,4]),
("Asistencia virtual","srv","Tareas administrativas remotas para clientes.","Upwork, directo","$0",True,"Por horas",1,"Medio","Vende horas, no escala.","Poca.",[5,1,2,1,3,4,4]),
("Sistemas de generación de clientes potenciales","srv","Se arma una página y un flujo que capta contactos para un negocio.","Páginas, WhatsApp, correo","$0-bajo",True,"Por proyecto",3,"Medio","Resultados dependen del tráfico del cliente.","Seguimiento automático.",[4,3,4,3,4,3,4]),
("Impresión bajo demanda (camisetas, tazas)","pod","Diseños impresos y enviados por un tercero al vender.","Printify, Etsy","$0 (Etsy cobra por publicación)",True,"Diseño por producto",2,"Bajo","Márgenes pequeños; mucha competencia; derechos de autor.","Cumplimiento por la plataforma.",[5,4,5,5,2,3,3]),
("Marketplaces especializados","saas","Un sitio que une compradores y vendedores de un nicho.","Hosting, pasarela de pago","Medio",False,"Meses",5,"Bajo","Problema del huevo y la gallina; pagos y confianza.","Parcial.",[3,3,5,3,4,1,3]),
("Packs de recursos descargables","dig","Conjuntos de iconos, mockups, hojas de cálculo o textos listos.","Gumroad, Polar","$0",True,"5-20 h",2,"Bajo-Medio","Mucha competencia gratuita.","Entrega automática.",[5,4,5,5,3,3,4]),
("Gestión de redes sociales para negocios","srv","Se publican y analizan las redes de un negocio por cuota mensual.","Meta Business Suite, Canva","$0",True,"Continuo",2,"Medio","Cliente exigente; depende del algoritmo.","Programación de publicaciones.",[5,2,2,2,4,4,4]),
("Sistemas de reservas online","loc","Agenda de citas con confirmación para clínicas, barberías y talleres.","Formularios, calendarios, WhatsApp","$0-bajo",True,"10-20 h por cliente",3,"Medio","Soporte; hay software barato ya hecho.","Recordatorios automáticos.",[4,3,5,3,4,3,5]),
("Comparadores de precios","afi","Un sitio que compara productos y gana por comisión.","Sitio estático, afiliados","$0",True,"Semanas",3,"Bajo","Los datos de precios cambian; permisos de las tiendas.","Actualización automática.",[4,4,5,5,3,2,3]),
("Herramientas web de productividad","saas","Utilidades en línea gratuitas con anuncios o versión pro.","Sitio estático","$0",True,"Semanas por herramienta",2,"Bajo-Medio","Necesita tráfico de búsqueda.","Muy alta.",[5,4,5,5,3,3,4]),
("Sitios web especializados con publicidad","ads","Sitios de nicho que ganan por anuncios.","Sitio estático, AdSense","$0",True,"Meses",3,"Bajo","Aprobación de anuncios; tráfico lento.","Contenido con IA y revisión.",[5,4,5,5,3,2,3]),
("Investigación de mercado por encargo","srv","Informes breves sobre un mercado para un cliente.","Búsqueda web, Sheets","$0",True,"Por encargo",3,"Bajo-Medio","Credibilidad; datos verificables.","Resumen con IA.",[5,2,2,2,2,3,4]),
("Cotizadores y generadores de presupuestos","saas","Herramienta web para armar cotizaciones y presupuestos en PDF para pequeños negocios.","Sitio estático (sin servidor)","$0",True,"Ya construido (ver cotizador.html)",2,"Bajo-Medio","Hay alternativas; se vende bien solo con nicho (ferreterías, talleres).","Muy alta: corre en el navegador del cliente.",[5,5,5,5,4,3,5]),
("Productos basados en IA (plantillas de instrucciones)","dig","Colecciones de instrucciones y flujos para tareas concretas.","Gumroad, Polar","$0",True,"5-15 h",2,"Bajo","Mercado saturado; el valor está en el nicho.","Entrega automática.",[5,4,5,5,3,2,4]),
("Canales de contenido educativo","ads","Videos o artículos educativos en un tema concreto.","YouTube, blog","$0",True,"Constante",3,"Bajo","Crecimiento lento.","Parcial.",[5,3,5,5,3,2,3]),
("Recursos para programadores","dig","Plantillas de código, componentes y guías.","GitHub, Gumroad, Polar","$0",True,"10-30 h",3,"Bajo-Medio","Mucho código gratuito disponible.","Entrega automática.",[5,4,5,5,3,3,4]),
("Servicios de transcripción","srv","Pasar audio o video a texto.","Herramientas de transcripción, Upwork","$0-bajo",True,"Por encargo",2,"Bajo","Precios muy bajos por la IA.","Alta, con revisión.",[5,3,4,3,2,3,4]),
("Automatización de correos","srv","Se crean secuencias de correos para un negocio.","Plataformas de correo","$0-bajo",True,"Por proyecto",3,"Medio","Cumplir normas anti-spam.","Alta.",[5,4,5,4,4,3,4]),
("SEO local para negocios","srv","Se optimiza la presencia en Google de comercios de una zona.","Google Business Profile, Search Console","$0",True,"Continuo",3,"Medio","Resultados lentos.","Reportes automáticos.",[5,3,3,2,4,4,4]),
("Comunidades digitales de pago","ads","Grupo privado con contenido o apoyo por suscripción.","Comunidades en línea","$0-bajo",True,"Continuo",3,"Bajo","Necesita audiencia previa.","Parcial.",[5,3,5,5,5,2,3]),
("Plataformas de suscripción","saas","Contenido o servicio por suscripción mensual.","Polar, sitio propio","Bajo",False,"Meses",4,"Bajo","Retención de clientes.","Alta.",[3,4,5,4,5,2,3]),
("Diseños y recursos para Canva","dig","Plantillas de Canva para negocios.","Canva, Gumroad, Polar","$0",True,"3-10 h",2,"Bajo-Medio","Competencia fuerte; reglas de licencias.","Entrega automática.",[5,4,5,5,3,3,3]),
("Pedidos por WhatsApp para restaurantes y sodas","loc","Menú digital con pedido por WhatsApp y pago SINPE.","HTML estático, WhatsApp","$0",True,"6-12 h por local",2,"Medio","Comisión de plataformas grandes compite; soporte.","Plantilla reutilizable.",[5,3,5,3,4,3,5]),
("Asistentes digitales para pequeñas empresas","srv","Asistente de WhatsApp que responde preguntas frecuentes y toma pedidos.","WhatsApp Business, IA","$0-bajo",True,"Por proyecto",3,"Medio","Reglas de WhatsApp; precisión de respuestas.","Alta.",[4,3,5,3,4,3,5]),
("Guías y herramientas de orden contable para pymes (factura electrónica)","dig","Guías, hojas y listas de verificación para pymes ante los cambios de factura electrónica 4.4. No sustituye a un contador.","Gumroad, Polar, sitio","$0",True,"10-20 h",3,"Medio","No dar asesoría fiscal; información que cambia con Hacienda.","Entrega automática.",[5,3,3,3,4,3,5]),
]
W=[1.5,1.5,1,1,1.5,2,1]
def build():
    out=[]
    for i,(n,c,co,pl,ci,gr,ti,di,po,ri,au,sc) in enumerate(O,1):
        tot=round(sum(a*b for a,b in zip(sc,W))/sum(W)*20,1)
        out.append(dict(id=i,nombre=n,categoria=c,como_funciona=co,plataformas=pl,costo_inicio=ci,gratis=gr,tiempo=ti,dificultad=di,potencial=po,
            ingreso_nota="Estimación cualitativa del analista. No hay ingresos comprobados.",riesgos=ri,automatizacion=au,pagos_desde_cr=PAGOS[c],herramientas_ia=IA,
            puntajes=dict(zip(["costo","automatizable","24h","sin_empleados","recurrente","realismo","cobro_cr"],sc)),puntaje=tot))
    out.sort(key=lambda x:-x["puntaje"])
    for r,x in enumerate(out,1): x["ranking"]=r
    return out
if __name__=="__main__":
    import json,sys
    assert len(O)==50,len(O)
    d=build()
    json.dump(d,open(sys.argv[1],"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    for x in d[:12]: print(x["ranking"],x["puntaje"],x["nombre"])

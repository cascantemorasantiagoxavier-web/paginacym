import json,sys,os
sys.path.insert(0,os.path.dirname(__file__))
import oportunidades as o
d=o.build()
cnt={};sel=[]
for x in d:
    c=x["categoria"]
    if cnt.get(c,0)<2:
        cnt[c]=cnt.get(c,0)+1; sel.append(x["id"])
    if len(sel)==10: break
byid={x["id"]:x for x in d}
# nombre de la oportunidad -> id
nid={x["nombre"]:x["id"] for x in d}
def oid(n): return nid[n]
N=[
 dict(op=oid("Cotizadores y generadores de presupuestos"),proyecto="CotiRápido",lema="Cotizaciones claras en 2 minutos",color="#0F766E",
  estrategia="Herramienta gratuita en el navegador para ferreterías, talleres y servicios. Se atrae tráfico con la herramienta gratis y se vende una versión con plantillas por rubro y exportación avanzada.",
  estado="Construido (herramienta funcional, sin publicar)",activos=["cotizador.html"],
  siguiente=["Publicar en una dirección pública (requiere autorización para dominio/hosting)","Crear plantillas por rubro (ferretería, taller, eléctrica)","Medir uso con analítica (requiere cuenta)"],
  autorizacion=["Dominio o hosting público","Cuenta de analítica"]),
 dict(op=oid("Directorios de empresas"),proyecto="Directorio Pyme CR",lema="Negocios locales verificados",color="#1D4ED8",
  estrategia="Directorio por rubro y zona. Se llena con datos que los negocios entreguen voluntariamente; se cobra por destacar un negocio.",
  estado="Planificado",activos=[],siguiente=["Definir 1 rubro y 1 zona piloto","Formulario de alta con consentimiento de datos (Ley 8968)","Página de listado estática"],autorizacion=["Contactar negocios","Dominio"]),
 dict(op=oid("Automatización de correos"),proyecto="Correos que Venden",lema="Secuencias de correo para pymes",color="#B45309",
  estrategia="Servicio por proyecto: se escribe y configura una secuencia de bienvenida y seguimiento. Debe cumplir normas anti-spam.",
  estado="Planificado",activos=[],siguiente=["Plantilla de secuencia de 5 correos","Oferta con alcance y precio claros","Primer cliente piloto"],autorizacion=["Contactar clientes","Cuenta de plataforma de correo"]),
 dict(op=oid("Productos digitales (guías, kits)"),proyecto="Kit Ferretero",lema="Hojas listas para ordenar su negocio",color="#7C3AED",
  estrategia="Paquete de hojas de cálculo (inventario, cotización, control de gastos) vendido una sola vez. Primer producto: archivos CSV/Excel de inventario y gastos.",
  estado="Archivos creados (sin publicar)",activos=["productos/inventario.csv","productos/gastos.csv","productos/cotizacion.csv"],
  siguiente=["Convertir a Excel/Google Sheets con fórmulas","Redactar la página del producto","Subir a Gumroad o Polar"],autorizacion=["Crear cuenta de venta","Fijar precio"]),
 dict(op=oid("Libros electrónicos"),proyecto="Cotice sin Perder",lema="Guía corta para cotizar con margen",color="#BE123C",
  estrategia="Guía de 20-30 páginas para pequeños comercios, acompañando a CotiRápido y Kit Ferretero (venta cruzada).",
  estado="Planificado",activos=[],siguiente=["Esquema de capítulos","Redacción con ejemplos reales y revisión humana","Portada y publicación"],autorizacion=["Cuenta de venta"]),
 dict(op=oid("Herramientas web de productividad"),proyecto="Caja de Herramientas Pyme",lema="Utilidades gratis para su negocio",color="#0369A1",
  estrategia="Utilidades pequeñas y gratuitas que atraen búsquedas: calculadora de precio con margen e IVA, y otras. Dirigen tráfico a CotiRápido y al Kit.",
  estado="Construido (1 utilidad funcional, sin publicar)",activos=["calculadora-precios.html"],
  siguiente=["Añadir 4 utilidades más (conversor de unidades, calculadora de planilla)","Páginas optimizadas para búsqueda","Publicar"],autorizacion=["Dominio o hosting público"]),
 dict(op=oid("Pedidos por WhatsApp para restaurantes y sodas"),proyecto="PedidoZap",lema="Menú digital con pedido por WhatsApp",color="#15803D",
  estrategia="Plantilla de menú que arma el pedido y lo envía por WhatsApp; el pago se coordina por SINPE Móvil. Se instala por una tarifa única más mantenimiento.",
  estado="Construido (plantilla funcional, sin publicar)",activos=["pedidos-whatsapp.html"],
  siguiente=["Probar con un local piloto","Versión con varios idiomas","Publicar demo"],autorizacion=["Contactar negocios","Número de WhatsApp del negocio"]),
 dict(op=oid("Marketing de afiliados"),proyecto="Brújula Digital",lema="Reseñas honestas de herramientas",color="#C2410C",
  estrategia="Reseñas comparativas de herramientas para pymes, con enlaces de afiliado declarados. Se empieza sin dinero, pero el tráfico tarda meses.",
  estado="Planificado",activos=[],siguiente=["Lista de programas que acepten Costa Rica","5 reseñas con prueba real","Declarar los enlaces de afiliado"],autorizacion=["Registrarse en programas"]),
 dict(op=oid("Newsletters monetizadas"),proyecto="Pyme al Día CR",lema="Lo que cambia para su negocio, en 5 minutos",color="#334155",
  estrategia="Boletín quincenal sobre cambios y herramientas para pymes costarricenses (por ejemplo factura electrónica 4.4). Contenido verificado, sin asesoría fiscal.",
  estado="Planificado",activos=[],siguiente=["Primer número de muestra","Página de suscripción","Calendario de 8 números"],autorizacion=["Cuenta de plataforma de boletín"]),
 dict(op=oid("Impresión bajo demanda (camisetas, tazas)"),proyecto="Estampa Pura Vida",lema="Diseños propios, sin inventario",color="#0E7490",
  estrategia="Diseños originales impresos bajo demanda. Margen bajo y mucha competencia: es el de menor prioridad.",
  estado="Planificado (baja prioridad)",activos=[],siguiente=["Diez diseños originales","Verificar país de pago de la plataforma"],autorizacion=["Cuenta en Etsy/Printify"]),
]
for i,n in enumerate(N,1): n["id"]=i
AG=[
 dict(rol="Investigador de oportunidades",resp="Mantener y actualizar las 50 oportunidades con fuentes.",estado="Activo"),
 dict(rol="Analista de negocios",resp="Puntuar, clasificar y elegir los 10 negocios.",estado="Activo"),
 dict(rol="Desarrollador web",resp="Construir herramientas y páginas funcionales.",estado="Activo"),
 dict(rol="Diseñador",resp="Identidad visual de cada proyecto.",estado="Parcial (colores y lema)"),
 dict(rol="Especialista en marketing",resp="Anuncios y publicaciones; requiere cuentas y autorización.",estado="Preparando"),
 dict(rol="Gestor de redes sociales",resp="Calendario de publicaciones; no publica sin autorización.",estado="En espera"),
 dict(rol="Analista financiero",resp="Registro de ingresos y gastos reales (sin cifras inventadas).",estado="Activo"),
 dict(rol="Responsable de automatizaciones",resp="Tareas programadas y flujos; solo con autorización.",estado="En espera"),
]
T=[
 ("Investigar 50 oportunidades","Hecho","Alta","Investigador"),
 ("Puntuar y elegir los 10 mejores (máx. 2 por categoría)","Hecho","Alta","Analista"),
 ("Construir CotiRápido (cotizador)","Hecho","Alta","Desarrollador"),
 ("Construir Caja de Herramientas: calculadora de precios","Hecho","Media","Desarrollador"),
 ("Construir PedidoZap (plantilla de pedidos)","Hecho","Media","Desarrollador"),
 ("Crear archivos del Kit Ferretero (CSV)","Hecho","Media","Desarrollador"),
 ("Panel de control con registro de ingresos y gastos","Hecho","Alta","Analista financiero"),
 ("Herramienta de prospección (mensaje y seguimiento) y plantilla de sitio para negocios locales","Hecho","Alta","Desarrollador"),
 ("Buscar negocios sin sitio web en Google Maps y enviar los mensajes (10 por día)","Pendiente de autorización","Alta","Usted"),
 ("Publicar las herramientas en una dirección pública","Pendiente de autorización","Alta","Usted"),
 ("Crear cuenta de venta (Gumroad o Polar) y fijar precios","Pendiente de autorización","Alta","Usted"),
 ("Guardar la tienda Shopify en una cuenta y elegir proveedor","Pendiente de autorización","Media","Usted"),
 ("Conectar analítica para medir visitas y conversiones","Pendiente de autorización","Media","Usted"),
 ("Escribir guía 'Cotice sin Perder'","Pendiente","Media","Investigador"),
 ("Directorio Pyme CR: rubro y zona piloto","Pendiente","Media","Desarrollador"),
 ("Primer número de Pyme al Día CR","Pendiente","Baja","Marketing"),
]
P=[
 ("Stripe no está disponible en Costa Rica (según una guía de terceros). Se usan Polar, Gumroad o PayPal. Confirmar en cada sitio.","Aviso"),
 ("Lemon Squeezy cerró a vendedores nuevos según una fuente; no se usa.","Aviso"),
 ("YouTube no monetiza videos masivos y repetitivos; el canal automatizado tiene prioridad baja.","Aviso"),
 ("El conector de YouTube necesita reconectarse; sin él no hay estadísticas del canal.","Bloqueo"),
 ("La tienda Shopify es una vista previa: hay que guardarla en una cuenta, y las políticas no se pudieron guardar por falta de permiso.","Bloqueo"),
 ("Los productos de la tienda Shopify son de muestra, no hay proveedor.","Bloqueo"),
 ("No se pudo crear un repositorio nuevo en GitHub (permiso denegado); todo está en la carpeta sistema-ingresos.","Aviso"),
 ("No tengo WhatsApp ni correo conectados: los mensajes a negocios los envía usted con un toque desde prospeccion.html.","Bloqueo"),
 ("Las cifras de ingreso son estimaciones cualitativas. Ningún ingreso está comprobado.","Aviso"),
]
datos=dict(generado="2026-12-05",
 oportunidades=d,negocios=N,seleccion=sel,agentes=AG,
 tareas=[dict(tarea=a,estado=b,prioridad=c,responsable=r) for a,b,c,r in T],
 problemas=[dict(texto=a,tipo=b) for a,b in P])
os.makedirs("datos",exist_ok=True)
for k in ["oportunidades","negocios","agentes","tareas","problemas"]:
    json.dump(datos[k],open("datos/%s.json"%k,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
open("datos/datos.js","w",encoding="utf-8").write("window.DATOS="+json.dumps(datos,ensure_ascii=False)+";")
print("ok",len(d),len(N),sel)

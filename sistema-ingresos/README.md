# Sistema de negocios digitales

Carpeta independiente de la tienda de C y M (no modifica ningún archivo de la tienda).

## Cómo abrirlo
Abra `index.html` en el navegador (funciona sin servidor). Las herramientas son archivos sueltos:
`cotizador.html`, `calculadora-precios.html`, `pedidos-whatsapp.html`,
`prospeccion.html` (armar y seguir mensajes a negocios sin web) y `plantilla-negocio.html` (sitio de muestra editable).

## Qué hay (y qué no)
- **Hecho:** investigación y puntaje de 50 oportunidades, selección de 10 negocios, panel de control,
  3 herramientas funcionales (probadas en navegador) y 3 archivos CSV del Kit Ferretero.
- **No hay ingresos.** Nada está publicado ni a la venta. Los "potenciales" son estimaciones cualitativas.
- Ingresos y gastos del panel son solo los que usted registre; se guardan en su navegador.

## Cómo se eligieron los 10
Puntaje ponderado (1-5 por criterio, criterio del analista, no medición): costo, automatizable, 24 h,
sin empleados, recurrente, realismo sin audiencia y cobro desde Costa Rica. Regla: máximo 2 por categoría.
Ver `herramientas/oportunidades.py`. Para regenerar los datos: `python3 herramientas/construir.py`.

## Pendiente de su autorización
Dominio/hosting, cuentas de venta (Gumroad o Polar), analítica, contactar clientes, publicar redes.
Por la investigación: Stripe no está disponible en Costa Rica (una guía de terceros); confirmar en cada sitio.
Las herramientas no sustituyen asesoría contable ni son factura electrónica.

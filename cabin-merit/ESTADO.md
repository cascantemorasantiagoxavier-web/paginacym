# Cabin Merit — estado (2026-12-06, fase 2)

## Hecho en Shopify (guardado; el tema nuevo espera publicarse)
- Páginas en inglés: About Us, FAQ, Contact Us, Shipping Policy, Return and Refund Policy, Privacy Policy, Terms of Service.
- Menú principal y de pie de página en inglés, con las páginas y 4 colecciones vacías (Organization, Comfort, Charging & Tech, Cleaning).
- Mercado "United States" creado (activo, pero hereda la moneda CRC).
- Tema Horizon con marca: logo SVG, favicon SVG, paleta, Manrope/Inter, botón naranja, barra de anuncio, hero, beneficios, confianza, FAQ, pie.

## Bloqueado por permisos o por el panel
- Moneda USD: la tienda no admite varias monedas; se cambia en Configuración > General > Moneda de la tienda.
- Idioma principal inglés: solo desde Configuración > Idiomas.
- Políticas legales de checkout: el conector no tiene el permiso write_legal_policies; copiar los textos de las páginas a Configuración > Políticas.
- Zona de envío a EE. UU.: falta el costo real de CJ y la moneda USD.
- Nombre de tienda: Configuración > General.

## Falta (necesita al dueño)
- CJ_API_KEY (variable de entorno). Sin ella no hay productos ni costos reales.
- PayPal Business verificado. Plan de Shopify, dominio, app de CJ: requieren autorización o dinero.

## Revisión previa a publicar (2026-12-06)
- Quitadas las afirmaciones de entrega "3 a 7 días" y de devolución "30 días" (tema y páginas). Pendiente verificar con CJ y definir la política final.
- FAQ y políticas ya no afirman que se acepta PayPal.
- Eliminada la sección de productos de ejemplo del inicio (0 productos en la tienda).
- Contact Us con formulario nativo de Shopify (envía al correo de la tienda).
- Shopify creó solo la página "Tus opciones de privacidad" (en español, automática) y la puso en el menú del pie.
- Tema guardado, NO publicado. Tienda con contraseña.

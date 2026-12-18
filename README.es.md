[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# multilingual-seo-geo-guide

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/multilingual-seo-geo-guide/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/multilingual-seo-geo-guide/actions/workflows/validate.yml)

Guía de **SEO y Generative Engine Optimization (GEO) para sitios multilingües y multirregionales**: cómo armar las URL de la home, las páginas y el blog, cuándo usar `rel="alternate"` con `hreflang`, `canonical` y `x-default`, qué cambia en las respuestas de las IA y qué muestran los casos con datos, incluidos los que salieron mal.

Creada y mantenida por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo licencia MIT. Para citarla, usa **Cite this repository** en GitHub (`CITATION.cff`).

## Visión general

| | |
|---|---|
| Qué es | Guía práctica con reglas de la documentación oficial, estudios con números y ejemplos de código |
| Para quién | Profesionales de SEO y GEO, desarrolladores y dueños de sitios que van a abrir un segundo idioma o país |
| Qué incluye | Estructura de URL, hreflang, canonical, x-default, traducción, IA, migración, medición, checklist, 16 casos y estudios y la estructura real de 14 sitios |
| Datos | [`data/cases.json`](data/cases.json), [`data/url-structures.json`](data/url-structures.json) y las versiones en CSV |
| Ejemplos | [`examples/`](examples): `<head>`, sitemap, encabezado HTTP y JSON-LD |
| Verificado el | 2026-12-18 |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com) |

## Contenido

- [Respuesta rápida](#respuesta-rápida)
- [Idioma o país](#idioma-o-país)
- [Estructura de URL](#estructura-de-url)
- [Cómo lo hacen los sitios grandes](#cómo-lo-hacen-los-sitios-grandes)
- [hreflang](#hreflang)
- [Canonical](#canonical)
- [x-default y la home](#x-default-y-la-home)
- [Redirección y selector de idioma](#redirección-y-selector-de-idioma)
- [Traducción y contenido](#traducción-y-contenido)
- [GEO en varios idiomas](#geo-en-varios-idiomas)
- [Casos y estudios](#casos-y-estudios)
- [Migración](#migración)
- [Medición](#medición)
- [Checklist](#checklist)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Limitaciones](#limitaciones)
- [Fuentes oficiales](#fuentes-oficiales)
- [Más información](#más-información)
- [Repositorios relacionados](#repositorios-relacionados)
- [Licencia](#licencia)

## Respuesta rápida

Para la mayoría de los sitios, la mejor opción es **un solo dominio, con una subcarpeta por idioma o país justo después del dominio**, antes de cualquier otra carpeta:

| Página | Versión original | Estados Unidos | Español |
|---|---|---|---|
| Home | `example.com/` | `example.com/us/` | `example.com/es/` |
| Servicio | `example.com/servicos/seo/` | `example.com/us/services/seo/` | `example.com/es/servicios/seo/` |
| Post | `example.com/marketing/o-que-e-seo/` | `example.com/us/marketing/what-is-seo/` | `example.com/es/marketing/que-es-seo/` |

En cada página:

1. **`canonical` hacia sí misma.** Nunca de la versión traducida a la original.
2. **`hreflang` con todas las versiones, incluida la propia**, igual en todas ellas.
3. **`x-default`** en la versión que debe atender a quien no habla ninguno de los idiomas del sitio.
4. **Contenido, título, menú y slug en el idioma de la página.**
5. **Enlaces visibles para cambiar de idioma**, sin redirigir a nadie a la fuerza.

La subcarpeta es una recomendación de esta guía, porque concentra el sitio en un dominio y exige menos mantenimiento. Google muestra ventajas y desventajas de cada estructura y no elige una ganadora.

## Idioma o país

Decide esto antes de las URL, porque cambia el código de `hreflang` y el nombre de la carpeta.

| Situación | Carpeta | hreflang |
|---|---|---|
| Un idioma para cualquier país | `/en/`, `/es/` | `en`, `es` |
| Precio, envío, moneda o ley cambia por país | `/us/`, `/mx/` | `en-US`, `es-MX` |
| Más de un idioma en el mismo país | `/ca/en/`, `/ca/fr/` o `/en-ca/`, `/fr-ca/` | `en-CA`, `fr-CA` |

- **El nombre de la carpeta no segmenta nada por sí solo.** La documentación de Google dice que el código en el subdominio no define el público y que el mapeo debe ser explícito. Es razonable aplicar la misma lectura a las carpetas: quien indica el destino es `hreflang`.
- **`/es/` es ambiguo.** Puede ser español o España. Con `hreflang="es"` vale para el idioma en cualquier país. Para España, usa `es-ES`.
- **Mezclar los dos tipos funciona.** Una versión `/us/` (país) puede convivir con `/es/` (idioma), siempre que `hreflang` diga qué es cada una.
- **Empieza por idioma.** Abre una versión por país solo cuando algo cambia de verdad para el lector. Las páginas casi iguales en el mismo idioma compiten entre sí.

## Estructura de URL

| Estructura | Ejemplo | A favor | En contra | Cuándo usarla |
|---|---|---|---|---|
| Subcarpeta | `example.com/us/` | Fácil de montar, poco mantenimiento, un servidor | Es más difícil separar los sitios, el país no es obvio en la URL | Opción por defecto para la mayoría |
| Subdominio | `us.example.com` | Fácil de montar, permite servidores distintos | El usuario no sabe si `de` es idioma o país | Equipos o plataformas separados |
| Dominio de país | `example.es` | Destino geográfico claro, sitios bien separados | Caro, más infraestructura, un solo país por dominio | Operación local fuerte o exigencia legal |
| Parámetro | `example.com?lang=es` | Ninguno | No recomendado por Google | No usar |

Las ventajas y desventajas vienen de la [documentación de Google](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites). La columna "Cuándo usarla" es recomendación de esta guía.

**Orden de las carpetas: primero el idioma.** Prefiere `/us/blog/categoria/slug/` a `/blog/us/categoria/slug/`. Google no tiene una posición oficial sobre ese orden. El motivo es práctico: un solo prefijo separa la versión completa en Search Console, en la analítica, en el sitemap y en las reglas del servidor.

**Slug y categoría: tradúcelos.** Google recomienda palabras en el idioma del público en la URL. Shopify, Ahrefs y Hostinger traducen slugs, como `/blog/what-is-shopify` y `/br/blog/o-que-e-shopify`. Notion y Deel mantienen el slug en inglés en los posts que revisamos. Las dos formas funcionan con `hreflang`, porque la relación entre versiones no depende del slug.

**Otras reglas de URL:** guion en lugar de guion bajo, UTF-8 con percent-encoding en los enlaces cuando haya caracteres especiales, y una URL propia para cada idioma, nunca la misma URL cambiando el texto por cookie o navegador.

## Cómo lo hacen los sitios grandes

Estructura leída en el HTML de 14 sitios conocidos el 2026-12-18. En los ocho sitios con subcarpeta y área de contenido localizada, el idioma siempre va antes del blog.

<!-- BEGIN:structures -->
| Sitio | Estructura | Home por defecto | Home de EE. UU. | Home de Brasil o en portugués | Área de contenido por defecto | Área en portugués | x-default en la home |
|---|---|---|---|---|---|---|---|
| Wise | subcarpeta | `/` | `/us/` | `/br/` | `/gb/blog/` | `/br/blog/` | sí |
| Shopify | subcarpeta | `/` | `/` | `/br` | `/blog` | `/br/blog` | sí |
| Notion | subcarpeta | `/` | `/` | `/pt` | `/blog` | `/pt/blog` | sí |
| Ahrefs | subcarpeta | `/` | `/` | `/pt` | `/blog/` | `/pt/blog/` | sí |
| Deel | subcarpeta | `/` | `/` | `/pt/` | `/blog/` | `/pt/blog/` | sí |
| Hostinger | subcarpeta | `/` | `/` | `/br` | `/tutorials/` | `/br/tutoriais/` | sí |
| Slack | subcarpeta | `/` | `/` | `/intl/pt-br` | `/blog` | `/intl/pt-br/blog` | sí |
| Canva | subcarpeta | `/` | `/` | `/pt_br/` | `/learn/` | `/pt_br/aprenda/` | sí |
| Stripe | subcarpeta | `/` | `/` | `/br` | n/a | n/a | sí |
| Cloudflare | subcarpeta | `/` | `/` | `/pt-br/` | n/a | n/a | sí |
| Apple | subcarpeta | `/` | `/` | `/br/` | n/a | n/a | no |
| HubSpot | subdominio y dominio de país | `www.hubspot.com` | `www.hubspot.com` | `br.hubspot.com` | `blog.hubspot.com` | `br.hubspot.com/blog` | sí |
| Semrush | subdominio | `www.semrush.com` | `www.semrush.com` | `pt.semrush.com` | `www.semrush.com/blog/` | `pt.semrush.com/blog/` | no |
| Airbnb | dominio de país | `www.airbnb.com` | `www.airbnb.com` | `www.airbnb.com.br` | n/a | n/a | no |
<!-- END:structures -->

`n/a` = sin versión localizada revisada. Es una muestra de conveniencia: muestra una práctica común, no prueba resultados. Ahrefs hoy redirige `/blog/es/` a `/es/blog/`.

## hreflang

`hreflang` le dice a Google qué páginas son versiones de la misma página para otro idioma o país.

```html
<link rel="canonical" href="https://example.com/us/marketing/what-is-seo/">
<link rel="alternate" hreflang="pt-BR" href="https://example.com/marketing/o-que-e-seo/">
<link rel="alternate" hreflang="en-US" href="https://example.com/us/marketing/what-is-seo/">
<link rel="alternate" hreflang="es" href="https://example.com/es/marketing/que-es-seo/">
<link rel="alternate" hreflang="x-default" href="https://example.com/us/marketing/what-is-seo/">
```

Las cuatro líneas `alternate` son idénticas en las tres páginas. Solo cambia el `canonical`.

**Reglas de Google**

- **Reciprocidad:** si dos páginas no se apuntan entre sí, las etiquetas se ignoran.
- **Autorreferencia:** cada versión se incluye a sí misma y a todas las demás.
- **URL completa**, con `https://`.
- **Código de idioma ISO 639-1**, con país ISO 3166-1 alpha-2 opcional. El país solo es inválido.
- **Un método basta:** HTML, [encabezado HTTP](examples/http-header.txt) y [sitemap](examples/sitemap.xml) son equivalentes para Google.
- **El uso parcial se acepta:** puedes usarlo solo en las páginas que tienen traducción.

| Incorrecto | Correcto | Motivo |
|---|---|---|
| `en-UK` | `en-GB` | El código del Reino Unido es GB, y UK no tiene efecto |
| `es-419` | `es` | Google no admite el código de América Latina |
| `us` | `en-US` | Un país sin idioma es inválido |
| `pt_BR` | `pt-BR` | hreflang usa guion. El guion bajo es de `og:locale` |

**Solo entra en el grupo la página que tiene equivalente.** Un post sin traducción no apunta a la home del otro idioma.

**Qué método elegir:** HTML para sitios pequeños y medianos, sitemap cuando hay muchos idiomas y encabezado HTTP para PDF. Yandex dejó de leer las versiones de idioma en el sitemap, así que usa HTML si te importa.

**`hreflang` no traduce, no aumenta la autoridad y no detecta el idioma.** Google identifica el idioma por el texto visible, no por el atributo `lang` ni por la URL. Mantén `lang` de todos modos, por accesibilidad y porque lo recomienda el W3C.

## Canonical

| Caso | Canonical |
|---|---|
| Página traducida | Hacia sí misma |
| Mismo idioma, países distintos, contenido con diferencia real | Hacia sí misma, con hreflang entre ellas |
| Mismo idioma, mismo contenido en dos URL | Elige la preferida y apunta a ella, o deja una sola página |
| URL con parámetros de campaña o filtro | Hacia la URL limpia del mismo idioma |

- Google recomienda el canonical autorreferente y pide que, con `hreflang`, el canonical quede **en el mismo idioma**.
- Las versiones localizadas solo cuentan como duplicadas cuando el contenido principal queda sin traducir. Traducir solo el menú y el pie crea ese problema.
- Una página con canonical hacia otra URL no debería estar en el `hreflang`. Las dos señales se contradicen.
- Una sola página puede atender dos códigos: `en` y `en-US` pueden apuntar a la misma URL.

## x-default y la home

`x-default` indica la página para quien no coincide con ningún idioma de la lista. Es opcional, y Google acepta tres usos: selector de idioma, página de destino para países sin versión o simplemente la versión que consideras predeterminada.

La home en la raíz (`/`) puede ser la versión original. No necesita redirigir ni convertirse en selector.

**`x-default` no tiene que ser la raíz.** Un sitio brasileño con versión en inglés suele ganar más apuntando `x-default` a `/us/` o `/en/`, porque un visitante de Alemania o Japón tiene más probabilidad de leer inglés que portugués. Es una decisión de público, no una regla técnica.

## Redirección y selector de idioma

- **No redirijas por IP ni por idioma del navegador.** Google pide evitarlo, porque el usuario y el buscador pueden no ver todas las versiones. Googlebot suele acceder desde Estados Unidos y sin `Accept-Language`.
- **Sugiere en lugar de forzar:** un aviso discreto con enlace a la otra versión es suficiente.
- **El selector lleva a la misma página en el otro idioma**, con un enlace `<a href>` normal en el HTML.
- **Escribe cada idioma en su propia lengua:** Português, English, Español.
- **Evita banderas para idiomas.** Una bandera representa un país, y es una recomendación del W3C.

## Traducción y contenido

- **Traducir a escala sin valor es un riesgo.** La política de spam de Google cita la traducción automatizada entre las transformaciones usadas para generar muchas páginas con poco valor. Usar IA no está prohibido: el problema es publicar volumen sin revisión ni utilidad.
- **Rehaz la investigación de palabras clave en cada idioma.** La búsqueda real de otro país rara vez es la traducción literal.
- **Localiza lo que cambia la decisión:** moneda, precio, medidas, ley, plazos, ejemplos, testimonios, teléfono y formulario.
- **Traduce también** el título, la meta description, el texto alternativo, los datos estructurados, los mensajes de error y los correos.
- **No mezcles idiomas en la página.** Google recomienda un solo idioma para el contenido y la navegación.
- **Empieza por pocas páginas completas**, las que venden y los posts que las apoyan, en lugar de un sitio entero traducido a medias.
- **Los enlaces internos quedan en el mismo idioma.** El post en inglés apunta al servicio en inglés.

## GEO en varios idiomas

Generative Engine Optimization (GEO) es el trabajo para que las respuestas de IA entiendan, citen y recomienden una marca.

**Lo que está documentado**

- AI Overviews y AI Mode usan los sistemas normales de la Búsqueda de Google. No hay marcado especial, y Google dice que no usa `llms.txt`.
- Bing recomienda `hreflang` y avisa que las [páginas regionales casi iguales](https://blogs.bing.com/webmaster/December-2025/Does-Duplicate-Content-Hurt-SEO-and-AI-Search-Visibility) cuentan como contenido duplicado y dificultan que las IA elijan la versión correcta.
- Las páginas de OpenAI, Anthropic y Perplexity sobre sus robots no mencionan `hreflang`. Eso no prueba que lo ignoren, solo que no hay confirmación.

**Lo que indican los estudios**

- La mayoría de las fuentes citadas está en el idioma de la pregunta, con mucha variación entre las IA.
- ChatGPT hace parte de las búsquedas en inglés aunque la pregunta esté en otro idioma.
- Cubrir el mismo tema por completo en dos idiomas apareció junto a más citas. Tener un selector y pocas páginas traducidas, no.

**Qué hacer con esto**

1. Ten una página completa y rastreable por idioma para cada tema importante, con la respuesta en el texto.
2. Si tu público pregunta en portugués o español, valora una buena versión en inglés de los temas en los que tienes datos propios, porque parte de la investigación de las IA pasa por ahí.
3. Pon al inicio de cada versión un enlace visible a las demás. Si la IA envía al lector al idioma equivocado, sabrá llegar al suyo.
4. Mantén el nombre de la marca, la dirección, los servicios y el autor iguales en todas las versiones.
5. Permite los robots de búsqueda de las IA en `robots.txt` y en el firewall, y no los envíes a otra versión por IP.
6. Usa `inLanguage` y `translationOfWork` en los datos estructurados para describir la relación entre versiones ([ejemplo](examples/article.jsonld)). No encontramos ningún estudio que relacione esto con más citas.

**Sin evidencia hasta ahora:** `llms.txt` por idioma, `sameAs` o Wikidata en varios idiomas como causa de citas.

## Casos y estudios

Cada fila indica el tipo de evidencia. Solo uno de los casos es una prueba controlada, y el relato de quien vende el servicio vale menos que una medición independiente.

### SEO

<!-- BEGIN:cases-seo -->
| Caso | Fecha | Evidencia | Qué pasó | Límites |
|---|---|---|---|---|
| [SearchPilot, UK to US wording](https://searchpilot.com/resources/case-studies/seo-split-test-lessons-localising-product-content-for-us-site) | 2021-03-23 | prueba controlada | Cambiar términos británicos por estadounidenses (trousers por pants) en páginas de producto trajo cerca de un 24% más de tráfico orgánico, con significación estadística | Una tienda de moda, mismo idioma, duración no informada |
| [Clarks, country domains to clarks.eu folders](https://www.sistrix.com/?p=69252) | 2020 | observacional | El índice de visibilidad cayó cerca de un 97% en España, un 92% en Francia y un 61% en Alemania. El análisis encontró redirecciones en cadena por /en/ y ningún hreflang | Visión externa de Sistrix, con cambio de plataforma al mismo tiempo. Muestra el riesgo de la ejecución, no que la subcarpeta sea peor |
| [Asda, subdomain to folder](https://www.sistrix.com/?p=175081) | 2025-11-18 | observacional | La visibilidad estaba un 12% más baja una semana después del cambio y se recuperó por completo en unos tres meses | Sitio de un solo idioma. Sirve como referencia de riesgo y plazo |
| [mention.com, subdomain to folder](https://ahrefs.com/blog/pt/subdominio-vs-subdiretorio) | 2016 | observacional | Ahrefs no vio un aumento real de tráfico después del cambio | Un sitio, lectura visual, sin varios idiomas |
| [SE Ranking, URL structures in 15 markets](https://seranking.com/blog/subdomains-vs-subdirectories-research/) | 2024-03-29 | observacional | En unas 20.000 palabras clave, los subdominios eran el 3% de las estructuras encontradas y las subcarpetas tenían más del 20% de las posiciones del top 3 | Solo e-commerce transaccional. Cuenta presencia, que depende de lo que eligen las grandes marcas |
| [Ahrefs, hreflang on 374,756 domains](https://ahrefs.com/blog/hreflang-study) | 2023-08-10 | observacional | El 67% tenía al menos un problema: 56,3% sin x-default, 18% sin autorreferencia, 16,9% apuntando a páginas redirigidas o rotas, 15,3% sin enlace de retorno | Cuenta errores, no efecto en el posicionamiento. El x-default es opcional |
| [HTTP Archive, Web Almanac 2025](https://almanac.httparchive.org/en/2025/seo) | 2025 | observacional | Cerca del 20% de las páginas llevan hreflang, frente al 9 a 10% en 2024 | Mide adopción, no calidad ni resultado |
| [Ahrefs, blog in Spanish](https://ahrefs.com/blog/localization-seo/) | 2025-06-20 | relato de la propia empresa | De 5.400 a más de 22.000 visitas en 18 meses, con investigación local de palabras clave y trabajo de localización en lugar de traducción pura | La empresa cuenta su propio caso y cambió varias cosas a la vez |
| [Reddit, machine translation at scale](https://www.gsqi.com/marketing-blog/reddit-ai-translations-drop/) | 2026-07-09 | observacional | Millones de URLs traducidas por IA posicionaron en 2025 y después cayeron con fuerza en varios países cerca de la core update de mayo de 2026 y la spam update de junio de 2026 | Causa atribuida por el analista con herramientas de terceros |
| [Ahrefs, Google translated pages](https://ahrefs.com/blog/google-is-stealing-your-international-search-traffic-with-automated-translations) | 2025-06-02 | observacional | Las páginas en translate.google.com sumaban 377 millones de visitas orgánicas estimadas al mes, 36,9 millones de ellas en Brasil. Google ocupa el espacio cuando falta una página local | Estimación de herramienta, y la lectura de tráfico perdido es del autor |
| [CSA Research, 8,709 consumers in 29 countries](https://csa-research.com/Blogs-Events/CSA-in-the-Media/Press-Releases/Consumers-Prefer-their-Own-Language) | 2020-07-07 | encuesta | El 76% prefiere comprar con información en su propio idioma y el 40% dice que nunca compra en sitios de otro idioma | Preferencia declarada, no comportamiento. Solo se leyó el comunicado |
<!-- END:cases-seo -->

### GEO

<!-- BEGIN:cases-geo -->
| Caso | Fecha | Evidencia | Qué pasó | Límites |
|---|---|---|---|---|
| [Weglot and Ellipsis, 1.14 million AI citations](https://www.weglot.com/blog/multilingual-geo-study-2026) | 2026-12-17 | observacional | Los sitios que cubren el mismo tema en inglés y español tuvieron una tasa de citación del 22,9%, frente al 11,6% en un solo idioma. Los sitios con pocas páginas traducidas no tuvieron ventaja general | Weglot vende traducción. Solo inglés y español, correlación |
| [Temso, 7 million AI citations in 6 languages](https://www.temso.ai/data/-Lost-in-Translation-How-AI-Models-Handle-Local-Language-Sources) | 2026-04-20 | observacional | Fuentes en el idioma de la pregunta: 85,4% en AI Overviews, 76,7% en Copilot, 70,2% en ChatGPT, 51,7% en Grok | Estudio de proveedor, prompts comerciales, sin portugués |
| [Peec AI, 20 million ChatGPT fan-out queries](https://peec.ai/blog/chatgpt-searches-in-english-even-when-you-don-t) | 2026-09-21 | observacional | El 43% de las búsquedas que hace ChatGPT para prompts en otros idiomas son en inglés. En portugués, el 87,6% de las conversaciones tuvo al menos una búsqueda en inglés, en español el 66,7% | Dato de proveedor, solo ChatGPT |
| [Independent test, which language version AI links to](https://www.gsqi.com/marketing-blog/ai-search-hreflang-multilingual-queries/) | 2025-12-01 | observacional | Copilot y, casi siempre, AI Mode llevaron al idioma correcto. ChatGPT, Perplexity y Claude muchas veces llevaron a la página en inglés de EE. UU. Los AI Overviews variaron | Prueba de un especialista con tres ejemplos principales |
| [Faux Polyglot (NAACL 2025, arXiv 2407.05502)](https://arxiv.org/abs/2407.05502) | 2025-02-11 | académico, laboratorio | Los modelos de lenguaje favorecieron la información en el idioma de la consulta, tanto al recuperar como al responder | Estudio de laboratorio, no los productos comerciales. Leído el resumen |
<!-- END:cases-geo -->

### Números que no se confirman

<!-- BEGIN:unconfirmed -->
| Afirmación | Lo que dice la fuente |
|---|---|
| El hreflang trajo un 15% más de tráfico en tres meses (caso de agencia) | La página de 2013 habla de páginas indexadas (230 mil a 655 mil), y el 15% no está en ella ([link](https://www.seerinteractive.com/insights/case-study-the-impact-of-hreflang-tag)) |
| El 75% de los sitios multilingües tiene errores de hreflang (Semrush) | La página de Semrush leída muestra un 58% con conflictos en el código fuente, en 20.000 sitios, sin fecha ([link](https://www.semrush.com/blog/the-most-common-hreflang-mistakes-infographic/)) |
| Los sitios traducidos tienen un 327% más de visibilidad en IA (Weglot, primer estudio) | El estudio de 2026 de la misma empresa no encontró el mismo efecto para la etiqueta de sitio traducido en AI Overviews y ChatGPT. Lo que destacó fue cubrir el mismo tema en los dos idiomas ([link](https://www.weglot.com/blog/multilingual-geo-study-2026)) |
| El SEO multilingüe aumenta el tráfico un 58% de media (Ahrefs) | El número está ahí, de una muestra pequeña de grandes marcas, sin explicar cómo se calculó el aumento ([link](https://ahrefs.com/blog/multilingual-seo)) |
<!-- END:unconfirmed -->

**Qué se puede sacar de los casos**

- Adaptar el lenguaje al país tiene el mejor respaldo: es el único resultado de prueba controlada.
- Cambiar de estructura no garantiza ganancias y puede costar meses. Si la actual funciona, toca poco.
- La ejecución pesa más que el modelo: las redirecciones en cadena y la falta de `hreflang` aparecen en el peor caso.
- Un gran volumen de páginas traducidas por máquina puede subir rápido y caer rápido.

## Migración

1. Exporta todas las URL con tráfico, enlaces y posiciones.
2. Haz el mapa de una URL antigua a una nueva, en el mismo idioma.
3. Usa redirecciones permanentes de un solo salto. Nunca envíes todo a la home.
4. Actualiza canonical, hreflang, sitemap, enlaces internos y datos estructurados el mismo día.
5. Evita cambiar plataforma, diseño y texto junto con las URL.
6. Empieza por un idioma menor, cuando sea posible, y migra el principal después.
7. Haz seguimiento por carpeta durante al menos tres meses.

## Medición

| Qué medir | Dónde |
|---|---|
| Clics e impresiones por versión | Search Console, filtro de página por prefijo (`/us/`, `/es/`) y de país |
| Presencia en AI Overviews y AI Mode | Search Console, informe de IA generativa, por página y país |
| Citas en Copilot y Bing | Bing Webmaster Tools, AI Performance |
| Versión equivocada en la búsqueda | Search Console, país Estados Unidos con páginas fuera de `/us/` |
| Respuesta de las otras IA | Las mismas preguntas en cada idioma, en fechas fijas, anotando la URL citada |
| Conversión por idioma | Analítica, página de entrada por carpeta |

Crea una propiedad de prefijo por carpeta en Search Console (`https://example.com/us/`). El antiguo informe de segmentación internacional se eliminó, y `hreflang` sigue siendo válido.

## Checklist

**Estrategia**
- [ ] Cada versión tiene público, oferta y atención en ese idioma o país.
- [ ] La elección entre idioma y país está escrita, con el código de cada carpeta.

**URL**
- [ ] Una URL por idioma, con el prefijo justo después del dominio.
- [ ] Slugs y categorías en el idioma de la página.

**Señales**
- [ ] Canonical hacia la propia página, en el mismo idioma.
- [ ] hreflang recíproco, con autorreferencia y URL completa.
- [ ] Todas las URL de hreflang responden 200, son indexables y canónicas.
- [ ] Códigos válidos (`en-GB`, `pt-BR`, `es`).
- [ ] `x-default` elegido por el público, no por costumbre.
- [ ] `lang` en `<html>` y `og:locale` correctos.

**Experiencia**
- [ ] Sin redirección por IP o navegador.
- [ ] El selector lleva a la misma página en el otro idioma.
- [ ] Título, menú, formulario y mensajes traducidos.

**GEO**
- [ ] Temas principales completos en cada idioma.
- [ ] Robots de búsqueda de las IA permitidos en todas las versiones.
- [ ] Datos de la marca iguales entre idiomas.

## Preguntas frecuentes

### ¿Qué es mejor, subcarpeta, subdominio o dominio de país?

La subcarpeta es la mejor opción para la mayoría de los sitios, porque mantiene todo en un dominio y exige menos mantenimiento. El dominio de país tiene sentido con una operación local fuerte. El subdominio sirve cuando los equipos o las plataformas están separados.

### ¿La versión en inglés debe tener canonical hacia la versión original?

No. Cada versión apunta el canonical hacia sí misma. Google pide un canonical en el mismo idioma, y la relación entre traducciones se declara con `hreflang`.

### ¿El blog va en /us/blog/ o en /blog/us/?

Prefiere `/us/blog/`. Google no tiene una posición oficial sobre el orden, pero el idioma al inicio facilita medir y administrar la versión completa, y es el patrón en los ocho sitios con subcarpeta y contenido localizado que revisamos.

### ¿Necesito hreflang si solo tengo dos idiomas?

Es recomendable. Google puede encontrar las versiones por su cuenta, pero indicarlas de forma explícita suele ser mejor, sobre todo en páginas parecidas o en el mismo idioma para países distintos.

### ¿La traducción con IA perjudica el posicionamiento?

La traducción con IA no está prohibida. El riesgo es publicar muchas páginas sin revisión y sin valor para el lector, lo que puede infringir la política de contenido a escala de Google.

### ¿Las IA respetan hreflang?

No hay confirmación de OpenAI, Anthropic ni Perplexity. En una prueba con pocos ejemplos, Copilot y AI Mode acertaron más el idioma del enlace, mientras que ChatGPT, Perplexity y Claude llevaron muchas veces a la página en inglés.

## Limitaciones

- Ninguna regla de esta guía garantiza una posición en Google ni una cita de IA.
- Varios estudios son de empresas que venden traducción o monitoreo. El conflicto está indicado en cada fila.
- No encontramos ningún caso brasileño con datos verificables ni una prueba controlada pública de `hreflang`.
- La estructura de los sitios se leyó desde Brasil, en una fecha, y puede cambiar.
- No se evaluaron Baidu, Naver ni Seznam.

## Fuentes oficiales

- Google: [sitios multirregionales y multilingües](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites), [versiones localizadas y hreflang](https://developers.google.com/search/docs/specialty/international/localized-versions), [páginas que se adaptan a la configuración regional](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages), [URL duplicadas y canonical](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [estructura de URL](https://developers.google.com/search/docs/crawling-indexing/url-structure), [x-default](https://developers.google.com/search/blog/2023/05/x-default), [políticas de spam](https://developers.google.com/search/docs/essentials/spam-policies), [funciones de IA en la Búsqueda](https://developers.google.com/search/docs/appearance/ai-features), [informe de IA generativa](https://support.google.com/webmasters/answer/16984139), [fin de la segmentación internacional](https://support.google.com/webmasters/answer/12474899)
- Microsoft Bing: [contenido duplicado y visibilidad en IA](https://blogs.bing.com/webmaster/December-2025/Does-Duplicate-Content-Hurt-SEO-and-AI-Search-Visibility), [AI Performance](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview)
- Yandex: [páginas localizadas](https://yandex.com/support/webmaster/en/yandex-indexing/locale-pages)
- Robots de IA: [OpenAI](https://platform.openai.com/docs/bots), [Anthropic](https://support.claude.com/en/articles/8896518), [Perplexity](https://docs.perplexity.ai/guides/bots)
- Estándares: [W3C, idioma en HTML](https://www.w3.org/International/questions/qa-html-language-declarations), [W3C, selector y banderas](https://www.w3.org/International/questions/qa-site-conneg), [RFC 5646](https://www.rfc-editor.org/rfc/rfc5646.html), [Open Graph](https://ogp.me/), [schema.org translationOfWork](https://schema.org/translationOfWork)
- Plataformas: [WordPress](https://wordpress.org/documentation/article/multilingual-wordpress/) (necesita plugin), [Shopify](https://help.shopify.com/en/manual/markets/seo) (hreflang automático), [Next.js](https://nextjs.org/docs/app/api-reference/functions/generate-metadata) (`alternates.languages`)

## Más información

Estas páginas están escritas en portugués de Brasil.

- [Checklist técnico de migración](https://lucasferraz.com/blog/checklist-tecnico-de-migracao/)
- [Crawlers de IA en el log del servidor](https://lucasferraz.com/blog/crawlers-de-ia-no-log-do-servidor/)
- [Cómo observar el query fan-out](https://lucasferraz.com/blog/como-observar-query-fan-out/)
- [Consultoría de SEO](https://lucasferrazseo.com/servicos/consultoria-de-seo/) de Lucas Ferraz SEO

## Repositorios relacionados

- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists)
- [ai-bots-list](https://github.com/LucasFerrazSEO/ai-bots-list)
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br)
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization)

Las correcciones y los nuevos casos con datos son bienvenidos, consulta [CONTRIBUTING.md](CONTRIBUTING.md).

## Licencia

Contenido bajo [CC BY 4.0](LICENSE) y código bajo [MIT](LICENSE-CODE). Los estudios citados pertenecen a quienes los publicaron.

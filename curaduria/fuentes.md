# Registro de fuentes

Lo leen las corridas automáticas de relevamiento. URLs verificadas el 24/11/2026: todas respondieron con un feed o una página válida. Cada corrida guarda, por fuente, la fecha del último ítem leído (marcador), así no depende de una ventana fija.

Estados posibles: `confiable` (elegida por Ari o con buena tasa de aceptación), `a prueba` (nueva) y `en pausa` (casi nada suyo entra en dos meses).

## Lista de X "Tech" (de Ari)

| Campo | Valor |
|---|---|
| Lista | "Tech", privada, de Ari |
| id | `2042208628715692293` |
| Miembros | 185 (al 24/11/2026) |
| Conector | `user-X` (la conexión de X de Ari) |
| Permisos | **Solo lectura.** Nunca publicar, seguir, dar like, ni modificar la lista ni sus miembros. |
| Estado | confiable (en las personas, no en todo lo que publican: cada post pasa por los filtros) |
| Cadencia | Diaria (ventana del digest: los últimos 14 días en la primera corrida, después desde el marcador) |

Cómo leerla:

1. `get_lists_members` (id de arriba, `max_results` 100, paginando) para tener los `username` de los miembros. Se puede cachear y refrescar una vez por semana.
2. `get_lists_posts` trae unos 100 posts por hora de actividad de la lista: sirve para lo más reciente, pero no alcanza para cubrir días.
3. Para cubrir la ventana completa: búsqueda pública `search_posts_all` del conector `x`, con lotes de unos 50 usuarios por consulta: `(from:a OR from:b …) has:links -is:retweet -is:reply`, con `start_time` en el marcador y `sort_order: relevancy`. El operador `list:` no devuelve resultados para esta lista privada.
4. Sumar una consulta por los miembros de más señal sin `has:links`, porque muchos posts largos (note posts) no linkean a nada.
5. Seguir el link del post hasta el recurso original y evaluar el recurso, no el post. Un post de X entra como ficha solo si es largo y sustantivo por sí mismo.

Límites del conector (al 24/11/2026): 30 lecturas por minuto y 1000 por día.

## Referentes elegidos por Ari

| Referente | Feed o canal verificado | Último ítem al 24/11/2026 | Estado | Cadencia | Notas |
|---|---|---|---|---|---|
| Henrik Kniberg | YouTube RSS: https://www.youtube.com/feeds/videos.xml?channel_id=UCW0cG4zyFG8oKAlOom4KonQ | 22/04/2026 | confiable | Semanal | El blog de Abundly, su empresa, tiene fila propia más abajo. El feed de Crisp (https://blog.crisp.se/author/henrikkniberg/feed) está inactivo desde 2023. Publica mucho en LinkedIn, que no leemos. |
| Marty Cagan | https://www.svpg.com/feed/ | 06/11/2026 | confiable | Semanal | |
| Roman Pichler | https://www.romanpichler.com/feed/ | 24/11/2026 | confiable | Semanal | Desde el box, curl da timeout: leer con web fetch. |
| Aaron Levie | Sin blog ni feed. X: @levie (id `914061`) | 23/11/2026 (X) | confiable | Diaria (por la lista Tech) | Ya es miembro de la lista Tech. Publica posts largos de opinión sobre agentes en la empresa: casi siempre sin datos, por eso puntúan bajo en evidencia. |
| Addy Osmani | https://addyosmani.com/rss.xml y https://addyo.substack.com/feed | 14/09/2026 (blog), 14/10/2026 (Substack) | confiable | Semanal | También publica artículos en X que no salen en su RSS ni en su Substack (p. ej. el del 02/12/2026). Leerlo también por la lista Tech. |
| Birgitta Böckeler | https://birgitta.info/feed.xml | 20/10/2026 | confiable | Semanal | También publica en martinfowler.com. Ese feed (https://martinfowler.com/feed.atom) atribuye todo a Martin Fowler: el autor real está en `<address class='name'>` de cada página. Leerlo completo, porque otros autores de Thoughtworks también suelen calificar. |
| Thinking Inc | Sin RSS. Sitemap: https://thinking.inc/sitemap-0.xml | Sin fecha por página (el sitemap tiene un único `lastmod`, 12/11/2026) | a prueba | Mensual | Detectar páginas nuevas comparando el sitemap con la corrida anterior; la fecha real está en el `datePublished` del JSON-LD de cada página. Contenido de consultora, orientado a SEO: verificar las estadísticas que cita antes de usarlas. Ya hay una ficha suya en el vault. |
| Jurgen Appelo | https://substack.jurgenappelo.com/feed | 14/10/2026 | confiable | Semanal | La URL `jurgenappelo.substack.com/feed` da error ("invite-only"): usar la de arriba. |
| Agility at Scale | https://agility-at-scale.com/feed/ | 22/11/2026 | a prueba | Semanal | Ari tiene que confirmar que es el sitio que quiso decir. Publica guías largas de gestión del cambio (ADKAR, Kotter, Cynefin), casi sin IA: ver la pregunta abierta en `rubrica.md`. |
| Chip Huyen | https://huyenchip.com/feed.xml | 16/01/2025 | confiable | Mensual | Sumada por Ari el 24/11/2026. Publica poco pero en profundidad (AI Engineering, agentes, plataformas de IA generativa). No tiene newsletter activo (lo dice en su sitio). Su X (@chipro) no está en la lista Tech. |

## Consultoras que valoramos (sumadas por Ari el 24/11/2026)

Entran con la misma rúbrica que el resto: si son el mejor recurso del tema, aunque compitan con liqueed. Penalizar el tono de infomercial (casos de éxito propios sin datos, CTA a sus programas).

| Consultora | Feed o método verificado | Último ítem al 24/11/2026 | Estado | Cadencia | Notas |
|---|---|---|---|---|---|
| Teamcubation / Booster AI | https://teamcubation.com/blog/feed/ | 05/10/2026 | a prueba | Semanal | Blog en español sobre adopción de IA y automatización en equipos de negocio. Booster AI es su programa (https://teamcubation.com/servicios/booster-ai/), no un sitio aparte: boosterai.com no responde. Vigilar el tono comercial. |
| Thinking With You | https://thinkingwithyou.com/feed/ | 04/08/2026 | a prueba | Mensual | Consultora de cambio organizacional, en español. Publica poco y mezcla noticias propias (eventos, cursos) con contenido: filtrar las noticias. |
| Runroom | Sin RSS. Sitemap: https://www.runroom.com/sitemap.xml (sin `lastmod`) y categoría https://www.runroom.com/es/realworld/categoria/adopcion-de-la-ia | 19/11/2026 | a prueba | Semanal | Sección "Realworld": artículos y podcast, en español e inglés. Detectar URLs nuevas de `/realworld/` comparando el sitemap con la corrida anterior; la fecha real está en el `datePublished` del JSON-LD de cada página. Usar la versión en español. |
| Abundly AI (empresa de Henrik Kniberg) | Sin RSS. Sitemap: https://www.abundly.ai/sitemap.xml y listado https://www.abundly.ai/blog | 06/11/2026 | confiable | Mensual | El `lastmod` del sitemap no es la fecha de publicación (se reescribe al editar): la fecha real está en el `datePublished` de cada página. El listado del blog viene ordenado del más nuevo al más viejo. `/blog/rss.xml` devuelve HTML, no un feed. |

## Sumadas por Ari el 01/12/2026 (digest del 30/11)

| Fuente | Feed verificado | Último ítem al 01/12/2026 | Estado | Cadencia | Notas |
|---|---|---|---|---|---|
| Félix López (Substack) | https://flopezluis.substack.com/feed | 13/11/2026 | a prueba | Mensual | En español. Ya hay tres fichas suyas en el vault. |
| Geoffrey Litt | https://www.geoffreylitt.com/feed.xml | 02/07/2026 | a prueba | Mensual | Publica poco. Trabaja en Notion: separar las ideas de las demos de producto. |
| Simon Willison (blog) | https://simonwillison.net/atom/everything/ | 30/11/2026 | a prueba | Semanal | Publica varias veces por día (artículos, links y citas). Filtrar los posts sobre sus propias herramientas (Datasette, LLM y similares); quedarse con análisis y con lo que cuenta de sus apariciones en podcasts. |

## Otras fuentes ya presentes en el vault (semilla, a prueba)

Se suman al relevamiento cuando Ari lo confirme: martinfowler.com, Anthropic, HumanLayer, Sebastian Raschka, Age of Product (Stefan Wolpers), McKinsey.

## Sumadas por Ari el 07/12/2026 (digest del 07/12)

| Fuente | Feed o método verificado | Último ítem al 07/12/2026 | Estado | Cadencia | Notas |
|---|---|---|---|---|---|
| Every (every.to) | Sitio https://every.to; no verificamos un feed en esta carga (seguir también por la lista Tech) | 30/11/2026 (Laura Entis, *Five setups for getting AI to write like you*) | a prueba | Semanal | Medio que vende un producto propio. Vigilar el tono comercial y aplicar la penalización de la rúbrica cuando corresponda. |

## Sumadas por Ari el 14/12/2026 (digest del 14/12)

| Fuente | Feed o método verificado | Último ítem al 14/12/2026 | Estado | Cadencia | Notas |
|---|---|---|---|---|---|
| Lucas Biagetti (lucasbiagetti.com.ar) | Sin RSS ni sitemap. Índice de posts con fechas en https://lucasbiagetti.com.ar/posts.js (cada post tiene texto fuente en `/posts/<id>.md`) | 03/12/2026 (*Sistemas con IA: del "organigrama" al "diagrama" de arquitectura*) | a prueba | Irregular (4 posts en 2026) | En español. Practicante, no referente: desarrolla Optea y la usa de ejemplo; separar el criterio de diseño de lo que sea promoción de su producto. También se lo sigue por la lista Tech (@LucasBiagettiA). |

## Pendientes

- Newsletters por email: esperan a que Ari active el email de Faro. Hasta entonces, no suscribirse a nada.

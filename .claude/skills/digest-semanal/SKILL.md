---
name: digest-semanal
description: Método completo de la corrida del digest semanal de curaduría de Recursos de IA de liqueed (lunes 9:00, hora de Buenos Aires). Usalo cuando haya que correr el digest semanal, relevar bookmarks de X, la lista Tech, los feeds o los newsletters de la semana, armar las candidatas para que Ari apruebe por número, o proponer cambios a lecturas.yaml.
---

# Digest semanal

Proceso de la corrida semanal de curaduría. Respondé siempre en español, sobrio. Seguí los pasos en orden y entregá **un solo informe final**.

Las reglas de evaluación (filtros de entrada, puntaje, umbrales, penalizaciones, etiquetado, reglas del digest, eficiencia y corte ante fallas) están en [curaduria/rubrica.md](../../../curaduria/rubrica.md). Esta skill no las repite: las referencia. Si algo de acá choca con la rúbrica, manda la rúbrica, salvo que Ari haya decidido otra cosa después.

## Resultado

- Un digest que Ari pueda leer en el celular y aprobar por número: primero un resumen corto, después el detalle numerado con links de todo, descartes incluidos.
- Registro de la corrida en el repo: el digest guardado, los bookmarks revisados y los marcadores actualizados, en un PR mergeado.
- **Nada se publica ni se convierte en ficha durante la corrida.** Las fichas y los cambios a `lecturas.yaml` se hacen solo después de que Ari apruebe, y lo aprobado se publica directo (rúbrica, sección 5).

## Fuentes

Leé primero:

- [curaduria/rubrica.md](../../../curaduria/rubrica.md) y [curaduria/fuentes.md](../../../curaduria/fuentes.md).
- Digests anteriores en `curaduria/digests/`, para no repetir candidatas ni propuestas.
- [curaduria/marcadores.yaml](../../../curaduria/marcadores.yaml): dónde quedó cada fuente en la última corrida.

Después relevá:

1. **Bookmarks de X de Ari**, con el conector `user-X` (`get_users_bookmarks`, y las carpetas si hay). **Solo lectura.** El registro de lo ya revisado está en `curaduria/bookmarks-revisados.md`.
2. **Últimos 7 días** (o desde el marcador) de:
   - la lista de X "Tech" (**solo lectura**);
   - los feeds de las fuentes de `fuentes.md`;
   - los newsletters de la bandeja de Faro (`s57wmj4g@mail.grokbot.com`).

### Eficiencia

Seguí la sección "Eficiencia de la corrida" de la rúbrica. En resumen operativo:

- Cada fuente se lee solo desde su marcador. Si el marcador es `null`, usá los últimos 7 días y completalo al terminar.
- **Bookmarks:** no hay `since_id`. Paginar desde la primera página y cortar apenas una página entera ya está en `bookmarks-revisados.md`. Evaluar solo los nuevos.
- **Lista Tech:** reusar los miembros cacheados en `/workspace/tech_members.json` (refrescar cada 4 semanas) y pedir posts desde el `ultimo_post_id` del marcador.
- **Feeds:** bajarlos con curl y quedarse con título, link y fecha. Abrir el artículo completo solo si pasa los filtros de entrada.
- La corrida trabaja sola: no abre subagentes para pasos chicos.

## Restricciones

- **Solo lectura en X:** nunca publicar, seguir, dar like, ni agregar, borrar o mover bookmarks, ni modificar la lista o sus miembros.
- **No crear fichas ni publicar** en esta corrida.
- **Duplicados:** descartar lo que ya está en `vault/fuentes/` (buscar la URL sin tracking) y lo ya evaluado en digests anteriores.
- **Descartes de bookmarks:** descartar lo no aplicable a corporaciones, lo promocional, lo duplicado o lo que ya está en `vault/`.
- **Cada bookmark pasa por la rúbrica.** Si enlaza un artículo, evaluar el artículo. Un hilo con valor propio puede ser ficha. Un referente valioso se propone para `fuentes.md`.
- **Todo recurso lleva el link a su fuente**, también los descartes, para que Ari pueda chequearlos (pedido de Ari, 14/12/2026).
- **Corte:** si un mismo paso falla dos veces, anotarlo en "Bloqueos y notas de la corrida" y seguir con las otras fuentes. No reintentar en bucle. Una lectura que falla no mueve el marcador.
- **Marca:** "liqueed" siempre en minúscula. No usar la tipografía IBM Plex Mono.
- **Git:** nunca `git add .`; agregar solo lo que corresponde (`curaduria`). Nunca imprimir el token de GitHub.

## Pasos

1. `git pull` para partir de la última versión de `main`.
2. Leer los archivos de "Fuentes" y los marcadores.
3. Revisar la bandeja de Faro por newsletters.
4. Leer los bookmarks nuevos de Ari y registrar cada uno en `bookmarks-revisados.md` (ID, fecha, decisión y motivo).
5. Leer la lista Tech, los feeds y los newsletters de la ventana.
6. Aplicar los filtros de entrada y puntuar con la rúbrica (sección 2).
7. Armar el digest (ver "Entregable").
8. Guardar y publicar el registro (ver "Registro en el repo").
9. Entregar el digest a Ari.

## Entregable

El digest va en este orden.

### 1. Resumen para celular

Al principio, **3 o 4 líneas** pensadas para leerse en el celular:

- cuántas candidatas hay;
- cuáles se destacan, cada una con su link;
- la frase: **"respondé con los números que apruebes"**.

Modelo (los datos son de ejemplo):

```
3 candidatas superan 3,5. Destacamos la n.º 1, [Título](link), y la n.º 2, [Título](link).
1 propuesta de cambio para lecturas.yaml (n.º 4).
Respondé con los números que apruebes.
```

Si no hay candidatas por encima de 3,5, el resumen lo dice en una línea y aclara que no se baja la vara (rúbrica, sección 5).

### 2. Detalle numerado

Debajo del resumen, todo el detalle, **numerado en una sola secuencia** para que Ari apruebe por número, y con el link a la fuente de cada recurso:

- **Candidatas** que superan 3,5 (rúbrica: de 3,5 a 3,9 "candidata"; 4,0 o más "recomendada"). Ordenadas por puntaje. Marcar las de más de 4,0. Orientación: alrededor de 2 de cada 3 aplicadas; gobernanza es prioridad. Si no hay 3 que superen el umbral, se dice así.
- **Cada candidata lleva:** título, autor o fuente, URL verificada, fecha de publicación del recurso, tipo, idioma, perfil del ICP, madurez, valor, esfuerzo, minutos (medido o estimado), puntaje (total y por dimensión), origen (de dónde salió) y 1 o 2 frases sobre por qué sirve. Los campos se definen en la rúbrica, secciones 4 y 5.
- **Fuentes y referentes nuevos sugeridos**, para `fuentes.md`.
- **Posibles:** hasta 3 hilos de X sin link con valor propio (regla pendiente de Ari).
- **Descartes que rozaron la vara**, con puntaje, motivo y link a la fuente.
- **Propuestas para `curaduria/lecturas.yaml`**, numeradas: qué cambia (alta, baja o reemplazo), dónde (paquete o recorrido), por qué y los minutos. Ver la rúbrica, sección 4, "Lecturas rápidas y recorridos recomendados".
- **Bloqueos y notas de la corrida:** pasos que fallaron, fuentes sin acceso y lo que quedó sin evaluar.

El archivo guardado en `curaduria/digests/` tiene el mismo contenido y el mismo orden que el digest entregado.

## Registro en el repo

1. Guardar `curaduria/digests/AAAA-MM-DD.md` (fecha de la corrida).
2. Actualizar `curaduria/bookmarks-revisados.md` con los bookmarks nuevos.
3. Actualizar `curaduria/marcadores.yaml` con lo que quedó leído de cada fuente.
4. Abrir un PR con esos tres archivos (`git add curaduria`, nunca `git add .`) y mergearlo con squash.
5. No crear fichas ni tocar `lecturas.yaml` en este PR: eso va en otro PR, después de la aprobación de Ari.

## Entrega a Ari

Entregar el digest completo: resumen para celular arriba y detalle numerado con links debajo, descartes incluidos. Ari responde por número (entra, no entra o más tarde) y puede sumar una nota. Lo que Ari aprueba se publica directo.

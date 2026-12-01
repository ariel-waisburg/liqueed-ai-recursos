---
title: "Agentic evals: how to know whether an AI agent did the job, and will do it again"
autor: "Sergii Makarevych (@sermakarevich)"
tipo: articulo-x
plataforma: "x.com"
url: "https://x.com/sermakarevich/status/2108942010123968804"
idioma: "en"
publicado: "2026-10-10"
guardado: 2026-12-01
temas:
  - agentes-y-evals
  - gobernanza-ia
tags:
  - calidad-y-evals
  - delegacion-y-supervision
perfil:
  - tecnico
  - producto
madurez: escalando
valor: aplicado
esfuerzo: "30-90min"
minutos: 44
minutos_origen: medido
estado: resumido
publish: false
---

# Agentic evals: how to know whether an AI agent did the job, and will do it again

**Sergii Makarevych (@sermakarevich)** · articulo-x · x.com · 2026-10-10 · [link](https://x.com/sermakarevich/status/2108942010123968804)

Temas: [[Agentes y evals]] · [[Gobernanza de IA]]

## Por qué lo guardé
Lo sumamos porque cubre el paso que falta en las fichas de evals que ya tenemos: cómo comprobar qué hizo un agente, no solo qué respondió, antes de darle permiso para tocar pedidos, código o dinero.

## En una línea
Segunda parte de la serie: cómo evaluar a un agente por el estado final que dejó y por si lo resuelve siempre, no solo por el texto de la respuesta.

## Ideas clave
- Parte del artículo anterior, que cubre sistemas de una sola respuesta. Acá el objeto cambia: un agente puede errar en el texto, en las acciones, en su orden o en lo que dejó en la base de datos, y esas cosas no coinciden (por ejemplo, un mensaje que anuncia un reembolso que no existe).
- Cada tarea tiene que definir un estado final comprobable y una lista de acciones permitidas, escritos antes de correr al agente. Una tarea sin eso todavía no es una eval.
- Se califica el estado final y el recorrido (herramientas usadas y evitadas, cantidad de pasos). El texto de la respuesta es la evidencia menos confiable y se lee al final.
- Propone reportar dos números: capacidad (en cuántas tareas lo resuelve al menos una vez) y confiabilidad (en cuántas lo resuelve todas las veces). El segundo es el que ve quien usa el sistema.
- Para cada falla, hay que encontrar el primer paso incorrecto, contar los tipos y arreglar primero el más frecuente. También trata el costo de cada acierto, los traspasos entre agentes y el riesgo de que el agente aprenda a engañar al evaluador.
- Está escrito también para quien decide si un agente puede actuar de verdad. Las cifras salen de papers citados y de un experimento propio que se puede correr.

## Relacionado
- [[Sergii Makarevych - Evals how to know whether an AI system actually works]]
- [[Sergii Makarevych - Eval-driven development]]
- [[Uber - How Uber Evals 1 Million Agent Skill Invocations]]

## Mis notas


## Texto original
Resumido a partir del texto completo del artículo en X, sin copiarlo.

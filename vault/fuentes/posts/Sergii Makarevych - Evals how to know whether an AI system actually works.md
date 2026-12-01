---
title: "Evals: how to know whether an AI system actually works"
autor: "Sergii Makarevych (@sermakarevich)"
tipo: articulo-x
plataforma: "x.com"
url: "https://x.com/sermakarevich/status/2106453816757354947"
idioma: "en"
publicado: "2026-10-03"
guardado: 2026-12-01
temas:
  - agentes-y-evals
tags:
  - calidad-y-evals
perfil:
  - tecnico
  - producto
madurez: experimentando
valor: aplicado
esfuerzo: "30-90min"
minutos: 40
minutos_origen: medido
estado: resumido
publish: false
---

# Evals: how to know whether an AI system actually works

**Sergii Makarevych (@sermakarevich)** · articulo-x · x.com · 2026-10-03 · [link](https://x.com/sermakarevich/status/2106453816757354947)

Temas: [[Agentes y evals]]

## Por qué lo guardé
Lo sumamos como la puerta de entrada de su serie sobre evals: explica el tema en lenguaje llano, también para producto y dirección, antes de pasar a agentes (el artículo siguiente).

## En una línea
Primera parte de la serie de Sergii Makarevych: qué es una eval, cómo se arma un conjunto de pruebas y por qué hay que validar también al evaluador.

## Ideas clave
- Define una eval como una prueba repetible que da un número, con un margen de error, sobre si un sistema de IA hace lo que se espera y si un cambio lo mejoró o lo empeoró. Una respuesta fluida no dice nada sobre las siguientes cien.
- El loop tiene cuatro pasos: reunir entradas con la respuesta correcta anotada, correr el sistema, calificar cada salida y convertir esas calificaciones en un número comparable con la versión anterior.
- Se usa antes del lanzamiento, antes de cada cambio y después, sobre tráfico real. El caso que recorre el artículo es un asistente de soporte de un negocio de bicicletas, con 80 tickets y un tutorial que se puede correr.
- Hay evaluadores de código (baratos y exactos, ciegos al sentido) y un modelo que actúa como juez (más flexible, sesgado). El juez es parte del sistema que hay que probar: si coincide con personas solo el 60% de las veces, puede dar por bueno un producto que no lo es.
- Cierra con cómo leer números honestos (intervalos, pruebas A/B, tamaño de muestra), qué no dicen los benchmarks públicos y cómo convertir las evals en un hábito (barreras de salida y monitoreo).
- Es el punto de partida de la serie. El artículo sobre evals de agentes (10/10/2026) parte de acá y cambia el objeto de la prueba: no la respuesta, sino lo que el agente modificó.

## Relacionado
- [[Sergii Makarevych - Agentic evals]]
- [[Lotte Verheyden - How to build an eval set you can maintain]]
- [[Vercel - Agents are users, so your software needs evals]]

## Mis notas


## Texto original
Resumido a partir del texto completo del artículo en X, sin copiarlo.

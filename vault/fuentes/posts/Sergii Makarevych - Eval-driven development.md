---
title: "Eval-driven development: how to choose model, retrieval, and design by testing instead of guessing"
autor: "Sergii Makarevych (@sermakarevich)"
tipo: articulo-x
plataforma: "x.com"
url: "https://x.com/sermakarevich/status/2123078038598365335"
idioma: "en"
publicado: "2026-11-18"
guardado: 2026-12-01
temas:
  - agentes-y-evals
  - desarrollo-agentico
tags:
  - calidad-y-evals
  - experimentacion-y-prototipado
perfil:
  - tecnico
madurez: escalando
valor: aplicado
esfuerzo: "30-90min"
minutos: 43
minutos_origen: medido
estado: resumido
publish: false
---

# Eval-driven development: how to choose model, retrieval, and design by testing instead of guessing

**Sergii Makarevych (@sermakarevich)** · articulo-x · x.com · 2026-11-18 · [link](https://x.com/sermakarevich/status/2123078038598365335)

Temas: [[Agentes y evals]] · [[Desarrollo con agentes]]

## Por qué lo guardé
Lo sumamos porque cierra la serie en el momento del diseño: cómo usar las evals para elegir modelo, retrieval y arquitectura, no solo para controlar un agente que ya está en marcha.

## En una línea
Tercera parte de la serie: escribir las evals antes de construir el agente y usarlas para decidir modelo, retrieval y diseño, en lugar de guiarse por la última demo.

## Ideas clave
- Eval-driven development consiste en definir qué es "bueno" como pruebas puntuadas antes de construir, y someter a esas mismas pruebas cada decisión posterior (modelo, retrieval, un agente o varios, herramientas).
- Un "golden" empareja una entrada con una descripción de la conducta aceptable: qué tiene que pasar, qué no y cómo se puntúa. Los casos que fallan se conservan para que el error no vuelva sin que se note.
- Se puntúan tasas en varias corridas, no un acierto aislado, porque los agentes varían de una ejecución a otra. Un conjunto de guarda, apartado, cubre fallas ya conocidas.
- El código alcanza cuando una regla puede decidir; un modelo juez entra cuando hace falta leer. Las personas definen qué es aceptable y auditan al juez, no califican cada corrida.
- Se publica un cambio solo si gana de forma repetida y no rompe las fallas ya cubiertas. El conjunto crece con cada error que aparece en uso real.
- No reemplaza a los dos artículos anteriores: el primero explica cómo medir un sistema de una respuesta; el segundo, cómo medir a un agente. Este usa esas medidas para decidir el diseño desde el día uno.

## Relacionado
- [[Sergii Makarevych - Agentic evals]]
- [[Sergii Makarevych - How to write and test agent skills with evals]]
- [[Lotte Verheyden - How to build an eval set you can maintain]]

## Mis notas


## Texto original
Resumido a partir del texto completo del artículo en X, sin copiarlo.

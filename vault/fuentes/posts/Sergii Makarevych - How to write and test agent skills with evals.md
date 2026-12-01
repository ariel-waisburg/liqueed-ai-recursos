---
title: "How to write and test agent skills with evals"
autor: "Sergii Makarevych (@sermakarevich)"
tipo: articulo-x
plataforma: "x.com"
url: "https://x.com/sermakarevich/status/2112198653469241856"
idioma: "en"
publicado: "2026-10-19"
guardado: 2026-12-01
temas:
  - agentes-y-evals
  - desarrollo-agentico
tags:
  - calidad-y-evals
  - agent-engineering
perfil:
  - tecnico
madurez: escalando
valor: aplicado
esfuerzo: "30-90min"
minutos: 48
minutos_origen: medido
estado: resumido
publish: false
---

# How to write and test agent skills with evals

**Sergii Makarevych (@sermakarevich)** · articulo-x · x.com · 2026-10-19 · [link](https://x.com/sermakarevich/status/2112198653469241856)

Temas: [[Agentes y evals]] · [[Desarrollo con agentes]]

## Por qué lo guardé
Lo sumamos para quien aprueba una biblioteca interna de skills: muestra cómo medir si el agente las sigue y si seguirlas mejora el resultado, antes de instalarlas en todos los flujos.

## En una línea
Cuarta parte de la serie: cómo tomar una skill, extraer las ideas en las que se apoya y medir, en dos números, si el agente la sigue y si seguirla ayuda.

## Ideas clave
- El objeto acá no es el agente entero, sino una skill (un archivo de instrucciones que se instala o se escribe). Antes de que toque el prompt, se puede medir adhesión (si la sigue) y efecto (si seguirla mejora el resultado).
- Tener una skill instalada ya cuesta: su nombre y descripción ocupan tokens en cada turno. En una máquina de desarrollo revisada con el reporte skill-doctor, 81 de 89 skills listadas nunca se habían invocado. Además, publicar una skill no equivale a haberla probado.
- La misma skill puede cambiar de signo al pasar de un modelo o de un entorno a otro. El test de otra persona, por honesto que sea, se corrió en su entorno.
- Hay que declarar cómo se cargó la skill: según las pruebas que cita, el paso nativo de selección la activa alrededor de la mitad de las veces, y empeora a medida que crece el conjunto. Si no se aclara, los números mezclan dos condiciones.
- Antes de escribir instrucciones, propone una oración con un resultado medible. Las ideas de la skill se extraen de evidencia medida, no solo del texto, y eso es lo que se prueba.
- Completa la serie: los otros tres artículos cubren sistemas, agentes y el diseño guiado por evals; este se concentra en las skills compartidas.

## Relacionado
- [[Sergii Makarevych - Eval-driven development]]
- [[Sergii Makarevych - Agentic evals]]
- [[Uber - How Uber Evals 1 Million Agent Skill Invocations]]

## Mis notas


## Texto original
Resumido a partir del texto completo del artículo en X, sin copiarlo.

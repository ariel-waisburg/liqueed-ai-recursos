---
title: "¿Cuál es el número óptimo de agentes?"
autor: "Lorna Suriano (@lornasuriano)"
tipo: articulo-x
plataforma: "x.com"
url: "https://x.com/lornasuriano/status/2088742742499205219"
idioma: "es"
publicado: "2026-08-15"
guardado: 2026-12-01
temas:
  - agentes-y-evals
  - desarrollo-agentico
tags:
  - agent-engineering
  - costos-ia
perfil:
  - tecnico
  - producto
madurez: experimentando
valor: aplicado
esfuerzo: "<10min"
minutos: 5
minutos_origen: medido
estado: resumido
publish: false
---

# ¿Cuál es el número óptimo de agentes?

**Lorna Suriano (@lornasuriano)** · articulo-x · x.com · 2026-08-15 · [link](https://x.com/lornasuriano/status/2088742742499205219)

Temas: [[Agentes y evals]] · [[Desarrollo con agentes]]

## Por qué lo guardé
Lo sumamos porque, en español y con fuentes, da un criterio para decidir cuántos agentes usar en lugar de armar "oficinas de agentes" por moda.

## En una línea
Lorna Suriano repasa estudios de Princeton, Anthropic, Cognition y Google y llega a reglas simples para elegir entre un agente, varios en paralelo o un pipeline.

## Ideas clave
- Dos tensiones: separar de más pierde contexto (cada traspaso resume y descarta información) y juntar de más pierde especialización (un solo modelo puede ser bueno en una parte y malo en otra).
- Los estudios parecen contradecirse: Anthropic reporta mejores resultados con varios agentes en investigación y Cognition recomienda no hacerlo para escribir código.
- El estudio de Google ordena la cuestión: en tareas secuenciales, todas las variantes con varios agentes empeoraron, entre un 39% y un 70%.
- La pregunta clave es si las tareas se tocan entre sí. Si no (cada agente edita algo distinto y no depende del resultado de otro), conviene paralelizar; por ejemplo, diagnóstico de bugs o traducciones.
- Si se tocan, lo recomendado es un solo agente. Un pipeline (por ejemplo, implementador y revisor) solo se justifica con modelos distintos o si el revisor tiene contexto que el otro no tenía.
- Cierra con una skill propia que aplica estas reglas al repositorio.

## Relacionado
- [[Santi - Cuándo usar un workflow y cuándo un agente]]
- [[OpenAI - A practical guide to building agents]]
- [[Anthropic - Building effective agent automations]]

## Mis notas


## Texto original
Resumido a partir del texto completo del artículo en X, sin copiarlo.

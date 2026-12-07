---
title: "Agentes de IA 101: qué son y cómo funcionan"
autor: "santi (@santtiagom_)"
tipo: articulo-x
plataforma: "x.com"
url: "https://x.com/santtiagom_/status/2129233504357507256"
idioma: "es"
publicado: "2026-12-05"
guardado: 2026-12-07
temas:
  - agentes-y-evals
  - fundamentos-ia
tags:
  - fundamentos
  - agent-engineering
  - workflows-con-agentes
perfil:
  - producto
  - tecnico
  - cultura-organizacion
madurez: explorando
valor: concepto
esfuerzo: "10-30min"
minutos: 24
minutos_origen: medido
estado: resumido
publish: false
---

# Agentes de IA 101: qué son y cómo funcionan

**santi (@santtiagom_)** · articulo-x · x.com · 2026-12-05 · [link](https://x.com/santtiagom_/status/2129233504357507256)

Temas: [[Agentes y evals]] · [[Fundamentos técnicos de IA]]

## Por qué lo guardé
Lo sumamos como puerta de entrada, en español y sin pedir que se sepa programar: explica qué es un agente con un ejemplo cotidiano y lo arma pieza por pieza, incluidas dos decisiones que aparecen en cualquier equipo (workflow o agente, y armar uno propio o usar uno que ya existe).

## En una línea
Artículo de Santi que explica qué es un agente de IA, de qué piezas está hecho (modelo, instrucciones, tools, ciclo, memoria, permisos y harness) y cuándo conviene construirlo.

## Ideas clave
- Parte de un ejemplo cotidiano (organizar un viaje): un agente no es solo un chat, es un sistema que puede usar herramientas, recordar preferencias y saber qué decide solo y qué consulta.
- El modelo solo lee y escribe texto, y no recuerda nada de una llamada a otra. Lo rodean instrucciones, tools (nombre, descripción y datos que necesita), un ciclo que pide, ejecuta y decide el siguiente paso, contexto y memoria, y permisos. A ese entorno lo llama harness: agente = modelo + harness.
- Dos decisiones de diseño: si los pasos se pueden fijar de antemano, conviene un workflow; si el camino depende de lo que va apareciendo, entra el agente. La sección se superpone con su ficha más corta sobre ese criterio; esta es más completa y sirve como introducción.
- Tres niveles para tener un agente: usar uno que ya existe (ChatGPT, Claude, Codex) cuando la tarea es general; configurarlo con instrucciones, skills y tools; o armar el propio cuando tiene que vivir dentro de un producto o correr solo, con control sobre modelo, gasto y permisos.
- Recorre fallas frecuentes (arrastrar un error, autoaprobarse, perder el hilo, no saber cuándo parar) y propone mirar la traza para corregir la pieza que falló. Si un solo agente no alcanza, un patrón habitual es que uno use a otro como tool.
- Ya tenemos otras fichas suyas (workflow o agente, harness, flujo de trabajo). Esta no las reemplaza: las ordena y cubre el panorama.

## Relacionado
- [[Santi - Cuándo usar un workflow y cuándo un agente]]
- [[Santi - Harness Engineering explicado desde cero]]
- [[OpenAI - A practical guide to building agents]]

## Mis notas


## Texto original
Resumido a partir del texto completo del artículo en X, sin copiarlo.

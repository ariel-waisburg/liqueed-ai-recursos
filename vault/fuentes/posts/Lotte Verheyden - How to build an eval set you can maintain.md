---
title: "How to build an eval set you can maintain"
autor: "Lotte Verheyden (Langfuse)"
tipo: articulo-x
plataforma: "x.com"
url: "https://x.com/lotte_verheyden/status/2089838277729890437"
idioma: "en"
publicado: "2026-08-18"
guardado: 2026-12-01
temas:
  - agentes-y-evals
tags:
  - calidad-y-evals
perfil:
  - tecnico
madurez: escalando
valor: aplicado
esfuerzo: "<10min"
minutos: 5
minutos_origen: medido
estado: resumido
publish: false
---

# How to build an eval set you can maintain

**Lotte Verheyden (Langfuse)** · articulo-x · x.com · 2026-08-18 · [link](https://x.com/lotte_verheyden/status/2089838277729890437)

Temas: [[Agentes y evals]]

## Por qué lo guardé
Lo sumamos porque cubre el paso previo a las fichas de evals que ya tenemos: elegir qué medir en un agente que ya está en producción.

## En una línea
Una guía de la Langfuse Academy para elegir qué métricas evaluar en un agente: pocas, salidas de fallas reales y atadas a una decisión.

## Ideas clave
- Tres tipos de métricas: de objetivo (las que se quieren subir), guardrails (fallas que no se pueden permitir ni una vez) y operativas (para entender el sistema). Cuantas menos, mejor.
- La mayoría de las métricas salen del análisis de errores sobre trazas reales; las reglas de compliance, seguridad y formato se evalúan desde el primer día.
- Si un cambio simple en el prompt arregla una falla, se arregla y no se mide. Se mide lo que hay que seguir en el tiempo, como si la respuesta se apoya en el contexto recuperado o si el agente eligió la herramienta correcta.
- Cada métrica tiene que llevar a una acción (frenar un deploy, volver atrás un prompt, investigar). Si no cambia ninguna decisión, es ruido.
- Para empezar: leer de 30 a 50 trazas con una nota libre y un pasa/no pasa, agrupar las notas en categorías de falla y crear una métrica booleana por categoría.
- Mantenimiento: repetir el análisis después de cambios grandes, retirar métricas que llevan meses en 100% (salvo guardrails) y cuidarse de sobreajustar los prompts a las métricas. Linkea a documentación de Langfuse, pero el método no depende de la herramienta.

## Relacionado
- [[Uber - How Uber Evals 1 Million Agent Skill Invocations]]
- [[Vercel - Agents are users, so your software needs evals]]
- [[Yan et al. - What We Learned from a Year of Building with LLMs (Part I)]]

## Mis notas


## Texto original
Resumido a partir del texto completo del artículo en X (página de la Langfuse Academy), sin copiarlo.

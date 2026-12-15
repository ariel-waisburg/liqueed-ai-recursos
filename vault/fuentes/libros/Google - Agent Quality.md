---
title: "Agent Quality"
autor: "Meltem Subasioglu, Turan Bulmus y Wafae Bakkali (Google)"
tipo: guia
plataforma: "Kaggle (whitepaper de Google)"
url: "https://www.kaggle.com/whitepaper-agent-quality"
idioma: "en"
publicado: "2025-11"
guardado: 2026-12-14
temas:
  - agentes-y-evals
tags:
  - calidad-y-evals
  - agent-engineering
perfil:
  - tecnico
madurez: escalando
valor: framework
esfuerzo: "30-90min"
minutos: 52
minutos_origen: medido
estado: resumido
publish: false
---

# Agent Quality

**Meltem Subasioglu, Turan Bulmus y Wafae Bakkali (Google)** · guia · Kaggle (whitepaper de Google) · 2025-11 · [link](https://www.kaggle.com/whitepaper-agent-quality)

Temas: [[Agentes y evals]]

## Por qué lo guardé
Lo sumamos porque propone un marco para evaluar agentes que mira no solo si la tarea se hizo, sino cómo: cuatro pilares de calidad, evaluación del resultado y de la trayectoria, y observabilidad con logs, trazas y métricas.

## En una línea
Whitepaper de Google (día 4 de su curso de agentes) que propone cuatro pilares de calidad, una evaluación "de afuera hacia adentro" y la observabilidad con logs, trazas y métricas.

## Ideas clave
- Parten de que los agentes, al ser no deterministas, rompen la idea clásica de calidad del software: no alcanza con saber si la tarea se hizo, hay que mirar cómo se hizo.
- Cuatro pilares de calidad: efectividad, eficiencia de costos, seguridad y confianza del usuario.
- Evaluación "de afuera hacia adentro": primero el resultado de punta a punta (caja negra) y después la trayectoria (caja de vidrio), con métricas automáticas, un LLM como juez, el agente como juez y revisión humana como referencia calibrada.
- Observabilidad sobre tres pilares: logs (el diario), trazas (la narración) y métricas (el estado de salud), con ejemplos de registros y trazas.
- Cierran con un "volante de calidad": definir calidad, instrumentar, evaluar el proceso y usar lo que se aprende para mejorar, de modo que cada vuelta acumule impulso.
- Los ejemplos de instrumentación usan herramientas de Google (ADK, Cloud Trace), pero el marco de evaluación sirve para cualquier plataforma.

## Relacionado
- [[Lotte Verheyden - How to build an eval set you can maintain]]
- [[Uber - How Uber Evals 1 Million Agent Skill Invocations]]
- [[Vercel - Agents are users, so your software needs evals]]

## Mis notas


## Texto original
Resumido a partir de una copia en Markdown, derivada del PDF de noviembre de 2025 y alojada en un repositorio de terceros; el link de la ficha es la página oficial en Kaggle, cuya versión vigente puede traer cambios. Sin copiar texto.

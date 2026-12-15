---
title: "Context Engineering: Sessions & Memory"
autor: "Kimberly Milam y Antonio Gulli (Google)"
tipo: guia
plataforma: "Kaggle (whitepaper de Google)"
url: "https://www.kaggle.com/whitepaper-context-engineering-sessions-and-memory"
idioma: "en"
publicado: "2025-11"
guardado: 2026-12-14
temas:
  - agentes-y-evals
  - fundamentos-ia
tags:
  - context-engineering
  - agent-engineering
perfil:
  - tecnico
madurez: escalando
valor: concepto
esfuerzo: "30-90min"
minutos: 73
minutos_origen: medido
estado: resumido
publish: false
---

# Context Engineering: Sessions & Memory

**Kimberly Milam y Antonio Gulli (Google)** · guia · Kaggle (whitepaper de Google) · 2025-11 · [link](https://www.kaggle.com/whitepaper-context-engineering-sessions-and-memory)

Temas: [[Agentes y evals]] · [[Fundamentos técnicos de IA]]

## Por qué lo guardé
Lo sumamos porque explica con detalle cómo armar el contexto de un agente en dos piezas, la sesión en curso y la memoria que persiste entre sesiones, y trata decisiones concretas como compactar historiales largos, consolidar memorias y registrar de dónde salió cada una.

## En una línea
Whitepaper de Google (día 3 de su curso de agentes) sobre cómo armar el contexto de un agente con dos piezas: la sesión (la conversación en curso) y la memoria (lo que persiste entre sesiones).

## Ideas clave
- Definen la ingeniería de contexto como armar de forma dinámica, en la ventana del modelo, el historial, las memorias y el conocimiento externo. La sesión maneja el "ahora"; la memoria, la personalización de largo plazo.
- Sesiones largas: la ventana de contexto, el costo por tokens y la latencia obligan a compactar el historial, con técnicas como truncar por tokens o resumir de forma recursiva. También piden redactar datos personales antes de guardar la sesión.
- La memoria va más allá de RAG: RAG vuelve al agente experto en hechos y la memoria lo vuelve experto en el usuario. La describen como un proceso LLM de extracción, consolidación y recuperación.
- La consolidación integra lo nuevo con lo existente, resuelve conflictos y borra redundancias, y conviene correrla en segundo plano después de responder para no sumar latencia.
- Alcance de la memoria (por usuario, por sesión o por aplicación), tipos de información y organización son decisiones de diseño. También tratan la memoria multimodal.
- La procedencia de cada memoria (de dónde salió y cómo cambió) sirve para evaluar su confiabilidad, y la validación ayuda a frenar el envenenamiento de memorias.

## Relacionado
- [[Anthropic - Effective context engineering for AI agents]]
- [[Anthropic - Building always-on agents]]
- [[Google - Introduction to Agents]]

## Mis notas


## Texto original
Resumido a partir del PDF de noviembre de 2025 (lo leímos en una copia alojada en otro sitio); el link de la ficha es la página oficial en Kaggle, cuya versión vigente puede traer cambios. Sin copiar texto.

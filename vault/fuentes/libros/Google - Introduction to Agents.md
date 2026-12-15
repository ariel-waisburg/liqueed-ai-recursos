---
title: "Introduction to Agents"
autor: "Alan Blount, Antonio Gulli, Shubham Saboo, Michael Zimmermann y Vladimir Vuskovic (Google)"
tipo: guia
plataforma: "Kaggle (whitepaper de Google)"
url: "https://www.kaggle.com/whitepaper-introduction-to-agents"
idioma: "en"
publicado: "2025-11"
guardado: 2026-12-14
temas:
  - agentes-y-evals
  - fundamentos-ia
tags:
  - agent-engineering
  - fundamentos
perfil:
  - tecnico
  - producto
madurez: experimentando
valor: framework
esfuerzo: "30-90min"
minutos: 56
minutos_origen: medido
estado: resumido
publish: false
---

# Introduction to Agents

**Alan Blount, Antonio Gulli, Shubham Saboo, Michael Zimmermann y Vladimir Vuskovic (Google)** · guia · Kaggle (whitepaper de Google) · 2025-11 · [link](https://www.kaggle.com/whitepaper-introduction-to-agents)

Temas: [[Agentes y evals]] · [[Fundamentos técnicos de IA]]

## Por qué lo guardé
Lo sumamos como puerta de entrada al tema para perfiles técnicos y de producto: define qué es un agente a partir de modelo, herramientas y orquestación, propone una taxonomía de cinco niveles y explica por qué la calidad depende de la ingeniería de todo el sistema y no solo del prompt.

## En una línea
Whitepaper de Google (día 1 de su curso de agentes) que define qué es un agente, lo descompone en modelo, herramientas y orquestación, y propone una taxonomía de cinco niveles.

## Ideas clave
- Un agente se describe con tres componentes: el modelo (el "cerebro"), las herramientas (las "manos") y la capa de orquestación, que gobierna un ciclo de pensar, actuar y observar.
- Taxonomía de niveles: 0 (el modelo solo), 1 (conectado a herramientas), 2 (estratégico, con ingeniería de contexto), 3 (sistema multiagente, donde los agentes se tratan como herramientas) y 4 (se amplía creando nuevas herramientas o agentes).
- Como el comportamiento es probabilístico, proponen "Agent Ops": medir como en un experimento A/B, usar un LLM como juez para evaluar calidad, fijar métricas como criterio de salida a producción, depurar con trazas de OpenTelemetry y valorar el feedback humano.
- Dedican una sección a la interoperabilidad: agentes con personas, con otros agentes y con pagos, donde mencionan protocolos en desarrollo como A2A y AP2.
- La conclusión: el trabajo pasa de definir lógica explícita a guiar, acotar y depurar a una entidad autónoma, y el éxito depende de la ingeniería de todo el sistema (contratos de herramientas, manejo de errores, contexto y evaluación), no solo del prompt.
- Es una guía de Google: los ejemplos de despliegue usan su plataforma, pero el marco conceptual no depende de ella. Es la primera de una serie de cinco.

## Relacionado
- [[OpenAI - A practical guide to building agents]]
- [[Santi - Agentes de IA 101]]
- [[Kaggle y Google - 5-Day AI Agents Intensive]]

## Mis notas


## Texto original
Resumido a partir del PDF de noviembre de 2025 (lo leímos en una copia alojada en otro sitio); el link de la ficha es la página oficial en Kaggle, cuya versión vigente puede traer cambios. Sin copiar texto.

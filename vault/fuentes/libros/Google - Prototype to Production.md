---
title: "Prototype to Production"
autor: "Sokratis Kartakis, Gabriela Hernandez Larios, Ran Li, Elia Secchi, Huang Xia y Anant Nawalgaria (Google)"
tipo: guia
plataforma: "Kaggle (whitepaper de Google)"
url: "https://www.kaggle.com/whitepaper-prototype-to-production"
idioma: "en"
publicado: "2026-05 (actualización de la versión de noviembre de 2025)"
guardado: 2026-12-14
temas:
  - agentes-y-evals
  - gobernanza-ia
tags:
  - mlops
  - calidad-y-evals
perfil:
  - tecnico
madurez: escalando
valor: framework
esfuerzo: "30-90min"
minutos: 37
minutos_origen: medido
estado: resumido
publish: false
---

# Prototype to Production

**Sokratis Kartakis, Gabriela Hernandez Larios, Ran Li, Elia Secchi, Huang Xia y Anant Nawalgaria (Google)** · guia · Kaggle (whitepaper de Google) · 2026-05 (actualización de la versión de noviembre de 2025) · [link](https://www.kaggle.com/whitepaper-prototype-to-production)

Temas: [[Agentes y evals]] · [[Gobernanza de IA]]

## Por qué lo guardé
Lo sumamos porque describe cómo llevar un agente a producción: evaluación como control del pipeline, despliegues graduales con todo versionado para poder volver atrás, y un ciclo de operación que convierte cada incidente en un caso de la suite de evaluación.

## En una línea
Whitepaper de Google (día 5 de su curso de agentes) con una guía para llevar un agente a producción: evaluación como control de calidad, CI/CD, despliegues graduales, operación y protocolo A2A.

## Ideas clave
- Plantean una brecha de "última milla": dicen que en la práctica con clientes cerca del 80 % del esfuerzo no va a la inteligencia del agente sino a la infraestructura, la seguridad y la validación.
- Tres pilares: evaluación automatizada, despliegue automatizado (CI/CD) y observabilidad. La evaluación es una compuerta: o una revisión manual antes del pull request, o un paso del pipeline que bloquea el despliegue si cae una métrica.
- Despliegues graduales (canary, blue-green, pruebas A/B y feature flags), con todo versionado (código, prompts, esquemas de herramientas, memoria y datasets de evaluación) para poder volver atrás.
- En producción proponen un ciclo observar, actuar y evolucionar: cada incidente de seguridad, como un nuevo ataque de inyección de prompts, pasa a ser un caso permanente de la suite de evaluación.
- Para varios agentes, A2A organiza la colaboración entre agentes y MCP el acceso a herramientas: los presentan como complementarios, no competidores.
- Los ejemplos prácticos usan el Agent Starter Pack de Google Cloud; el marco de AgentOps (personas, proceso y tecnología) no depende de esa plataforma.

> [!note] Nota de captura
> Leímos la versión actualizada en mayo de 2026 (PDF de 41 páginas, compartido por un link de Drive). La página oficial enlazada es la fuente pública del documento.

## Relacionado
- [[Google - Agent Quality]]
- [[IMDA - Model AI Governance Framework for Agentic AI]]
- [[Uber - How Uber Evals 1 Million Agent Skill Invocations]]

## Mis notas


## Texto original
Resumido a partir del PDF de la versión de mayo de 2026, sin copiar texto. El link de la ficha es la página oficial en Kaggle.

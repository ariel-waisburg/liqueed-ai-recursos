---
title: "Agent Tools & Interoperability with MCP"
autor: "Mike Styer, Kanchana Patlolla, Madhuranjan Mohan y Sal Diaz (Google)"
tipo: guia
plataforma: "Kaggle (whitepaper de Google)"
url: "https://www.kaggle.com/whitepaper-agent-tools-and-interoperability-with-mcp"
idioma: "en"
publicado: "2025-11"
guardado: 2026-12-14
temas:
  - agentes-y-evals
  - gobernanza-ia
tags:
  - agent-engineering
  - seguridad-ia
perfil:
  - tecnico
madurez: escalando
valor: concepto
esfuerzo: "30-90min"
minutos: 57
minutos_origen: medido
estado: resumido
publish: false
---

# Agent Tools & Interoperability with MCP

**Mike Styer, Kanchana Patlolla, Madhuranjan Mohan y Sal Diaz (Google)** · guia · Kaggle (whitepaper de Google) · 2025-11 · [link](https://www.kaggle.com/whitepaper-agent-tools-and-interoperability-with-mcp)

Temas: [[Agentes y evals]] · [[Gobernanza de IA]]

## Por qué lo guardé
Lo sumamos porque junta buenas prácticas para diseñar herramientas para agentes con una mirada sobria de MCP: qué resuelve como estándar abierto y qué riesgos de seguridad trae en una empresa, desde la inyección de capacidades hasta el problema del 'confused deputy'.

## En una línea
Whitepaper de Google (día 2 de su curso de agentes) sobre cómo diseñar herramientas para agentes y sobre el Model Context Protocol, con sus ventajas y sus riesgos para uso en empresas.

## Ideas clave
- Buenas prácticas de diseño de herramientas: documentar bien (la descripción le habla al modelo), describir acciones y no implementaciones, publicar tareas y no llamadas a una API, mantener cada herramienta acotada, devolver salidas concisas y validar.
- Una herramienta no debería ser un envoltorio fino de una API: las APIs las usan desarrolladores que conocen todos los parámetros, y los agentes las usan de forma dinámica.
- MCP se presenta como un estándar abierto que resuelve el problema de integraciones "N por M" con una arquitectura de hosts, clientes y servidores sobre JSON-RPC. Además de herramientas define recursos, prompts, sampling, elicitation y roots.
- Ventajas que señalan: desarrollo más rápido y un ecosistema reutilizable, y descubrimiento dinámico de herramientas.
- Riesgos para empresas: MCP nació centrado en desarrolladores y no trae de fábrica seguridad, identidad ni observabilidad de nivel empresarial. Describen ataques como inyección dinámica de capacidades, "tool shadowing" y el problema del "confused deputy".
- Recomiendan defensa en capas (pasarelas de API para aplicar políticas, SDKs endurecidos con listas de permitidos) y advierten que el estándar da interoperabilidad pero la empresa debe construir el marco seguro y auditable.

## Relacionado
- [[Cloudflare - Code Mode]]
- [[OWASP - Top 10 2025 de riesgos para LLMs y aplicaciones de IA generativa]]
- [[Google - Introduction to Agents]]

## Mis notas


## Texto original
Resumido a partir del PDF de noviembre de 2025 (lo leímos en una copia alojada en otro sitio); el link de la ficha es la página oficial en Kaggle, cuya versión vigente puede traer cambios. Sin copiar texto.
